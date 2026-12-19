"""RO-01/05/06/07 host metadata synthetic fixtures."""
from datetime import datetime, timezone
from pathlib import Path
import unittest

from core.contracts.engine import SampleTime
from core.contracts.recipe import ResultStatus
from core.resources.host_observation import CacheState, LimitKind
from core.resources.host_parsers import (parse_cache, parse_cgroup, parse_filesystem, parse_ple,
                                         parse_swap_counters)
from core.resources.observation import Availability, Coverage, ObservationStamp, QueryStatus, SourceKind
from core.resources.observation_ports import RawObservationBatch

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures/p2/observations"
DIGEST = "sha256:" + "a" * 64


def batch(source, raw, scope, coverage=Coverage.COMPLETE, status=QueryStatus.OK):
    at = SampleTime(datetime(2026, 1, 1, tzinfo=timezone.utc), 10, "clock")
    stamp = ObservationStamp(source, "fake", "host", "boot", "collection", scope, "v1", at, at)
    return RawObservationBatch(stamp, status, coverage, raw.encode() if isinstance(raw, str) else raw)


class HostObservationTest(unittest.TestCase):
    def test_swap_fixture_and_zero(self):
        x = parse_swap_counters(batch(SourceKind.SWAP_COUNTERS, (FIXTURES / "swap.txt").read_bytes(), "host")).value
        self.assertEqual(x.page_size.value, 4096)
        self.assertEqual(x.swap_in_pages.value, 2)
        self.assertEqual(x.swap_in_bytes.value, 8192)
        self.assertEqual(x.swap_out_bytes.value, 0)
        self.assertIs(x.coverage, Coverage.COMPLETE)

    def test_swap_missing_invalid_and_overflow(self):
        for raw, state in (("pswpin=1", Availability.UNKNOWN),
                           ("page_size=0\npswpin=0", Availability.INVALID),
                           ("page_size=4096\npswpin=2251799813685248", Availability.INVALID),
                           ("page_size=4096\npswpin=-1", Availability.INVALID)):
            x = parse_swap_counters(batch(SourceKind.SWAP_COUNTERS, raw, "host")).value
            self.assertIs(x.swap_in_bytes.availability, state)
            self.assertIsNone(x.swap_in_bytes.value)
            self.assertIs(x.coverage, Coverage.PARTIAL)

    def test_cgroup_max_numeric_zero_and_unknown(self):
        raw = (FIXTURES / "cgroup.txt").read_text()
        x = parse_cgroup(batch(SourceKind.CGROUP, raw, "cg-fixture")).value
        self.assertIs(x.memory_max.kind, LimitKind.UNLIMITED)
        self.assertIsNone(x.memory_max.value.value)
        self.assertIs(x.coverage, Coverage.COMPLETE)
        x = parse_cgroup(batch(SourceKind.CGROUP, raw.replace("memory.max=max", "memory.max=0"), "cg-fixture")).value
        self.assertIs(x.memory_max.kind, LimitKind.NUMERIC)
        self.assertEqual(x.memory_max.value.value, 0)
        self.assertEqual(x.memory_current.value, 8192)  # no admission inference
        x = parse_cgroup(batch(SourceKind.CGROUP, raw.replace("memory.max=max", "memory.max=N/A"), "cg-fixture")).value
        self.assertIs(x.memory_max.kind, LimitKind.UNKNOWN)
        self.assertIs(x.coverage, Coverage.PARTIAL)

    def test_cgroup_v1_scope_and_partial(self):
        raw = (FIXTURES / "cgroup.txt").read_text()
        self.assertIs(parse_cgroup(batch(SourceKind.CGROUP, raw.replace("version=2", "version=1"),
                                         "cg-fixture")).status, ResultStatus.UNSUPPORTED)
        self.assertIs(parse_cgroup(batch(SourceKind.CGROUP, raw, "other")).status, ResultStatus.INVALID)
        self.assertIs(parse_cgroup(batch(SourceKind.CGROUP, "version=2", "cg-fixture")).status, ResultStatus.UNKNOWN)
        self.assertIs(parse_cgroup(batch(SourceKind.CGROUP, raw, "cg-fixture", Coverage.PARTIAL)).value.coverage,
                      Coverage.PARTIAL)

    def test_filesystem_bytes_inodes_and_identity(self):
        raw = (FIXTURES / "filesystem.txt").read_text()
        x = parse_filesystem(batch(SourceKind.FILESYSTEM, raw, "fs-root")).value
        self.assertEqual((x.total_bytes.value, x.available_bytes.value, x.free_inodes.value),
                         (409600, 102400, 0))
        self.assertEqual((x.fs_id, x.mount_id, x.root_scope), ("fs-one", "mount-one", "fs-root"))
        self.assertIs(x.coverage, Coverage.COMPLETE)
        other = parse_filesystem(batch(SourceKind.FILESYSTEM, raw.replace("fs-root", "another-root"),
                                       "another-root")).value
        self.assertEqual(other.fs_id, x.fs_id)  # dedup identity retained; no aggregation here

    def test_filesystem_consistency_overflow_and_missing(self):
        raw = (FIXTURES / "filesystem.txt").read_text()
        for modified in (raw.replace("f_bavail=25", "f_bavail=101"),
                         raw.replace("f_frsize=4096", "f_frsize=0"),
                         raw.replace("f_frsize=4096", "f_frsize=9223372036854775807")):
            x = parse_filesystem(batch(SourceKind.FILESYSTEM, modified, "fs-root")).value
            self.assertIs(x.total_bytes.availability, Availability.INVALID)
            self.assertIsNone(x.total_bytes.value)
            self.assertIs(x.coverage, Coverage.PARTIAL)
        x = parse_filesystem(batch(SourceKind.FILESYSTEM, raw.replace("f_favail=0\n", ""), "fs-root")).value
        self.assertIs(x.free_inodes.availability, Availability.UNKNOWN)
        self.assertIs(x.coverage, Coverage.PARTIAL)

    def test_ple_residency_unknown_and_manifest(self):
        raw = (FIXTURES / "ple.txt").read_text()
        x = parse_ple(batch(SourceKind.PLE_META, raw, "ple-root")).value
        self.assertEqual(x.logical_bytes.value, 8192)
        self.assertEqual(x.allocated_bytes.value, 4096)
        self.assertIsNone(x.resident_bytes.value)
        self.assertEqual(x.expected_manifest, DIGEST)
        self.assertIs(x.coverage, Coverage.PARTIAL)
        x = parse_ple(batch(SourceKind.PLE_META, raw.replace("resident_bytes=N/A", "resident_bytes=0"),
                            "ple-root")).value
        self.assertEqual(x.resident_bytes.value, 0)
        self.assertIs(x.coverage, Coverage.COMPLETE)
        self.assertIs(parse_ple(batch(SourceKind.PLE_META, raw.replace(DIGEST, "bad"), "ple-root")).status,
                      ResultStatus.INVALID)

    def test_cache_declared_resolved_no_inferred_digest(self):
        raw = "artifact_ref=cache-root\nstate=DECLARED"
        x = parse_cache(batch(SourceKind.CACHE_META, raw, "cache-root")).value
        self.assertIs(x.state, CacheState.DECLARED)
        self.assertIsNone(x.reported_digest)
        self.assertIs(x.coverage, Coverage.PARTIAL)
        resolved = raw.replace("DECLARED", "RESOLVED") + "\nreported_digest=" + DIGEST
        x = parse_cache(batch(SourceKind.CACHE_META, resolved, "cache-root")).value
        self.assertIs(x.state, CacheState.RESOLVED)
        self.assertIs(x.coverage, Coverage.COMPLETE)
        self.assertIs(parse_cache(batch(SourceKind.CACHE_META, raw + "\nreported_digest=" + DIGEST,
                                        "cache-root")).status, ResultStatus.INVALID)

    def test_malformed_duplicate_source_control_and_failure(self):
        for raw in (b"page_size=4096\npage_size=4096", b"extra=1", b"page_size=1\x00", b"\xff"):
            self.assertIs(parse_swap_counters(batch(SourceKind.SWAP_COUNTERS, raw, "host")).status,
                          ResultStatus.INVALID)
        self.assertIs(parse_swap_counters(batch(SourceKind.FILESYSTEM, b"", "host")).status, ResultStatus.INVALID)
        for status in (QueryStatus.TIMEOUT, QueryStatus.CANCELLED, QueryStatus.FAILED, QueryStatus.NOT_SUPPORTED):
            result = parse_swap_counters(batch(SourceKind.SWAP_COUNTERS, None, "host",
                                               Coverage.UNAVAILABLE, status))
            self.assertIsNot(result.status, ResultStatus.OK)
            self.assertIsNone(result.value)
