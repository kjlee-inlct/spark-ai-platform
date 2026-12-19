"""선언된 profile과 기본값의 정적 검증; 실제 설치/조회 없음."""
import json
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import Mock, patch

from core.compatibility.legacy_catalog import DeclarationSource, SourceProvenance, load_catalog
from core.compatibility.legacy_profiles import (
    Completeness, ContextMode, ProfileSource, ProfileSourcePin, SelectionKind,
    check_recipe_context, installer_default, load_profile_rules, resolve_alias, resolve_profile, resolve_target,
)
from core.contracts.recipe import ResultStatus

ROOT = Path(__file__).resolve().parents[2]
FIX = ROOT / "tests/fixtures/p1/legacy"


class LegacyProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        g = json.loads((FIX / "lane-inventory.json").read_text())
        pin = SourceProvenance(g["source_sha"], g["source_blob"])
        reader = Mock()
        reader.read.return_value = DeclarationSource(pin, (ROOT / pin.source_path).read_bytes())
        cls.catalog = load_catalog(reader, pin).value
        cls.pins = tuple(ProfileSourcePin(**d) for d in json.loads((FIX / "profile-pins.json").read_text()))
        cls.sources = tuple(ProfileSource(p, (ROOT / p.path).read_bytes()) for p in cls.pins)
        cls.rules_result = load_profile_rules(cls.catalog, cls.sources, cls.pins)
        cls.rules = cls.rules_result.value

    def success(self, result):
        self.assertEqual(result.status, ResultStatus.OK, result.issue)
        return result.value

    def rejected(self, result, state, code):
        self.assertEqual((result.status, result.value, result.issue.code), (state, None, code))

    def profile(self, target, mode="native", cls="128"):
        selected = self.success(resolve_target(target, self.catalog))
        return resolve_profile(selected, mode, cls, self.catalog, self.rules)

    def test_source_pins_and_defaults(self):
        rules = self.success(self.rules_result)
        self.assertEqual(len(self.pins), 7)
        self.assertEqual(rules.root_targets, ("stock", "uncensored", "fp8", "uncensored-fp8",
                          "arete", "daisyrose", "flash", "flash-nvda", "flash-uncensored"))
        root = self.success(installer_default("root", self.catalog, rules))
        default = self.success(installer_default("flash-unsloth", self.catalog, rules))
        self.assertEqual((root.descriptor.target, default.descriptor.target), ("stock", "flash-unsloth-iq3"))
        self.assertEqual(default.selection_kind, SelectionKind.LEGACY_DEFAULT)
        self.assertEqual(default.default_source.path, "lanes/install-flash-unsloth.sh")
        self.assertEqual(self.success(resolve_target("flash-unsloth", self.catalog)).descriptor.target, "flash-unsloth")

    def test_bare_switch_and_exact_names(self):
        for bad in ("", None, False, " stock", "STOCK"):
            with self.subTest(bad=bad):
                self.assertNotEqual(resolve_target(bad, self.catalog).status, ResultStatus.OK)
        self.rejected(resolve_target("27b", self.catalog), ResultStatus.UNKNOWN, "TARGET_UNKNOWN")
        self.rejected(resolve_target("speech", self.catalog), ResultStatus.UNSUPPORTED, "SIDE_NO_SWITCH_TARGET")

    def test_alias_requires_target_when_ambiguous(self):
        for alias in ("qwen3.8-27b", "qwen38", "qwen3.8-flash-next-unsloth", "flash-unsloth"):
            self.rejected(resolve_alias(alias, self.catalog), ResultStatus.INVALID, "ALIAS_AMBIGUOUS")
        v = self.success(resolve_alias("flash-unsloth", self.catalog, "flash-unsloth-iq3"))
        self.assertEqual(v.selection.descriptor.target, "flash-unsloth-iq3")
        self.rejected(resolve_alias("flash-unsloth", self.catalog, "stock"), ResultStatus.INVALID, "ALIAS_TARGET_MISMATCH")
        v = self.success(resolve_alias("flash-local", self.catalog))
        self.assertEqual(v.selection.selection_kind, SelectionKind.UNSPECIFIED)
        self.rejected(resolve_profile(v.selection, "native", "128", self.catalog, self.rules),
                      ResultStatus.BLOCKED, "EXPLICIT_TARGET_REQUIRED")

    def test_native_27b_omission_and_explicit_1m(self):
        native = self.success(self.profile("stock"))
        one = self.success(self.profile("stock", "1m"))
        self.assertEqual((native.context_tokens, native.concurrency, native.context_mode),
                         (None, 8, ContextMode.NATIVE))
        self.assertEqual((one.context_tokens, one.concurrency), (1010000, 8))
        self.success(check_recipe_context(native, {}))
        self.success(check_recipe_context(one, {"context_length": 1010000}))
        self.rejected(check_recipe_context(native, None), ResultStatus.UNKNOWN, "PROFILE_UNAVAILABLE")
        for bad in (None, 0, True, "262144", -1):
            self.rejected(check_recipe_context(native, {"context_length": bad}), ResultStatus.INVALID, "CONTEXT_VALUE")
        self.rejected(check_recipe_context(native, {"context_length": 1010000}), ResultStatus.INVALID, "CONTEXT_MISMATCH")
        self.rejected(check_recipe_context(one, {}), ResultStatus.UNKNOWN, "CONTEXT_MISSING")

    def test_64_declaration_not_capacity(self):
        low = self.success(self.profile("stock", "64", "64"))
        self.assertEqual((low.context_tokens, low.concurrency), (None, 4))
        for target in ("fp8", "uncensored-fp8", "flash", "flash-local", "flash-unsloth"):
            self.rejected(self.profile(target, "64", "64"), ResultStatus.BLOCKED, "DECLARED_64_EXCLUDED")
        self.rejected(self.profile("stock", "1m", "64"), ResultStatus.INVALID, "CONTEXT_CLASS_MISMATCH")
        self.rejected(self.profile("stock", "64", "128"), ResultStatus.INVALID, "CONTEXT_CLASS_MISMATCH")
        self.rejected(self.profile("stock", "native", None), ResultStatus.UNKNOWN, "MEMORY_CLASS_UNKNOWN")

    def test_flash_profiles_and_partial_dynamic_tier(self):
        self.assertEqual(self.success(self.profile("flash")).completeness, Completeness.PARTIAL)
        self.assertIsNone(self.success(self.profile("flash")).concurrency)
        self.rejected(self.profile("flash", "1m"), ResultStatus.UNSUPPORTED, "PROFILE_UNSUPPORTED")
        for target, slots in (("flash-local", 16), ("flash-unsloth", 2), ("flash-unsloth-iq3", 4)):
            with self.subTest(target=target):
                native = self.success(self.profile(target))
                million = self.success(self.profile(target, "1m"))
                self.assertEqual((native.context_tokens, native.concurrency), (262144, slots))
                self.assertEqual((million.context_tokens, million.concurrency),
                                 (1048576, 16 if target == "flash-local" else 1))

    def test_unsupported_other_and_invalid_mode(self):
        for target in ("nemotron", "image", "transcribe", "qwen4-35b-fp8"):
            self.rejected(self.profile(target), ResultStatus.UNSUPPORTED, "PROFILE_UNSUPPORTED")
        self.rejected(self.profile("stock", "latest"), ResultStatus.INVALID, "CONTEXT_MODE_INPUT")

    def test_missing_duplicate_and_changed_sources(self):
        self.rejected(load_profile_rules(self.catalog, self.sources[:-1], self.pins),
                      ResultStatus.UNKNOWN, "PROFILE_SOURCE_MISSING")
        self.rejected(load_profile_rules(self.catalog, self.sources + self.sources[:1], self.pins),
                      ResultStatus.INVALID, "PROFILE_SOURCE_DUPLICATE")
        corrupt = replace(self.sources[1], raw=self.sources[1].raw + b"\n")
        self.rejected(load_profile_rules(self.catalog, (self.sources[0], corrupt) + self.sources[2:], self.pins),
                      ResultStatus.STALE, "PROFILE_SOURCE_MISMATCH")
        stale = replace(self.pins[0], source_sha="a"*40)
        self.rejected(load_profile_rules(self.catalog, self.sources, (stale,)+self.pins[1:]),
                      ResultStatus.STALE, "PROFILE_SOURCE_COMMIT")

    def test_profile_read_no_io_or_execution(self):
        with patch("builtins.open", side_effect=AssertionError), patch("subprocess.Popen", side_effect=AssertionError), \
             patch("socket.socket", side_effect=AssertionError), patch("os.system", side_effect=AssertionError):
            rules = self.success(load_profile_rules(self.catalog, self.sources, self.pins))
            self.assertEqual(self.success(installer_default("root", self.catalog, rules)).descriptor.target, "stock")
        with self.assertRaises(TypeError):
            rules.rules[("27b", ContextMode.NATIVE)] = None


if __name__ == "__main__":
    unittest.main()
