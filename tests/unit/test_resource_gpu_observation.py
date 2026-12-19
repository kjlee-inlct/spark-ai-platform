"""RO-02/06/07 synthetic fixtures; no live tool subprocess."""
from datetime import datetime, timezone
from pathlib import Path
import unittest

from core.contracts.engine import SampleTime
from core.contracts.engine_ports import Deadline
from core.contracts.recipe import ResultStatus
from core.resources.fake_reader import ScriptedObservationReader, ScriptedRead
from core.resources.gpu_observation import AtsMode, Platform
from core.resources.gpu_parsers import parse_device, parse_gpu_processes
from core.resources.observation import Availability, Coverage, ObservationStamp, QueryStatus, SourceKind
from core.resources.observation_ports import ObservationRequest, RawObservationBatch

GPU = "GPU-12345678-1234-5678-9abc-123456789abc"
OTHER = "GPU-aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa"
FIXTURES = Path(__file__).resolve().parents[1] / "fixtures/p2/observations"


def sample(ns, domain="fake-clock"):
    return SampleTime(datetime(2026, 1, 1, tzinfo=timezone.utc), ns, domain)


def batch(source, raw, coverage=Coverage.COMPLETE, status=QueryStatus.OK, scope=GPU):
    stamp = ObservationStamp(source, "smi-fixture", "host", "boot", "collection",
                             scope, "v1", sample(10), sample(20))
    return RawObservationBatch(stamp, status, coverage, raw)


def device(*fields, coverage=Coverage.COMPLETE):
    return parse_device(batch(SourceKind.DEVICE, (GPU + "," + ",".join(fields)).encode(), coverage))


class GpuObservationTest(unittest.TestCase):
    def test_device_fixture_units_and_no_platform_claim(self):
        value = parse_device(batch(SourceKind.DEVICE, (FIXTURES / "device.csv").read_bytes())).value
        self.assertEqual(value.memory_total.value, 128 * 2**20)
        self.assertEqual(value.memory_used.value, 32 * 2**20)
        self.assertEqual(value.raw_utilization.value, 1225)
        self.assertEqual(value.power.value, 17125)
        self.assertEqual(value.temperature.value, 45500)
        self.assertEqual(value.clock.value, 1000)
        self.assertIs(value.ats_mode, AtsMode.ATS)
        self.assertIs(value.platform, Platform.UNKNOWN)
        self.assertIsNone(value.cuda_headroom.value)
        self.assertIs(value.coverage, Coverage.COMPLETE)

    def test_na_unknown_zero_and_ats(self):
        result = device("N/A", "None", "[N/A]", "N/A", "0", "", "0", "0")
        self.assertIs(result.status, ResultStatus.OK)
        value = result.value
        self.assertIs(value.ats_mode, AtsMode.NONE)
        self.assertIs(value.driver_availability, Availability.UNSUPPORTED)
        self.assertIs(value.memory_total.availability, Availability.UNSUPPORTED)
        self.assertEqual(value.raw_utilization.value, 0)
        self.assertIs(value.power.availability, Availability.UNKNOWN)
        self.assertIs(value.coverage, Coverage.PARTIAL)
        for token, mode in (("HMM", AtsMode.HMM), ("N/A", AtsMode.UNKNOWN), ("garbage", AtsMode.UNKNOWN)):
            self.assertIs(device("580.1", token, "1", "0", "0", "0", "0", "0").value.ats_mode, mode)

    def test_unit_range_and_consistency(self):
        value = device("580.1", "ATS", "1", "2", "100.01", "NaN", "-1.125", "1.2").value
        self.assertIs(value.memory_total.availability, Availability.INVALID)
        self.assertIs(value.memory_used.availability, Availability.INVALID)
        for field in (value.raw_utilization, value.power, value.clock):
            self.assertIs(field.availability, Availability.INVALID)
        self.assertEqual(value.temperature.value, -1125)
        for token in ("-1", "1 MiB", "8796093022208", "1e3"):
            self.assertIs(device("580.1", "ATS", token, "0", "0", "0", "0", "0").value.memory_total.availability,
                          Availability.INVALID)

    def test_partial_device_never_promoted_and_duplicate_invalid(self):
        raw = (FIXTURES / "device.csv").read_bytes()
        self.assertIs(parse_device(batch(SourceKind.DEVICE, raw, Coverage.PARTIAL)).value.coverage,
                      Coverage.PARTIAL)
        self.assertIs(parse_device(batch(SourceKind.DEVICE, raw + raw)).status, ResultStatus.INVALID)
        self.assertIs(parse_device(batch(SourceKind.DEVICE, b"")).status, ResultStatus.UNKNOWN)
        self.assertIs(parse_device(batch(SourceKind.DEVICE, raw, scope=OTHER)).status, ResultStatus.INVALID)

    def test_process_empty_vs_partial_and_failure(self):
        for raw in (b"", b"\n"):
            self.assertTrue(parse_gpu_processes(batch(SourceKind.GPU_PROCESSES, raw)).value.observed_empty)
            self.assertFalse(parse_gpu_processes(batch(SourceKind.GPU_PROCESSES, raw,
                                                      Coverage.PARTIAL)).value.observed_empty)
        for status in (QueryStatus.TIMEOUT, QueryStatus.DENIED, QueryStatus.FAILED,
                       QueryStatus.NOT_SUPPORTED, QueryStatus.CANCELLED, QueryStatus.MALFORMED):
            result = parse_gpu_processes(batch(SourceKind.GPU_PROCESSES, None, Coverage.UNAVAILABLE, status))
            self.assertIsNot(result.status, ResultStatus.OK)
            self.assertIsNone(result.value)

    def test_process_fixture_and_na(self):
        value = parse_gpu_processes(batch(SourceKind.GPU_PROCESSES,
                                          (FIXTURES / "gpu-processes.csv").read_bytes())).value
        self.assertEqual(tuple(r.pid for r in value.rows), (123, 456))
        self.assertEqual(tuple(r.reported_memory.value for r in value.rows), (16 * 2**20, 0))
        self.assertIs(value.coverage, Coverage.COMPLETE)
        value = parse_gpu_processes(batch(SourceKind.GPU_PROCESSES, f"{GPU},1,N/A".encode())).value
        self.assertFalse(value.observed_empty)
        self.assertIs(value.coverage, Coverage.PARTIAL)
        self.assertIsNone(value.rows[0].reported_memory.value)

    def test_process_reject_duplicate_pid_wrong_scope_and_malformed(self):
        for raw in (f"{GPU},0,0", f"{GPU},2147483648,0", f"{GPU},-1,0",
                    f"{GPU},1,0\n{GPU},01,1", f"{OTHER},1,0", f"{GPU},1",
                    f"{GPU},1,0\n\n", f"{GPU},1,0\t", f'{GPU},"1",0'):
            with self.subTest(raw=raw):
                result = parse_gpu_processes(batch(SourceKind.GPU_PROCESSES, raw.encode()))
                self.assertIs(result.status, ResultStatus.INVALID)
                self.assertIsNone(result.value)

    def test_source_and_encoding(self):
        self.assertIs(parse_device(batch(SourceKind.GPU_PROCESSES, b"")).status, ResultStatus.INVALID)
        self.assertIs(parse_gpu_processes(batch(SourceKind.GPU_PROCESSES, b"\xff")).status, ResultStatus.INVALID)


