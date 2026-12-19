"""RO-01/03/07: monotonic, snapshot collection and swap counter boundaries."""
from datetime import datetime, timezone, timedelta
import unittest

from core.contracts.engine import SampleTime
from core.contracts.engine_ports import Deadline
from core.contracts.recipe import Result, ResultStatus
from core.resources.collection import CollectionRequest, collect_snapshot, current_complete
from core.resources.freshness import ClockContext, FreshnessPolicy, FreshnessState, evaluate_freshness, swap_delta
from core.resources.host_parsers import parse_swap_counters
from core.resources.observation import Coverage, ObservationStamp, QueryStatus, SourceKind
from core.resources.observation_ports import ObservationRequest, RawObservationBatch

GPU = "GPU-12345678-1234-5678-9abc-123456789abc"
MEMINFO = b"MemTotal: 10 kB\nMemAvailable: 8 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB\nCached: 1 kB\nDirty: 0 kB\n"
NS = 1_000_000_000


def at(ns, domain="clock", shift=0):
    return SampleTime(datetime(2026, 1, 1, tzinfo=timezone.utc) + timedelta(days=shift), ns, domain)


def req(source, scope="host", *, collection="collection", boot="boot", source_id="fake"):
    return ObservationRequest(source, source_id, "host", boot, collection, scope)


def batch(request, start=10, end=20, raw=MEMINFO, *, coverage=Coverage.COMPLETE, version="v1",
          domain="clock"):
    stamp = ObservationStamp(request.source, request.source_id, request.host_id, request.boot_id,
                             request.collection_id, request.scope_id, version, at(start, domain), at(end, domain))
    return RawObservationBatch(stamp, QueryStatus.OK, coverage, raw)


