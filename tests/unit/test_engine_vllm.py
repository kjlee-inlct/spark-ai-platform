"""CA02 actual synthetic adapter tests; no real engine or network."""
import copy
import hashlib
import json
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import Mock, patch

from core.contracts.engine import (
    DiscoveryResult, EstimateState, MetricSample, Observation, PlanScope, Presence,
    ResourceEstimate, StopReason, descriptor_from_recipe,
)
from core.contracts.engine_ports import Deadline, ProbeReply, ProbeRequest
from core.contracts.identity import parse_recipe, verify_artifacts
from core.contracts.recipe import ExtensionValidators, Result, ResultStatus, ValueRule
from engines.vllm.adapter import VllmAdapter
from engines.vllm.extension import EXTENSIONS
from test_engine_contract import sample
from test_engine_plans_ports import cancel, clock, ok
from test_recipe_body import POLICY, encode, fixture
from test_recipe_identity import FakeReader, payloads

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "p1" / "engines"
VLLM_POLICY = replace(POLICY, options=POLICY.options + (
    ("vllm", "--served-model-name", ValueRule("reference", ("served_alias",))),
    ("vllm", "--max-num-seqs", ValueRule("integer", minimum=1)),
    ("vllm", "--gpu-memory-utilization", ValueRule("integer", minimum=1, maximum=10000)),
    ("vllm", "--kv-cache-dtype", ValueRule("enum", ("fp8",))),
))


class VllmTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((FIXTURES / "fx-vllm-engine-01.json").read_bytes())
        self.golden = json.loads((FIXTURES / "fx-vllm-engine-01-plan.json").read_bytes())
        self.raw = payloads("vllm")
        parsed = self.parse(self.data)
        self.assertEqual(parsed.status, ResultStatus.OK, parsed.issue)
        self.recipe = parsed.value
        self.adapter = VllmAdapter(descriptor_from_recipe(self.recipe).value)
        self.validated = self.adapter.validate_recipe(self.recipe, VLLM_POLICY).value
        self.checked = verify_artifacts(self.recipe.manifest, FakeReader(self.raw), VLLM_POLICY)

    def parse(self, data):
        return parse_recipe(encode(data), VLLM_POLICY, EXTENSIONS)

    def plan(self, checked=None):
        return self.adapter.build_launch_plan(
            self.validated, self.checked if checked is None else checked,
            PlanScope.SYNTHETIC, VLLM_POLICY)

    def profile(self):
        return tuple(ResourceEstimate(
            name, row["value"], row["unit"], row["source_id"],
            EstimateState.ESTIMATED if row["state"] == "estimated" else EstimateState.UNAVAILABLE,
            sample(120), "fixture-profile",
        ) for name, row in self.data["body"]["resources"]["estimates"].items())

    def test_real_validator_and_exact_golden_plan(self):
        self.assertEqual(self.checked.status, ResultStatus.OK)
        result = self.plan()
        self.assertEqual(result.status, ResultStatus.OK, result.issue)
        plan = result.value
        self.assertEqual(plan.argv, tuple(self.golden["argv"]))
        self.assertEqual(plan.artifact_count, self.golden["artifact_count"])
        self.assertEqual(plan.artifact_size_bytes, self.golden["artifact_size_bytes"])
        self.assertEqual(plan.scope.value, self.golden["scope"])
        independent = json.dumps(plan.canonical_body(), sort_keys=True, separators=(",", ":"),
                                 ensure_ascii=False).encode()
        self.assertEqual(plan.plan_digest, "sha256:" + hashlib.sha256(independent).hexdigest())

    def test_negative_extension_and_selection(self):
        for field, value in (("gmu_basis_points", 0), ("gmu_basis_points", 10001),
                             ("gmu_basis_points", True), ("kv_dtype", "bf16"),
                             ("mtp", True), ("ple_mode", "enabled"), ("unknown", 1),
                             ("max_num_seqs", 0)):
            data = copy.deepcopy(self.data)
            data["body"]["extensions"]["data"][field] = value
            with self.subTest(field=field, value=value):
                self.assertNotEqual(self.parse(data).status, ResultStatus.OK)
        data = copy.deepcopy(self.data)
        data["body"]["settings"]["context_tokens"] = {"mode": "native"}
        self.assertNotEqual(self.parse(data).status, ResultStatus.OK)

    def test_exact_declared_argv_and_no_silent_options(self):
        for mutation in ("remove", "reorder", "mismatch", "extra"):
            data = copy.deepcopy(self.data)
            argv = data["body"]["settings"]["argv"]
            if mutation == "remove":
                argv.pop()
            elif mutation == "reorder":
                argv[-1], argv[-2] = argv[-2], argv[-1]
            elif mutation == "mismatch":
                argv[-2]["value"] = 9000
            else:
                argv.append({"kind": "option", "name": "--trust-remote-code", "value": True})
            self.assertNotEqual(self.parse(data).status, ResultStatus.OK, mutation)

    def test_stub_cannot_bypass_concrete_recheck(self):
        data = copy.deepcopy(self.data)
        data["body"]["extensions"]["data"]["mtp"] = True
        stub = ExtensionValidators((("vllm", 1, lambda body: True),))
        parsed = parse_recipe(encode(data), VLLM_POLICY, stub)
        self.assertEqual(parsed.status, ResultStatus.OK)
        self.assertNotEqual(self.adapter.validate_recipe(parsed.value, VLLM_POLICY).status,
                            ResultStatus.OK)
        self.assertNotEqual(self.parse(fixture("llamacpp")).status, ResultStatus.OK)

    def test_capability_and_profile_no_inference(self):
        cap = self.adapter.capabilities(self.adapter.descriptor).value
        self.assertEqual(cap.demand("generation").status, ResultStatus.OK)
        self.assertEqual(cap.demand("vision").status, ResultStatus.UNSUPPORTED)
        self.assertEqual(cap.demand("ple").status, ResultStatus.UNKNOWN)
        profile = self.profile()
        out = self.adapter.estimate_resources(self.validated, profile)
        self.assertEqual(out.status, ResultStatus.OK)
        self.assertIsNone(next(x.value for x in out.value if x.name == "kv"))
        self.assertEqual(self.adapter.estimate_resources(self.validated, profile[:-1]).status,
                         ResultStatus.UNKNOWN)
        changed = tuple(replace(x, value=999) if x.name == "gmu" else x for x in profile)
        self.assertEqual(self.adapter.estimate_resources(self.validated, changed).status,
                         ResultStatus.INVALID)

    def test_missing_corrupt_and_wrong_manifest(self):
        key = next(k for k in self.raw if k.endswith(".safetensors"))
        for raw in ({k: v for k, v in self.raw.items() if k != key},
                    {**self.raw, key: b"x" * len(self.raw[key])}):
            checked = verify_artifacts(self.recipe.manifest, FakeReader(raw), VLLM_POLICY)
            self.assertNotEqual(checked.status, ResultStatus.OK)
            self.assertEqual(self.plan(checked).status, ResultStatus.BLOCKED)
        wrong = ok(replace(self.checked.value, manifest_digest="sha256:" + "0"*64))
        self.assertEqual(self.plan(wrong).status, ResultStatus.STALE)
        index = next(k for k in self.raw if k.endswith(".json"))
        checked = verify_artifacts(self.recipe.manifest, FakeReader({**self.raw, index: b"{}"}),
                                   VLLM_POLICY)
        self.assertNotEqual(checked.status, ResultStatus.OK)

    def test_ten_operations_with_injected_ports_only(self):
        desc = self.adapter.descriptor
        deadline = Deadline("clock-1", 100, 200)
        discovery = Mock()
        discovery.discover.return_value = ok(DiscoveryResult(desc, desc, Presence.PRESENT,
                                                            "fixture", sample(120)))
        with patch("builtins.open") as io, patch("socket.socket") as net, \
             patch("subprocess.Popen") as proc:
            self.assertEqual(self.adapter.discover(desc, discovery, deadline,
                                                   clock(110, 130)).status, ResultStatus.OK)
            self.assertEqual(self.adapter.capabilities(desc).status, ResultStatus.OK)
            self.assertEqual(self.adapter.validate_recipe(self.recipe, VLLM_POLICY).status,
                             ResultStatus.OK)
            self.assertEqual(self.adapter.estimate_resources(self.validated, self.profile()).status,
                             ResultStatus.OK)
            plan = self.plan().value
            expected = replace(plan.expected_identity(), workload_id="job-1", owner_id="owner-1",
                               generation_id="gen-1")
            obs = Observation(expected, expected, Presence.PRESENT, "fixture", sample(120))
            inventory = Mock()
            inventory.read.return_value = ok(obs)
            self.assertEqual(self.adapter.observe(expected, inventory, deadline, clock(110, 130), 10).status,
                             ResultStatus.OK)
            transport = Mock()
            transport.request.return_value = ok(ProbeReply(expected, "health", b'{"healthy":true}', sample(120)))
            self.assertTrue(self.adapter.health(expected, transport, deadline,
                                                cancel(False, False), clock(110, 130)).value.healthy)
            request = ProbeRequest(expected, "generation", b"synthetic", 2)
            transport.request.return_value = ok(ProbeReply(expected, "generation",
                b'{"generated_tokens":2,"text":"ok"}', sample(120)))
            self.assertEqual(self.adapter.generation_probe(expected, request, transport, deadline,
                cancel(False, False), clock(110, 130)).value.generated_tokens, 2)
            self.assertEqual(self.adapter.stop_plan(expected, obs, sample(130), 10,
                "fixture-exclusive", StopReason.REQUESTED).status, ResultStatus.OK)
            metrics = Mock()
            metrics.read.return_value = ok((MetricSample("resident_bytes", 0, "bytes", "fixture",
                sample(120), expected, EstimateState.MEASURED),))
            self.assertEqual(self.adapter.collect_metrics(expected, metrics, deadline,
                clock(110, 130), 10).value[0].value, 0)
            wrong = replace(expected, engine_digest="sha256:" + "0"*64)
            inventory.reset_mock()
            self.assertEqual(self.adapter.observe(wrong, inventory, deadline,
                                                  clock(110, 130), 10).status, ResultStatus.BLOCKED)
            inventory.read.assert_not_called()
            for spy in (io, net, proc):
                spy.assert_not_called()

    def test_same_alias_new_digest_and_policy_recheck(self):
        data = copy.deepcopy(self.data)
        data["body"]["revision"] = "r2"
        parsed = self.parse(data)
        self.assertEqual(parsed.status, ResultStatus.OK)
        other = self.adapter.validate_recipe(parsed.value, VLLM_POLICY).value
        out = self.adapter.build_launch_plan(other, self.checked, PlanScope.SYNTHETIC, VLLM_POLICY)
        self.assertEqual(out.status, ResultStatus.OK)
        self.assertNotEqual(out.value.plan_digest, self.plan().value.plan_digest)
        denied = replace(VLLM_POLICY, secret_refs=frozenset())
        self.assertNotEqual(self.adapter.build_launch_plan(self.validated, self.checked,
                            PlanScope.SYNTHETIC, denied).status, ResultStatus.OK)
