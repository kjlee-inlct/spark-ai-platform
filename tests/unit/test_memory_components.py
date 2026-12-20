"""P2.2 합성 구성요소 회계: MP-03/05 및 MP-08 일부."""
from dataclasses import replace
import unittest

from core.contracts.engine import EstimateState, PlanScope, digest
from core.contracts.recipe import INT_MAX, ResultStatus
from core.resources.freshness import FreshnessPolicy
from core.resources.memory_estimate import summarize_demand
from core.resources.memory_types import (
    STANDARD_PHASES, ComponentKind as K, ComponentSemantics as S, MemoryComponent,
    MemoryMode, MemoryPolicy, MemoryProfileKey, OverlapKind, OverlapProof, overlap_member_digest,
)
from core.resources.observation import SourceKind


class ComponentTests(unittest.TestCase):
    def setUp(self):
        self.policy = MemoryPolicy(MemoryMode.ADAPTIVE, 1, (SourceKind.MEMINFO,), ("full",),
                                   100, 10, 3, 1000, FreshnessPolicy(), True,
                                   PlanScope.SYNTHETIC, "test")
        self.key = MemoryProfileKey(digest("r"), digest("e"), "1", digest("m"), None,
                                    "gb10", "128", digest("driver"), digest("backend"),
                                    digest("allocator"), digest("quant"), digest("kv"), digest("execution"))
        self.plan = digest("plan")

    def component(self, kind, bound, phases=None, *, cid=None, backing=None, semantics=S.ADDITIONAL):
        return MemoryComponent(cid or kind.value, kind, bound,
                               EstimateState.UNAVAILABLE if bound is None else EstimateState.ESTIMATED,
                               phases, "uma", backing, semantics, True, "test-bound",
                               digest("source"), digest("assumption"),
                               digest("lifetime") if phases is not None else None)

    def complete(self, *components):
        return components + tuple(MemoryComponent(k.value, k, None, EstimateState.UNAVAILABLE,
            None, "uma", None, S.EXCLUDED, False, "not-applicable", digest("source"), digest("assumption"))
            for k in K if not any(c.kind is k for c in components))

    def run_bound(self, components, proofs=(), **kwargs):
        inputs = dict(policy=self.policy, key=self.key, plan_input_digest=self.plan,
                      architecture="full", domain_id="uma", phases=STANDARD_PHASES,
                      components=components, proofs=proofs)
        inputs.update(kwargs)
        return summarize_demand(**inputs)

    def proof(self, kind, members, parent=None):
        return OverlapProof(kind, tuple(c.component_id for c in members), self.key.profile_digest,
                            self.plan, overlap_member_digest(members), digest("evidence"), parent)

    def test_phase_peak_and_margin(self):
        weights = self.component(K.WEIGHTS, 100)
        kv = self.component(K.KV, 20, ("SERVE",))
        graph = self.component(K.GRAPH, 40, ("CAPTURE_GRAPH",))
        result = self.run_bound(self.complete(weights, kv, graph))
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(dict(result.value.phase_bounds)["SERVE"], 120)
        self.assertEqual(result.value.peak_bytes, 140)
        self.assertEqual(result.value.policy_margin_bytes, 14)
        self.assertEqual(result.value.required_bytes, 154)
        self.assertEqual(result.value.scope, PlanScope.SYNTHETIC)

    def test_unknown_lifetime_sums_and_zero_is_known(self):
        weights = self.component(K.WEIGHTS, 10)
        kv = self.component(K.KV, 0)
        graph = self.component(K.GRAPH, 20)
        result = self.run_bound(self.complete(weights, kv, graph))
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(set(dict(result.value.phase_bounds).values()), {30})
        self.assertEqual(result.value.required_bytes, 33)

    def test_missing_unknown_coverage_block(self):
        weights = self.component(K.WEIGHTS, 10)
        for components, args in (((weights,), {}), (self.complete(), {}),
                (self.complete(weights, self.component(K.KV, None)), {}),
                (self.complete(weights), {"phases": ("SERVE",)})):
            with self.subTest(components=components, args=args):
                r = self.run_bound(components, **args)
                self.assertEqual(r.status, ResultStatus.BLOCKED)
                self.assertIsNone(r.value)
        self.assertEqual(self.run_bound(self.complete(weights), architecture="hybrid").status,
                         ResultStatus.UNSUPPORTED)
        self.assertEqual(self.run_bound(self.complete(weights),
                         key=replace(self.key, draft_manifest_digest=digest("draft"))).status,
                         ResultStatus.BLOCKED)

    def test_shared_only_with_bound_exact_proof(self):
        w = self.component(K.WEIGHTS, 100, backing="shared")
        kv = self.component(K.KV, 20, backing="shared")
        cs = self.complete(w, kv)
        self.assertEqual(self.run_bound(cs).value.peak_bytes, 120)
        proof = self.proof(OverlapKind.SHARED, (w, kv))
        self.assertEqual(self.run_bound(cs, (proof,)).value.peak_bytes, 100)
        for changed in (replace(proof, profile_digest=digest("wrong")),
                        replace(proof, plan_input_digest=digest("wrong")),
                        replace(proof, member_digest=digest("wrong"))):
            self.assertEqual(self.run_bound(cs, (changed,)).status, ResultStatus.INVALID)
        self.assertEqual(self.run_bound(self.complete(w, replace(kv, upper_bytes=21)), (proof,)).status,
                         ResultStatus.INVALID)
        bad = replace(kv, backing_id="different")
        self.assertEqual(self.run_bound(self.complete(w, bad),
                         (self.proof(OverlapKind.SHARED, (w, bad)),)).status, ResultStatus.INVALID)
        self.assertEqual(self.run_bound(cs, (proof, proof)).status, ResultStatus.INVALID)

    def test_inclusive_parent_bounds_children_and_phases(self):
        w = self.component(K.WEIGHTS, 50, semantics=S.INCLUSIVE)
        kv = self.component(K.KV, 20, ("SERVE",))
        graph = self.component(K.GRAPH, 30, ("SERVE",))
        cs = self.complete(w, kv, graph)
        self.assertEqual(self.run_bound(cs).status, ResultStatus.BLOCKED)
        proof = self.proof(OverlapKind.INCLUSIVE, (w, kv, graph), w.component_id)
        self.assertEqual(self.run_bound(cs, (proof,)).value.peak_bytes, 50)
        too_small = replace(w, upper_bytes=49)
        short_lived = replace(w, phases=("WARMUP",), lifetime_ref=digest("life"))
        for parent in (too_small, short_lived):
            changed = self.complete(parent, kv, graph)
            proof = self.proof(OverlapKind.INCLUSIVE, (parent, kv, graph), parent.component_id)
            self.assertEqual(self.run_bound(changed, (proof,)).status, ResultStatus.INVALID)

    def test_invalid_boundary(self):
        w = self.component(K.WEIGHTS, INT_MAX)
        kv = self.component(K.KV, 1)
        self.assertEqual(self.run_bound(self.complete(w, kv)).status, ResultStatus.INVALID)
        self.assertEqual(self.run_bound(self.complete(w)).status, ResultStatus.INVALID)
        for bad in (replace(kv, domain_id="other"),
                    replace(kv, phases=("OTHER",), lifetime_ref=digest("life"))):
            self.assertEqual(self.run_bound(self.complete(w, bad)).status, ResultStatus.INVALID)
        for values in ({"upper_bytes": False}, {"provenance": EstimateState.UNAVAILABLE},
                       {"phases": ("SERVE",)}, {"semantics": S.EXCLUDED}, {"applicable": False}):
            with self.assertRaises(ValueError):
                replace(kv, **values)
        self.assertEqual(self.run_bound(self.complete(w, w)).status, ResultStatus.INVALID)

    def test_extra_phase_explicit_and_no_reserve_double_count(self):
        w = self.component(K.WEIGHTS, 10)
        graph = self.component(K.GRAPH, 6, ("CUSTOM",))
        r = self.run_bound(self.complete(w, graph), phases=STANDARD_PHASES + ("CUSTOM",))
        self.assertEqual(r.value.peak_bytes, 16)
        self.assertEqual(r.value.required_bytes, 19)  # OS reserve belongs to budget, not demand.
        with self.assertRaises(ValueError):
            replace(r.value, required_bytes=0)


if __name__ == "__main__":
    unittest.main()