class FreshnessTest(unittest.TestCase):
    def test_age_boundary_oldest_and_wall_jump(self):
        stamp = batch(req(SourceKind.MEMINFO), 10, 20).stamp
        for age, expected in ((5*NS, FreshnessState.FRESH), (5*NS+1, FreshnessState.STALE)):
            verdict = evaluate_freshness(stamp, ClockContext("host", "boot", at(10+age, shift=-1)),
                                         FreshnessPolicy())
            self.assertIs(verdict.state, expected)
            self.assertEqual(verdict.age_ns, age)

    def test_boot_host_future_domain_and_span(self):
        stamp = batch(req(SourceKind.MEMINFO)).stamp
        for context, expected in ((ClockContext("other", "boot", at(20)), FreshnessState.INVALID),
                                  (ClockContext("host", "other", at(20)), FreshnessState.UNKNOWN),
                                  (ClockContext("host", "boot", at(19)), FreshnessState.UNKNOWN),
                                  (ClockContext("host", "boot", at(20, "else")), FreshnessState.UNKNOWN)):
            self.assertIs(evaluate_freshness(stamp, context, FreshnessPolicy()).state, expected)
        long_stamp = batch(req(SourceKind.MEMINFO), 0, 2*NS+1).stamp
        self.assertIs(evaluate_freshness(long_stamp, ClockContext("host", "boot", at(2*NS+1)),
                                        FreshnessPolicy()).state, FreshnessState.INVALID)

    def test_slow_source_and_policy_bounds(self):
        stamp = batch(req(SourceKind.FILESYSTEM)).stamp
        self.assertIs(evaluate_freshness(stamp, ClockContext("host", "boot", at(30*NS+10)),
                                        FreshnessPolicy()).state, FreshnessState.FRESH)
        for kwargs in ({"total_ns": 5*NS+1}, {"per_read_ns": NS+1}, {"max_span_ns": 2*NS+1},
                       {"fast_age_ns": True}, {"slow_age_ns": 30*NS+1}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                FreshnessPolicy(**kwargs)

    def swap(self, count, *, coll="collection", boot="boot", start=10, end=20, page=4096, coverage=Coverage.COMPLETE):
        raw = f"page_size={page}\npswpin={count}\npswpout=0\n".encode()
        return parse_swap_counters(batch(req(SourceKind.SWAP_COUNTERS, collection=coll, boot=boot),
                                         start, end, raw, coverage=coverage)).value

    def test_swap_delta_and_reset(self):
        old = self.swap(1)
        context = ClockContext("host", "boot", at(40))
        new = self.swap(3, coll="next", start=30, end=40)
        value = swap_delta(old, new, context, FreshnessPolicy()).value
        self.assertEqual((value.in_bytes, value.out_bytes, value.elapsed_ns), (8192, 0, 20))
        reset = self.swap(0, coll="next", start=30, end=40)
        self.assertIs(swap_delta(old, reset, context, FreshnessPolicy()).status, ResultStatus.UNKNOWN)

    def test_swap_mixed_interval_page_boot_and_partial(self):
        old = self.swap(1)
        context = ClockContext("host", "boot", at(40))
        for new in (self.swap(2, start=30, end=40), self.swap(2, coll="next", start=19, end=40),
                    self.swap(2, coll="next", start=30, end=40, boot="else"),
                    self.swap(2, coll="next", start=30, end=40, page=8192),
                    self.swap(2, coll="next", start=30, end=40, coverage=Coverage.PARTIAL)):
            self.assertIs(swap_delta(old, new, context, FreshnessPolicy()).status, ResultStatus.UNKNOWN)


class Clock:
    now = 0
    domain = "clock"

    def sample(self):
        return at(self.now, self.domain)


class Cancel:
    flag = False

    def is_cancelled(self):
        return self.flag


class Reader:
    def __init__(self, clock, script):
        self.clock = clock
        self.script = list(script)
        self.calls = []

    def read(self, request, deadline, cancel):
        self.calls.append((request, deadline))
        response, elapsed = self.script.pop(0)
        self.clock.now += elapsed
        return response


class CollectionTest(unittest.TestCase):
    def setUp(self):
        self.clock = Clock()
        self.cancel = Cancel()
        self.policy = FreshnessPolicy()
        self.memory = req(SourceKind.MEMINFO)
        self.gpu = req(SourceKind.GPU_PROCESSES, GPU)
        self.request = CollectionRequest("snapshot", (self.memory, self.gpu))

    def collect(self, script, request=None):
        reader = Reader(self.clock, script)
        result = collect_snapshot(request or self.request, reader, self.clock, self.policy,
                                  Deadline("clock", 0, 5*NS), self.cancel)
        return result, reader

    def test_complete_and_recheck_original_stamp(self):
        a = batch(self.memory, 0, 10)
        b = batch(self.gpu, 10, 20, b"")
        result, reader = self.collect(((Result(ResultStatus.OK, a), 10), (Result(ResultStatus.OK, b), 10)))
        self.assertIs(result.status, ResultStatus.OK)
        snap = result.value
        self.assertIs(snap.coverage, Coverage.COMPLETE)
        self.assertTrue(snap.sources[1].value.observed_empty)
        self.assertEqual(snap.sources[0].value.stamp, a.stamp)
        self.assertEqual(reader.calls[1][1].start_ns, 10)
        self.assertIs(current_complete(snap, ClockContext("host", "boot", at(5*NS)),
                                       self.policy).status, ResultStatus.OK)
        self.assertIs(current_complete(snap, ClockContext("host", "boot", at(5*NS+1)),
                                       self.policy).status, ResultStatus.STALE)

    def test_partial_empty_and_failed_source(self):
        a = batch(self.memory, 0, 10)
        b = batch(self.gpu, 10, 20, b"", coverage=Coverage.PARTIAL)
        result, _ = self.collect(((Result(ResultStatus.OK, a), 10), (Result(ResultStatus.OK, b), 10)))
        self.assertIs(result.value.coverage, Coverage.PARTIAL)
        self.assertFalse(result.value.sources[1].value.observed_empty)
        self.assertIs(current_complete(result.value, ClockContext("host", "boot", at(20)),
                                       self.policy).status, ResultStatus.BLOCKED)
        self.clock.now = 0
        result, _ = self.collect(((Result(ResultStatus.OK, a), 10), (Result(ResultStatus.FAILED), 10)))
        self.assertIs(result.value.coverage, Coverage.PARTIAL)
        self.assertIsNone(result.value.sources[1].value)

    def test_mismatched_scope_and_cached_before_read(self):
        a = batch(self.memory, 0, 10)
        for b in (batch(req(SourceKind.GPU_PROCESSES, GPU, boot="other"), 10, 20, b""),
                  batch(self.gpu, 0, 5, b"")):
            self.clock.now = 0
            result, _ = self.collect(((Result(ResultStatus.OK, a), 10), (Result(ResultStatus.OK, b), 10)))
            self.assertIs(result.value.coverage, Coverage.PARTIAL)
            self.assertIsNone(result.value.sources[1].value)

    def test_mixed_version_and_timeout(self):
        a = batch(self.memory, 0, 10)
        b = batch(self.gpu, 10, 20, b"", version="v2")
        result, _ = self.collect(((Result(ResultStatus.OK, a), 10), (Result(ResultStatus.OK, b), 10)))
        self.assertEqual(result.value.reason, "MIXED_PROVIDER_VERSION")
        self.clock.now = 0
        result, _ = self.collect(((Result(ResultStatus.OK, a), 10), (Result(ResultStatus.OK, b), NS)))
        self.assertIs(result.value.coverage, Coverage.PARTIAL)
        self.assertEqual(result.value.sources[1].reason, "READ_TIMEOUT")

    def test_collection_span_and_no_data(self):
        third = req(SourceKind.SWAP_COUNTERS)
        request = CollectionRequest("snap", (self.memory, self.gpu, third))
        a = batch(self.memory, 0, 800_000_000)
        b = batch(self.gpu, 800_000_000, 1_600_000_000, b"")
        c = batch(third, 1_600_000_000, 2_400_000_000, b"page_size=4096\npswpin=0\npswpout=0")
        result, _ = self.collect(tuple((Result(ResultStatus.OK, x), 800_000_000) for x in (a,b,c)),
                                 request)
        self.assertEqual(result.value.reason, "COLLECTION_SPAN")
        self.clock.now = 0
        result, _ = self.collect(((Result(ResultStatus.FAILED), 10), (Result(ResultStatus.UNKNOWN), 10)))
        self.assertIs(result.status, ResultStatus.UNKNOWN)
        self.assertIsNone(result.value)

    def test_cancel_and_duplicate_request(self):
        self.cancel.flag = True
        result, reader = self.collect(())
        self.assertIs(result.status, ResultStatus.UNKNOWN)
        self.assertEqual(reader.calls, [])
        with self.assertRaises(ValueError):
            CollectionRequest("snap", (self.memory, self.memory))
        with self.assertRaises(ValueError):
            CollectionRequest("snap", (self.memory, req(SourceKind.GPU_PROCESSES, GPU, boot="other")))
