"""LG-05 대표 read-only 관측 및 P08-C02/C03 실패 경계."""
import hashlib
import unittest
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import Mock, patch

from core.compatibility.legacy_catalog import DeclarationSource, SourceProvenance, load_catalog
from core.compatibility.legacy_observation import (
    EndpointSample, LegacyObservationInput, NoteState, PortState, ReadState, StateSample,
    TextSample, read_snapshot,
)
from core.contracts.engine import (
    ExpectedIdentity, GenerationEvidence, HealthEvidence, Observation, Presence, SampleTime,
)
from core.contracts.recipe import ResultStatus

ROOT = Path(__file__).resolve().parents[2]
DIGEST = "sha256:" + "1" * 64
UTC = datetime(2026, 12, 19, tzinfo=timezone.utc)


class LegacyObservationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = (ROOT / "lanes/lane_registry.py").read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw, usedforsecurity=False).hexdigest()
        pin = SourceProvenance("103a56670a436a339d0247bfe6af5f758fbdd4b0",
                               "2359d5456e19f589bab3fd5ccf46c2060ee0772a")
        if blob != pin.source_blob:
            raise AssertionError("legacy source changed")
        result = load_catalog(Mock(read=Mock(return_value=DeclarationSource(pin, raw))), pin)
        if result.status is not ResultStatus.OK:
            raise AssertionError(result.issue)
        cls.catalog = result.value

    def setUp(self):
        self.lane = next(x for x in self.catalog.lanes if x.lane_id == "flash-local")
        self.expected = ExpectedIdentity(DIGEST, DIGEST, DIGEST, DIGEST, "work", "owner", "g2")
        self.sampled = SampleTime(UTC, 950, "clock")
        self.now = SampleTime(UTC, 1000, "clock")
        self.deadline = SampleTime(UTC, 1100, "clock")
        self.unit = self.text(b"[Service]\nExecStart=/opt/engine --port 30000\n")
        self.process = Observation(self.expected, self.expected, Presence.PRESENT, "proc", self.sampled)
        self.present = StateSample(Presence.PRESENT, "state", self.sampled)
        self.absent = StateSample(Presence.ABSENT, "state", self.sampled)
        self.data = LegacyObservationInput(
            self.lane.lane_id, self.unit, self.absent, installed=self.present,
            prepared=self.present, desired=self.absent, boot_enabled=self.absent, pending=self.present,
            prepare_note=self.text(b"completed"), pending_needs=self.text(b"model"),
            pending_base=self.text(hashlib.sha256(self.unit.raw).hexdigest().encode()),
            process=self.process, health=HealthEvidence(self.expected, True, self.sampled),
            generation=GenerationEvidence(self.expected, 1, self.sampled),
            endpoints=(EndpointSample(0, 30000, self.process),),
        )

    def text(self, raw, state=ReadState.PRESENT, sampled=None):
        return TextSample(state, "unit", sampled or self.sampled, raw)

    def project(self, data=None, lane=None, expected=None, reader=None, deadline=None):
        lane = lane or self.lane
        reader = reader or Mock(read=Mock(return_value=data if data is not None else self.data))
        return read_snapshot(lane, expected or self.expected, reader, now=self.now,
                             deadline=deadline or self.deadline, max_age_ns=100)

    def snap(self, **changes):
        result = self.project(replace(self.data, **changes))
        self.assertIs(result.status, ResultStatus.OK, result.issue)
        return result.value

    def assert_unknown_port(self, snap, status):
        self.assertTrue(all(x.value is None and x.state is PortState.UNKNOWN and x.status is status
                            for x in snap.observed_endpoints))

    def test_exact_synthetic_identity_separate_states(self):
        snap = self.snap()
        self.assertEqual(snap.declared_ports, (30000,))
        self.assertEqual(snap.declaration_source, self.lane.provenance)
        self.assertEqual(snap.display_ports[0].state, PortState.UNIT_LITERAL)
        endpoint = snap.observed_endpoints[0]
        self.assertEqual((endpoint.value, endpoint.state, endpoint.identity), (30000, PortState.OBSERVED, self.expected))
        self.assertEqual(snap.installed.presence, Presence.PRESENT)
        self.assertEqual(snap.prepared.presence, Presence.PRESENT)
        self.assertEqual(snap.desired.presence, Presence.ABSENT)
        self.assertEqual(snap.boot_enabled.presence, Presence.ABSENT)
        self.assertEqual(snap.pending.presence, Presence.PRESENT)
        self.assertEqual(snap.pending_base_match.presence, Presence.PRESENT)
        self.assertEqual(snap.process_presence.presence, Presence.PRESENT)
        self.assertEqual(snap.health.presence, Presence.PRESENT)
        self.assertEqual(snap.generation.presence, Presence.PRESENT)
        self.assertFalse(hasattr(snap, "ready"))
        with self.assertRaises(FrozenInstanceError):
            snap.lane_id = "other"

    def test_display_fallback_never_observed(self):
        for unit in (self.text(None, ReadState.MISSING), self.text(None, ReadState.UNAVAILABLE),
                     self.text(b""), self.text(b"[Service]\n# --port 30000\nExecStart=/opt/engine")):
            with self.subTest(unit=unit):
                snap = self.snap(unit=unit)
                self.assertEqual((snap.display_ports[0].value, snap.display_ports[0].state),
                                 (30000, PortState.DISPLAY_FALLBACK))
                self.assertIsNone(snap.display_ports[0].source_id)
                self.assert_unknown_port(snap, ResultStatus.UNKNOWN)

    def test_literal_comment_ignores_misleading_port(self):
        unit = self.text(b"[Service]\n# ExecStart=/bad --port 9999\nExecStart=/opt/engine --port=30000")
        snap = self.snap(unit=unit)
        self.assertEqual(snap.display_ports[0].value, 30000)
        self.assertEqual(snap.observed_endpoints[0].state, PortState.OBSERVED)

    def test_invalid_ambiguous_and_shell_units(self):
        for suffix in (b"--port 0", b"--port -2", b"--port 65536", b"--port 30000 --port=30000",
                       b"--port", b"--port=abc"):
            with self.subTest(suffix=suffix):
                self.assert_unknown_port(self.snap(unit=self.text(b"[Service]\nExecStart=/opt/engine " + suffix)), ResultStatus.INVALID)
        for raw in (b"[Service]\nExecStart=/bin/bash -c --port 30000",
                    b"[Service]\nExecStart=/opt/engine --port $PORT",
                    b"[Service]\nExecStart=/opt/engine --port 30000\nExecStart=/opt/engine --port 30000",
                    b"[Service]\nExecStart=/opt/engine \\\n --port 30000"):
            self.assert_unknown_port(self.snap(unit=self.text(raw)), ResultStatus.UNKNOWN)

    def test_dropin_unknown_or_present_no_effective_config(self):
        for dropins in (self.present, StateSample(Presence.UNKNOWN, "state", self.sampled)):
            self.assert_unknown_port(self.snap(dropins=dropins), ResultStatus.UNKNOWN)
        stale = StateSample(Presence.ABSENT, "state", SampleTime(UTC, 0, "clock"))
        self.assert_unknown_port(self.snap(dropins=stale), ResultStatus.STALE)

    def test_config_and_endpoint_identity_must_match(self):
        self.assert_unknown_port(self.snap(endpoints=()), ResultStatus.UNKNOWN)
        self.assert_unknown_port(self.snap(endpoints=(EndpointSample(0, 30001, self.process),)), ResultStatus.STALE)
        self.assert_unknown_port(self.snap(endpoints=(EndpointSample(1, 30000, self.process),)), ResultStatus.INVALID)
        stale = replace(self.expected, generation_id="g1")
        self.assert_unknown_port(self.snap(endpoints=(EndpointSample(0, 30000, replace(self.process, observed=stale)),)), ResultStatus.STALE)
        wrong_owner = replace(self.expected, owner_id="other")
        self.assert_unknown_port(self.snap(endpoints=(EndpointSample(0, 30000, replace(self.process, observed=wrong_owner)),)), ResultStatus.STALE)
        self.assert_unknown_port(self.snap(process=None), ResultStatus.UNKNOWN)
        self.assert_unknown_port(self.snap(endpoints=(EndpointSample(0, 30000, self.process),) * 2), ResultStatus.INVALID)

    def test_freshness_and_clock_domain(self):
        for at, status in ((SampleTime(UTC, 0, "clock"), ResultStatus.STALE),
                           (SampleTime(UTC, 950, "other"), ResultStatus.UNKNOWN),
                           (SampleTime(UTC, 1001, "clock"), ResultStatus.UNKNOWN)):
            with self.subTest(at=at):
                obs = replace(self.process, sampled_at=at)
                snap = self.snap(process=obs, endpoints=(EndpointSample(0, 30000, obs),))
                self.assert_unknown_port(snap, status)
                self.assertEqual(snap.process_presence.status, status)
        older = replace(self.process, sampled_at=SampleTime(UTC, 940, "clock"))
        self.assert_unknown_port(self.snap(endpoints=(EndpointSample(0, 30000, older),)), ResultStatus.STALE)

    def test_prepare_note_missing_empty_damaged_not_prepared(self):
        for note, state in ((self.text(None, ReadState.MISSING), NoteState.MISSING),
                            (self.text(b" \n"), NoteState.EMPTY), (self.text(b"\xff"), NoteState.DAMAGED),
                            (self.text(b"\x00secret"), NoteState.DAMAGED)):
            snap = self.snap(prepare_note=note)
            self.assertEqual(snap.prepare_note.state, state)
            self.assertIs(snap.prepared.presence, Presence.UNKNOWN)
            self.assertNotIn("secret", repr(snap))
        self.assertIs(self.snap(prepared=None).prepared.presence, Presence.UNKNOWN)

    def test_pending_note_base_status_separate(self):
        for note, state in ((self.text(None, ReadState.MISSING), NoteState.MISSING),
                            (self.text(b""), NoteState.EMPTY), (self.text(b"broken"), NoteState.DAMAGED)):
            snap = self.snap(pending_base=note)
            self.assertEqual(snap.pending_base.state, state)
            self.assertIs(snap.pending_base_match.presence, Presence.UNKNOWN)
            self.assertIs(snap.pending.presence, Presence.PRESENT)
        stale = self.snap(pending_base=self.text(b"0" * 64), pending_needs=self.text(None, ReadState.MISSING))
        self.assertIs(stale.pending_base_match.status, ResultStatus.STALE)
        self.assertIs(stale.pending_needs.state, NoteState.MISSING)
        self.assertIs(stale.pending.presence, Presence.PRESENT)

    def test_flash_pending_base_uses_launcher_not_service(self):
        flash = next(x for x in self.catalog.lanes if x.lane_id == "flash")
        data = replace(self.data, lane_id=flash.lane_id)
        missing = self.project(data, lane=flash).value
        self.assertIs(missing.pending_base_match.status, ResultStatus.UNKNOWN)
        launcher = self.text(b"synthetic launcher")
        mismatch = self.project(replace(data, in_place_launcher=launcher), lane=flash).value
        self.assertIs(mismatch.pending_base_match.status, ResultStatus.STALE)
        match = self.project(replace(data, in_place_launcher=launcher,
                                     pending_base=self.text(hashlib.sha256(launcher.raw).hexdigest().encode())),
                             lane=flash).value
        self.assertIs(match.pending_base_match.presence, Presence.PRESENT)

    def test_old_health_generation_not_current(self):
        old = replace(self.expected, generation_id="g1")
        snap = self.snap(health=HealthEvidence(old, True, self.sampled),
                         generation=GenerationEvidence(old, 1, self.sampled))
        self.assertIs(snap.health.status, ResultStatus.STALE)
        self.assertIs(snap.generation.presence, Presence.UNKNOWN)
        self.assertIs(self.snap(health=HealthEvidence(self.expected, False, self.sampled)).health.presence, Presence.ABSENT)

    def test_composite_and_nontext_fail_closed(self):
        for lane in (x for x in self.catalog.lanes if x.kind in ("ocr", "speech")):
            snap = self.project(replace(self.data, lane_id=lane.lane_id), lane=lane).value
            self.assertEqual(snap.declared_ports, lane.declared_ports)
            self.assertEqual(tuple(x.value for x in snap.display_ports), lane.declared_ports)
            self.assert_unknown_port(snap, ResultStatus.UNSUPPORTED)
            self.assertIs(snap.generation.status, ResultStatus.UNSUPPORTED)

    def test_reader_deadline_and_no_effect(self):
        reader = Mock(read=Mock(return_value=self.data))
        with patch("builtins.open", side_effect=AssertionError) as fs, \
             patch("socket.socket", side_effect=AssertionError) as net, \
             patch("subprocess.Popen", side_effect=AssertionError) as proc, \
             patch("os.system", side_effect=AssertionError) as shell:
            result = self.project(reader=reader)
            self.assertIs(result.status, ResultStatus.OK)
            reader.read.assert_called_once_with(self.lane, self.expected, self.deadline)
            for spy in (fs, net, proc, shell):
                spy.assert_not_called()
        bad = Mock(read=Mock(return_value=self.data))
        self.assertIs(self.project(reader=bad, deadline=self.now).status, ResultStatus.UNKNOWN)
        bad.read.assert_not_called()
        error = Mock(read=Mock(side_effect=OSError("private-secret")))
        result = self.project(reader=error)
        self.assertIs(result.status, ResultStatus.UNKNOWN)
        self.assertNotIn("private-secret", repr(result))
        self.assertIs(self.project(replace(self.data, lane_id="other")).status, ResultStatus.STALE)


if __name__ == "__main__":
    unittest.main()
