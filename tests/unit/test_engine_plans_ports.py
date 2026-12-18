"""P1.2 2B: plan binding 및 injected read/probe guard. 실제 I/O 없음."""
import hashlib
import unittest
from dataclasses import FrozenInstanceError, replace
from unittest.mock import Mock, patch

from core.contracts.engine import (
    DiscoveryResult, EstimateState, ExpectedIdentity, LaunchPlan, MetricSample,
    Observation, PlanScope, Presence, StopReason, build_stop_plan,
    build_synthetic_launch_plan, descriptor_from_recipe, validate_engine_recipe,
)
from core.contracts.engine_ports import Deadline, EngineAdapter, ProbeReply, ProbeRequest
from core.contracts.identity import canonical_json_bytes, parse_recipe, verify_artifacts
from core.contracts.recipe import Result, ResultStatus
from engines.base import collect_metrics, discover_engine, generation_probe, health_probe, observe_engine
from test_engine_contract import D, identity, sample
from test_recipe_body import EXTENSIONS, POLICY, encode, fixture
from test_recipe_identity import FakeReader, payloads


def ok(value):
    return Result(ResultStatus.OK, value)


def clock(*times):
    obj = Mock()
    obj.sample.side_effect = [sample(t) for t in times]
    return obj


def cancel(*states):
    obj = Mock()
    obj.is_cancelled.side_effect = list(states)
    return obj


class PlanTests(unittest.TestCase):
    def setUp(self):
        self.recipe = parse_recipe(encode(fixture("vllm")), POLICY, EXTENSIONS).value
        self.checked = verify_artifacts(self.recipe.manifest, FakeReader(payloads("vllm")), POLICY)
        self.validated = validate_engine_recipe(self.recipe, "vllm", POLICY, EXTENSIONS).value
        self.argv = ("vllm", "serve", "MODEL_REF", "--revision", "REV", "--max-model-len", "4096")
        self.flags = frozenset({"--revision", "--max-model-len"})

    def build(self, **changes):
        args = dict(validated=self.validated, artifact_check=self.checked,
                    scope=PlanScope.SYNTHETIC, argv=self.argv, policy=POLICY,
                    extensions=EXTENSIONS, allowed_flags=self.flags)
        args.update(changes)
        return build_synthetic_launch_plan(**args)

    def test_exact_plan_digest_and_immutable(self):
        result = self.build()
        self.assertEqual(result.status, ResultStatus.OK, result.issue)
        plan = result.value
        self.assertIsInstance(plan, LaunchPlan)
        self.assertEqual(plan.plan_digest, "sha256:" + hashlib.sha256(
            canonical_json_bytes(plan.canonical_body())).hexdigest())
        self.assertEqual(plan.expected_identity().plan_digest, plan.plan_digest)
        self.assertFalse(plan.expected_identity().generation_bound)
        self.assertNotEqual(replace(plan, port=18003).plan_digest, plan.plan_digest)
        with self.assertRaises(FrozenInstanceError):
            plan.port = 18003

    def test_manifest_binding_and_unverified(self):
        for field, value in (("manifest_digest", D), ("artifact_count", True),
                             ("artifact_count", 0), ("size_bytes", 0)):
            out = self.build(artifact_check=ok(replace(self.checked.value, **{field: value})))
            self.assertEqual(out.status, ResultStatus.STALE)
            self.assertIsNone(out.value)
        self.assertEqual(self.build(artifact_check=Result(ResultStatus.UNKNOWN)).status,
                         ResultStatus.BLOCKED)

    def test_recheck_forged_manifest_and_family(self):
        forged = replace(self.recipe, manifest=replace(self.recipe.manifest, components=()))
        self.assertEqual(validate_engine_recipe(forged, "vllm", POLICY, EXTENSIONS).status,
                         ResultStatus.INVALID)
        self.assertEqual(validate_engine_recipe(self.recipe, "llamacpp", POLICY, EXTENSIONS).status,
                         ResultStatus.UNSUPPORTED)
        changed = replace(self.validated, recipe=forged)
        self.assertEqual(self.build(validated=changed).status, ResultStatus.INVALID)

    def test_plan_refuses_raw_tokens(self):
        for argv in (("sh",), self.argv + (";bad",), self.argv + ("--unknown",),
                     self.argv + ("/tmp/model",)):
            self.assertNotEqual(self.build(argv=argv).status, ResultStatus.OK)
        result = self.build(argv=self.argv + ("--trust-remote-code",),
                            allowed_flags=self.flags | {"--trust-remote-code"})
        self.assertNotEqual(result.status, ResultStatus.OK)
        self.assertEqual(self.build(scope="LOCAL").status, ResultStatus.BLOCKED)

    def test_stop_candidate_only_current_owner(self):
        expected = identity()
        obs = Observation(expected, expected, Presence.PRESENT, "fixture", sample())
        with patch("subprocess.Popen") as proc, patch("socket.socket") as net:
            out = build_stop_plan(expected, obs, sample(105), 10, "policy", StopReason.SWITCH)
            self.assertEqual(out.status, ResultStatus.OK)
            self.assertEqual(out.value.identity, expected)
            self.assertEqual(build_stop_plan(expected, obs, sample(111), 10, "policy",
                                             StopReason.SWITCH).status, ResultStatus.STALE)
            wrong = replace(obs, observed=replace(expected, owner_id="other"))
            self.assertEqual(build_stop_plan(expected, wrong, sample(105), 10, "policy",
                                             StopReason.SWITCH).status, ResultStatus.STALE)
            proc.assert_not_called()
            net.assert_not_called()


