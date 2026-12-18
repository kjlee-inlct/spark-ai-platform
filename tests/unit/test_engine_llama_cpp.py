"""CA03 llama.cpp independent synthetic fixture/plan and ten-operation checks."""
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
from core.contracts.recipe import ExtensionValidators, ResultStatus, ValueRule
from engines.llama_cpp.adapter import LlamaCppAdapter
from engines.llama_cpp.extension import EXTENSIONS
from test_engine_contract import sample
from test_engine_plans_ports import cancel, clock, ok
from test_recipe_body import POLICY, encode, fixture
from test_recipe_identity import FakeReader, payloads

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "p1" / "engines"
LLAMA_POLICY = replace(POLICY, options=POLICY.options + (
    ("llamacpp", "--alias", ValueRule("reference", ("served_alias",))),
    ("llamacpp", "--parallel", ValueRule("integer", minimum=1)),
    ("llamacpp", "--cache-type-k", ValueRule("enum", ("q8",))),
    ("llamacpp", "--cache-type-v", ValueRule("enum", ("q8",))),
    ("llamacpp", "--mmap", ValueRule("boolean")),
))


class LlamaCppTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((FIXTURES / "fx-llamacpp-engine-01.json").read_bytes())
        self.golden = json.loads((FIXTURES / "fx-llamacpp-engine-01-plan.json").read_bytes())
        self.raw = payloads("llamacpp")
        result = self.parse(self.data)
        self.assertEqual(result.status, ResultStatus.OK, result.issue)
        self.recipe = result.value
        self.adapter = LlamaCppAdapter(descriptor_from_recipe(self.recipe).value)
        validated = self.adapter.validate_recipe(self.recipe, LLAMA_POLICY)
        self.assertEqual(validated.status, ResultStatus.OK, validated.issue)
        self.validated = validated.value
        self.checked = verify_artifacts(self.recipe.manifest, FakeReader(self.raw), LLAMA_POLICY)

    def parse(self, data):
        return parse_recipe(encode(data), LLAMA_POLICY, EXTENSIONS)

    def plan(self, checked=None):
        return self.adapter.build_launch_plan(self.validated, self.checked if checked is None else checked,
                                              PlanScope.SYNTHETIC, LLAMA_POLICY)

    def profile(self):
        return tuple(ResourceEstimate(
            name, row["value"], row["unit"], row["source_id"],
            EstimateState.ESTIMATED if row["state"] == "estimated" else EstimateState.UNAVAILABLE,
            sample(120), "fixture-profile",
        ) for name, row in self.data["body"]["resources"]["estimates"].items())

    def test_gguf_golden_plan_and_digest(self):
        self.assertEqual(self.checked.status, ResultStatus.OK)
        out = self.plan()
        self.assertEqual(out.status, ResultStatus.OK, out.issue)
        plan = out.value
        self.assertEqual(plan.argv, tuple(self.golden["argv"]))
        self.assertEqual(plan.artifact_count, self.golden["artifact_count"])
        self.assertEqual(plan.artifact_size_bytes, self.golden["artifact_size_bytes"])
        self.assertEqual(plan.scope.value, self.golden["scope"])
        raw = json.dumps(plan.canonical_body(), sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False).encode()
        self.assertEqual(plan.plan_digest, "sha256:" + hashlib.sha256(raw).hexdigest())
        self.assertEqual([c.scope for c in self.recipe.manifest.components], ["model", "draft"])

    def test_invalid_extensions_and_selection(self):
        for field, value in (("slots", 0), ("slots", True), ("slots", 4097),
                             ("context_tokens", 0), ("kv_type_k", "fp8"), ("kv_type_v", "f16"),
                             ("load_mode", "eager"), ("spec_type", "mtp"), ("gmu_basis_points", 8000)):
            with self.subTest(field=field, value=value):
                data = copy.deepcopy(self.data)
                data["body"]["extensions"]["data"][field] = value
                self.assertNotEqual(self.parse(data).status, ResultStatus.OK)
        data = copy.deepcopy(self.data)
        data["body"]["settings"]["concurrency"] = {"mode": "default"}
        self.assertNotEqual(self.parse(data).status, ResultStatus.OK)

    def test_exact_argv_and_wrong_format(self):
        for mutation in ("remove", "reorder", "mismatch", "vllm", "format"):
            data = copy.deepcopy(self.data)
            argv = data["body"]["settings"]["argv"]
            if mutation == "remove":
                argv.pop()
            elif mutation == "reorder":
                argv[2], argv[3] = argv[3], argv[2]
            elif mutation == "mismatch":
                argv[4]["value"] = 3
            elif mutation == "vllm":
                argv.append({"kind": "option", "name": "--max-model-len", "value": 4096})
            else:
                data["body"]["model"]["format"] = "safetensors"
            self.assertNotEqual(self.parse(data).status, ResultStatus.OK, mutation)
        self.assertNotEqual(self.parse(fixture("vllm")).status, ResultStatus.OK)

    def test_missing_split_and_draft_manifest(self):
        for mutation in ("part", "draft", "duplicate", "draft-format", "draft-revision"):
            data = copy.deepcopy(self.data)
            model = data["body"]["model"]
            if mutation == "part":
                model["artifacts"].pop()
            elif mutation == "draft":
                model.pop("draft")
            elif mutation == "duplicate":
                model["artifacts"][-1] = copy.deepcopy(model["artifacts"][0])
            elif mutation == "draft-format":
                model["draft"]["format"] = "safetensors"
            else:
                model["draft"]["immutable_revision"] = "9"*40
            self.assertNotEqual(self.parse(data).status, ResultStatus.OK, mutation)

    def test_optional_draft_explicit_none_and_digest(self):
        data = copy.deepcopy(self.data)
        body = data["body"]
        body["model"].pop("draft")
        body["extensions"]["data"]["spec_type"] = "none"
        body["settings"]["argv"].pop()
        body["revision"] = "r2"
        result = self.parse(data)
        self.assertEqual(result.status, ResultStatus.OK, result.issue)
        candidate = self.adapter.validate_recipe(result.value, LLAMA_POLICY).value
        old_check = self.adapter.build_launch_plan(candidate, self.checked, PlanScope.SYNTHETIC,
                                                   LLAMA_POLICY)
        self.assertEqual(old_check.status, ResultStatus.STALE)
        checked = verify_artifacts(result.value.manifest, FakeReader(self.raw), LLAMA_POLICY)
        plan = self.adapter.build_launch_plan(candidate, checked, PlanScope.SYNTHETIC, LLAMA_POLICY)
        self.assertEqual(plan.status, ResultStatus.OK, plan.issue)
        self.assertNotIn("-md", plan.value.argv)
        self.assertEqual(plan.value.artifact_count, 4)
        self.assertNotEqual(plan.value.plan_digest, self.plan().value.plan_digest)

    def test_missing_or_corrupt_part_and_draft_bytes(self):
        part = next(key for key in self.raw if key.startswith("model/"))
        draft = next(key for key in self.raw if key.startswith("draft/"))
        for key in (part, draft):
            for raw in ({k: v for k, v in self.raw.items() if k != key},
                        {**self.raw, key: b"x" * len(self.raw[key])}):
                checked = verify_artifacts(self.recipe.manifest, FakeReader(raw), LLAMA_POLICY)
                self.assertNotEqual(checked.status, ResultStatus.OK)
                self.assertEqual(self.plan(checked).status, ResultStatus.BLOCKED)

    def test_stub_bypass_and_policy_recheck(self):
        data = copy.deepcopy(self.data)
        data["body"]["extensions"]["data"]["load_mode"] = "eager"
        permissive = ExtensionValidators((("llamacpp", 1, lambda body: True),))
        candidate = parse_recipe(encode(data), LLAMA_POLICY, permissive)
        self.assertEqual(candidate.status, ResultStatus.OK)
        self.assertNotEqual(self.adapter.validate_recipe(candidate.value, LLAMA_POLICY).status,
                            ResultStatus.OK)
        denied = replace(LLAMA_POLICY, secret_refs=frozenset())
        self.assertNotEqual(self.adapter.build_launch_plan(self.validated, self.checked,
                            PlanScope.SYNTHETIC, denied).status, ResultStatus.OK)

    def test_capability_and_resource_semantics(self):
        cap = self.adapter.capabilities(self.adapter.descriptor).value
        self.assertEqual(cap.demand("speculative_decoding").status, ResultStatus.OK)
        self.assertEqual(cap.demand("ple").status, ResultStatus.UNSUPPORTED)
        self.assertEqual(cap.demand("logprobs").status, ResultStatus.UNKNOWN)
        profile = self.profile()
        out = self.adapter.estimate_resources(self.validated, profile)
        self.assertEqual(out.status, ResultStatus.OK)
        values = {x.name: x.value for x in out.value}
        self.assertEqual(values["context"], 4096)
        self.assertEqual(values["slots"], 2)
        self.assertIsNone(values["draft"])
        self.assertIsNone(values["kv"])
        self.assertNotIn("gmu", values)
        self.assertEqual(self.adapter.estimate_resources(self.validated, profile[:-1]).status,
                         ResultStatus.UNKNOWN)
        changed = tuple(replace(x, value=2048) if x.name == "context" else x for x in profile)
        self.assertEqual(self.adapter.estimate_resources(self.validated, changed).status,
                         ResultStatus.INVALID)

    def test_ten_operations_injected_only(self):
        desc = self.adapter.descriptor
        deadline = Deadline("clock-1", 100, 200)
        discovery = Mock()
        discovery.discover.return_value = ok(DiscoveryResult(desc, desc, Presence.PRESENT,
                                                              "fixture", sample(120)))
        with patch("builtins.open") as io, patch("socket.socket") as net, \
             patch("subprocess.Popen") as proc:
            self.assertEqual(self.adapter.discover(desc, discovery, deadline, clock(110, 130)).status,
                             ResultStatus.OK)
            self.assertEqual(self.adapter.capabilities(desc).status, ResultStatus.OK)
            self.assertEqual(self.adapter.validate_recipe(self.recipe, LLAMA_POLICY).status,
                             ResultStatus.OK)
            self.assertEqual(self.adapter.estimate_resources(self.validated, self.profile()).status,
                             ResultStatus.OK)
            out = self.plan()
            self.assertEqual(out.status, ResultStatus.OK)
            expected = replace(out.value.expected_identity(), workload_id="llama-job",
                               owner_id="owner-1", generation_id="gen-1")
            obs = Observation(expected, expected, Presence.PRESENT, "fixture", sample(120))
            inventory = Mock()
            inventory.read.return_value = ok(obs)
            self.assertEqual(self.adapter.observe(expected, inventory, deadline,
                                                  clock(110, 130), 10).status, ResultStatus.OK)
            transport = Mock()
            transport.request.return_value = ok(ProbeReply(expected, "health",
                                                           b'{"healthy":true}', sample(120)))
            self.assertTrue(self.adapter.health(expected, transport, deadline,
                                               cancel(False, False), clock(110, 130)).value.healthy)
            req = ProbeRequest(expected, "generation", b"synthetic", 2)
            transport.request.return_value = ok(ProbeReply(expected, "generation",
                b'{"generated_tokens":2,"text":"ok"}', sample(120)))
            self.assertEqual(self.adapter.generation_probe(expected, req, transport, deadline,
                cancel(False, False), clock(110, 130)).value.generated_tokens, 2)
            self.assertEqual(self.adapter.stop_plan(expected, obs, sample(130), 10,
                "fixture-exclusive", StopReason.REQUESTED).status, ResultStatus.OK)
            reader = Mock()
            reader.read.return_value = ok((MetricSample("active_slots", 0, "slots", "fixture",
                sample(120), expected, EstimateState.MEASURED),))
            self.assertEqual(self.adapter.collect_metrics(expected, reader, deadline,
                clock(110, 130), 10).value[0].value, 0)
            wrong = replace(expected, engine_digest="sha256:" + "0"*64)
            transport.reset_mock()
            self.assertEqual(self.adapter.health(wrong, transport, deadline,
                cancel(False, False), clock(110, 130)).status, ResultStatus.BLOCKED)
            transport.request.assert_not_called()
            for spy in (io, net, proc):
                spy.assert_not_called()
