"""정확한 GPU workload identity join; synthetic read-only authority, mutation 없음."""
from __future__ import annotations

import re
from dataclasses import dataclass
from enum import StrEnum

from core.contracts.engine import ExpectedIdentity, Presence, is_id, is_uint, match_generation, require
from core.contracts.recipe import Result, ResultStatus, ValidationIssue
from .freshness import ClockContext, FreshnessPolicy, FreshnessState, evaluate_freshness
from .gpu_observation import GpuProcess, GpuProcessInventory, is_gpu_id
from .observation import Coverage, ObservationStamp, QueryStatus, SourceKind
from .observation_ports import ObservationRequest, RawObservationBatch

_MAX_ROWS = 1024


class ProcPhase(StrEnum):
    BEFORE = "before"
    AFTER = "after"


def proc_scope(device_id: str, phase: ProcPhase) -> str:
    require(is_gpu_id(device_id) and type(phase) is ProcPhase, "PROC_SCOPE")
    return device_id + "." + phase.value


@dataclass(frozen=True, slots=True)
class ProcessIdentity:
    """Full normalized OS identity. NONE is an explicit known native/no-service token."""
    pid: int
    start_ticks: int
    boot_id: str
    pid_namespace_id: str
    container_id: str
    service_id: str
    cgroup_id: str

    def __post_init__(self):
        require(is_uint(self.pid, 2**31-1) and self.pid > 0
                and is_uint(self.start_ticks) and self.start_ticks > 0
                and all(is_id(v) and v not in ("UNKNOWN", "NONE") for v in
                        (self.boot_id, self.pid_namespace_id, self.cgroup_id))
                and (self.container_id == "NONE" or
                     type(self.container_id) is str and re.fullmatch(r"[0-9a-f]{64}", self.container_id))
                and is_id(self.service_id) and self.service_id != "UNKNOWN", "PROC_IDENTITY")


@dataclass(frozen=True, slots=True)
class ProcessRow:
    identity: ProcessIdentity
    observed_generation: ExpectedIdentity | None

    def __post_init__(self):
        require(type(self.identity) is ProcessIdentity
                and (self.observed_generation is None or
                     type(self.observed_generation) is ExpectedIdentity
                     and self.observed_generation.generation_bound), "PROC_GENERATION")


@dataclass(frozen=True, slots=True)
class ProcIdentityInventory:
    device_id: str
    phase: ProcPhase
    rows: tuple[ProcessRow, ...]
    coverage: Coverage
    stamp: ObservationStamp

    def __post_init__(self):
        require(type(self.stamp) is ObservationStamp and self.stamp.source is SourceKind.PROC_IDENTITY
                and is_gpu_id(self.device_id) and type(self.phase) is ProcPhase
                and self.stamp.scope_id == proc_scope(self.device_id, self.phase)
                and type(self.rows) is tuple and len(self.rows) <= _MAX_ROWS
                and type(self.coverage) is Coverage and self.coverage is not Coverage.UNAVAILABLE,
                "PROC_INVENTORY")
        require(all(type(row) is ProcessRow and row.identity.boot_id == self.stamp.boot_id
                    for row in self.rows), "PROC_ROW_BOOT")
        require(len({row.identity.pid for row in self.rows}) == len(self.rows), "PROC_DUPLICATE")


def _error(status, code):
    return Result(status, issue=ValidationIssue(code, "$.resource.ownership", code))


