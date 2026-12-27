"""Fixed, in-memory P2.4 representative cases using actual RO product APIs.

No admission, CAS, reserve/release, engine or artifact mutation implementation.
The test fixture is data; case functions are a fixed allowlist, not selectors
provided by that data. All imports and fixture reads precede the effect spies.
"""
from contextlib import ExitStack
from dataclasses import replace
from datetime import datetime, timezone
from unittest.mock import patch
import builtins
import io
import os
import socket
import subprocess
import time

from core.contracts.engine import EstimateState, ResourceEstimate, SampleTime
from core.contracts.engine_ports import Deadline
from core.contracts.recipe import ResultStatus
from core.resources.collection import (CollectionRequest, collect_snapshot,
    select_current_sources, classify_snapshot_ownership)
from core.resources.fake_reader import ScriptedObservationReader, ScriptedRead
from core.resources.freshness import ClockContext, FreshnessPolicy
from core.resources.observation import Availability, Coverage, ObservationStamp, QueryStatus, SourceKind
from core.resources.observation_ports import ObservationRequest, RawObservationBatch
from core.resources.ownership import ProcPhase, proc_scope
from p1_acceptance_runner import Probe
from p1_acceptance import CaseKey

NS = 1_000_000_000
POLICY = FreshnessPolicy()
# Map observed low-level effects to existing P1 evidence categories. No assertion
# of host sandbox isolation: this in-process test observes covered entry points.
TARGETS = (
    (builtins, "open", "secret"), (io, "open", "secret"), (os, "open", "secret"),
    (os, "stat", "secret"), (os, "listdir", "secret"), (os, "scandir", "secret"),
    (os, "readlink", "secret"), (os, "getenv", "secret"),
    (os, "remove", "host_write"), (os, "unlink", "host_write"),
    (os, "rename", "host_write"), (os, "replace", "host_write"),
    (os, "mkdir", "host_write"), (os, "rmdir", "host_write"),
    (os, "chmod", "host_write"), (os, "putenv", "host_write"),
    (os, "kill", "subprocess"), (os, "system", "subprocess"),
    (subprocess, "Popen", "subprocess"), (socket, "socket", "network"),
    (socket, "create_connection", "network"), (time, "monotonic", "secret"),
    (time, "monotonic_ns", "secret"), (time, "sleep", "secret"),
)


