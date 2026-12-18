"""P1.2 EA cross-family contract smoke, independent of unit-test modules.

All fixtures load before the no-effect boundary. No real executor, SDK,
network, credential lookup or write is permitted during adapter operations.
"""
import copy
import json
import unittest
from contextlib import ExitStack
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import Mock, patch

from core.contracts.engine import (
    DiscoveryResult, EstimateState, MetricSample, Observation, PlanScope, Presence,
    ResourceEstimate, SampleTime, StopReason, descriptor_from_recipe,
)
from core.contracts.engine_ports import Deadline, ProbeReply, ProbeRequest
from core.contracts.identity import ArtifactRead, ArtifactReadState, parse_recipe, verify_artifacts
from core.contracts.recipe import ExtensionValidators, Result, ResultStatus, ValidationPolicy, ValueRule
from core.verification.evidence import (
    EvidenceExpectation, EvidenceOutcome, EvidenceProvenance, EvidenceScope, MatchStatus,
    Receipt, VerificationLevel, bind_recipe_identity, match_receipt,
)
from engines.base import AdapterRegistry
from engines.vllm.adapter import VllmAdapter
from engines.vllm.extension import validate_extension as validate_vllm
from engines.llama_cpp.adapter import LlamaCppAdapter
from engines.llama_cpp.extension import validate_extension as validate_llama

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "p1"
FAMILIES = ("vllm", "llamacpp")
POLICY = ValidationPolicy(
    roots={"fixture-root"}, mount_pairs={("fixture-root", "model-dir")},
    executables={("vllm", "vllm"), ("llamacpp", "llama-server")},
    literals={("vllm", "serve"), ("vllm", "model")},
    options=(
        ("vllm", "--revision", ValueRule("reference", ("model_revision",))),
        ("vllm", "--served-model-name", ValueRule("reference", ("served_alias",))),
        ("vllm", "--max-model-len", ValueRule("integer", minimum=1)),
        ("vllm", "--max-num-seqs", ValueRule("integer", minimum=1)),
        ("vllm", "--gpu-memory-utilization", ValueRule("integer", minimum=1, maximum=10000)),
        ("vllm", "--kv-cache-dtype", ValueRule("enum", ("fp8",))),
        ("llamacpp", "-m", ValueRule("reference", ("first_part",))),
        ("llamacpp", "--alias", ValueRule("reference", ("served_alias",))),
        ("llamacpp", "-c", ValueRule("integer", minimum=1)),
        ("llamacpp", "--parallel", ValueRule("integer", minimum=1)),
        ("llamacpp", "--cache-type-k", ValueRule("enum", ("q8",))),
        ("llamacpp", "--cache-type-v", ValueRule("enum", ("q8",))),
        ("llamacpp", "--mmap", ValueRule("boolean")),
        ("llamacpp", "-md", ValueRule("reference", ("draft",))),
    ),
    env=(("vllm", "SYNTHETIC_MODE", ValueRule("enum", ("test",))),),
    secret_refs={"backend-auth"}, platforms={"linux-arm64"},
    orchestration_policies={"fixture-exclusive"},
)
EXTENSIONS = ExtensionValidators((("vllm", 1, validate_vllm), ("llamacpp", 1, validate_llama)))
DEADLINE = Deadline("contract-clock", 100, 200)


def stamp(ns=120):
    return SampleTime(datetime(2026, 1, 1, tzinfo=timezone.utc), ns, "contract-clock")


def clock(*times):
    obj = Mock()
    obj.sample.side_effect = [stamp(t) for t in (times or (110, 130))]
    return obj


def cancel(*states):
    obj = Mock()
    obj.is_cancelled.side_effect = list(states or (False, False))
    return obj


def ok(value):
    return Result(ResultStatus.OK, value)


def parse(value, policy=POLICY):
    return parse_recipe(json.dumps(value).encode(), policy, EXTENSIONS)


class MemoryReader:
    def __init__(self, payloads):
        self.payloads = payloads

    def read(self, request):
        key = request.scope + "/" + request.descriptor.path
        if key not in self.payloads:
            return ArtifactRead(ArtifactReadState.ABSENT)
        return ArtifactRead(ArtifactReadState.PRESENT, request, (self.payloads[key],))