def parse_proc_identity(batch: RawObservationBatch) -> Result[ProcIdentityInventory]:
    """Fixed synthetic CSV: UUID,pid,start_ticks,namespace,container,service,cgroup,
    recipe,engine,manifest,plan,workload,owner,generation (all seven '-' or exact P1 identity).
    """
    if type(batch) is not RawObservationBatch or batch.stamp.source is not SourceKind.PROC_IDENTITY:
        return _error(ResultStatus.INVALID, "PROC_SOURCE")
    if batch.query_status is not QueryStatus.OK:
        return _error({QueryStatus.NOT_SUPPORTED: ResultStatus.UNSUPPORTED,
                       QueryStatus.MALFORMED: ResultStatus.INVALID,
                       QueryStatus.FAILED: ResultStatus.FAILED}.get(
                           batch.query_status, ResultStatus.UNKNOWN), batch.query_status.value)
    stamp = batch.stamp
    device, sep, raw_phase = stamp.scope_id.rpartition(".")
    if not sep or not is_gpu_id(device) or raw_phase not in ("before", "after"):
        return _error(ResultStatus.INVALID, "PROC_SCOPE")
    phase = ProcPhase(raw_phase)
    try:
        text = batch.raw.decode("ascii").replace("\r\n", "\n")
    except UnicodeDecodeError:
        return _error(ResultStatus.INVALID, "PROC_ENCODING")
    if any(ord(ch) < 32 and ch != "\n" or ord(ch) == 127 for ch in text):
        return _error(ResultStatus.INVALID, "PROC_CONTROL")
    lines = text.removesuffix("\n").split("\n") if text not in ("", "\n") else []
    if len(lines) > _MAX_ROWS:
        return _error(ResultStatus.INVALID, "PROC_ROW_LIMIT")
    rows = []
    seen = set()
    for line in lines:
        fields = line.split(",")
        if len(fields) != 14 or fields[0] != device or any(len(v) > 128 for v in fields):
            return _error(ResultStatus.INVALID, "PROC_ROW_FORMAT")
        _, pid, ticks, namespace, container, service, cgroup, *generation = fields
        if not re.fullmatch(r"[0-9]{1,10}", pid) or not re.fullmatch(r"[0-9]{1,19}", ticks):
            return _error(ResultStatus.INVALID, "PROC_PID_TICKS")
        try:
            identity = ProcessIdentity(int(pid), int(ticks), stamp.boot_id, namespace,
                                       container, service, cgroup)
            observed = None if generation == ["-"] * 7 else ExpectedIdentity(*generation)
            row = ProcessRow(identity, observed)
        except (TypeError, ValueError):
            return _error(ResultStatus.INVALID, "PROC_ROW_IDENTITY")
        if identity.pid in seen:
            return _error(ResultStatus.INVALID, "PROC_DUPLICATE")
        seen.add(identity.pid)
        rows.append(row)
    return Result(ResultStatus.OK, ProcIdentityInventory(device, phase, tuple(rows),
                                                        batch.coverage, stamp))


class Ownership(StrEnum):
    OWNED_MATCHED = "OWNED_MATCHED"
    EXTERNAL = "EXTERNAL"
    UNKNOWN = "UNKNOWN"


class AuthorityDisposition(StrEnum):
    OWNED = "OWNED"
    EXTERNAL = "EXTERNAL"


@dataclass(frozen=True, slots=True)
class AuthorityEntry:
    identity: ProcessIdentity
    disposition: AuthorityDisposition
    expected: ExpectedIdentity | None

    def __post_init__(self):
        require(type(self.identity) is ProcessIdentity and type(self.disposition) is AuthorityDisposition,
                "AUTHORITY_ENTRY")
        require((self.disposition is AuthorityDisposition.OWNED and
                 type(self.expected) is ExpectedIdentity and self.expected.generation_bound)
                or (self.disposition is AuthorityDisposition.EXTERNAL and self.expected is None),
                "AUTHORITY_GENERATION")


@dataclass(frozen=True, slots=True)
class AuthoritySnapshot:
    """Injected read-only inventory, not an owner/lease minting API."""
    device_id: str
    entries: tuple[AuthorityEntry, ...]
    coverage: Coverage
    stamp: ObservationStamp

    def __post_init__(self):
        require(type(self.stamp) is ObservationStamp and self.stamp.source is SourceKind.PROC_IDENTITY
                and is_gpu_id(self.device_id) and self.stamp.scope_id == self.device_id + ".authority"
                and type(self.entries) is tuple and len(self.entries) <= _MAX_ROWS
                and type(self.coverage) is Coverage, "AUTHORITY_SCOPE")
        require(all(type(entry) is AuthorityEntry and entry.identity.boot_id == self.stamp.boot_id
                    for entry in self.entries), "AUTHORITY_BOOT")
        require(len({entry.identity.pid for entry in self.entries}) == len(self.entries),
                "AUTHORITY_DUPLICATE")
        require(self.coverage is not Coverage.UNAVAILABLE or not self.entries, "AUTHORITY_UNAVAILABLE")


