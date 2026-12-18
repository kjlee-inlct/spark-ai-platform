"""P1.2 2A: 공통 typed 값 및 fail-closed guard, 실제 engine 없음."""
import unittest
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timezone
from unittest.mock import patch

from core.contracts.engine import (
    BackendKind, CapabilityMatrix, EngineDescriptor, EstimateState,
    ExpectedIdentity, Observation, Presence, ResourceEstimate, SampleTime,
    Support, current_owned, descriptor_from_recipe, freshness, match_generation,
)
from core.contracts.engine_ports import Deadline, ProbeReply, ProbeRequest
from core.contracts.identity import parse_recipe
from core.contracts.recipe import CAPABILITIES, ResultStatus
from core.verification.evidence import bind_recipe_identity
from engines.base import AdapterRegistry
from test_recipe_body import EXTENSIONS, POLICY, encode, fixture

D = "sha256:" + "1" * 64
E = "sha256:" + "2" * 64
M = "sha256:" + "3" * 64
P = "sha256:" + "4" * 64


def identity():
    return ExpectedIdentity(D, E, M, P, "job-1", "owner-1", "gen-1")


def sample(ns=100, domain="clock-1"):
    return SampleTime(datetime(2026, 1, 1, tzinfo=timezone.utc), ns, domain)


class EngineValuesTests(unittest.TestCase):
    def test_descriptor_matches_recipe_evidence_for_both_families(self):
        for family in ("vllm", "llamacpp"):
            with self.subTest(family=family):
                recipe = parse_recipe(encode(fixture(family)), POLICY, EXTENSIONS).value
                out = descriptor_from_recipe(recipe)
                self.assertEqual(out.status, ResultStatus.OK)
                self.assertEqual(out.value.family, family)
                self.assertEqual(out.value.engine_digest,
                                 bind_recipe_identity(recipe, "hw", "test", "env").engine_digest)
                self.assertEqual(descriptor_from_recipe(replace(recipe, digest=D)).status,
                                 ResultStatus.INVALID)

    def test_descriptor_union_and_immutable(self):
        desc = EngineDescriptor("vllm", "1", "linux-arm64", BackendKind.IMAGE, D)
        with self.assertRaises(FrozenInstanceError):
            desc.family = "llamacpp"
        with self.assertRaises(ValueError):
            replace(desc, backend_kind="image")
        with self.assertRaises(ValueError):
            replace(desc, backend_digest="latest")

    def test_capability_explicit_unknown_and_unsupported(self):
        entries = tuple((k, Support.SUPPORTED if k == "generation" else
                         Support.UNSUPPORTED if k == "vision" else Support.UNKNOWN)
                        for k in CAPABILITIES)
        cap = CapabilityMatrix("text", 1, entries)
        self.assertEqual(cap.demand("generation").status, ResultStatus.OK)
        self.assertEqual(cap.demand("vision").status, ResultStatus.UNSUPPORTED)
        self.assertEqual(cap.demand("ple").status, ResultStatus.UNKNOWN)
        self.assertIsNone(cap.demand("ple").value)
        for bad in (entries[:-1], entries + (entries[0],), list(entries)):
            with self.assertRaises(ValueError):
                CapabilityMatrix("text", 1, bad)

    def test_generation_requires_complete_identity(self):
        with self.assertRaises(ValueError):
            ExpectedIdentity(D, E, M, P, "job", None, None)
        with self.assertRaises(ValueError):
            ExpectedIdentity(D, E, M, None, "job", "owner", "gen")
        self.assertEqual(match_generation(identity(), ExpectedIdentity(D, E, M)).status,
                         ResultStatus.UNKNOWN)
        for field in ("owner_id", "generation_id", "workload_id"):
            self.assertEqual(match_generation(identity(), replace(identity(), **{field: "other"})).status,
                             ResultStatus.STALE)

    def test_freshness_boundary_and_clock_domain(self):
        self.assertEqual(freshness(sample(), sample(110), 10).value, 10)
        self.assertEqual(freshness(sample(), sample(111), 10).status, ResultStatus.STALE)
        self.assertEqual(freshness(sample(), sample(99), 10).status, ResultStatus.UNKNOWN)
        self.assertEqual(freshness(sample(), sample(100, "other"), 10).status, ResultStatus.UNKNOWN)
        self.assertEqual(freshness(sample(), sample(), True).status, ResultStatus.INVALID)

    def test_resource_zero_unknown_and_units(self):
        known = ResourceEstimate("kv", 0, "bytes", "synthetic", EstimateState.ESTIMATED,
                                 sample(), "fixture")
        unknown = replace(known, value=None, state=EstimateState.UNAVAILABLE)
        self.assertEqual(known.value, 0)
        self.assertIsNone(unknown.value)
        for kwargs in ({"value": True}, {"value": -1}, {"unit": "slots"},
                       {"state": EstimateState.UNAVAILABLE}, {"value": None}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                replace(known, **kwargs)

    def test_observation_requires_fresh_exact_owner(self):
        expected = identity()
        obs = Observation(expected, expected, Presence.PRESENT, "fixture", sample())
        self.assertEqual(current_owned(expected, obs, sample(105), 10).status, ResultStatus.OK)
        self.assertEqual(current_owned(expected, obs, sample(111), 10).status, ResultStatus.STALE)
        wrong = replace(obs, observed=replace(expected, generation_id="gen-2"))
        self.assertEqual(current_owned(expected, wrong, sample(), 10).status, ResultStatus.STALE)
        absent = replace(obs, observed=None, presence=Presence.ABSENT)
        self.assertEqual(current_owned(expected, absent, sample(), 10).status, ResultStatus.UNKNOWN)
        with self.assertRaises(ValueError):
            replace(obs, observed=None)

    def test_deadline_and_bounded_probe(self):
        deadline = Deadline("clock-1", 100, 200)
        self.assertTrue(deadline.active(sample(199)))
        self.assertFalse(deadline.active(sample(200)))
        self.assertFalse(deadline.active(sample(99)))
        self.assertFalse(deadline.active(sample(150, "other")))
        with self.assertRaises(ValueError):
            Deadline("clock-1", 0, 5_000_000_001)
        req = ProbeRequest(identity(), "generation", b"synthetic", 16)
        with self.assertRaises(ValueError):
            replace(req, max_tokens=17)
        with self.assertRaises(ValueError):
            replace(req, payload=b"x" * 4097)
        with self.assertRaises(ValueError):
            ProbeRequest(identity(), "health", b"prompt", 0)
        with self.assertRaises(ValueError):
            ProbeReply(identity(), "health", b"x" * 65537, sample())

    def test_dispatch_exact_and_no_effects(self):
        vllm, llama = object(), object()
        registry = AdapterRegistry((("vllm", "1", vllm), ("llamacpp", "1", llama)))
        with patch("socket.socket") as net, patch("subprocess.Popen") as proc, patch("builtins.open") as io:
            self.assertIs(registry.resolve("vllm", "1").value, vllm)
            self.assertIs(registry.resolve("llamacpp", "1").value, llama)
            self.assertEqual(registry.resolve("llama_cpp", "1").status, ResultStatus.UNSUPPORTED)
            self.assertEqual(registry.resolve("vllm", "2").status, ResultStatus.UNSUPPORTED)
            self.assertEqual(registry.resolve("vllm;run", "1").status, ResultStatus.INVALID)
            for spy in (net, proc, io):
                spy.assert_not_called()
        with self.assertRaises(ValueError):
            AdapterRegistry((("vllm", "1", vllm), ("vllm", "1", llama)))
