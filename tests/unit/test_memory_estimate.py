"""합성 P2.2 산술 및 값 계약 경계 (MP-01/02/08 일부)."""
from dataclasses import FrozenInstanceError, replace
import json
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from core.compatibility.legacy_catalog import DeclarationSource, SourceProvenance, load_catalog
from core.compatibility.legacy_profiles import ProfileSource, ProfileSourcePin, resolve_target
from core.contracts.engine import PlanScope, digest
from core.contracts.recipe import INT_MAX, ResultStatus
from core.resources.freshness import FreshnessPolicy
from core.resources.memory_estimate import (
    align_up, ceil_basis_points, ceil_div, checked_add, checked_mul, resolve_legacy_memory_input,
)
from core.resources.memory_types import MemoryMode, MemoryPolicy, MemoryProfileKey
from core.resources.observation import SourceKind
from dashboard import recipes


class OriginalRecipeMemoryTests(unittest.TestCase):
    """기존 P1.3 pin 및 실제 Alzeo install/template 사용. 실행/렌더 파일 생성 없음."""

    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[2]
        fix = root / "tests/fixtures/p1/legacy"
        inventory = json.loads((fix / "lane-inventory.json").read_text())
        pin = SourceProvenance(inventory["source_sha"], inventory["source_blob"])
        reader = Mock()
        reader.read.return_value = DeclarationSource(pin, (root / pin.source_path).read_bytes())
        result = load_catalog(reader, pin)
        assert result.status is ResultStatus.OK, result.issue
        cls.catalog = result.value
        cls.pins = tuple(ProfileSourcePin(**d) for d in json.loads((fix / "profile-pins.json").read_text()))
        cls.sources = tuple(ProfileSource(p, (root / p.path).read_bytes()) for p in cls.pins)
        cls.assigns = recipes.parse_assignments((root / "install.sh").read_text(encoding="utf-8"))
        cls.templates = recipes.load_templates(root)

    def resolve(self, target="stock", mode="native", memory_class="128", sources=None):
        return resolve_legacy_memory_input(self.catalog, self.sources if sources is None else sources,
                                           self.pins, target, mode, memory_class)

    def test_original_target_support_is_independent_of_memory_projection(self):
        """원본 29 Target 보존과 격리된 P2 선언 투영을 별개로 확인한다.

        투영되지 않은 원본 Target은 제품 결함이나 자동 확장 요구가 아니다.
        기존 실제 caller의 차이·필요성이 검증될 때만 투영 범위를 바꾼다.
        """
        connected_lanes = {"27b", "flash", "flash-local", "flash-unsloth"}
        connected, pending, side = 0, 0, 0
        for lane in self.catalog.lanes:
            if not lane.targets:
                with self.subTest(lane=lane.lane_id):
                    result = self.resolve(lane.lane_id)
                    self.assertEqual(result.status, ResultStatus.UNSUPPORTED)
                    self.assertIsNone(result.value)
                    side += 1
            for target in lane.targets:
                with self.subTest(target=target, engine=lane.engine_family):
                    original = resolve_target(target, self.catalog)
                    self.assertEqual(original.status, ResultStatus.OK, original.issue)
                    self.assertEqual(original.value.descriptor.lane_id, lane.lane_id)
                    result = self.resolve(target)
                    if lane.lane_id in connected_lanes:
                        self.assertEqual(result.status, ResultStatus.OK, result.issue)
                        self.assertEqual(result.value.profile.target, target)
                        self.assertEqual(result.value.engine_family, lane.engine_family)
                        connected += 1
                    else:
                        self.assertEqual(result.status, ResultStatus.UNSUPPORTED, result.issue)
                        self.assertIsNone(result.value)
                        pending += 1
        self.assertEqual((connected, pending, side), (12, 17, 4))

    def test_stock_modes_match_original(self):
        for mode, memory_class, tokens, requests, fraction, mamba in (
                ("native", "128", None, 8, 5000, 96),
                ("1m", "128", 1010000, 8, 7600, 96),
                ("64", "64", None, 4, 6500, 12)):
            with self.subTest(mode=mode):
                result = self.resolve(mode=mode, memory_class=memory_class)
                self.assertEqual(result.status, ResultStatus.OK, result.issue)
                value = result.value
                original = recipes.builtin("stock", self.assigns, self.templates, mode)
                self.assertEqual(dict(value.serve), original["serve"])
                self.assertEqual(dict(value.switches), original["switches"])
                self.assertEqual((value.profile.context_tokens, value.profile.concurrency,
                                  value.mem_fraction_bp, value.serve["max_mamba_cache_size"]),
                                 (tokens, requests, fraction, mamba))
                self.assertEqual(value.installer_source, self.pins[0])
                self.assertIsNone(value.default_flash_tier)
                self.assertIsNone(value.ple_file_rss_budget_gb)
                self.assertIn(value.profile.source, self.pins)
                self.assertEqual("context_length" in value.serve, tokens is not None)
                for absent in ("kv_cache_dtype", "page_size", "max_total_tokens"):
                    self.assertNotIn(absent, value.serve)
                with self.assertRaises(TypeError):
                    value.serve["mem_fraction"] = 0.95

    def test_original_fp8_substitution(self):
        for target in ("fp8", "uncensored-fp8"):
            result = self.resolve(target)
            self.assertEqual(result.status, ResultStatus.OK, result.issue)
            self.assertEqual(result.value.serve["kv_cache_dtype"], "fp8_e4m3")
            self.assertEqual(dict(result.value.serve),
                             recipes.builtin(target, self.assigns, self.templates)["serve"])

    def test_flash_installer_default_matches_original(self):
        for target in ("flash", "flash-nvda", "flash-uncensored"):
            with self.subTest(target=target):
                result = self.resolve(target)
                self.assertEqual(result.status, ResultStatus.OK, result.issue)
                value = result.value
                original = recipes.builtin(target, self.assigns, self.templates)
                self.assertEqual(dict(value.serve), original["serve"])
                self.assertEqual(dict(value.switches), original["switches"])
                self.assertEqual(value.profile.context_tokens, 262144)
                self.assertIsNone(value.profile.concurrency)  # actual tier unknown
                self.assertEqual(value.default_flash_tier, "concurrency")
                self.assertEqual(value.mem_fraction_bp, 8500)
                self.assertEqual(value.ple_file_rss_budget_gb, 8)
                self.assertEqual(value.serve["max_running_requests"], 8)
                self.assertEqual(value.serve["page_size"], 64)
                self.assertEqual(value.serve["max_mamba_cache_size"], 40)
                self.assertEqual(value.serve["ple_offload_backend"], "file")
                if target == "flash-nvda":
                    self.assertNotIn("quantization", value.serve)
                else:
                    self.assertEqual(value.serve["quantization"], "modelopt_fp4")

    def test_flash_rejects_fallback_or_conflicting_declaration(self):
        for tier in ("invalid", None):
            changed = {k: v for k, v in self.assigns.items() if k != "FLASH_TIER"}
            if tier is not None:
                changed["FLASH_TIER"] = tier
            with patch.object(recipes, "parse_assignments", return_value=changed):
                self.assertEqual(self.resolve("flash").status, ResultStatus.UNKNOWN)
        original = recipes.builtin("flash", self.assigns, self.templates)
        for change in ({"max_running_requests": 4}, {"mem_fraction": 0.86},
                       {"ple_offload_backend": "pinned"}):
            altered = {**original, "serve": {**original["serve"], **change}}
            with patch.object(recipes, "builtin", return_value=altered):
                self.assertEqual(self.resolve("flash").status, ResultStatus.INVALID)
        altered = {**original, "env": {**original["env"],
                   "SGLANG_QWEN4_PLE_FILE_RSS_BUDGET_GB": "9"}}
        with patch.object(recipes, "builtin", return_value=altered):
            self.assertEqual(self.resolve("flash").status, ResultStatus.INVALID)

    def test_invalid_or_unconnected_target_and_class(self):
        for target, mode, memory_class, status in (
                ("fp8", "64", "64", ResultStatus.BLOCKED),
                ("stock", "1m", "64", ResultStatus.INVALID),
                ("stock", "native", "unknown", ResultStatus.UNKNOWN),
                ("missing", "native", "128", ResultStatus.UNKNOWN),
                ("flash", "native", "64", ResultStatus.BLOCKED),
                ("flash", "1m", "128", ResultStatus.UNSUPPORTED),
                ("flash-local", "native", "64", ResultStatus.BLOCKED),
                ("flash-unsloth", "64", "128", ResultStatus.INVALID)):
            with self.subTest(target=target, mode=mode):
                result = self.resolve(target, mode, memory_class)
                self.assertEqual(result.status, status, result.issue)
                self.assertIsNone(result.value)

    def test_flash_local_declaration(self):
        for mode, tokens in (("native", 262144), ("1m", 1048576)):
            result = self.resolve("flash-local", mode)
            self.assertEqual(result.status, ResultStatus.OK, result.issue)
            value = result.value
            self.assertEqual(value.engine_family, "vllm")
            self.assertEqual(dict(value.serve), {"max_model_len": tokens, "max_num_seqs": 16,
                                                "gpu_memory_utilization": 0.8})
            self.assertEqual(value.gpu_memory_utilization_bp, 8000)
            self.assertIsNone(value.mem_fraction_bp)
            self.assertEqual(value.context_conditional, mode == "1m")
            self.assertEqual(value.installer_source, self.pins[1])
            self.assertIsNone(value.ple_file_rss_budget_gb)

    def test_flash_unsloth_declarations(self):
        for target, mode, tokens, slots, kv in (
                ("flash-unsloth", "native", 262144, 2, None),
                ("flash-unsloth-iq3", "native", 262144, 4, "q8_0"),
                ("flash-unsloth", "1m", 1048576, 1, "q8_0"),
                ("flash-unsloth-iq3", "1m", 1048576, 1, "q8_0")):
            with self.subTest(target=target, mode=mode):
                result = self.resolve(target, mode)
                self.assertEqual(result.status, ResultStatus.OK, result.issue)
                value = result.value
                self.assertEqual(value.engine_family, "llamacpp")
                self.assertEqual(value.profile.context_tokens, tokens)
                self.assertEqual(value.serve["ctx_size"], tokens * slots)
                self.assertEqual(value.serve["parallel"], slots)
                self.assertEqual(value.serve.get("cache_type_k"), kv)
                self.assertEqual(value.serve.get("cache_type_v"), kv)
                self.assertEqual(value.serve.get("rope_scale"), 4 if mode == "1m" else None)
                self.assertIsNone(value.mem_fraction_bp)
                self.assertIsNone(value.gpu_memory_utilization_bp)
                self.assertEqual(value.installer_source, self.pins[2])

    def test_alternative_lane_original_template_bindings(self):
        root = Path(__file__).resolve().parents[2]
        for lane, flags in (("local", ("--max-model-len __MAXLEN__", "--max-num-seqs __SEQS__",
                                       "--gpu-memory-utilization __GMU__")),
                            ("unsloth", ("-c __CTX__ __SLOTS__ __KV__ __YARN__",))):
            template = (root / f"systemd/qwen38-flash-{lane}.service.template").read_text()
            for flag in flags:
                self.assertIn(flag, template)
        with patch.object(recipes, "builtin", side_effect=AssertionError("SGLang only")):
            self.assertEqual(self.resolve("flash-local").status, ResultStatus.OK)
            self.assertEqual(self.resolve("flash-unsloth").status, ResultStatus.OK)

    def test_alternative_lane_invalid_and_stale(self):
        for target, pin_index, var, bad in (
                ("flash-local", 1, "FLASH_LOCAL_GMU", "NaN"),
                ("flash-local", 1, "FLASH_LOCAL_GMU", "0.80001"),
                ("flash-unsloth", 2, "FLASH_UNSLOTH_SHARED", "1"),
                ("flash-unsloth-iq3", 2, "FLASH_UNSLOTH_IQ3_KV", "fp8")):
            with self.subTest(target=target, var=var):
                assigns = recipes.parse_assignments(self.sources[pin_index].raw.decode())
                assigns[var] = bad
                with patch.object(recipes, "parse_assignments", return_value=assigns):
                    self.assertEqual(self.resolve(target).status, ResultStatus.INVALID)
                changed = tuple(replace(s, raw=s.raw + b"\n") if s.pin == self.pins[pin_index]
                                else s for s in self.sources)
                self.assertEqual(self.resolve(target, sources=changed).status, ResultStatus.STALE)

    def test_changed_source_does_not_reach_parser(self):
        changed = tuple(replace(s, raw=s.raw + b"\n") if s.pin.path == "install.sh" else s
                        for s in self.sources)
        with patch.object(recipes, "builtin", side_effect=AssertionError("must not parse")):
            self.assertEqual(self.resolve(sources=changed).status, ResultStatus.STALE)
            self.assertEqual(self.resolve(sources=self.sources[:-1]).status, ResultStatus.UNKNOWN)

    def test_reject_inconsistent_original_projection(self):
        original = recipes.builtin("stock", self.assigns, self.templates)
        for change in ({"max_running_requests": 4}, {"max_running_requests": 8.0}, {"context_length": 1010000},
                       {"mem_fraction": 0.50001}):
            changed = {**original, "serve": {**original["serve"], **change}}
            with patch.object(recipes, "builtin", return_value=changed):
                self.assertEqual(self.resolve().status, ResultStatus.INVALID)


