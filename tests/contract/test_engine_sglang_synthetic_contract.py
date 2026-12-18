"""5C: explicit composition of a third own synthetic engine and toy format.

Legacy fixtures/tests and Core/Engine sources are unchanged. No vendor runtime.
"""
import copy
import hashlib
import json
import unittest
from contextlib import ExitStack
from dataclasses import replace
from unittest.mock import Mock, patch

import test_engine_fixture_contract as legacy

from core.contracts.artifact_formats import DEFAULT_FORMAT_REGISTRY, ArtifactFormatRegistry
from core.contracts.engine import (
    BackendKind, DiscoveryResult, EstimateState, ExpectedIdentity, ExtensionResourceEstimate,
    ExtensionResourceProfile, ExtensionResourceUnit, MetricSample, Observation, PlanScope,
    Presence, ResourceEstimate, StopReason, descriptor_from_recipe,
)
from core.contracts.engine_ports import ProbeReply, ProbeRequest
from core.contracts.identity import parse_recipe, verify_artifacts
from core.contracts.recipe import CAPABILITIES, RESOURCE_UNITS, ResultStatus, ValueRule
from core.verification.evidence import (
    EvidenceExpectation, EvidenceOutcome, EvidenceProvenance, EvidenceScope,
    MatchStatus, Receipt, VerificationLevel, bind_recipe_identity, match_receipt,
)
from engines.registry import PluginCatalog, PluginState
from engines.vllm.plugin import PLUGIN as VLLM
from engines.llama_cpp.plugin import PLUGIN as LLAMA
from engines.sglang_synthetic.extension import (
    EXECUTABLE, FAMILY, PROFILE_SOURCE, declared_argv,
)
from engines.sglang_synthetic.format import FORMAT, HANDLER, INDEX_PATH
from engines.sglang_synthetic.plugin import PLUGIN_V1, PLUGIN_V2

ROOT = legacy.ROOT / "engines"
NAME = "fx-sglang-synthetic-01"
CATALOG = PluginCatalog((VLLM, LLAMA, PLUGIN_V1, PLUGIN_V2))
POLICY = replace(legacy.POLICY,
    executables=legacy.POLICY.executables | {(FAMILY, EXECUTABLE)},
    literals=legacy.POLICY.literals | {(FAMILY, "model")},
    options=legacy.POLICY.options + (
        (FAMILY, "--fixture-context", ValueRule("integer", minimum=1, maximum=1000000)),
        (FAMILY, "--fixture-slots", ValueRule("integer", minimum=1, maximum=64)),
        (FAMILY, "--fixture-static-fraction", ValueRule("integer", minimum=1, maximum=10000)),
        (FAMILY, "--fixture-profile", ValueRule("integer", minimum=1, maximum=2)),
    ),
    format_registry=ArtifactFormatRegistry(DEFAULT_FORMAT_REGISTRY.entries + (HANDLER,)),
)
ok, stamp, clock, cancel, DEADLINE = legacy.ok, legacy.stamp, legacy.clock, legacy.cancel, legacy.DEADLINE


def parse(data, policy=POLICY, catalog=CATALOG, *, experimental=False, historical=False):
    exts = (catalog.historical_validators() if historical else
            catalog.new_recipe_validators(include_experimental=experimental))
    return parse_recipe(json.dumps(data).encode(), policy, exts)