@dataclass(frozen=True, slots=True)
class OwnershipEvidence:
    process: GpuProcess
    observed: ProcessIdentity | None
    generation: ExpectedIdentity | None
    ownership: Ownership
    presence: Presence
    reason: str

    @property
    def protected(self) -> bool:
        """Only whether this is unknown/external evidence; never permission to stop even when False."""
        return self.ownership is not Ownership.OWNED_MATCHED

    def __post_init__(self):
        require(type(self.process) is GpuProcess
                and (self.observed is None or type(self.observed) is ProcessIdentity)
                and (self.generation is None or type(self.generation) is ExpectedIdentity)
                and type(self.ownership) is Ownership and type(self.presence) is Presence
                and is_id(self.reason), "OWNERSHIP_EVIDENCE")
        require(self.ownership is not Ownership.OWNED_MATCHED or
                (self.observed is not None and self.generation is not None
                 and self.generation.generation_bound and self.presence is Presence.PRESENT),
                "OWNED_EVIDENCE")
        require(self.ownership is not Ownership.EXTERNAL or
                (self.observed is not None and self.generation is None
                 and self.presence is Presence.PRESENT), "EXTERNAL_EVIDENCE")


@dataclass(frozen=True, slots=True)
class WorkloadInventory:
    gpu: GpuProcessInventory
    workloads: tuple[OwnershipEvidence, ...]
    coverage: Coverage
    reason: str
    identity_stamps: tuple[ObservationStamp, ...] = ()

    def __post_init__(self):
        require(type(self.identity_stamps) is tuple and len(self.identity_stamps) <= 3
                and all(type(stamp) is ObservationStamp for stamp in self.identity_stamps),
                "WORKLOAD_STAMPS")
        require(type(self.gpu) is GpuProcessInventory and type(self.workloads) is tuple
                and all(type(w) is OwnershipEvidence for w in self.workloads)
                and tuple(w.process for w in self.workloads) == self.gpu.rows
                and type(self.coverage) is Coverage and is_id(self.reason), "WORKLOAD_INVENTORY")
        require(self.coverage is not Coverage.COMPLETE or
                (self.gpu.coverage is Coverage.COMPLETE and len(self.identity_stamps) == 3 and
                 all(w.ownership is not Ownership.UNKNOWN for w in self.workloads)),
                "WORKLOAD_PARTIAL")

    @property
    def observed_empty(self):
        return self.coverage is Coverage.COMPLETE and self.gpu.observed_empty