class EngineFixtureContract(unittest.TestCase):
    def setUp(self):
        self.data, self.raw, self.recipes, self.adapters = {}, {}, {}, {}
        self.validated, self.checks, self.plans, self.identities = {}, {}, {}, {}
        for family, cls in zip(FAMILIES, (VllmAdapter, LlamaCppAdapter), strict=True):
            data = json.loads((ROOT / "engines" / f"fx-{family}-engine-01.json").read_bytes())
            payloads = json.loads((ROOT / "recipe" / f"fx-{family}-01-bytes.json").read_bytes())
            self.data[family] = data
            self.raw[family] = {k: v.encode() for k, v in payloads.items()}
            result = parse(data)
            self.assertEqual(result.status, ResultStatus.OK, result.issue)
            recipe = self.recipes[family] = result.value
            adapter = self.adapters[family] = cls(descriptor_from_recipe(recipe).value)
            validated = adapter.validate_recipe(recipe, POLICY)
            self.assertEqual(validated.status, ResultStatus.OK, validated.issue)
            self.validated[family] = validated.value
            checked = verify_artifacts(recipe.manifest, MemoryReader(self.raw[family]), POLICY)
            self.assertEqual(checked.status, ResultStatus.OK, checked.issue)
            self.checks[family] = checked
            result = adapter.build_launch_plan(validated.value, checked, PlanScope.SYNTHETIC, POLICY)
            self.assertEqual(result.status, ResultStatus.OK, result.issue)
            self.plans[family] = result.value
            # Deliberately identical runtime labels across both engines.
            self.identities[family] = replace(result.value.expected_identity(),
                workload_id="shared-job", owner_id="shared-owner", generation_id="shared-gen")
        self.registry = AdapterRegistry(tuple((f, "1", self.adapters[f]) for f in FAMILIES))

    def profile(self, family):
        return tuple(ResourceEstimate(name, row["value"], row["unit"], row["source_id"],
            EstimateState.ESTIMATED if row["state"] == "estimated" else EstimateState.UNAVAILABLE,
            stamp(), "contract-profile")
            for name, row in self.data[family]["body"]["resources"]["estimates"].items())

    def reject(self, result, expected=None):
        self.assertNotEqual(result.status, ResultStatus.OK)
        if expected is not None:
            self.assertEqual(result.status, expected, result.issue)
        self.assertIsNone(result.value)

    def test_dispatch_distinct_plans_and_receipts(self):
        a, b = FAMILIES
        self.assertEqual(self.data[a]["body"]["settings"]["served_alias"],
                         self.data[b]["body"]["settings"]["served_alias"])
        for field in ("recipe_digest", "engine_digest", "model_manifest_digest", "plan_digest"):
            self.assertNotEqual(getattr(self.plans[a], field), getattr(self.plans[b], field))
        self.assertNotEqual(self.plans[a].argv, self.plans[b].argv)
        self.assertNotEqual(self.adapters[a].capabilities(self.adapters[a].descriptor).value,
                            self.adapters[b].capabilities(self.adapters[b].descriptor).value)
        self.reject(self.registry.resolve("unknown", "1"), ResultStatus.UNSUPPORTED)
        self.reject(self.registry.resolve(a, "2"), ResultStatus.UNSUPPORTED)
        identities = {}
        for family in FAMILIES:
            self.assertIs(self.registry.resolve(family, "1").value, self.adapters[family])
            runtime = self.identities[family]
            identities[family] = bind_recipe_identity(self.recipes[family], "fake-hw", "1", "fake-env",
                plan_digest=runtime.plan_digest, workload_id=runtime.workload_id,
                owner_id=runtime.owner_id, generation_id=runtime.generation_id)
        receipt = Receipt(EvidenceScope.GENERATION, identities[a], EvidenceOutcome.PASS,
                          VerificationLevel.V4_GENERATION, EvidenceProvenance.SYNTHETIC, "fixture")
        expected = EvidenceExpectation(EvidenceScope.GENERATION, identities[b],
                                       VerificationLevel.V4_GENERATION, EvidenceProvenance.SYNTHETIC)
        self.assertEqual(match_receipt(expected, receipt).status, MatchStatus.STALE)
        local = replace(expected, identity=identities[a], provenance=EvidenceProvenance.LOCAL)
        self.assertEqual(match_receipt(local, receipt).status, MatchStatus.UNKNOWN)

    def test_cross_family_declared_recipe_plan_and_artifacts(self):
        for family, other in (FAMILIES, FAMILIES[::-1]):
            with self.subTest(family=family):
                adapter = self.adapters[family]
                self.reject(adapter.validate_recipe(self.recipes[other], POLICY), ResultStatus.UNSUPPORTED)
                self.reject(adapter.build_launch_plan(self.validated[other], self.checks[other],
                            PlanScope.SYNTHETIC, POLICY), ResultStatus.INVALID)
                self.reject(adapter.build_launch_plan(self.validated[family], self.checks[other],
                            PlanScope.SYNTHETIC, POLICY), ResultStatus.STALE)
                for field in ("extensions", "model"):
                    data = copy.deepcopy(self.data[family])
                    data["body"][field] = copy.deepcopy(self.data[other]["body"][field])
                    self.reject(parse(data))
                denied = copy.deepcopy(self.data[family])
                denied["body"]["settings"]["mounts"][0]["relative_path"] = "../outside"
                self.reject(parse(denied))
                denied = copy.deepcopy(self.data[family])
                denied["body"]["model"]["immutable_revision"] = "latest"
                self.reject(parse(denied))
                self.reject(adapter.estimate_resources(self.validated[family], self.profile(other)))

    def test_discovery_unknown_and_timeout_for_both(self):
        for family in FAMILIES:
            with self.subTest(family=family):
                adapter = self.adapters[family]
                desc = adapter.descriptor
                reader = Mock()
                for presence in (Presence.ABSENT, Presence.UNKNOWN):
                    reader.discover.return_value = ok(DiscoveryResult(desc, None, presence, "fake", stamp()))
                    self.assertEqual(adapter.discover(desc, reader, DEADLINE, clock()).value.presence,
                                     presence)
                reader.discover.side_effect = RuntimeError("redact-secret")
                result = adapter.discover(desc, reader, DEADLINE, clock())
                self.reject(result, ResultStatus.FAILED)
                self.assertNotIn("redact-secret", repr(result))
                reader.reset_mock()
                self.reject(adapter.discover(desc, reader, DEADLINE, clock(200)), ResultStatus.BLOCKED)
                reader.discover.assert_not_called()

    def test_observation_stop_and_probe_cross_identity(self):
        for family, other in (FAMILIES, FAMILIES[::-1]):
            with self.subTest(family=family):
                adapter, identity, foreign = self.adapters[family], self.identities[family], self.identities[other]
                inventory, transport = Mock(), Mock()
                wrong = Observation(identity, foreign, Presence.PRESENT, "fake", stamp())
                inventory.read.return_value = ok(wrong)
                self.reject(adapter.observe(identity, inventory, DEADLINE, clock(), 10), ResultStatus.STALE)
                self.reject(adapter.stop_plan(identity, wrong, stamp(130), 10, "fixture-exclusive",
                                              StopReason.SWITCH), ResultStatus.STALE)
                stale = Observation(identity, identity, Presence.PRESENT, "fake", stamp(100))
                self.reject(adapter.stop_plan(identity, stale, stamp(130), 10, "fixture-exclusive",
                                              StopReason.SWITCH), ResultStatus.STALE)
                absent = Observation(identity, None, Presence.UNKNOWN, "fake", stamp())
                self.reject(adapter.stop_plan(identity, absent, stamp(130), 10, "fixture-exclusive",
                                              StopReason.SWITCH), ResultStatus.UNKNOWN)
                transport.request.return_value = ok(ProbeReply(foreign, "health",
                                                               b'{"healthy":true}', stamp()))
                self.reject(adapter.health(identity, transport, DEADLINE, cancel(), clock()),
                            ResultStatus.STALE)
                request = ProbeRequest(identity, "generation", b"fixture", 2)
                transport.request.return_value = ok(ProbeReply(identity, "health",
                                                               b'{"healthy":true}', stamp()))
                self.reject(adapter.generation_probe(identity, request, transport, DEADLINE,
                                                     cancel(), clock()), ResultStatus.INVALID)
                transport.request.return_value = ok(ProbeReply(identity, "generation",
                    b'{"generated_tokens":1,"text":"x"}', stamp()))
                self.reject(adapter.generation_probe(identity, request, transport, DEADLINE,
                                                     cancel(False, True), clock(110)), ResultStatus.BLOCKED)
                self.reject(adapter.generation_probe(identity, request, transport, DEADLINE,
                                                     cancel(), clock(110, 200)), ResultStatus.BLOCKED)

    def test_metrics_cross_identity_unknown_and_malformed(self):
        for family, other in (FAMILIES, FAMILIES[::-1]):
            with self.subTest(family=family):
                adapter, identity = self.adapters[family], self.identities[family]
                row = MetricSample("kv_bytes", None, "bytes", "fake", stamp(), identity,
                                   EstimateState.UNAVAILABLE)
                reader = Mock()
                reader.read.return_value = ok((row, replace(row, name="resident_bytes", value=0,
                                                            state=EstimateState.MEASURED)))
                result = adapter.collect_metrics(identity, reader, DEADLINE, clock(), 10)
                self.assertEqual(result.status, ResultStatus.OK)
                self.assertEqual([x.value for x in result.value], [None, 0])
                for value in ((), (row, row), ("bad",)):
                    reader.read.return_value = ok(value)
                    self.reject(adapter.collect_metrics(identity, reader, DEADLINE, clock(), 10),
                                ResultStatus.INVALID)
                reader.read.return_value = ok((replace(row, identity=self.identities[other]),))
                self.reject(adapter.collect_metrics(identity, reader, DEADLINE, clock(), 10),
                            ResultStatus.STALE)
                reader.read.return_value = ok((row,))
                self.reject(adapter.collect_metrics(identity, reader, DEADLINE, clock(110, 140), 10),
                            ResultStatus.STALE)
                self.reject(adapter.collect_metrics(identity, reader, DEADLINE, clock(110, 200), 10),
                            ResultStatus.BLOCKED)

    def test_all_operations_positive_negative_no_external_effect(self):
        targets = ("builtins.open", "io.open", "os.open", "os.system", "os.unlink",
                   "os.remove", "os.mkdir", "os.rename", "os.replace", "subprocess.Popen",
                   "subprocess.run", "socket.socket", "socket.create_connection")
        for family, other in (FAMILIES, FAMILIES[::-1]):
            with self.subTest(family=family), ExitStack() as stack:
                spies = [stack.enter_context(patch(target, side_effect=AssertionError("forbidden effect")))
                         for target in targets]
                adapter, identity, foreign = self.adapters[family], self.identities[family], self.identities[other]
                desc = adapter.descriptor
                reader, transport = Mock(), Mock()
                reader.discover.return_value = ok(DiscoveryResult(desc, desc, Presence.PRESENT, "fake", stamp()))
                self.assertEqual(adapter.discover(desc, reader, DEADLINE, clock()).status, ResultStatus.OK)
                self.reject(adapter.discover(self.adapters[other].descriptor, reader, DEADLINE, clock()),
                            ResultStatus.UNSUPPORTED)
                self.assertEqual(adapter.capabilities(desc).status, ResultStatus.OK)
                self.reject(adapter.capabilities(self.adapters[other].descriptor), ResultStatus.UNSUPPORTED)
                self.assertEqual(adapter.validate_recipe(self.recipes[family], POLICY).status, ResultStatus.OK)
                self.reject(adapter.validate_recipe(self.recipes[other], POLICY), ResultStatus.UNSUPPORTED)
                self.assertEqual(adapter.estimate_resources(self.validated[family], self.profile(family)).status,
                                 ResultStatus.OK)
                self.reject(adapter.estimate_resources(self.validated[family], ()), ResultStatus.UNKNOWN)
                self.assertEqual(adapter.build_launch_plan(self.validated[family], self.checks[family],
                                 PlanScope.SYNTHETIC, POLICY).status, ResultStatus.OK)
                self.reject(adapter.build_launch_plan(self.validated[family], self.checks[other],
                            PlanScope.SYNTHETIC, POLICY), ResultStatus.STALE)
                obs = Observation(identity, identity, Presence.PRESENT, "fake", stamp())
                reader.read.return_value = ok(obs)
                self.assertEqual(adapter.observe(identity, reader, DEADLINE, clock(), 10).status, ResultStatus.OK)
                self.reject(adapter.observe(foreign, reader, DEADLINE, clock(), 10), ResultStatus.BLOCKED)
                transport.request.return_value = ok(ProbeReply(identity, "health", b'{"healthy":false}', stamp()))
                self.assertFalse(adapter.health(identity, transport, DEADLINE, cancel(), clock()).value.healthy)
                self.reject(adapter.health(foreign, transport, DEADLINE, cancel(), clock()), ResultStatus.BLOCKED)
                request = ProbeRequest(identity, "generation", b"fixture", 2)
                transport.request.return_value = ok(ProbeReply(identity, "generation",
                    b'{"generated_tokens":1,"text":"x"}', stamp()))
                self.assertEqual(adapter.generation_probe(identity, request, transport, DEADLINE,
                    cancel(), clock()).status, ResultStatus.OK)
                self.reject(adapter.generation_probe(foreign, request, transport, DEADLINE, cancel(), clock()),
                            ResultStatus.BLOCKED)
                self.assertEqual(adapter.stop_plan(identity, obs, stamp(130), 10, "fixture-exclusive",
                    StopReason.REQUESTED).status, ResultStatus.OK)
                self.reject(adapter.stop_plan(foreign, obs, stamp(130), 10, "fixture-exclusive",
                    StopReason.REQUESTED), ResultStatus.BLOCKED)
                reader.read.return_value = ok((MetricSample("active_slots", 0, "slots", "fake",
                                                             stamp(), identity, EstimateState.MEASURED),))
                self.assertEqual(adapter.collect_metrics(identity, reader, DEADLINE, clock(), 10).status,
                                 ResultStatus.OK)
                self.reject(adapter.collect_metrics(foreign, reader, DEADLINE, clock(), 10), ResultStatus.BLOCKED)
                for spy in spies:
                    spy.assert_not_called()
