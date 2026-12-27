"""RO-08 narrow cross-contract and synthetic read-only resource boundary."""
from contextlib import ExitStack
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timezone
import unittest
from unittest.mock import patch

from core.contracts.engine import EstimateState, ResourceEstimate, SampleTime
from core.contracts.engine_ports import Deadline
from core.contracts.recipe import ResultStatus
from core.resources.collection import CollectionRequest, collect_snapshot, select_current_sources, classify_snapshot_ownership
from core.resources.fake_reader import ScriptedObservationReader, ScriptedRead
from core.resources.freshness import ClockContext, FreshnessPolicy
from core.resources.gpu_observation import AtsMode, Platform
from core.resources.observation import Availability, Coverage, ObservationStamp, PressureHint, QueryStatus, SourceKind
from core.resources.observation_ports import ObservationRequest, RawObservationBatch
from core.resources.ownership import AuthoritySnapshot, ProcPhase, proc_scope

GPU = "GPU-12345678-1234-5678-9abc-123456789abc"
POLICY = FreshnessPolicy()
NS = 1_000_000_000
MEM = b"MemTotal: 128 kB\nMemAvailable: 64 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB\nCached: 1 kB\nDirty: 0 kB\n"
DEVICE = f"{GPU},580.65.06,ATS,128,32,12.25,17.125,45.5,1000".encode()
FS = b"root_scope=fs-root\nfs_id=fs-one\nmount_id=mount-one\nf_frsize=4096\nf_blocks=100\nf_bavail=25\nf_favail=0"
PLE = ("path_ref=ple-root\nfile_id=ple-file\nexpected_manifest=sha256:" + "a"*64
       + "\nlogical_bytes=8192\nallocated_bytes=4096\nresident_bytes=1024").encode()
SWAP = b"page_size=4096\npswpin=2\npswpout=0"


def at(ns=10, domain="fake-clock"):
    return SampleTime(datetime(2026, 1, 1, tzinfo=timezone.utc), ns, domain)


class Clock:
    def sample(self):
        return at()


class Cancel:
    def __init__(self, flag=False):
        self.flag = flag

    def is_cancelled(self):
        return self.flag


def request(source, scope):
    return ObservationRequest(source, "synthetic", "host", "boot", "collection", scope)


def read(req, raw, coverage=Coverage.COMPLETE, status=QueryStatus.OK):
    stamp = ObservationStamp(req.source, req.source_id, req.host_id, req.boot_id,
                             req.collection_id, req.scope_id, "v1", at(), at())
    return ScriptedRead(req, RawObservationBatch(stamp, status, coverage, raw))