def classify_ownership(gpu: GpuProcessInventory, before: ProcIdentityInventory | None,
                       after: ProcIdentityInventory | None, authority: AuthoritySnapshot | None,
                       authority_request: ObservationRequest, context: ClockContext,
                       policy: FreshnessPolicy, *,
                       gpu_request: ObservationRequest, before_request: ObservationRequest,
                       after_request: ObservationRequest) -> Result[WorkloadInventory]:
    """Bracket GPU sample with process inventory and exact trusted authority mapping.

    Caller selects trusted source IDs through collection request and authority_request.
    Matching is diagnostic evidence only, not stop/release/cleanup authority.
    """
    if (type(gpu) is not GpuProcessInventory or type(authority_request) is not ObservationRequest
            or type(context) is not ClockContext or type(policy) is not FreshnessPolicy
            or any(type(request) is not ObservationRequest for request in
                   (gpu_request, before_request, after_request))):
        return _error(ResultStatus.INVALID, "OWNERSHIP_INPUT")

    identity_stamps = tuple(inv.stamp for inv, cls in ((before, ProcIdentityInventory),
                            (after, ProcIdentityInventory), (authority, AuthoritySnapshot))
                            if type(inv) is cls)

    def unknown(reason):
        return Result(ResultStatus.OK, WorkloadInventory(gpu, tuple(
            OwnershipEvidence(row, None, None, Ownership.UNKNOWN, Presence.UNKNOWN, reason)
            for row in gpu.rows), Coverage.PARTIAL, reason, identity_stamps))

    if (type(before) is not ProcIdentityInventory or type(after) is not ProcIdentityInventory
            or type(authority) is not AuthoritySnapshot):
        return unknown("IDENTITY_MISSING")
    if (before.phase is not ProcPhase.BEFORE or after.phase is not ProcPhase.AFTER
            or any(inv.device_id != gpu.device_id for inv in (before, after, authority))):
        return unknown("IDENTITY_SCOPE")
    stamp = gpu.stamp
    auth = authority.stamp
    for observed, request in ((stamp, gpu_request), (before.stamp, before_request),
                              (after.stamp, after_request), (auth, authority_request)):
        if ((observed.source, observed.source_id, observed.host_id, observed.boot_id,
             observed.collection_id, observed.scope_id) !=
                (request.source, request.source_id, request.host_id, request.boot_id,
                 request.collection_id, request.scope_id)):
            return unknown("IDENTITY_SOURCE")
    stamps = (before.stamp, stamp, after.stamp, auth)
    if any((s.host_id, s.boot_id, s.collection_id, s.started.clock_domain) !=
           (stamp.host_id, stamp.boot_id, stamp.collection_id, stamp.started.clock_domain) for s in stamps):
        return unknown("IDENTITY_COLLECTION")
    if (before.stamp.source_id != after.stamp.source_id
            or before.stamp.provider_version != after.stamp.provider_version):
        return unknown("IDENTITY_PROVIDER")
    if any(evaluate_freshness(s, context, policy).state is not FreshnessState.FRESH for s in stamps):
        return unknown("IDENTITY_NOT_FRESH")
    if (max(s.finished.monotonic_ns for s in stamps) - min(s.started.monotonic_ns for s in stamps)
            > policy.max_span_ns
            or before.stamp.finished.monotonic_ns > stamp.started.monotonic_ns
            or stamp.finished.monotonic_ns > after.stamp.started.monotonic_ns):
        return unknown("IDENTITY_BRACKET")
    if any(inv.coverage is not Coverage.COMPLETE for inv in (gpu, before, after, authority)):
        return unknown("IDENTITY_PARTIAL")
    earlier = {r.identity.pid: r for r in before.rows}
    later = {r.identity.pid: r for r in after.rows}
    expected = {r.identity.pid: r for r in authority.entries}
    rows = []
    for process in gpu.rows:
        a, b, entry = earlier.get(process.pid), later.get(process.pid), expected.get(process.pid)
        state, reason, identity, generation = Ownership.UNKNOWN, "IDENTITY_UNMATCHED", None, None
        if a is not None and b is not None and a == b and entry is not None and a.identity == entry.identity:
            identity, generation = a.identity, a.observed_generation
            if (entry.disposition is AuthorityDisposition.OWNED and
                    match_generation(entry.expected, generation).status is ResultStatus.OK):
                state, reason = Ownership.OWNED_MATCHED, "EXACT_GENERATION"
            elif entry.disposition is AuthorityDisposition.EXTERNAL and generation is None:
                state, reason = Ownership.EXTERNAL, "EXPLICIT_EXTERNAL"
            else:
                reason = "GENERATION_MISMATCH"
        elif a is not None and b is not None and a != b:
            reason = "PROCESS_CHANGED"
        rows.append(OwnershipEvidence(process, identity, generation, state,
                                      Presence.PRESENT if state is not Ownership.UNKNOWN else Presence.UNKNOWN,
                                      reason))
    complete = all(row.ownership is not Ownership.UNKNOWN for row in rows)
    return Result(ResultStatus.OK, WorkloadInventory(gpu, tuple(rows),
                  Coverage.COMPLETE if complete else Coverage.PARTIAL,
                  "EXACT_INVENTORY" if complete else "IDENTITY_UNMATCHED", identity_stamps))