class FakeClock:
    now = 20

    def sample(self):
        return sample(self.now)


class Cancel:
    cancelled = False

    def is_cancelled(self):
        return self.cancelled


class ScriptedReaderTest(unittest.TestCase):
    def setUp(self):
        self.batch = batch(SourceKind.GPU_PROCESSES, b"")
        stamp = self.batch.stamp
        self.request = ObservationRequest(stamp.source, stamp.source_id, stamp.host_id, stamp.boot_id,
                                          stamp.collection_id, stamp.scope_id)
        self.clock = FakeClock()
        self.cancel = Cancel()
        self.deadline = Deadline("fake-clock", 10, 30)

    def test_sequence_and_exhaustion(self):
        reader = ScriptedObservationReader((ScriptedRead(self.request, self.batch),), self.clock)
        self.assertEqual(reader.read(self.request, self.deadline, self.cancel).value, self.batch)
        self.assertEqual(reader.consumed, 1)
        self.assertIs(reader.read(self.request, self.deadline, self.cancel).status, ResultStatus.UNKNOWN)

    def test_cancel_deadline_scope_no_consume(self):
        reader = ScriptedObservationReader((ScriptedRead(self.request, self.batch),), self.clock)
        self.cancel.cancelled = True
        self.assertIs(reader.read(self.request, self.deadline, self.cancel).status, ResultStatus.UNKNOWN)
        self.cancel.cancelled = False
        self.clock.now = 30
        self.assertIs(reader.read(self.request, self.deadline, self.cancel).status, ResultStatus.UNKNOWN)
        self.clock.now = 20
        other = ObservationRequest(self.request.source, self.request.source_id, self.request.host_id,
                                   "other-boot", self.request.collection_id, self.request.scope_id)
        self.assertIs(reader.read(other, self.deadline, self.cancel).status, ResultStatus.INVALID)
        self.assertEqual(reader.consumed, 0)
        with self.assertRaises(ValueError):
            ScriptedRead(other, self.batch)

    def test_future_interval_domain_and_failed_fixture(self):
        reader = ScriptedObservationReader((ScriptedRead(self.request, self.batch),), self.clock)
        self.clock.now = 19
        self.assertIs(reader.read(self.request, self.deadline, self.cancel).status, ResultStatus.UNKNOWN)
        self.clock.now = 20
        self.assertIs(reader.read(self.request, Deadline("other-clock", 10, 30), self.cancel).status,
                      ResultStatus.UNKNOWN)
        self.assertEqual(reader.consumed, 0)
        failed = batch(SourceKind.GPU_PROCESSES, None, Coverage.UNAVAILABLE, QueryStatus.TIMEOUT)
        reader = ScriptedObservationReader((ScriptedRead(self.request, failed),), self.clock)
        result = reader.read(self.request, self.deadline, self.cancel)
        self.assertIs(result.status, ResultStatus.UNKNOWN)
        self.assertIsNone(result.value)
        self.assertEqual(reader.consumed, 1)
