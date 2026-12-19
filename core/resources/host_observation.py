"""Typed synthetic host/storage metadata. 실제 IO 및 자원 정책은 포함하지 않는다."""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from core.contracts.engine import EstimateState, is_digest, is_id, is_uint, require
from .observation import Availability, ByteValue, Coverage, ObservationStamp, SourceKind


@dataclass(frozen=True, slots=True)
class CountValue:
    value: int | None
    availability: Availability
    stamp: ObservationStamp
    reason: str | None = None

    @property
    def unit(self) -> str:
        return "count"

    @property
    def evidence_kind(self) -> EstimateState:
        return (EstimateState.MEASURED if self.availability is Availability.KNOWN
                else EstimateState.UNAVAILABLE)

    def __post_init__(self):
        require(type(self.stamp) is ObservationStamp and type(self.availability) is Availability,
                "COUNT_PROVENANCE")
        if self.availability is Availability.KNOWN:
            require(is_uint(self.value) and self.reason is None, "COUNT_KNOWN")
        else:
            require(self.value is None and is_id(self.reason), "COUNT_UNKNOWN")


def _validate_fields(stamp, source, coverage, byte_fields=(), count_fields=()):
    require(type(stamp) is ObservationStamp and stamp.source is source
            and type(coverage) is Coverage and coverage is not Coverage.UNAVAILABLE,
            "HOST_SOURCE")
    require(all(type(value) is ByteValue and value.stamp == stamp for value in byte_fields)
            and all(type(value) is CountValue and value.stamp == stamp for value in count_fields),
            "HOST_FIELDS")
    require(coverage is not Coverage.COMPLETE
            or all(v.availability is Availability.KNOWN for v in (*byte_fields, *count_fields)),
            "HOST_INCOMPLETE")


@dataclass(frozen=True, slots=True)
class SwapCounters:
    """Kernel 누적 pages와 explicit page size. 변화량/boot reset 판정은 후속 단계."""
    page_size: ByteValue
    swap_in_pages: CountValue
    swap_out_pages: CountValue
    swap_in_bytes: ByteValue
    swap_out_bytes: ByteValue
    coverage: Coverage
    stamp: ObservationStamp

    def __post_init__(self):
        _validate_fields(self.stamp, SourceKind.SWAP_COUNTERS, self.coverage,
                         (self.page_size, self.swap_in_bytes, self.swap_out_bytes),
                         (self.swap_in_pages, self.swap_out_pages))
        require(self.page_size.value is None or self.page_size.value > 0, "PAGE_SIZE")
        for pages, total in ((self.swap_in_pages, self.swap_in_bytes),
                             (self.swap_out_pages, self.swap_out_bytes)):
            require(total.value is None or (self.page_size.value is not None
                    and pages.value is not None
                    and self.page_size.value * pages.value == total.value), "SWAP_PRODUCT")


class LimitKind(StrEnum):
    NUMERIC = "NUMERIC"
    UNLIMITED = "UNLIMITED"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class MemoryLimit:
    kind: LimitKind
    value: ByteValue

    def __post_init__(self):
        require(type(self.kind) is LimitKind and type(self.value) is ByteValue,
                "MEMORY_LIMIT")
        require((self.kind is LimitKind.NUMERIC) == (self.value.availability is Availability.KNOWN),
                "MEMORY_LIMIT_VALUE")
        if self.kind is LimitKind.UNLIMITED:
            require(self.value.availability is Availability.UNSUPPORTED
                    and self.value.reason == "UNLIMITED", "MEMORY_LIMIT_UNLIMITED")


@dataclass(frozen=True, slots=True)
class CgroupObservation:
    cgroup_id: str
    memory_current: ByteValue
    memory_max: MemoryLimit
    io_read_bytes: ByteValue
    io_write_bytes: ByteValue
    coverage: Coverage
    stamp: ObservationStamp

    def __post_init__(self):
        _validate_fields(self.stamp, SourceKind.CGROUP, self.coverage,
                         (self.memory_current, self.io_read_bytes, self.io_write_bytes))
        require(is_id(self.cgroup_id) and self.cgroup_id == self.stamp.scope_id
                and type(self.memory_max) is MemoryLimit
                and self.memory_max.value.stamp == self.stamp, "CGROUP_SCOPE")
        require(self.coverage is not Coverage.COMPLETE
                or self.memory_max.kind is not LimitKind.UNKNOWN, "CGROUP_LIMIT_UNKNOWN")


@dataclass(frozen=True, slots=True)
class StorageObservation:
    fs_id: str
    mount_id: str
    root_scope: str
    total_bytes: ByteValue
    available_bytes: ByteValue
    free_inodes: CountValue
    coverage: Coverage
    stamp: ObservationStamp

    def __post_init__(self):
        _validate_fields(self.stamp, SourceKind.FILESYSTEM, self.coverage,
                         (self.total_bytes, self.available_bytes), (self.free_inodes,))
        require(all(is_id(v) for v in (self.fs_id, self.mount_id, self.root_scope))
                and self.root_scope == self.stamp.scope_id, "FILESYSTEM_SCOPE")
        require(self.total_bytes.value is None or self.available_bytes.value is None
                or self.available_bytes.value <= self.total_bytes.value, "FILESYSTEM_ORDER")


@dataclass(frozen=True, slots=True)
class PleObservation:
    declared_path_ref: str
    file_id: str
    expected_manifest: str | None
    logical_bytes: ByteValue
    allocated_bytes: ByteValue
    resident_bytes: ByteValue
    coverage: Coverage
    stamp: ObservationStamp

    def __post_init__(self):
        _validate_fields(self.stamp, SourceKind.PLE_META, self.coverage,
                         (self.logical_bytes, self.allocated_bytes, self.resident_bytes))
        require(is_id(self.declared_path_ref) and self.declared_path_ref == self.stamp.scope_id
                and is_id(self.file_id)
                and (self.expected_manifest is None or is_digest(self.expected_manifest)),
                "PLE_SCOPE")
        require(self.coverage is not Coverage.COMPLETE or self.expected_manifest is not None,
                "PLE_MANIFEST_UNKNOWN")


class CacheState(StrEnum):
    DECLARED = "DECLARED"
    RESOLVED = "RESOLVED"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class CacheObservation:
    """선언 및 resolved descriptor만 보존. 무결성/사용 중 여부/삭제 가능성 증명 아님."""
    artifact_ref: str
    state: CacheState
    reported_digest: str | None
    coverage: Coverage
    stamp: ObservationStamp

    def __post_init__(self):
        _validate_fields(self.stamp, SourceKind.CACHE_META, self.coverage)
        require(is_id(self.artifact_ref) and self.artifact_ref == self.stamp.scope_id
                and type(self.state) is CacheState, "CACHE_SCOPE")
        require(self.reported_digest is None or is_digest(self.reported_digest), "CACHE_DIGEST")
        require((self.state is CacheState.RESOLVED) == (self.reported_digest is not None),
                "CACHE_RESOLUTION")
        require(self.coverage is not Coverage.COMPLETE or self.state is CacheState.RESOLVED,
                "CACHE_UNRESOLVED")
