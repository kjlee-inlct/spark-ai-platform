"""RO-01/07 체크 2 부분 A: 합성 bytes 및 입력 경계."""
import unittest
from datetime import datetime, timezone

from core.contracts.engine import EstimateState, SampleTime
from core.contracts.engine_ports import MAX_RESPONSE_BYTES
from core.contracts.recipe import ResultStatus
from core.resources.observation import (
    Availability, ByteValue, Coverage, ObservationStamp, QueryStatus, SourceKind,
)
from core.resources.observation_ports import ObservationRequest, RawObservationBatch
from core.resources.parsers import parse_meminfo


class MemoryObservationTest(unittest.TestCase):
    def stamp(self, source=SourceKind.MEMINFO):
        at = SampleTime(datetime(2026, 1, 1, tzinfo=timezone.utc), 10, "fake-clock")
        return ObservationStamp(source, "fake-source", "fake-host", "fake-boot",
                                "collection-1", "host-memory", "v1", at, at)

    def parse(self, raw, coverage=Coverage.COMPLETE):
        result = parse_meminfo(RawObservationBatch(self.stamp(), QueryStatus.OK, coverage, raw))
        self.assertIs(result.status, ResultStatus.OK)
        return result.value

    def test_complete_units_zero_and_estimate(self):
        value = self.parse(b"MemTotal: 100 kB\nMemAvailable: 75 kB\nSwapTotal: 0 kB\n"
                           b"SwapFree: 0 kB\nCached: 3 kB\nDirty: 0 kB\n")
        self.assertIs(value.coverage, Coverage.COMPLETE)
        self.assertEqual(value.mem_total.value, 102400)
        self.assertEqual(value.mem_available.value, 76800)
        self.assertIs(value.mem_available.evidence_kind, EstimateState.ESTIMATED)
        self.assertEqual(value.swap_free.value, 0)
        self.assertEqual(value.swap_free.unit, "bytes")

    def test_missing_not_zero_and_partial(self):
        value = self.parse(b"MemTotal: 10 kB\n")
        self.assertIs(value.coverage, Coverage.PARTIAL)
        self.assertIs(value.mem_available.availability, Availability.UNKNOWN)
        self.assertIsNone(value.mem_available.value)

    def test_duplicate_unit_overflow_negative(self):
        for raw in (b"MemTotal: 10 kB\nMemTotal: 10 kB\n",
                    b"MemTotal: 10 MB\n", b"MemTotal: 9007199254740992 kB\n",
                    b"MemTotal: -1 kB\n", b"MemTotal 10 kB\n"):
            with self.subTest(raw=raw):
                value = self.parse(raw)
                self.assertIs(value.mem_total.availability, Availability.INVALID)
                self.assertIsNone(value.mem_total.value)

    def test_totals_inconsistent(self):
        value = self.parse(b"MemTotal: 1 kB\nMemAvailable: 2 kB\nSwapTotal: 0 kB\nSwapFree: 1 kB\n")
        for field in (value.mem_total, value.mem_available, value.swap_total, value.swap_free):
            self.assertIs(field.availability, Availability.INVALID)

    def test_source_partial_never_promoted(self):
        value = self.parse(b"MemTotal: 1 kB\nMemAvailable: 1 kB\nSwapTotal: 0 kB\n"
                           b"SwapFree: 0 kB\nCached: 0 kB\nDirty: 0 kB\n", Coverage.PARTIAL)
        self.assertIs(value.coverage, Coverage.PARTIAL)

    def test_failed_query_is_unavailable(self):
        for status in (QueryStatus.TIMEOUT, QueryStatus.DENIED, QueryStatus.CANCELLED,
                       QueryStatus.NOT_SUPPORTED, QueryStatus.MALFORMED, QueryStatus.FAILED):
            with self.subTest(status=status):
                result = parse_meminfo(RawObservationBatch(self.stamp(), status, Coverage.UNAVAILABLE))
                expected = {QueryStatus.NOT_SUPPORTED: ResultStatus.UNSUPPORTED,
                            QueryStatus.MALFORMED: ResultStatus.INVALID,
                            QueryStatus.FAILED: ResultStatus.FAILED}.get(status, ResultStatus.UNKNOWN)
                self.assertIs(result.status, expected)
                self.assertIsNone(result.value)
                self.assertEqual(result.issue.code, status.value)

    def test_bad_encoding_source_and_size(self):
        for raw in (b"\xff", b"\x00"):
            result = parse_meminfo(RawObservationBatch(self.stamp(), QueryStatus.OK, Coverage.COMPLETE, raw))
            self.assertIs(result.status, ResultStatus.INVALID)
        wrong = RawObservationBatch(self.stamp(SourceKind.DEVICE), QueryStatus.OK, Coverage.COMPLETE, b"")
        self.assertIs(parse_meminfo(wrong).status, ResultStatus.INVALID)
        with self.assertRaises(ValueError):
            RawObservationBatch(self.stamp(), QueryStatus.OK, Coverage.COMPLETE, b"x" * (MAX_RESPONSE_BYTES + 1))

    def test_exact_source_scope_and_no_error_payload(self):
        stamp = self.stamp()
        batch = RawObservationBatch(stamp, QueryStatus.OK, Coverage.COMPLETE, b"")
        request = ObservationRequest(stamp.source, stamp.source_id, stamp.host_id, stamp.boot_id,
                                     stamp.collection_id, stamp.scope_id)
        self.assertTrue(batch.matches(request))
        other = ObservationRequest(stamp.source, stamp.source_id, stamp.host_id, "other-boot",
                                   stamp.collection_id, stamp.scope_id)
        self.assertFalse(batch.matches(other))
        with self.assertRaises(ValueError):
            RawObservationBatch(stamp, QueryStatus.TIMEOUT, Coverage.UNAVAILABLE, b"partial")

    def test_byte_values_no_coercion(self):
        for bad in (True, -1, 1.0, "1", 2**63):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                ByteValue(bad, EstimateState.MEASURED, Availability.KNOWN, self.stamp())
        with self.assertRaises(ValueError):
            ByteValue(0, EstimateState.UNAVAILABLE, Availability.UNKNOWN, self.stamp(), "MISSING")
