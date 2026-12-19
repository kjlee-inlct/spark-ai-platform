"""Bounded synthetic collection and immutable per-source evidence; no actual IO."""
from __future__ import annotations

from dataclasses import dataclass

from core.contracts.engine import SampleTime, is_id, require
from core.contracts.engine_ports import CancellationToken, Clock, Deadline
from core.contracts.recipe import Result, ResultStatus, ValidationIssue
from .freshness import ClockContext, FreshnessPolicy, FreshnessState, evaluate_freshness
from .gpu_observation import DeviceObservation, GpuProcessInventory
from .gpu_parsers import parse_device, parse_gpu_processes
from .host_observation import (CacheObservation, CgroupObservation, PleObservation,
                               StorageObservation, SwapCounters)
from .host_parsers import (parse_cache, parse_cgroup, parse_filesystem, parse_ple,
                          parse_swap_counters)
from .observation import Coverage, HostMemory, SourceKind
from .observation_ports import ObservationReader, ObservationRequest, RawObservationBatch
from .parsers import parse_meminfo
from .ownership import (AuthoritySnapshot, ProcIdentityInventory, ProcPhase, WorkloadInventory,
                        classify_ownership, parse_proc_identity, proc_scope)
from .gpu_observation import is_gpu_id

_MAX_REQUESTS = 32
# Immutable registry and explicit typed output boundary.
_PARSERS = (
    (SourceKind.MEMINFO, parse_meminfo, HostMemory),
    (SourceKind.SWAP_COUNTERS, parse_swap_counters, SwapCounters),
    (SourceKind.DEVICE, parse_device, DeviceObservation),
    (SourceKind.GPU_PROCESSES, parse_gpu_processes, GpuProcessInventory),
    (SourceKind.PROC_IDENTITY, parse_proc_identity, ProcIdentityInventory),
    (SourceKind.CGROUP, parse_cgroup, CgroupObservation),
    (SourceKind.FILESYSTEM, parse_filesystem, StorageObservation),
    (SourceKind.PLE_META, parse_ple, PleObservation),
    (SourceKind.CACHE_META, parse_cache, CacheObservation),
)
ObservationValue = (HostMemory | SwapCounters | DeviceObservation | GpuProcessInventory |
                    CgroupObservation | StorageObservation | PleObservation | CacheObservation |
                    ProcIdentityInventory)


def _parser(source):
    return next(((fn, cls) for kind, fn, cls in _PARSERS if kind is source), None)


def _error(status, code):
    return Result(status, issue=ValidationIssue(code, "$.resource.collection", code))


@dataclass(frozen=True, slots=True)
class CollectionRequest:
    snapshot_id: str
    requests: tuple[ObservationRequest, ...]

    def __post_init__(self):
        require(is_id(self.snapshot_id) and type(self.requests) is tuple
                and 0 < len(self.requests) <= _MAX_REQUESTS
                and all(type(r) is ObservationRequest for r in self.requests), "COLLECTION_REQUEST")
        first = self.requests[0]
        require(all((r.host_id, r.boot_id, r.collection_id) ==
                    (first.host_id, first.boot_id, first.collection_id) for r in self.requests),
                "COLLECTION_IDENTITY")
        require(len({(r.source, r.scope_id) for r in self.requests}) == len(self.requests),
                "COLLECTION_DUPLICATE")


@dataclass(frozen=True, slots=True)
class SourceObservation:
    request: ObservationRequest
    status: ResultStatus
    value: ObservationValue | None
    reason: str | None

    def __post_init__(self):
        require(type(self.request) is ObservationRequest and type(self.status) is ResultStatus,
                "SOURCE_OBSERVATION")
        if self.status is ResultStatus.OK:
            pair = _parser(self.request.source)
            require(pair is not None and type(self.value) is pair[1]
                    and self.reason is None, "SOURCE_VALUE")
            stamp = self.value.stamp
            require((stamp.source, stamp.source_id, stamp.host_id, stamp.boot_id,
                     stamp.collection_id, stamp.scope_id) ==
                    (self.request.source, self.request.source_id, self.request.host_id,
                     self.request.boot_id, self.request.collection_id, self.request.scope_id),
                    "SOURCE_BINDING")
        else:
            require(self.value is None and is_id(self.reason), "SOURCE_FAILURE")

    @property
    def coverage(self):
        return self.value.coverage if self.status is ResultStatus.OK else Coverage.UNAVAILABLE


