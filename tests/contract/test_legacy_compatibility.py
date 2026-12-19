"""P1.3 narrow synthetic cross-module compatibility (LG-01~05, RC/EA boundaries)."""
import json
import unittest
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import Mock, patch

from core.compatibility.legacy_catalog import DeclarationSource, SourceProvenance, load_catalog
from core.compatibility.legacy_observation import (
    EndpointSample, LegacyObservationInput, PortState, ReadState, StateSample, TextSample, read_snapshot,
)
from core.compatibility.legacy_profiles import (
    ProfileSource, ProfileSourcePin, load_profile_rules, resolve_profile, resolve_target,
)
from core.compatibility.legacy_provider import FixtureBinding, load_recipe_provider
from core.contracts.engine import (
    GenerationEvidence, HealthEvidence, Observation, PlanScope, Presence, SampleTime, descriptor_from_recipe,
)
from core.contracts.identity import verify_artifacts
from core.contracts.recipe import ResultStatus
import test_engine_fixture_contract as prior
import test_engine_sglang_synthetic_contract as third

ROOT = Path(__file__).resolve().parents[2]
FIX = ROOT / "tests/fixtures/p1/legacy"
UTC = datetime(2026, 12, 19, tzinfo=timezone.utc)


class LegacyCompatibilityContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Raw source/fixture reads happen before no-effect spies; no actual runtime access.
        gold = json.loads((FIX / "lane-inventory.json").read_text())
        cls.pin = SourceProvenance(gold["source_sha"], gold["source_blob"])
        cls.declaration = DeclarationSource(cls.pin, (ROOT / cls.pin.source_path).read_bytes())
        cls.pins = tuple(ProfileSourcePin(**d) for d in json.loads((FIX / "profile-pins.json").read_text()))
        cls.sources = tuple(ProfileSource(p, (ROOT / p.path).read_bytes()) for p in cls.pins)
        cls.rows = json.loads((FIX / "fixture-bindings.json").read_text())
        cls.bindings = tuple(FixtureBinding(r["target"], r["mode"], r["memory_class"], r["digest"],
                                            (FIX / r["recipe"]).read_bytes()) for r in cls.rows)
        cls.payloads = {r["target"]: {k: v.encode() for k, v in json.loads((FIX / r["bytes"]).read_bytes()).items()}
                        for r in cls.rows}

    def ok(self, result):
        self.assertIs(result.status, ResultStatus.OK, result.issue)
        return result.value

    def plans(self):
        catalog = self.ok(load_catalog(Mock(read=Mock(return_value=self.declaration)), self.pin))
        self.assertEqual((len(catalog.lanes), len(catalog.target_index), len(catalog.ca_map)), (22, 29, 8))
        rules = self.ok(load_profile_rules(catalog, self.sources, self.pins))
        provider = self.ok(load_recipe_provider(catalog, rules, self.bindings, third.POLICY, third.CATALOG))
        plans = {}
        for row in self.rows:
            target = row["target"]
            selection = self.ok(resolve_target(target, catalog))
            profile = self.ok(resolve_profile(selection, row["mode"], row["memory_class"], catalog, rules))
            recipe = self.ok(provider.select(profile, row["digest"], synthetic=True))
            self.assertEqual(recipe, self.ok(provider.resolve(row["alias"])))
            adapter = self.ok(third.CATALOG.resolve(self.ok(descriptor_from_recipe(recipe))))
            validated = self.ok(adapter.validate_recipe(recipe, third.POLICY))
            # Verify again through the public Result contract, not a fabricated artifact receipt.
            verified = verify_artifacts(recipe.manifest, prior.MemoryReader(self.payloads[target]), third.POLICY)
            self.ok(verified)
            plan = self.ok(adapter.build_launch_plan(validated, verified, PlanScope.SYNTHETIC, third.POLICY))
            plans[target] = selection.descriptor.lane, plan
        return catalog, provider, plans

    def snapshot(self, lane, plan, expected, observed, *, unit_available=True):
        sampled = SampleTime(UTC, 950, "fake-clock")
        now = SampleTime(UTC, 1000, "fake-clock")
        deadline = SampleTime(UTC, 1100, "fake-clock")
        unit = TextSample(ReadState.PRESENT if unit_available else ReadState.UNAVAILABLE,
                          "fake-unit", sampled,
                          f"[Service]\nExecStart=/opt/fake --port {plan.port}\n".encode() if unit_available else None)
        process = Observation(expected, observed, Presence.PRESENT, "fake-process", sampled)
        health = HealthEvidence(observed, True, sampled) if observed.generation_bound else None
        generation = GenerationEvidence(observed, 1, sampled) if observed.generation_bound else None
        data = LegacyObservationInput(lane.lane_id, unit, StateSample(Presence.ABSENT, "fake-dropins", sampled),
                                      process=process, health=health, generation=generation,
                                      endpoints=(EndpointSample(0, plan.port, process),))
        reader = Mock(read=Mock(return_value=data))
        snapshot = self.ok(read_snapshot(lane, expected, reader, now=now, deadline=deadline, max_age_ns=100))
        reader.read.assert_called_once_with(lane, expected, deadline)
        return snapshot

    @staticmethod
    def synthetic_bound(plan):
        # Local fake identities only: no RuntimeManager/lease created.
        return replace(plan.expected_identity(), workload_id="fake-work", owner_id="fake-owner", generation_id="fake-g1")

    def test_exact_chain_never_promotes_declared_port_or_plan_to_authority(self):
        with patch("builtins.open", side_effect=AssertionError) as fs, \
             patch("pathlib.Path.open", side_effect=AssertionError) as path_fs, \
             patch("socket.socket", side_effect=AssertionError) as net, \
             patch("subprocess.Popen", side_effect=AssertionError) as proc, \
             patch("os.system", side_effect=AssertionError) as shell:
            _, provider, plans = self.plans()
            self.assertEqual(len(plans), 5)
            for target, (lane, plan) in plans.items():
                with self.subTest(target=target):
                    self.assertIs(plan.scope, PlanScope.SYNTHETIC)
                    self.assertFalse(plan.expected_identity().generation_bound)
                    bound = self.synthetic_bound(plan)
                    snap = self.snapshot(lane, plan, bound, bound)
                    self.assertEqual(snap.declared_ports, lane.declared_ports)
                    self.assertNotEqual(snap.declared_ports, (plan.port,))
                    self.assertEqual(snap.observed_endpoints[0].value, plan.port)
                    self.assertIs(snap.observed_endpoints[0].state, PortState.OBSERVED)
                    self.assertEqual(snap.observed_endpoints[0].identity, bound)
                    self.assertFalse(hasattr(snap, "ready"))
                    self.assertFalse(hasattr(provider, "activate"))
                    unavailable = self.snapshot(lane, plan, bound, bound, unit_available=False)
                    self.assertIs(unavailable.display_ports[0].state, PortState.DISPLAY_FALLBACK)
                    self.assertIsNone(unavailable.observed_endpoints[0].value)
            for spy in (fs, path_fs, net, proc, shell):
                spy.assert_not_called()

    def test_same_synthetic_port_does_not_collapse_target_and_recipe_identity(self):
        _, _, plans = self.plans()
        for left, right in (("flash-unsloth", "flash-unsloth-iq3"), ("stock", "flash")):
            with self.subTest(left=left, right=right):
                lane, plan = plans[left]
                _, different = plans[right]
                self.assertEqual(plan.port, different.port)
                expected = self.synthetic_bound(plan)
                observed = self.synthetic_bound(different)
                self.assertNotEqual(expected.recipe_digest, observed.recipe_digest)
                self.assertNotEqual(expected.plan_digest, observed.plan_digest)
                snap = self.snapshot(lane, plan, expected, observed)
                self.assertIs(snap.process_presence.status, ResultStatus.STALE)
                self.assertIs(snap.health.status, ResultStatus.STALE)
                self.assertIs(snap.generation.status, ResultStatus.STALE)
                self.assertIs(snap.observed_endpoints[0].status, ResultStatus.STALE)
                self.assertIsNone(snap.observed_endpoints[0].value)

    def test_unbound_synthetic_plan_and_side_lanes_fail_closed(self):
        catalog, _, plans = self.plans()
        lane, plan = plans["flash-local"]
        bare = plan.expected_identity()
        snap = self.snapshot(lane, plan, bare, bare)
        self.assertIs(snap.process_presence.presence, Presence.UNKNOWN)
        self.assertIsNone(snap.observed_endpoints[0].value)
        for side in (x for x in catalog.lanes if not x.targets):
            with self.subTest(lane=side.lane_id):
                result = resolve_target(side.lane_id, catalog)
                self.assertIs(result.status, ResultStatus.UNSUPPORTED)
                self.assertIsNone(result.value)
        self.assertEqual(sum(not x.targets for x in catalog.lanes), 4)


if __name__ == "__main__":
    unittest.main()
