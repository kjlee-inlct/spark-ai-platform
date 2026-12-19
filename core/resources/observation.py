"""P2.1 typed observation foundation. 수집 및 freshness/ownership 판정과 분리."""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from core.contracts.engine import EstimateState, SampleTime, is_id, is_uint, require


class Availability(StrEnum):
    KNOWN = "KNOWN"
    UNKNOWN = "UNKNOWN"
    UNSUPPORTED = "UNSUPPORTED"
    INVALID = "INVALID"
    STALE = "STALE"


class Coverage(StrEnum):
    COMPLETE = "COMPLETE"
    PARTIAL = "PARTIAL"
    UNAVAILABLE = "UNAVAILABLE"


class SourceKind(StrEnum):
    MEMINFO = "MEMINFO"
    SWAP_COUNTERS = "SWAP_COUNTERS"
    DEVICE = "DEVICE"
    GPU_PROCESSES = "GPU_PROCESSES"
    PROC_IDENTITY = "PROC_IDENTITY"
    CGROUP = "CGROUP"
    FILESYSTEM = "FILESYSTEM"
    PLE_META = "PLE_META"
    CACHE_META = "CACHE_META"


class QueryStatus(StrEnum):
    OK = "OK"
    NOT_SUPPORTED = "NOT_SUPPORTED"
    TIMEOUT = "TIMEOUT"
    DENIED = "DENIED"
    MALFORMED = "MALFORMED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"


@dataclass(frozen=True, slots=True)
class ObservationStamp:
    source: SourceKind
    source_id: str
    host_id: str
    boot_id: str
    collection_id: str
    scope_id: str
    provider_version: str
    started: SampleTime
    finished: SampleTime

    def __post_init__(self):
        require(type(self.source) is SourceKind and all(is_id(x) for x in (
            self.source_id, self.host_id, self.boot_id, self.collection_id,
            self.scope_id, self.provider_version
        )), "OBSERVATION_PROVENANCE")
        require(type(self.started) is SampleTime and type(self.finished) is SampleTime
                and self.started.clock_domain == self.finished.clock_domain
                and self.started.monotonic_ns <= self.finished.monotonic_ns,
                "OBSERVATION_INTERVAL")


@dataclass(frozen=True, slots=True)
class ByteValue:
    """현재 값은 strict signed-range byte count 또는 None. 추정과 측정을 분리."""
    value: int | None
    evidence_kind: EstimateState
    availability: Availability
    stamp: ObservationStamp
    reason: str | None = None

    @property
    def unit(self) -> str:
        return "bytes"

    def __post_init__(self):
        require(type(self.stamp) is ObservationStamp
                and type(self.evidence_kind) is EstimateState
                and type(self.availability) is Availability, "BYTE_PROVENANCE")
        if self.availability is Availability.KNOWN:
            require(is_uint(self.value) and self.evidence_kind is not EstimateState.UNAVAILABLE
                    and self.reason is None, "BYTE_KNOWN")
        else:
            require(self.value is None and self.evidence_kind is EstimateState.UNAVAILABLE
                    and is_id(self.reason), "BYTE_UNAVAILABLE")


class PressureHint(StrEnum):
    UNKNOWN = "UNKNOWN"  # meminfo reports capacity, not an observed pressure state.


MEMINFO_KEYS = ("MemTotal", "MemAvailable", "SwapTotal", "SwapFree", "Cached", "Dirty")


@dataclass(frozen=True, slots=True)
class HostMemory:
    mem_total: ByteValue
    mem_available: ByteValue
    swap_total: ByteValue
    swap_free: ByteValue
    cached: ByteValue
    dirty: ByteValue
    coverage: Coverage
    stamp: ObservationStamp

    @property
    def pressure_hint(self) -> PressureHint:
        """No direct pressure observation in the meminfo source; never infer idle."""
        return PressureHint.UNKNOWN

    def __post_init__(self):
        fields = (self.mem_total, self.mem_available, self.swap_total,
                  self.swap_free, self.cached, self.dirty)
        require(type(self.stamp) is ObservationStamp and self.stamp.source is SourceKind.MEMINFO
                and type(self.coverage) is Coverage
                and all(type(v) is ByteValue and v.stamp == self.stamp for v in fields),
                "MEMINFO_PROVENANCE")
        require(self.coverage is not Coverage.COMPLETE
                or all(v.availability is Availability.KNOWN for v in fields),
                "MEMINFO_COMPLETE")
        require(self.coverage is not Coverage.UNAVAILABLE
                or all(v.availability is not Availability.KNOWN for v in fields),
                "MEMINFO_UNAVAILABLE")
        for total, available in ((self.mem_total, self.mem_available),
                                 (self.swap_total, self.swap_free)):
            require(total.value is None or available.value is None
                    or available.value <= total.value, "MEMINFO_CONSISTENCY")