@dataclass(frozen=True, slots=True)
class ResourceSnapshot:
    request: CollectionRequest
    started: SampleTime
    finished: SampleTime
    sources: tuple[SourceObservation, ...]
    coverage: Coverage
    reason: str | None

    @property
    def schema_version(self):
        return 1

    @property
    def snapshot_id(self):
        return self.request.snapshot_id

    @property
    def host_id(self):
        return self.request.requests[0].host_id

    @property
    def boot_id(self):
        return self.request.requests[0].boot_id

    @property
    def collection_id(self):
        return self.request.requests[0].collection_id

    def __post_init__(self):
        require(type(self.request) is CollectionRequest
                and type(self.started) is SampleTime and type(self.finished) is SampleTime
                and self.started.clock_domain == self.finished.clock_domain
                and self.started.monotonic_ns <= self.finished.monotonic_ns
                and type(self.sources) is tuple and all(type(s) is SourceObservation for s in self.sources)
                and tuple(s.request for s in self.sources) == self.request.requests
                and type(self.coverage) is Coverage and self.coverage is not Coverage.UNAVAILABLE,
                "SNAPSHOT_TYPE")
        require(any(s.status is ResultStatus.OK for s in self.sources), "SNAPSHOT_NO_DATA")
        require((self.reason is None and all(s.coverage is Coverage.COMPLETE for s in self.sources))
                if self.coverage is Coverage.COMPLETE else is_id(self.reason), "SNAPSHOT_COVERAGE")
        versions = {}
        for source in self.sources:
            if source.value is not None:
                stamp = source.value.stamp
                require(stamp.started.clock_domain == self.started.clock_domain
                        and self.started.monotonic_ns <= stamp.started.monotonic_ns
                        <= stamp.finished.monotonic_ns <= self.finished.monotonic_ns,
                        "SNAPSHOT_INTERVAL")
                previous = versions.setdefault(stamp.source_id, stamp.provider_version)
                require(self.coverage is not Coverage.COMPLETE or previous == stamp.provider_version,
                        "SNAPSHOT_PROVIDER_VERSION")


def _failure(request, status, reason):
    return SourceObservation(request, status, None, reason)