class FakeGB10:
    def __init__(self, raw):
        if (type(raw) is not dict or set(raw) != {"schema_version", "scope", "fixture_id",
                "host", "boot", "clock_domain", "now_ns", "gpu", "raw", "expected"}
                or type(raw["schema_version"]) is not int or raw["schema_version"] != 1
                or raw["scope"] != "SOURCE_ONLY" or raw["fixture_id"] != "fake-gb10-ro-v1"
                or (raw["host"], raw["boot"], raw["clock_domain"]) != ("fake-host", "fake-boot", "fake-clock")
                or type(raw["now_ns"]) is not int or raw["now_ns"] != 10
                or raw["gpu"] != "GPU-12345678-1234-5678-9abc-123456789abc"
                or type(raw["expected"]) is not dict
                or any(type(v) not in (int, str) for v in raw["expected"].values())
                or type(raw["raw"]) is not dict or set(raw["raw"]) != {"mem","device","fs","ple","swap","gpu"}
                or not all(type(x) is str for x in raw["raw"].values())
                or raw["expected"] != {
                   "available_bytes":65536, "fs_available_bytes":102400, "free_inodes":0,
                   "device_total_bytes":134217728, "logical_bytes":8192, "allocated_bytes":4096,
                   "resident_bytes":1024, "swap_in_bytes":8192, "ats_mode":"ATS","pressure":"UNKNOWN"}):
            raise ValueError("FIXTURE_SCOPE_OR_EXPECTATION")
        self.raw = raw
        self.expect = raw["expected"]
        self.gpu = raw["gpu"]
        self.requests = {
            "mem": self.request(SourceKind.MEMINFO, "host"),
            "device": self.request(SourceKind.DEVICE, self.gpu),
            "fs": self.request(SourceKind.FILESYSTEM, "fs-root"),
            "ple": self.request(SourceKind.PLE_META, "ple-root"),
            "swap": self.request(SourceKind.SWAP_COUNTERS, "host"),
            "gpu": self.request(SourceKind.GPU_PROCESSES, self.gpu),
        }

    def at(self, ns=None, domain=None):
        return SampleTime(datetime(2026, 1, 1, tzinfo=timezone.utc),
                          self.raw["now_ns"] if ns is None else ns,
                          self.raw["clock_domain"] if domain is None else domain)

    def sample(self):
        return self.at()

    def context(self, ns=None, boot=None):
        return ClockContext(self.raw["host"], self.raw["boot"] if boot is None else boot, self.at(ns))

    def request(self, kind, scope):
        return ObservationRequest(kind, "synthetic", self.raw["host"], self.raw["boot"],
                                  "collection", scope)

    def read(self, req, raw, coverage=Coverage.COMPLETE, status=QueryStatus.OK):
        stamp = ObservationStamp(req.source, req.source_id, req.host_id, req.boot_id,
                                 req.collection_id, req.scope_id, "v1", self.at(), self.at())
        return ScriptedRead(req, RawObservationBatch(stamp, status, coverage, raw))

    def selected_read(self, key, raw=None):
        return self.read(self.requests[key],
                         self.raw["raw"][key].encode() if raw is None else raw)

    def collect(self, script, cancelled=False):
        class Cancel:
            def is_cancelled(self):
                return cancelled
        reader = ScriptedObservationReader(tuple(script), self)
        result = collect_snapshot(CollectionRequest("snap", tuple(x.request for x in script)),
                                  reader, self, POLICY, Deadline("fake-clock", 0, NS), Cancel())
        return result, reader.consumed

    def select(self, snapshot, *requests, context=None):
        return select_current_sources(snapshot, CollectionRequest("snap", requests),
                                      self.context() if context is None else context, POLICY)

    def typed(self, *keys):
        return self.collect(tuple(self.selected_read(k) for k in keys))


def ra01(p, f):
    result, consumed = f.typed("mem", "device", "fs")
    p.check(result.status is ResultStatus.OK and consumed == 3)
    selected = f.select(result.value, f.requests["mem"], f.requests["device"], f.requests["fs"])
    p.check(selected.status is ResultStatus.OK)
    mem, device, storage = (x.value for x in selected.value)
    estimate = ResourceEstimate("host", f.expect["available_bytes"], "bytes", "synthetic",
                                EstimateState.ESTIMATED, f.at(), "profile")
    p.check(mem.mem_available.value == f.expect["available_bytes"]
            and estimate.value == mem.mem_available.value)
    p.check(f.select(estimate, f.requests["mem"]).status is ResultStatus.INVALID)
    p.check(device.memory_total.value == f.expect["device_total_bytes"]
            and device.cuda_headroom.availability is Availability.UNKNOWN)
    p.check(storage.available_bytes.value == f.expect["fs_available_bytes"]
            and storage.free_inodes.value == 0)


def ra02(p, f):
    result, _ = f.typed("mem", "device")
    p.check(result.status is ResultStatus.OK)
    stale = f.select(result.value, f.requests["mem"], context=f.context(5 * NS + 11))
    p.check(stale.status is ResultStatus.STALE and stale.value is None)
    wrong = replace(f.requests["device"], scope_id="GPU-11111111-1111-1111-1111-111111111111")
    missing = f.select(result.value, wrong)
    p.check(missing.status is ResultStatus.BLOCKED and missing.value is None)
    boot = f.select(result.value, f.requests["mem"], context=f.context(boot="different-boot"))
    p.check(boot.status is not ResultStatus.OK and boot.value is None)
    raw = f.raw["raw"]["device"].replace(",ATS,", ",[N/A],").encode()
    partial, _ = f.collect((f.selected_read("device", raw),))
    blocked = f.select(partial.value, f.requests["device"])
    p.check(blocked.status is not ResultStatus.OK and blocked.value is None)
    wrong_artifact = f.raw["raw"]["ple"].replace("expected_manifest=", "missing_manifest=").encode()
    invalid, _ = f.collect((f.selected_read("ple", wrong_artifact),))
    bad = f.select(invalid.value, f.requests["ple"])
    p.check(bad.status is not ResultStatus.OK and bad.value is None)


