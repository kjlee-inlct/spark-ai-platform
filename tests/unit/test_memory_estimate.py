"""합성 P2.2 산술 및 값 계약 경계 (MP-01/02/08 일부)."""
from dataclasses import FrozenInstanceError, replace
import unittest

from core.contracts.engine import PlanScope, digest
from core.contracts.recipe import INT_MAX
from core.resources.freshness import FreshnessPolicy
from core.resources.memory_estimate import (
    align_up, ceil_basis_points, ceil_div, checked_add, checked_mul,
)
from core.resources.memory_types import MemoryMode, MemoryPolicy, MemoryProfileKey
from core.resources.observation import SourceKind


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