def collect_snapshot(request: CollectionRequest, reader: ObservationReader, clock: Clock,
                     policy: FreshnessPolicy, deadline: Deadline,
                     cancel: CancellationToken) -> Result[ResourceSnapshot]:
    """Real providers must enforce their own bound; caller checks time before/after every read."""
    if (type(request) is not CollectionRequest or type(policy) is not FreshnessPolicy
            or type(deadline) is not Deadline
            or deadline.end_ns - deadline.start_ns > policy.total_ns):
        return _error(ResultStatus.INVALID, "COLLECTION_INPUT")
    try:
        started = clock.sample()
        if cancel.is_cancelled() is not False or not deadline.active(started):
            return _error(ResultStatus.UNKNOWN, "COLLECTION_CONTROL")
    except Exception:
        return _error(ResultStatus.UNKNOWN, "COLLECTION_CONTROL")
    entries = []
    last = started
    blocked = None
    for item in request.requests:
        if blocked:
            entries.append(_failure(item, ResultStatus.UNKNOWN, blocked))
            continue
        try:
            before = clock.sample()
            if (type(before) is not SampleTime or before.clock_domain != started.clock_domain
                    or before.monotonic_ns < last.monotonic_ns):
                return _error(ResultStatus.UNKNOWN, "COLLECTION_CLOCK")
            last = before
            if cancel.is_cancelled() is not False or not deadline.active(before):
                blocked = "COLLECTION_CONTROL"
                entries.append(_failure(item, ResultStatus.UNKNOWN, blocked))
                continue
            read_deadline = Deadline(deadline.clock_domain, before.monotonic_ns,
                                    min(deadline.end_ns, before.monotonic_ns + policy.per_read_ns))
        except Exception:
            return _error(ResultStatus.UNKNOWN, "COLLECTION_CONTROL")
        try:
            result = reader.read(item, read_deadline, cancel)
        except Exception:
            result = _error(ResultStatus.UNKNOWN, "READ_EXCEPTION")
        try:
            after = clock.sample()
            if (type(after) is not SampleTime or after.clock_domain != started.clock_domain
                    or after.monotonic_ns < last.monotonic_ns):
                return _error(ResultStatus.UNKNOWN, "COLLECTION_CLOCK")
            last = after
            if cancel.is_cancelled() is not False or not deadline.active(after):
                blocked = "COLLECTION_CONTROL"
                entries.append(_failure(item, ResultStatus.UNKNOWN, blocked))
                continue
            if not read_deadline.active(after):
                entries.append(_failure(item, ResultStatus.UNKNOWN, "READ_TIMEOUT"))
                continue
        except Exception:
            return _error(ResultStatus.UNKNOWN, "COLLECTION_CONTROL")
        if type(result) is not Result or type(result.status) is not ResultStatus:
            entries.append(_failure(item, ResultStatus.INVALID, "READER_RESULT"))
            continue
        if result.status is not ResultStatus.OK:
            entries.append(_failure(item, result.status, "READ_FAILED"))
            continue
        batch = result.value
        if type(batch) is not RawObservationBatch or not batch.matches(item):
            entries.append(_failure(item, ResultStatus.INVALID, "SOURCE_MISMATCH"))
            continue
        stamp = batch.stamp
        if (stamp.started.clock_domain != started.clock_domain
                or stamp.started.monotonic_ns < before.monotonic_ns
                or stamp.finished.monotonic_ns > after.monotonic_ns):
            entries.append(_failure(item, ResultStatus.UNKNOWN, "READ_INTERVAL"))
            continue
        pair = _parser(item.source)
        if pair is None:
            entries.append(_failure(item, ResultStatus.UNSUPPORTED, "NO_PARSER"))
            continue
        try:
            parsed = pair[0](batch)
        except (TypeError, ValueError, OverflowError):
            entries.append(_failure(item, ResultStatus.INVALID, "PARSE_INVALID"))
            continue
        if parsed.status is not ResultStatus.OK:
            entries.append(_failure(item, parsed.status, "PARSE_FAILED"))
            continue
        if (type(parsed.value) is not pair[1]
                or (batch.coverage is Coverage.PARTIAL and parsed.value.coverage is Coverage.COMPLETE)):
            entries.append(_failure(item, ResultStatus.INVALID, "PARSE_COVERAGE"))
            continue
        entries.append(SourceObservation(item, ResultStatus.OK, parsed.value, None))
    # Final clock/cancel is checked even if the last read already returned.
    try:
        finished = clock.sample()
        if (type(finished) is not SampleTime or finished.clock_domain != started.clock_domain
                or finished.monotonic_ns < last.monotonic_ns):
            return _error(ResultStatus.UNKNOWN, "COLLECTION_CLOCK")
        if cancel.is_cancelled() is not False or not deadline.active(finished):
            blocked = "COLLECTION_CONTROL"
    except Exception:
        return _error(ResultStatus.UNKNOWN, "COLLECTION_CONTROL")
    if not any(s.status is ResultStatus.OK for s in entries):
        return _error(ResultStatus.UNKNOWN, "NO_OBSERVATIONS")
    reason = blocked
    if finished.monotonic_ns - started.monotonic_ns > policy.max_span_ns:
        reason = reason or "COLLECTION_SPAN"
    context = ClockContext(request.requests[0].host_id, request.requests[0].boot_id, finished)
    if any(s.value is not None and evaluate_freshness(s.value.stamp, context, policy).state
           is not FreshnessState.FRESH for s in entries):
        reason = reason or "SOURCE_NOT_FRESH"
    if any(s.coverage is not Coverage.COMPLETE for s in entries):
        reason = reason or "SOURCE_PARTIAL"
    versions = {}
    for source in entries:
        if source.value is not None:
            stamp = source.value.stamp
            prior = versions.setdefault(stamp.source_id, stamp.provider_version)
            if prior != stamp.provider_version:
                reason = reason or "MIXED_PROVIDER_VERSION"
    return Result(ResultStatus.OK, ResourceSnapshot(request, started, finished, tuple(entries),
                  Coverage.PARTIAL if reason else Coverage.COMPLETE, reason))


