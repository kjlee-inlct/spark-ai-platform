"""GPU 관측 자료형. 실제 드라이버 접근 및 소유권 발급 없음."""
from __future__ import annotations

import re
from dataclasses import dataclass
from enum import StrEnum

from core.contracts.engine import EstimateState, is_uint, require
from core.contracts.recipe import INT_MAX, INT_MIN
from .observation import Availability, ByteValue, Coverage, ObservationStamp, SourceKind


def is_gpu_id(value: object) -> bool:
    return type(value) is str and re.fullmatch(
        r"GPU-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", value
    ) is not None


class Unit(StrEnum):
    BASIS_POINTS = "basis_points"
    MILLI_WATTS = "mW"
    MILLI_CELSIUS = "mC"
    MEGAHERTZ = "MHz"


@dataclass(frozen=True, slots=True)
class ScalarValue:
    value: int | None
    unit: Unit
    availability: Availability
    stamp: ObservationStamp

    @property
    def evidence_kind(self) -> EstimateState:
        return (EstimateState.MEASURED if self.availability is Availability.KNOWN
                else EstimateState.UNAVAILABLE)

    @property
    def reason(self) -> str | None:
        return None if self.availability is Availability.KNOWN else self.availability.value

    def __post_init__(self):
        require(type(self.unit) is Unit and type(self.stamp) is ObservationStamp
                and type(self.availability) is Availability, "SCALAR_PROVENANCE")
        if self.availability is Availability.KNOWN:
            lower = INT_MIN if self.unit is Unit.MILLI_CELSIUS else 0
            upper = 10000 if self.unit is Unit.BASIS_POINTS else INT_MAX
            require(type(self.value) is int and lower <= self.value <= upper, "SCALAR_RANGE")
        else:
            require(self.value is None, "SCALAR_UNAVAILABLE")


class Platform(StrEnum):
    UNKNOWN = "UNKNOWN"  # SMI fields alone do not prove GB10/OTHER platform.


class AtsMode(StrEnum):
    ATS = "ATS"
    HMM = "HMM"
    NONE = "NONE"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class DeviceObservation:
    device_id: str
    driver_version: str | None
    driver_availability: Availability
    ats_mode: AtsMode
    ats_availability: Availability
    memory_total: ByteValue
    memory_used: ByteValue
    raw_utilization: ScalarValue
    power: ScalarValue
    temperature: ScalarValue
    clock: ScalarValue
    coverage: Coverage
    stamp: ObservationStamp

    @property
    def platform(self) -> Platform:
        return Platform.UNKNOWN

    @property
    def cuda_headroom(self) -> ByteValue:
        return ByteValue(None, EstimateState.UNAVAILABLE, Availability.UNKNOWN,
                         self.stamp, "NOT_OBSERVED")

    def __post_init__(self):
        require(type(self.stamp) is ObservationStamp and self.stamp.source is SourceKind.DEVICE
                and is_gpu_id(self.device_id) and self.device_id == self.stamp.scope_id
                and type(self.coverage) is Coverage and self.coverage is not Coverage.UNAVAILABLE,
                "DEVICE_SCOPE")
        require(type(self.driver_availability) is Availability
                and type(self.ats_availability) is Availability
                and type(self.ats_mode) is AtsMode, "DEVICE_STATUS")
        if self.driver_availability is Availability.KNOWN:
            require(type(self.driver_version) is str
                    and re.fullmatch(r"[0-9]{1,8}(?:\.[0-9]{1,8}){1,3}",
                                     self.driver_version) is not None, "DRIVER_VERSION")
        else:
            require(self.driver_version is None, "DRIVER_UNAVAILABLE")
        require((self.ats_availability is Availability.KNOWN) ==
                (self.ats_mode is not AtsMode.UNKNOWN), "ATS_EVIDENCE")
        require(all(type(v) is ByteValue and v.stamp == self.stamp
                    for v in (self.memory_total, self.memory_used)), "DEVICE_BYTES")
        scalars = ((self.raw_utilization, Unit.BASIS_POINTS), (self.power, Unit.MILLI_WATTS),
                   (self.temperature, Unit.MILLI_CELSIUS), (self.clock, Unit.MEGAHERTZ))
        require(all(type(v) is ScalarValue and v.stamp == self.stamp and v.unit is unit
                    for v, unit in scalars), "DEVICE_SCALARS")
        require(self.memory_total.value is None or self.memory_used.value is None
                or self.memory_used.value <= self.memory_total.value, "DEVICE_MEMORY_ORDER")
        states = (self.driver_availability, self.ats_availability,
                  self.memory_total.availability, self.memory_used.availability,
                  *(v.availability for v, _ in scalars))
        require(self.coverage is not Coverage.COMPLETE
                or all(s is Availability.KNOWN for s in states), "DEVICE_INCOMPLETE")


@dataclass(frozen=True, slots=True)
class GpuProcess:
    """PID는 보고된 identity fragment일 뿐, process 소유권 증거가 아니다."""
    device_id: str
    pid: int
    reported_memory: ByteValue

    def __post_init__(self):
        require(is_gpu_id(self.device_id) and is_uint(self.pid, 2**31 - 1) and self.pid > 0
                and type(self.reported_memory) is ByteValue
                and self.reported_memory.stamp.source is SourceKind.GPU_PROCESSES
                and self.reported_memory.stamp.scope_id == self.device_id, "GPU_PROCESS")


@dataclass(frozen=True, slots=True)
class GpuProcessInventory:
    device_id: str
    rows: tuple[GpuProcess, ...]
    coverage: Coverage
    stamp: ObservationStamp

    def __post_init__(self):
        require(type(self.stamp) is ObservationStamp and self.stamp.source is SourceKind.GPU_PROCESSES
                and is_gpu_id(self.device_id) and self.device_id == self.stamp.scope_id
                and type(self.rows) is tuple and type(self.coverage) is Coverage
                and self.coverage is not Coverage.UNAVAILABLE, "GPU_INVENTORY")
        require(all(type(r) is GpuProcess and r.device_id == self.device_id
                    and r.reported_memory.stamp == self.stamp for r in self.rows), "GPU_ROW_SCOPE")
        require(len({r.pid for r in self.rows}) == len(self.rows), "GPU_DUPLICATE_PID")
        require(self.coverage is not Coverage.COMPLETE
                or all(r.reported_memory.availability is Availability.KNOWN for r in self.rows),
                "GPU_INCOMPLETE")

    @property
    def observed_empty(self) -> bool:
        """해당 scope의 완전한 compute-process 목록만 비었다고 표시. GPU idle 아님."""
        return self.coverage is Coverage.COMPLETE and not self.rows