def ra03(p, f):
    result, consumed = f.typed("mem", "swap", "gpu")
    p.check(result.status is ResultStatus.OK and consumed == 3)
    selected = f.select(result.value, f.requests["mem"], f.requests["swap"], f.requests["gpu"])
    p.check(selected.status is ResultStatus.OK)
    mem, swap, gpu = (x.value for x in selected.value)
    p.check(mem.pressure_hint.value == f.expect["pressure"])
    p.check(swap.swap_in_bytes.value == f.expect["swap_in_bytes"])
    # observed_empty is scoped compute observation, not managed release or READY.
    p.check(gpu.observed_empty and mem.mem_available.value == f.expect["available_bytes"])


def ra06(p, f):
    result, _ = f.typed("fs", "ple", "device")
    p.check(result.status is ResultStatus.OK)
    selected = f.select(result.value, f.requests["fs"], f.requests["ple"], f.requests["device"])
    p.check(selected.status is ResultStatus.OK)
    fs, ple, device = (x.value for x in selected.value)
    p.check((fs.fs_id, fs.mount_id, fs.root_scope) == ("fs-one", "mount-one", "fs-root")
            and fs.free_inodes.value == f.expect["free_inodes"])
    p.check((ple.logical_bytes.value, ple.allocated_bytes.value, ple.resident_bytes.value)
             == (f.expect["logical_bytes"], f.expect["allocated_bytes"], f.expect["resident_bytes"])
             and device.ats_mode.value == f.expect["ats_mode"])
    raw = f.raw["raw"]["ple"].replace("resident_bytes=1024", "resident_bytes=N/A").encode()
    partial, _ = f.collect((f.selected_read("fs"), f.selected_read("ple", raw)))
    blocked = f.select(partial.value, f.requests["fs"])
    p.check(blocked.status is ResultStatus.BLOCKED and blocked.value is None)


def ra07(p, f):
    before = f.request(SourceKind.PROC_IDENTITY, proc_scope(f.gpu, ProcPhase.BEFORE))
    after = f.request(SourceKind.PROC_IDENTITY, proc_scope(f.gpu, ProcPhase.AFTER))
    auth_request = f.request(SourceKind.PROC_IDENTITY, f.gpu + ".authority")
    script = (f.read(before, b""), f.selected_read("gpu"), f.read(after, b""))
    result, count = f.collect(script)
    p.check(result.status is ResultStatus.OK and count == 3)
    unknown = classify_snapshot_ownership(result.value, f.gpu, None, auth_request, f.context(), POLICY)
    p.check(unknown.status is ResultStatus.OK)
    p.check(unknown.value.coverage is Coverage.PARTIAL and not unknown.value.observed_empty)
    cancelled, count = f.collect(script, cancelled=True)
    p.check(cancelled.status is ResultStatus.UNKNOWN)
    p.check(count == 0 and cancelled.value is None)


REGISTRY = {
    CaseKey("RA-01", "estimate-not-admission", "fake-gb10-ro-v1"): ra01,
    CaseKey("RA-02", "scope-and-freshness", "fake-gb10-ro-v1"): ra02,
    CaseKey("RA-03", "pressure-unknown-not-admission", "fake-gb10-ro-v1"): ra03,
    CaseKey("RA-06", "separate-fs-ple-inputs", "fake-gb10-ro-v1"): ra06,
    CaseKey("RA-07", "missing-authority-and-cancel", "fake-gb10-ro-v1"): ra07,
}


def run_case(key, fixture):
    if key not in REGISTRY:
        raise ValueError("UNREGISTERED_CASE")
    box = FakeGB10(fixture)
    probe = Probe()
    try:
        with ExitStack() as stack:
            for module, name, category in TARGETS:
                stack.enter_context(patch.object(module, name,
                    side_effect=lambda *a, cat=category, **kw: probe.effect(cat)))
            REGISTRY[key](probe, box)
    except Exception:
        probe.failed = True
    return not probe.failed, probe.checks, probe.spies