def current_complete(snapshot: ResourceSnapshot, context: ClockContext,
                     policy: FreshnessPolicy) -> Result[ResourceSnapshot]:
    """Fresh complete requested scope only; never resource admission or ownership permission."""
    if (type(snapshot) is not ResourceSnapshot or type(context) is not ClockContext
            or type(policy) is not FreshnessPolicy):
        return _error(ResultStatus.INVALID, "SNAPSHOT_INPUT")
    if (snapshot.host_id != context.host_id or snapshot.boot_id != context.boot_id
            or snapshot.finished.clock_domain != context.now.clock_domain
            or snapshot.finished.monotonic_ns > context.now.monotonic_ns):
        return _error(ResultStatus.UNKNOWN, "SNAPSHOT_CONTEXT")
    if (snapshot.coverage is not Coverage.COMPLETE
            or snapshot.finished.monotonic_ns - snapshot.started.monotonic_ns > policy.max_span_ns):
        return _error(ResultStatus.BLOCKED, "SNAPSHOT_INCOMPLETE")
    for source in snapshot.sources:
        verdict = evaluate_freshness(source.value.stamp, context, policy)
        if verdict.state is not FreshnessState.FRESH:
            return _error(ResultStatus.STALE if verdict.state is FreshnessState.STALE
                          else ResultStatus.UNKNOWN, verdict.reason)
    return Result(ResultStatus.OK, snapshot)


def select_current_sources(snapshot: ResourceSnapshot, required: CollectionRequest,
                           context: ClockContext, policy: FreshnessPolicy) -> Result[tuple[SourceObservation, ...]]:
    """Recheck consumer-supplied required scope, not merely the collected scope.

    The consumer independently binds the expected snapshot and requested sources.
    Return original evidence in required order; no field, platform, capacity,
    admission, release or ownership inference is made here.
    """
    if type(required) is not CollectionRequest or type(snapshot) is not ResourceSnapshot:
        return _error(ResultStatus.INVALID, "CONSUMER_INPUT")
    if required.snapshot_id != snapshot.snapshot_id:
        return _error(ResultStatus.BLOCKED, "CONSUMER_SNAPSHOT")
    current = current_complete(snapshot, context, policy)
    if current.status is not ResultStatus.OK:
        return Result(current.status, issue=current.issue)
    by_request = {source.request: source for source in snapshot.sources}
    if any(request not in by_request for request in required.requests):
        return _error(ResultStatus.BLOCKED, "CONSUMER_SCOPE_MISSING")
    return Result(ResultStatus.OK, tuple(by_request[request] for request in required.requests))


def classify_snapshot_ownership(snapshot: ResourceSnapshot, device_id: str,
                                authority: AuthoritySnapshot | None,
                                authority_request: ObservationRequest,
                                context: ClockContext, policy: FreshnessPolicy) -> Result[WorkloadInventory]:
    """Join only source-bound observations from the requested snapshot; no live authority."""
    if type(snapshot) is not ResourceSnapshot or not is_gpu_id(device_id):
        return _error(ResultStatus.INVALID, "OWNERSHIP_SNAPSHOT")
    current = current_complete(snapshot, context, policy)
    if current.status is not ResultStatus.OK:
        return Result(current.status, issue=current.issue)
    keyed = {(item.request.source, item.request.scope_id): item for item in snapshot.sources}
    gpu = keyed.get((SourceKind.GPU_PROCESSES, device_id))
    before = keyed.get((SourceKind.PROC_IDENTITY, proc_scope(device_id, ProcPhase.BEFORE)))
    after = keyed.get((SourceKind.PROC_IDENTITY, proc_scope(device_id, ProcPhase.AFTER)))
    if gpu is None or before is None or after is None:
        return _error(ResultStatus.UNKNOWN, "OWNERSHIP_SCOPE_MISSING")
    return classify_ownership(gpu.value, before.value, after.value, authority, authority_request,
                              context, policy, gpu_request=gpu.request,
                              before_request=before.request, after_request=after.request)