class ResourceConsumerContractTest(unittest.TestCase):
    def setUp(self):
        self.mem = request(SourceKind.MEMINFO, "host")
        self.swap = request(SourceKind.SWAP_COUNTERS, "host")
        self.device = request(SourceKind.DEVICE, GPU)
        self.gpu = request(SourceKind.GPU_PROCESSES, GPU)
        self.fs = request(SourceKind.FILESYSTEM, "fs-root")
        self.ple = request(SourceKind.PLE_META, "ple-root")
        self.script = (read(self.mem, MEM), read(self.swap, SWAP),
                       read(self.device, DEVICE), read(self.gpu, b""),
                       read(self.fs, FS), read(self.ple, PLE))
        self.context = ClockContext("host", "boot", at())

    def collect(self, script=None, cancel=None):
        script = self.script if script is None else script
        reader = ScriptedObservationReader(script, Clock())
        req = CollectionRequest("snap", tuple(x.request for x in script))
        result = collect_snapshot(req, reader, Clock(), POLICY,
                                  Deadline("fake-clock", 0, NS), cancel or Cancel())
        return result, reader

    def select(self, snapshot, *required, context=None, snapshot_id="snap"):
        return select_current_sources(snapshot, CollectionRequest(snapshot_id, required),
                                      context or self.context, POLICY)

    def test_engine_estimate_is_not_observation(self):
        estimate = ResourceEstimate("host", 64*1024, "bytes", "synthetic",
                                    EstimateState.ESTIMATED, at(), "profile")
        snap = self.collect()[0].value
        measured = self.select(snap, self.mem).value[0].value.mem_available
        self.assertEqual(estimate.value, measured.value)
        self.assertIs(measured.evidence_kind, EstimateState.ESTIMATED)
        self.assertIs(select_current_sources(estimate, CollectionRequest("snap", (self.mem,)),
                                            self.context, POLICY).status, ResultStatus.INVALID)
        with self.assertRaises(ValueError):
            replace(snap.sources[0], value=estimate)

    def test_memory_consumer_preserves_constraints_not_admission(self):
        snap = self.collect()[0].value
        selected = self.select(snap, self.gpu, self.mem, self.device, self.swap)
        self.assertIs(selected.status, ResultStatus.OK)
        gpu, memory, device, swap = (item.value for item in selected.value)
        self.assertEqual(memory.mem_available.value, 65536)
        self.assertIs(memory.pressure_hint, PressureHint.UNKNOWN)
        self.assertEqual(device.memory_total.value, 128*2**20)
        self.assertIs(device.platform, Platform.UNKNOWN)
        self.assertIs(device.cuda_headroom.availability, Availability.UNKNOWN)
        self.assertTrue(gpu.observed_empty)  # compute scope only, not idle or owned absence
        self.assertEqual(swap.swap_in_bytes.value, 8192)
        self.assertIs(selected.value[1], snap.sources[0])
        with self.assertRaises(FrozenInstanceError):
            memory.mem_available.value = 0

    def test_storage_consumer_preserves_distinct_fields_and_zero(self):
        snap = self.collect()[0].value
        fs, ple, device = (s.value for s in self.select(snap, self.fs, self.ple, self.device).value)
        self.assertEqual((fs.fs_id, fs.mount_id, fs.root_scope), ("fs-one", "mount-one", "fs-root"))
        self.assertEqual((fs.available_bytes.value, fs.free_inodes.value), (25*4096, 0))
        self.assertIs(fs.free_inodes.availability, Availability.KNOWN)
        self.assertEqual((ple.logical_bytes.value, ple.allocated_bytes.value, ple.resident_bytes.value),
                         (8192, 4096, 1024))
        self.assertIs(device.ats_mode, AtsMode.ATS)

    def test_ple_consumer_never_selects_unknown_ats_wrong_device_or_missing_manifest(self):
        # These are observation gates only, not proof of engine/backend support.
        for req, raw in (
                (self.device, DEVICE.replace(b",ATS,", b",[N/A],")),
                (self.device, DEVICE.replace(GPU.encode(), b"GPU-11111111-1111-1111-1111-111111111111")),
                (self.device, DEVICE + b"\n" + DEVICE),
                (self.ple, b"\n".join(line for line in PLE.splitlines()
                                      if not line.startswith(b"expected_manifest=")))):
            with self.subTest(req=req, raw=raw):
                snap = self.collect((read(req, raw),))[0].value
                selected = self.select(snap, req)
                self.assertIsNot(selected.status, ResultStatus.OK)
                self.assertIsNone(selected.value)
        snap = self.collect((read(self.device, DEVICE),))[0].value
        self.assertIs(self.select(snap, self.device, context=ClockContext(
            "host", "boot", at(5*NS+11))).status, ResultStatus.STALE)
        wrong = replace(self.device, scope_id="GPU-11111111-1111-1111-1111-111111111111")
        self.assertIs(self.select(snap, wrong).status, ResultStatus.BLOCKED)

    def test_missing_scope_and_source_do_not_pass(self):
        snap = self.collect((self.script[0],))[0].value
        self.assertIs(snap.coverage, Coverage.COMPLETE)
        for req in (self.device, replace(self.mem, source_id="other"),
                    replace(self.mem, scope_id="other"), replace(self.mem, host_id="other"),
                    replace(self.mem, boot_id="other"), replace(self.mem, collection_id="other")):
            with self.subTest(req=req):
                result = self.select(snap, req)
                self.assertIs(result.status, ResultStatus.BLOCKED)
                self.assertIsNone(result.value)
        self.assertIs(self.select(snap, self.mem, snapshot_id="replay").status, ResultStatus.BLOCKED)

    def test_stale_and_wrong_clock_no_evidence(self):
        snap = self.collect()[0].value
        for now, status in ((at(5*NS+11), ResultStatus.STALE),
                            (at(10, "other"), ResultStatus.UNKNOWN)):
            result = self.select(snap, self.mem, context=ClockContext("host", "boot", now))
            self.assertIs(result.status, status)
            self.assertIsNone(result.value)

    def test_partial_required_and_unrelated_partial_are_blocked(self):
        bad = read(self.ple, PLE.replace(b"resident_bytes=1024", b"resident_bytes=N/A"))
        snap = self.collect(self.script[:-1]+(bad,))[0].value
        self.assertIs(snap.coverage, Coverage.PARTIAL)
        for req in (self.ple, self.mem):
            result = self.select(snap, req)
            self.assertIs(result.status, ResultStatus.BLOCKED)
            self.assertIsNone(result.value)

    def test_synthetic_only_side_effect_spies(self):
        # Imports/fixture construction done first; spy actual execution, including
        # failed/cancelled reads and consumer refusal. No external process starts.
        targets = ("builtins.open", "io.open", "os.open", "os.remove", "os.unlink",
                   "os.rename", "os.replace", "os.mkdir", "os.system", "os.getenv",
                   "os.stat", "os.listdir", "os.scandir", "os.readlink", "os.rmdir", "os.kill",
                   "os.chmod", "os.putenv", "subprocess.Popen", "socket.socket",
                   "socket.create_connection", "time.monotonic", "time.monotonic_ns")
        denied = read(self.gpu, None, Coverage.UNAVAILABLE, QueryStatus.DENIED)
        before = request(SourceKind.PROC_IDENTITY, proc_scope(GPU, ProcPhase.BEFORE))
        after = request(SourceKind.PROC_IDENTITY, proc_scope(GPU, ProcPhase.AFTER))
        authority_request = request(SourceKind.PROC_IDENTITY, GPU+".authority")
        authority = AuthoritySnapshot(GPU, (), Coverage.COMPLETE, read(authority_request, b"").batch.stamp)
        ownership_script = (read(before, b""), read(self.gpu, b""), read(after, b""))
        with ExitStack() as stack:
            spies = [stack.enter_context(patch(target, side_effect=AssertionError("SIDE_EFFECT")))
                     for target in targets]
            good, reader = self.collect()
            self.assertIs(good.status, ResultStatus.OK)
            self.assertEqual(reader.consumed, len(self.script))
            self.assertIs(self.select(good.value, self.mem, self.fs).status, ResultStatus.OK)
            owned_scope, _ = self.collect(ownership_script)
            joined = classify_snapshot_ownership(owned_scope.value, GPU, authority, authority_request,
                                                self.context, POLICY)
            self.assertTrue(joined.value.observed_empty)
            unknown = classify_snapshot_ownership(owned_scope.value, GPU, None, authority_request,
                                                  self.context, POLICY)
            self.assertFalse(unknown.value.observed_empty)
            partial, _ = self.collect((self.script[0], denied))
            self.assertIs(self.select(partial.value, self.gpu).status, ResultStatus.BLOCKED)
            cancelled, reader = self.collect(cancel=Cancel(True))
            self.assertIs(cancelled.status, ResultStatus.UNKNOWN)
            self.assertEqual(reader.consumed, 0)
            for spy in spies:
                spy.assert_not_called()


if __name__ == "__main__":
    unittest.main()