class GuardTests(unittest.TestCase):
    def setUp(self):
        self.expected = identity()
        self.deadline = Deadline("clock-1", 100, 200)
        self.req = ProbeRequest(self.expected, "generation", b"synthetic", 2)

    def transport(self, kind, payload, **changes):
        reply = ProbeReply(self.expected, kind, payload, sample(120))
        t = Mock()
        t.request.return_value = ok(replace(reply, **changes))
        return t

    def test_probe_success_and_separation(self):
        health = self.transport("health", b'{"healthy":false}')
        out = health_probe(self.expected, health, self.deadline, cancel(False, False), clock(110, 130))
        self.assertEqual(out.status, ResultStatus.OK)
        self.assertFalse(out.value.healthy)
        gen = self.transport("generation", b'{"generated_tokens":2,"text":"ok"}')
        out = generation_probe(self.expected, self.req, gen, self.deadline,
                               cancel(False, False), clock(110, 130))
        self.assertEqual(out.status, ResultStatus.OK)
        self.assertEqual(out.value.generated_tokens, 2)
        self.assertFalse(hasattr(out.value, "text"))

    def test_probe_pre_and_post_guard(self):
        t = self.transport("health", b'{"healthy":true}')
        self.assertEqual(health_probe(self.expected, t, self.deadline, cancel(True),
                                     clock()).status, ResultStatus.BLOCKED)
        self.assertEqual(health_probe(self.expected, t, self.deadline, cancel(False),
                                     clock(200)).status, ResultStatus.BLOCKED)
        t.request.assert_not_called()
        self.assertEqual(health_probe(self.expected, t, self.deadline, cancel(False, True),
                                     clock(110)).status, ResultStatus.BLOCKED)
        self.assertEqual(health_probe(self.expected, t, self.deadline, cancel(False, False),
                                     clock(110, 200)).status, ResultStatus.BLOCKED)
        self.assertEqual(t.request.call_count, 2)

    def test_probe_mismatch_and_stale_reply(self):
        wrong = self.transport("health", b'{"healthy":true}',
                               identity=replace(self.expected, owner_id="other"))
        self.assertEqual(health_probe(self.expected, wrong, self.deadline, cancel(False, False),
                                     clock(110, 130)).status, ResultStatus.STALE)
        old = self.transport("health", b'{"healthy":true}', sampled_at=sample(109))
        self.assertEqual(health_probe(self.expected, old, self.deadline, cancel(False, False),
                                     clock(110, 130)).status, ResultStatus.STALE)
        good = self.transport("health", b'{"healthy":true}')
        self.assertEqual(health_probe(self.expected, good, self.deadline, cancel(False, False),
                                     clock(130, 120)).status, ResultStatus.UNKNOWN)

    def test_probe_malformed_and_redacted_failure(self):
        for payload in (b'{"healthy":1}', b'{"healthy":true,"healthy":false}', b'not json'):
            t = self.transport("health", payload)
            self.assertEqual(health_probe(self.expected, t, self.deadline, cancel(False, False),
                                         clock(110, 130)).status, ResultStatus.INVALID)
        for payload in (b'{"generated_tokens":3,"text":"x"}', b'{"generated_tokens":0,"text":"x"}',
                        b'{"generated_tokens":1,"text":" "}'):
            t = self.transport("generation", payload)
            self.assertEqual(generation_probe(self.expected, self.req, t, self.deadline,
                                              cancel(False, False), clock(110, 130)).status,
                             ResultStatus.INVALID)
        t = Mock()
        t.request.side_effect = RuntimeError("private token")
        out = health_probe(self.expected, t, self.deadline, cancel(False, False), clock(110, 130))
        self.assertEqual(out.status, ResultStatus.FAILED)
        self.assertNotIn("private token", repr(out))

    def test_discovery_and_observe(self):
        recipe = parse_recipe(encode(fixture("vllm")), POLICY, EXTENSIONS).value
        desc = descriptor_from_recipe(recipe).value
        reader = Mock()
        reader.discover.return_value = ok(DiscoveryResult(desc, None, Presence.ABSENT,
                                                          "fixture", sample(120)))
        self.assertEqual(discover_engine(desc, reader, self.deadline, clock(110, 130)).value.presence,
                         Presence.ABSENT)
        reader.read.return_value = ok(Observation(self.expected, self.expected, Presence.PRESENT,
                                                   "fixture", sample(120)))
        self.assertEqual(observe_engine(self.expected, reader, self.deadline, clock(110, 130), 10).status,
                         ResultStatus.OK)
        self.assertEqual(observe_engine(self.expected, reader, self.deadline, clock(110, 131), 10).status,
                         ResultStatus.STALE)

    def test_metrics_unknown_zero_duplicate_and_wrong_identity(self):
        one = MetricSample("resident_bytes", 0, "bytes", "fixture", sample(120),
                           self.expected, EstimateState.MEASURED)
        unknown = MetricSample("kv_bytes", None, "bytes", "fixture", sample(120),
                               self.expected, EstimateState.UNAVAILABLE)
        reader = Mock()
        reader.read.return_value = ok((one, unknown))
        result = collect_metrics(self.expected, reader, self.deadline, clock(110, 130), 10)
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual([x.value for x in result.value], [0, None])
        reader.read.return_value = ok((one, one))
        self.assertEqual(collect_metrics(self.expected, reader, self.deadline, clock(110, 130), 10).status,
                         ResultStatus.INVALID)
        reader.read.return_value = ok((replace(one, identity=replace(self.expected, generation_id="other")),))
        self.assertEqual(collect_metrics(self.expected, reader, self.deadline, clock(110, 130), 10).status,
                         ResultStatus.STALE)
        with self.assertRaises(ValueError):
            replace(one, unit="slots")

    def test_protocol_ten_operations(self):
        names = {k for k, v in vars(EngineAdapter).items() if not k.startswith("_") and callable(v)}
        self.assertEqual(names, {"discover", "capabilities", "validate_recipe", "estimate_resources",
                                 "build_launch_plan", "observe", "health", "generation_probe",
                                 "stop_plan", "collect_metrics"})