class MemoryArithmeticTests(unittest.TestCase):
    def test_checked_edges(self):
        self.assertEqual(checked_add(INT_MAX - 1, 1), INT_MAX)
        self.assertEqual(checked_mul(INT_MAX, 1), INT_MAX)
        self.assertEqual(checked_mul(INT_MAX, 0), 0)
        for call in (lambda: checked_add(INT_MAX, 1), lambda: checked_mul(INT_MAX, 2),
                     lambda: align_up(INT_MAX, 2)):
            with self.assertRaises(ValueError):
                call()

    def test_strict_operand_types(self):
        for value in (True, False, 1.0, -1, INT_MAX + 1, "1", None):
            for func in (checked_add, checked_mul, ceil_div, align_up, ceil_basis_points):
                with self.subTest(value=value, func=func.__name__):
                    with self.assertRaises(ValueError):
                        func(value, 1)
                    with self.assertRaises(ValueError):
                        func(1, value)

    def test_rounding(self):
        self.assertEqual(ceil_div(INT_MAX, INT_MAX), 1)
        self.assertEqual(ceil_div(INT_MAX, 2), INT_MAX // 2 + 1)
        self.assertEqual(ceil_div(0, 4), 0)
        self.assertEqual(align_up(17, 16), 32)
        self.assertEqual(align_up(32, 16), 32)
        for function in (ceil_div, align_up):
            with self.assertRaises(ValueError):
                function(0, 0)

    def test_basis_points_ceiling(self):
        for value in (0, 1, 9999, 10000, INT_MAX):
            for bp in (0, 1, 9999, 10000):
                self.assertEqual(ceil_basis_points(value, bp), (value * bp + 9999) // 10000)
        with self.assertRaises(ValueError):
            ceil_basis_points(1, 10001)


class MemoryIdentityTests(unittest.TestCase):
    def setUp(self):
        self.policy = MemoryPolicy(MemoryMode.FIXED, 1,
            (SourceKind.MEMINFO, SourceKind.DEVICE), ("full-attention",),
            100, 10, 20, 50, FreshnessPolicy(), True, PlanScope.SYNTHETIC, "synthetic-1")
        self.key = MemoryProfileKey(digest("recipe"), digest("engine"), "1.0",
            digest("manifest"), None, "gb10", "128-class", digest("driver"),
            digest("backend"), digest("allocator"), digest("quant"), digest("kv"), digest("execution"))

    def test_policy_identity(self):
        self.assertEqual(self.policy.policy_digest, replace(self.policy,
                         required_fields=tuple(reversed(self.policy.required_fields))).policy_digest)
        for change in ({"margin_bytes": 21}, {"mode": MemoryMode.PROFILED},
                       {"max_age_policy": FreshnessPolicy(fast_age_ns=1)}, {"version": 2}):
            self.assertNotEqual(self.policy.policy_digest, replace(self.policy, **change).policy_digest)
        with self.assertRaises(FrozenInstanceError):
            self.policy.margin_bytes = 0

    def test_policy_rejects_invalid_and_nonexclusive(self):
        for change in ({"exclusive": False}, {"exclusive": 1}, {"scope": "ACTUAL"},
                       {"margin_bytes": True}, {"margin_bp": 10001}, {"version": 0},
                       {"required_fields": ()}, {"required_fields": (SourceKind.MEMINFO,) * 2},
                       {"supported_arch": []}, {"mode": "FIXED"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                replace(self.policy, **change)

    def test_profile_identity_all_fields(self):
        for field in ("recipe_digest", "engine_digest", "model_manifest_digest", "driver_digest",
                      "backend_digest", "allocator_digest", "quant_digest", "kv_config_digest",
                      "execution_config_digest", "draft_manifest_digest"):
            alternate = replace(self.key, **{field: digest("changed")})
            self.assertNotEqual(self.key, alternate)
            self.assertNotEqual(self.key.profile_digest, alternate.profile_digest)
        for field in ("engine_version", "platform", "device_class"):
            self.assertNotEqual(self.key.profile_digest,
                                replace(self.key, **{field: "changed"}).profile_digest)
        with self.assertRaises(ValueError):
            replace(self.key, driver_digest="unknown")
        with self.assertRaises(ValueError):
            replace(self.key, draft_manifest_digest="NONE")


if __name__ == "__main__":
    unittest.main()