class SGLangSyntheticContract(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / (NAME + ".json")).read_bytes())
        self.raw = {k: v.encode() for k, v in
                    json.loads((ROOT / (NAME + "-bytes.json")).read_bytes()).items()}
        self.recipe = self.value(parse(self.data))
        self.desc = self.value(descriptor_from_recipe(self.recipe))
        self.adapter = self.value(CATALOG.resolve(self.desc))
        self.valid = self.value(self.adapter.validate_recipe(self.recipe, POLICY))
        self.check = verify_artifacts(self.recipe.manifest, legacy.MemoryReader(self.raw), POLICY)
        self.value(self.check)
        self.plan = self.value(self.adapter.build_launch_plan(
            self.valid, self.check, PlanScope.SYNTHETIC, POLICY))
        self.runtime = replace(self.plan.expected_identity(), workload_id="shared-job",
                               owner_id="shared-owner", generation_id="shared-gen")

    def value(self, result):
        self.assertEqual(result.status, ResultStatus.OK, result.issue)
        return result.value

    def reject(self, result, status=None, code=None):
        self.assertNotEqual(result.status, ResultStatus.OK)
        self.assertIsNone(result.value)
        if status is not None:
            self.assertEqual(result.status, status, result.issue)
        if code is not None:
            self.assertEqual(result.issue.code, code)

    def variant(self):
        data = copy.deepcopy(self.data)
        body = data["body"]
        body["engine"]["adapter_version"] = "2"
        body["extensions"]["data"]["profile_revision"] = 2
        body["settings"]["argv"] = declared_argv(body["extensions"]["data"])
        return data

    def profile(self):
        return tuple(ResourceEstimate(name, row["value"], row["unit"], row["source_id"],
            EstimateState.ESTIMATED if row["state"] == "estimated" else EstimateState.UNAVAILABLE,
            stamp(), "fixture-assumption")
            for name, row in self.data["body"]["resources"]["estimates"].items())

    def optional(self):
        key = self.adapter.profile_key
        identity = ExpectedIdentity(self.recipe.digest, self.desc.engine_digest, self.recipe.manifest.digest)
        return ExtensionResourceProfile(key, identity, (
            ExtensionResourceEstimate("static_memory_fraction", 7250, ExtensionResourceUnit.BASIS_POINTS,
                PROFILE_SOURCE, EstimateState.ESTIMATED, stamp(), "fixture-assumption"),
            ExtensionResourceEstimate("cpu_threads", None, ExtensionResourceUnit.THREADS,
                PROFILE_SOURCE, EstimateState.UNAVAILABLE, stamp(), "fixture-assumption"),
        ))

    def test_explicit_three_family_composition_old_catalog_and_golden_unchanged(self):
        old = PluginCatalog((VLLM, LLAMA))
        self.reject(old.resolve(self.desc), ResultStatus.UNSUPPORTED)
        self.reject(parse(self.data, catalog=old), ResultStatus.UNSUPPORTED)
        self.assertEqual(self.desc.backend_kind, BackendKind.NATIVE)
        for family in legacy.FAMILIES:
            with self.subTest(family=family):
                data = json.loads((ROOT / f"fx-{family}-engine-01.json").read_bytes())
                original = self.value(parse(data, legacy.POLICY, old))
                extended = self.value(parse(data))
                self.assertEqual(original.digest, extended.digest)
                self.assertEqual(original.manifest.digest, extended.manifest.digest)
                desc = self.value(descriptor_from_recipe(extended))
                other = self.value(CATALOG.resolve(desc))
                self.reject(other.validate_recipe(self.recipe, POLICY), ResultStatus.UNSUPPORTED)
                self.reject(self.adapter.validate_recipe(extended, POLICY), ResultStatus.UNSUPPORTED)
                payloads = json.loads((legacy.ROOT / "recipe" / f"fx-{family}-01-bytes.json").read_bytes())
                check = verify_artifacts(extended.manifest, legacy.MemoryReader(
                    {k: v.encode() for k, v in payloads.items()}), POLICY)
                validated = self.value(other.validate_recipe(extended, POLICY))
                plan = self.value(other.build_launch_plan(validated, check, PlanScope.SYNTHETIC, POLICY))
                golden = json.loads((ROOT / f"fx-{family}-engine-01-plan.json").read_bytes())
                self.assertEqual(list(plan.argv), golden["argv"])
                self.assertEqual(plan.artifact_count, golden["artifact_count"])
                self.assertEqual(plan.artifact_size_bytes, golden["artifact_size_bytes"])
                self.assertEqual(plan.scope.value, golden["scope"])
                self.reject(self.adapter.build_launch_plan(self.valid, check, PlanScope.SYNTHETIC, POLICY),
                            ResultStatus.STALE)
                self.assertNotEqual(plan.engine_digest, self.plan.engine_digest)

    def test_exact_adapter_version_schema_and_opt_in(self):
        data = self.variant()
        self.reject(parse(data))
        recipe = self.value(parse(data, experimental=True))
        desc = self.value(descriptor_from_recipe(recipe))
        self.reject(CATALOG.resolve(desc), ResultStatus.BLOCKED)
        adapter = self.value(CATALOG.resolve(desc, include_experimental=True))
        validated = self.value(adapter.validate_recipe(recipe, POLICY))
        self.assertNotEqual(self.desc.engine_digest, desc.engine_digest)
        self.reject(self.adapter.validate_recipe(recipe, POLICY), ResultStatus.UNSUPPORTED)
        self.reject(adapter.validate_recipe(self.recipe, POLICY), ResultStatus.UNSUPPORTED)
        check = verify_artifacts(recipe.manifest, legacy.MemoryReader(self.raw), POLICY)
        plan = self.value(adapter.build_launch_plan(validated, check, PlanScope.SYNTHETIC, POLICY))
        self.assertNotEqual(plan.plan_digest, self.plan.plan_digest)
        self.assertEqual(plan.argv[-1], "2")
        self.assertEqual(recipe.manifest.digest, self.recipe.manifest.digest)
        for change in ("unknown-version", "wrong-data", "wrong-schema"):
            bad = copy.deepcopy(data)
            if change == "unknown-version":
                bad["body"]["engine"]["adapter_version"] = "3"
            elif change == "wrong-data":
                bad["body"]["extensions"]["data"]["profile_revision"] = 1
                bad["body"]["settings"]["argv"] = declared_argv(bad["body"]["extensions"]["data"])
            else:
                bad["body"]["extensions"]["schema_version"] = 2
            self.reject(parse(bad, experimental=True))
        self.reject(CATALOG.resolve(replace(desc, adapter_version="3")), ResultStatus.UNSUPPORTED)
        self.reject(PluginCatalog((replace(PLUGIN_V1, contract_version=99),)).resolve(self.desc),
                    ResultStatus.UNSUPPORTED)
        with self.assertRaises(ValueError):
            PluginCatalog((PLUGIN_V1, PLUGIN_V1))

    def test_lifecycle_historical_replay_and_tombstone(self):
        for state in (PluginState.DEPRECATED, PluginState.DISABLED, PluginState.RETIRED):
            with self.subTest(state=state):
                spy = Mock(side_effect=AssertionError("factory must not run"))
                plugin = replace(PLUGIN_V1, state=state,
                                 factory=None if state is PluginState.RETIRED else spy)
                catalog = PluginCatalog((VLLM, LLAMA, plugin, PLUGIN_V2))
                self.reject(catalog.resolve(self.desc, include_experimental=True), ResultStatus.BLOCKED)
                self.reject(parse(self.data, catalog=catalog, experimental=True))
                past = self.value(parse(self.data, catalog=catalog, historical=True))
                self.assertEqual(past.digest, self.recipe.digest)
                self.assertEqual(past.manifest.digest, self.recipe.manifest.digest)
                spy.assert_not_called()
        tombstone = PluginCatalog((replace(PLUGIN_V1, state=PluginState.RETIRED,
                                          factory=None, validator=None), PLUGIN_V2))
        self.assertEqual(self.value(tombstone.describe(FAMILY, "1")).state, PluginState.RETIRED)
        self.reject(tombstone.resolve(self.desc), ResultStatus.BLOCKED)
        self.reject(parse(self.data, catalog=tombstone, historical=True))
        # A previously recorded receipt/digest is unchanged, not a new admission.
        self.assertEqual(self.value(CATALOG.resolve(self.desc)).descriptor, self.desc)

    def test_format_exact_manifest_byte_metadata_bound_no_default(self):
        self.reject(parse(self.data, replace(POLICY, format_registry=None)),
                    ResultStatus.UNSUPPORTED, "UNSUPPORTED_ARTIFACT_FORMAT")
        self.assertIsNone(POLICY.format_registry.get("draft", FORMAT))
        self.assertIsNone(POLICY.format_registry.get("model", FORMAT.upper()))
        with self.assertRaises(ValueError):
            ArtifactFormatRegistry((HANDLER, HANDLER))
        for kind in ("role", "path", "oversize", "missing", "wrong-format"):
            data = copy.deepcopy(self.data)
            model = data["body"]["model"]
            if kind == "role":
                model["artifacts"][1]["role"] = "part"
            elif kind == "path":
                model["artifacts"][1]["path"] = "other.fixture"
            elif kind == "oversize":
                model["artifacts"][0]["size_bytes"] = 129
            elif kind == "missing":
                model["artifacts"].pop()
            else:
                model["format"] = "safetensors"
            self.reject(parse(data))
        raw = dict(self.raw)
        raw["model/" + INDEX_PATH] = b"bad member\n"
        self.reject(verify_artifacts(self.recipe.manifest, legacy.MemoryReader(raw), POLICY))
        # Correct hash/size but wrong toy index semantics: metadata still rejects.
        data = copy.deepcopy(self.data)
        index = data["body"]["model"]["artifacts"][0]
        index.update(size_bytes=len(raw["model/" + INDEX_PATH]),
                     sha256=hashlib.sha256(raw["model/" + INDEX_PATH]).hexdigest())
        recipe = self.value(parse(data))
        self.reject(verify_artifacts(recipe.manifest, legacy.MemoryReader(raw), POLICY),
                    ResultStatus.INVALID, "FORMAT_METADATA_INVALID")
        other_policy = replace(POLICY, format_registry=ArtifactFormatRegistry(POLICY.format_registry.entries))
        reader = Mock()
        self.reject(verify_artifacts(self.recipe.manifest, reader, other_policy))
        reader.read.assert_not_called()
        other_recipe = self.value(parse(self.data, other_policy))
        self.assertEqual(other_recipe.digest, self.recipe.digest)
        other_check = verify_artifacts(other_recipe.manifest, legacy.MemoryReader(self.raw), other_policy)
        self.reject(self.adapter.build_launch_plan(self.valid, other_check, PlanScope.SYNTHETIC, POLICY),
                    ResultStatus.STALE)

    def test_optional_capability_resource_consumption_exact(self):
        matrix = self.value(self.adapter.capabilities(self.desc))
        self.assertEqual(set(dict(matrix.entries)), set(CAPABILITIES))
        self.assertEqual(len(RESOURCE_UNITS), 14)
        key = self.adapter.profile_key
        ext = self.value(matrix.extension(key))
        self.value(ext.demand("synthetic_chunked_prefill"))
        self.reject(matrix.demand("synthetic_chunked_prefill"), ResultStatus.UNKNOWN)
        self.reject(ext.demand("dflash"), ResultStatus.UNKNOWN)
        self.reject(matrix.extension(replace(key, version=2)), ResultStatus.UNKNOWN)
        self.reject(matrix.extension(replace(key, descriptor=replace(self.desc, adapter_version="2"))),
                    ResultStatus.UNKNOWN)
        profile = self.optional()
        self.value(self.adapter.validate_optional_resources(self.valid, profile, POLICY))
        fraction, cpu = profile.estimates
        for rows in ((fraction,), (replace(fraction, value=7251), cpu),
                     (replace(fraction, unit=ExtensionResourceUnit.BYTES), cpu),
                     (replace(fraction, state=EstimateState.MEASURED), cpu),
                     (fraction, replace(cpu, value=4, state=EstimateState.ESTIMATED)),
                     (replace(fraction, source_id="foreign"), cpu)):
            self.reject(self.adapter.validate_optional_resources(
                self.valid, replace(profile, estimates=rows), POLICY))
        self.reject(self.adapter.validate_optional_resources(self.valid,
            replace(profile, identity=replace(profile.identity, recipe_digest="sha256:" + "d"*64)),
            POLICY), ResultStatus.STALE)
        self.assertNotIn("gmu", self.recipe.body.fields["resources"]["estimates"])

    def test_strict_family_declared_fields(self):
        for kind in ("image", "extra", "boolean", "gmu", "dflash", "unsupported-cap",
                     "argv", "vendor-source", "non-synthetic", "native-unsafe"):
            data = copy.deepcopy(self.data)
            body = data["body"]
            args = body["extensions"]["data"]
            if kind == "image":
                body["engine"]["image_digest"] = body["engine"].pop("native_runtime_digest")
            elif kind == "extra":
                args["unknown"] = 0
            elif kind == "boolean":
                args["static_memory_fraction_bp"] = True
            elif kind == "gmu":
                body["resources"]["estimates"]["gmu"] = {
                    "state":"estimated", "value":7250, "unit":"basis_points", "source_id":PROFILE_SOURCE}
            elif kind == "dflash":
                args["dflash"] = True
            elif kind == "unsupported-cap":
                body["capabilities"]["speculative_decoding"] = "SUPPORTED"
            elif kind == "argv":
                body["settings"]["argv"][-1]["value"] = 2
            elif kind == "vendor-source":
                body["model"]["source"]["repo_id"] = "vendor/model"
            elif kind == "non-synthetic":
                body["trust_class"] = "local"
            else:
                body["settings"]["argv"][0]["value"] = "python"
            self.reject(parse(data))

    def test_golden_and_receipt_identity_no_promotion(self):
        golden = json.loads((ROOT / (NAME + "-plan.json")).read_bytes())
        for name in ("recipe_digest", "engine_digest", "model_manifest_digest", "plan_digest",
                     "artifact_count", "artifact_size_bytes"):
            self.assertEqual(getattr(self.plan, name), golden[name])
        self.assertEqual(list(self.plan.argv), golden["argv"])
        self.assertEqual(self.plan.scope.value, golden["scope"])
        identity = bind_recipe_identity(self.recipe, "fake-hw", "1", "fake-env",
            plan_digest=self.plan.plan_digest, workload_id=self.runtime.workload_id,
            owner_id=self.runtime.owner_id, generation_id=self.runtime.generation_id)
        receipt = Receipt(EvidenceScope.GENERATION, identity, EvidenceOutcome.PASS,
                          VerificationLevel.V4_GENERATION, EvidenceProvenance.SYNTHETIC, "fixture")
        expected = EvidenceExpectation(EvidenceScope.GENERATION, identity,
            VerificationLevel.V4_GENERATION, EvidenceProvenance.SYNTHETIC)
        self.assertEqual(match_receipt(expected, receipt).status, MatchStatus.MATCHED)
        other = self.value(parse(self.variant(), experimental=True))
        other_adapter = self.value(CATALOG.resolve(self.value(descriptor_from_recipe(other)),
                                                    include_experimental=True))
        other_valid = self.value(other_adapter.validate_recipe(other, POLICY))
        other_plan = self.value(other_adapter.build_launch_plan(
            other_valid, verify_artifacts(other.manifest, legacy.MemoryReader(self.raw), POLICY),
            PlanScope.SYNTHETIC, POLICY))
        other_identity = bind_recipe_identity(other, "fake-hw", "1", "fake-env",
            plan_digest=other_plan.plan_digest, workload_id=self.runtime.workload_id,
            owner_id=self.runtime.owner_id, generation_id=self.runtime.generation_id)
        self.assertEqual(match_receipt(replace(expected, identity=other_identity), receipt).status,
                         MatchStatus.STALE)
        self.assertEqual(match_receipt(replace(expected, provenance=EvidenceProvenance.LOCAL), receipt).status,
                         MatchStatus.UNKNOWN)

    def test_all_ten_operations_no_effect_and_exact_identity(self):
        # All fixtures loaded before guarding external effects.
        foreign = replace(self.runtime, engine_digest="sha256:" + "d"*64)
        desc = self.desc
        reader, transport = Mock(), Mock()
        targets = ("builtins.open", "io.open", "os.open", "os.system", "os.unlink",
                   "os.remove", "os.mkdir", "os.rename", "os.replace", "subprocess.Popen",
                   "subprocess.run", "socket.socket", "socket.create_connection", "importlib.import_module")
        with ExitStack() as stack:
            spies = [stack.enter_context(patch(target, side_effect=AssertionError("forbidden effect")))
                     for target in targets]
            adapter = self.value(CATALOG.resolve(desc))
            reader.discover.return_value = ok(DiscoveryResult(desc, desc, Presence.PRESENT, "fake", stamp()))
            self.value(adapter.discover(desc, reader, DEADLINE, clock()))
            self.reject(adapter.discover(replace(desc, adapter_version="2"), reader, DEADLINE, clock()))
            self.value(adapter.capabilities(desc))
            self.reject(adapter.capabilities(replace(desc, adapter_version="2")))
            self.value(adapter.validate_recipe(self.recipe, POLICY))
            self.value(adapter.estimate_resources(self.valid, self.profile()))
            self.value(adapter.validate_optional_resources(self.valid, self.optional(), POLICY))
            self.reject(adapter.estimate_resources(self.valid, ()), ResultStatus.UNKNOWN)
            self.value(adapter.build_launch_plan(self.valid, self.check, PlanScope.SYNTHETIC, POLICY))
            self.reject(adapter.build_launch_plan(self.valid, self.check, "runtime", POLICY), ResultStatus.BLOCKED)
            obs = Observation(self.runtime, self.runtime, Presence.PRESENT, "fake", stamp())
            reader.read.return_value = ok(obs)
            self.value(adapter.observe(self.runtime, reader, DEADLINE, clock(), 10))
            transport.request.return_value = ok(ProbeReply(self.runtime, "health", b'{"healthy":true}', stamp()))
            self.assertTrue(self.value(adapter.health(self.runtime, transport, DEADLINE, cancel(), clock())).healthy)
            request = ProbeRequest(self.runtime, "generation", b"fixture", 2)
            transport.request.return_value = ok(ProbeReply(self.runtime, "generation",
                b'{"generated_tokens":1,"text":"x"}', stamp()))
            self.value(adapter.generation_probe(self.runtime, request, transport, DEADLINE, cancel(), clock()))
            self.value(adapter.stop_plan(self.runtime, obs, stamp(130), 10, "fixture-exclusive", StopReason.REQUESTED))
            reader.read.return_value = ok((MetricSample("active_slots", 0, "slots", "fake",
                                                        stamp(), self.runtime, EstimateState.MEASURED),))
            self.value(adapter.collect_metrics(self.runtime, reader, DEADLINE, clock(), 10))
            reader.reset_mock()
            transport.reset_mock()
            self.reject(adapter.observe(foreign, reader, DEADLINE, clock(), 10), ResultStatus.BLOCKED)
            self.reject(adapter.health(foreign, transport, DEADLINE, cancel(), clock()), ResultStatus.BLOCKED)
            self.reject(adapter.generation_probe(foreign, request, transport, DEADLINE, cancel(), clock()),
                        ResultStatus.BLOCKED)
            self.reject(adapter.stop_plan(foreign, obs, stamp(130), 10, "fixture-exclusive", StopReason.REQUESTED),
                        ResultStatus.BLOCKED)
            self.reject(adapter.collect_metrics(foreign, reader, DEADLINE, clock(), 10), ResultStatus.BLOCKED)
            reader.read.assert_not_called()
            transport.request.assert_not_called()
            for spy in spies:
                spy.assert_not_called()
