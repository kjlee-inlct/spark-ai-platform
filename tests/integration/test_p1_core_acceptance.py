"""P1.4 narrow E2E: existing independent fixtures, pure public contracts only.

The broader RC/EA/LG permutations remain P9 work. No real engine, executor,
service, model fetch, secret lookup or runtime authority is created here.
"""
from contextlib import ExitStack, contextmanager
from dataclasses import replace
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

TESTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TESTS / "contract"))
import test_engine_fixture_contract as prior
import test_engine_sglang_synthetic_contract as third
import test_legacy_compatibility as legacy

from core.compatibility.legacy_observation import PortState
from core.contracts.engine import (
    DiscoveryResult, EstimateState, MetricSample, Observation, PlanScope,
    Presence, ResourceEstimate, StopReason, descriptor_from_recipe,
)
from core.contracts.engine_ports import ProbeReply, ProbeRequest
from core.contracts.identity import parse_recipe, verify_artifacts
from core.contracts.recipe import ResultStatus
from core.verification.evidence import (
    EvidenceExpectation, EvidenceOutcome, EvidenceProvenance, EvidenceScope,
    MatchStatus, NotApplicable, Receipt, VerificationLevel, bind_recipe_identity,
    match_receipt,
)

FAMILIES = ("vllm", "llamacpp", "sglang-synthetic")
DIGEST_FIELDS = ("recipe_digest", "engine_digest", "model_manifest_digest", "plan_digest")
EFFECTS = (
    "builtins.open", "io.open", "os.open", "os.system", "os.unlink", "os.remove",
    "os.mkdir", "os.rename", "os.replace", "subprocess.Popen", "subprocess.run",
    "socket.socket", "socket.create_connection",
)


@contextmanager
def no_external_effects():
    """Count attempted calls even if the subject catches the exception."""
    with ExitStack() as stack:
        spies = tuple(stack.enter_context(patch(name, side_effect=AssertionError("forbidden effect")))
                      for name in EFFECTS)
        yield
        for spy in spies:
            spy.assert_not_called()


class CoreAcceptanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Only fixed source/fixture reads before the effect boundary.
        cls.inputs = {}
        for family in FAMILIES:
            name = third.NAME if family == FAMILIES[2] else f"fx-{family}-engine-01"
            root = prior.ROOT / "engines"
            body = json.loads((root / (name + ".json")).read_bytes())
            payload_path = (root / (name + "-bytes.json") if family == FAMILIES[2]
                            else prior.ROOT / "recipe" / f"fx-{family}-01-bytes.json")
            raw = {k: v.encode() for k, v in json.loads(payload_path.read_bytes()).items()}
            golden = json.loads((root / (name + "-plan.json")).read_bytes())
            cls.inputs[family] = (body, raw, golden)
        legacy.LegacyCompatibilityContract.setUpClass()

    def value(self, result):
        self.assertIs(result.status, ResultStatus.OK, result.issue)
        return result.value

    def chain(self, family):
        body, raw, golden = self.inputs[family]
        policy, catalog = third.POLICY, third.CATALOG
        recipe = self.value(parse_recipe(json.dumps(body).encode(), policy,
                                        catalog.new_recipe_validators()))
        desc = self.value(descriptor_from_recipe(recipe))
        adapter = self.value(catalog.resolve(desc))
        validated = self.value(adapter.validate_recipe(recipe, policy))
        checked = verify_artifacts(recipe.manifest, prior.MemoryReader(raw), policy)
        self.value(checked)
        plan = self.value(adapter.build_launch_plan(validated, checked, PlanScope.SYNTHETIC, policy))
        self.assertEqual(list(plan.argv), golden["argv"])
        self.assertEqual(plan.artifact_count, golden["artifact_count"])
        self.assertEqual(plan.artifact_size_bytes, golden["artifact_size_bytes"])
        self.assertEqual(plan.scope.value, golden["scope"])
        for name in DIGEST_FIELDS:
            if name in golden:
                self.assertEqual(getattr(plan, name), golden[name])
        self.assertEqual(plan.recipe_digest, recipe.digest)
        self.assertEqual(plan.engine_digest, desc.engine_digest)
        self.assertEqual(plan.model_manifest_digest, recipe.manifest.digest)
        self.assertFalse(plan.expected_identity().generation_bound)
        bound = replace(plan.expected_identity(), workload_id="synthetic-job",
                        owner_id="synthetic-owner", generation_id="synthetic-gen")
        return recipe, adapter, validated, plan, bound

    def evidence(self, recipe, plan, bound, scope):
        args = {}
        if scope is EvidenceScope.RECIPE:
            args.update(plan_not_applicable=NotApplicable.RECIPE_ONLY,
                        generation_not_applicable=NotApplicable.RECIPE_ONLY)
        elif scope is EvidenceScope.PLAN:
            args.update(plan_digest=plan.plan_digest, generation_not_applicable=NotApplicable.PLAN_ONLY)
        else:
            args.update(plan_digest=plan.plan_digest, workload_id=bound.workload_id,
                        owner_id=bound.owner_id, generation_id=bound.generation_id)
        identity = bind_recipe_identity(recipe, "synthetic-hw", "p1-acceptance-v1",
                                        "synthetic-env", **args)
        self.assertEqual(identity.recipe_digest, plan.recipe_digest)
        self.assertEqual(identity.engine_digest, plan.engine_digest)
        self.assertEqual(identity.model_manifest_digest, plan.model_manifest_digest)
        level = {EvidenceScope.RECIPE: VerificationLevel.V1_SCHEMA,
                 EvidenceScope.PLAN: VerificationLevel.V2_COMPATIBLE,
                 EvidenceScope.GENERATION: VerificationLevel.V4_GENERATION}[scope]
        expected = EvidenceExpectation(scope, identity, level, EvidenceProvenance.SYNTHETIC)
        receipt = Receipt(scope, identity, EvidenceOutcome.PASS, level,
                          EvidenceProvenance.SYNTHETIC, "synthetic-receipt")
        return expected, receipt

    def test_three_family_ten_operations_and_scope_bound_receipts(self):
        seen = []
        with no_external_effects():
            for family in FAMILIES:
                with self.subTest(family=family):
                    recipe, adapter, validated, plan, bound = self.chain(family)
                    desc = self.value(descriptor_from_recipe(recipe))
                    reader, transport = Mock(), Mock()
                    reader.discover.return_value = prior.ok(DiscoveryResult(
                        desc, desc, Presence.PRESENT, "fake", prior.stamp()))
                    self.value(adapter.discover(desc, reader, prior.DEADLINE, prior.clock()))
                    self.value(adapter.capabilities(desc))
                    body = self.inputs[family][0]["body"]
                    estimates = tuple(ResourceEstimate(
                        name, row["value"], row["unit"], row["source_id"],
                        EstimateState.ESTIMATED if row["state"] == "estimated" else EstimateState.UNAVAILABLE,
                        prior.stamp(), "fixture-assumption")
                        for name, row in body["resources"]["estimates"].items())
                    self.value(adapter.estimate_resources(validated, estimates))
                    obs = Observation(bound, bound, Presence.PRESENT, "fake", prior.stamp())
                    reader.read.return_value = prior.ok(obs)
                    self.value(adapter.observe(bound, reader, prior.DEADLINE, prior.clock(), 10))
                    transport.request.return_value = prior.ok(ProbeReply(
                        bound, "health", b'{"healthy":true}', prior.stamp()))
                    self.assertTrue(self.value(adapter.health(bound, transport, prior.DEADLINE,
                                                             prior.cancel(), prior.clock())).healthy)
                    request = ProbeRequest(bound, "generation", b"fixture", 2)
                    transport.request.return_value = prior.ok(ProbeReply(
                        bound, "generation", b'{"generated_tokens":1,"text":"x"}', prior.stamp()))
                    self.value(adapter.generation_probe(bound, request, transport, prior.DEADLINE,
                                                        prior.cancel(), prior.clock()))
                    self.value(adapter.stop_plan(bound, obs, prior.stamp(130), 10,
                                                 "fixture-exclusive", StopReason.REQUESTED))
                    reader.read.return_value = prior.ok((MetricSample(
                        "active_slots", 0, "slots", "fake", prior.stamp(), bound, EstimateState.MEASURED),))
                    self.value(adapter.collect_metrics(bound, reader, prior.DEADLINE, prior.clock(), 10))
                    for scope in EvidenceScope:
                        expected, receipt = self.evidence(recipe, plan, bound, scope)
                        match = match_receipt(expected, receipt)
                        self.assertIs(match.status, MatchStatus.MATCHED)
                        self.assertIs(match.outcome, EvidenceOutcome.PASS)
                        self.assertFalse(hasattr(match, "ready"))
                    seen.append(plan)
            for field in DIGEST_FIELDS:
                self.assertEqual(len({getattr(plan, field) for plan in seen}), 3)

    def test_lg06_actual_plan_identity_dimensions_and_incomplete_scope(self):
        with no_external_effects():
            recipe, _, _, plan, bound = self.chain("vllm")
            expected, receipt = self.evidence(recipe, plan, bound, EvidenceScope.GENERATION)
            for field in (*DIGEST_FIELDS, "hardware_id", "test_version", "environment_id",
                          "workload_id", "owner_id", "generation_id"):
                with self.subTest(field=field):
                    changed = "sha256:" + "9"*64 if field.endswith("digest") else "different"
                    wrong = replace(receipt, identity=replace(receipt.identity, **{field: changed}))
                    match = match_receipt(expected, wrong)
                    self.assertIs(match.status, MatchStatus.STALE)
                    self.assertIsNone(match.outcome)
                    missing = replace(receipt, identity=replace(receipt.identity, **{field: None}))
                    match = match_receipt(expected, missing)
                    self.assertIs(match.status, MatchStatus.UNKNOWN)
                    self.assertIsNone(match.outcome)
            for scope in (EvidenceScope.RECIPE, EvidenceScope.PLAN):
                other_expected, other_receipt = self.evidence(recipe, plan, bound, scope)
                self.assertIs(match_receipt(expected, other_receipt).status, MatchStatus.STALE)
                self.assertIs(match_receipt(other_expected, receipt).status, MatchStatus.STALE)
                no_reason = replace(other_receipt, identity=replace(
                    other_receipt.identity, generation_not_applicable=None))
                self.assertIs(match_receipt(other_expected, no_reason).status, MatchStatus.INVALID)

    def test_lg06_cross_family_and_history_outcomes_not_promoted(self):
        with no_external_effects():
            chains = [self.chain(family) for family in FAMILIES]
            pairs = [self.evidence(recipe, plan, bound, EvidenceScope.GENERATION)
                     for recipe, _, _, plan, bound in chains]
            for index, (expected, receipt) in enumerate(pairs):
                for other, (_, foreign) in enumerate(pairs):
                    if other != index:
                        self.assertIs(match_receipt(expected, foreign).status, MatchStatus.STALE)
                history = tuple(replace(receipt, result=state, receipt_id=f"history-{i}")
                                for i, state in enumerate((EvidenceOutcome.FAIL, EvidenceOutcome.NOT_RUN,
                                    EvidenceOutcome.SKIPPED_BY_POLICY, EvidenceOutcome.BLOCKED)))
                history += (replace(receipt, provenance=EvidenceProvenance.UPSTREAM_REPORTED,
                                    receipt_id="history-upstream"),)
                before = tuple((row.receipt_id, row.result, row.provenance, row.identity) for row in history)
                for row in history:
                    match = match_receipt(expected, row)
                    self.assertIs(match.status, MatchStatus.MATCHED if row.result is EvidenceOutcome.FAIL
                                  else MatchStatus.UNKNOWN)
                    self.assertIs(match.outcome, EvidenceOutcome.FAIL if row.result is EvidenceOutcome.FAIL else None)
                    self.assertFalse(hasattr(match, "effective_level"))
                self.assertIs(match_receipt(expected, receipt).outcome, EvidenceOutcome.PASS)
                self.assertEqual(before, tuple((row.receipt_id, row.result, row.provenance, row.identity)
                                               for row in history))

    def test_read_only_legacy_provider_plan_receipt_and_endpoint_mismatch(self):
        # Reuse pinned catalog/profile/fixture setup and pure projection helper.
        helper = legacy.LegacyCompatibilityContract()
        with no_external_effects():
            catalog, provider, plans = helper.plans()
            self.assertEqual((len(catalog.lanes), len(catalog.target_index), len(catalog.ca_map)), (22, 29, 8))
            self.assertEqual(len(plans), 5)
            self.assertFalse(hasattr(provider, "activate"))
            evidence = {}
            for row in helper.rows:
                target = row["target"]
                lane, plan = plans[target]
                recipe = self.value(provider.resolve(row["alias"]))
                self.assertEqual(recipe.digest, row["digest"])
                self.assertEqual(recipe.digest, plan.recipe_digest)
                bound = helper.synthetic_bound(plan)
                snapshot = helper.snapshot(lane, plan, bound, bound)
                self.assertIs(snapshot.observed_endpoints[0].state, PortState.OBSERVED)
                self.assertEqual(snapshot.observed_endpoints[0].identity, bound)
                expected, receipt = self.evidence(recipe, plan, bound, EvidenceScope.GENERATION)
                self.assertIs(match_receipt(expected, receipt).status, MatchStatus.MATCHED)
                evidence[target] = expected, receipt
                stale = replace(bound, generation_id="different-generation")
                snapshot = helper.snapshot(lane, plan, bound, stale)
                self.assertIs(snapshot.generation.status, ResultStatus.STALE)
                self.assertIsNone(snapshot.observed_endpoints[0].value)
                self.assertFalse(hasattr(snapshot, "ready"))
                bad = replace(receipt, identity=replace(receipt.identity, generation_id=stale.generation_id))
                self.assertIs(match_receipt(expected, bad).status, MatchStatus.STALE)
            for left, right in (("flash-unsloth", "flash-unsloth-iq3"), ("stock", "flash")):
                self.assertIs(match_receipt(evidence[left][0], evidence[right][1]).status, MatchStatus.STALE)


if __name__ == "__main__":
    unittest.main()
