"""고정 synthetic SMI nounits CSV schema; 실제 SMI 호출/포트 없음."""
from __future__ import annotations

import re

from core.contracts.engine import EstimateState
from core.contracts.recipe import INT_MAX, INT_MIN, Result, ResultStatus, ValidationIssue
from .gpu_observation import (AtsMode, DeviceObservation, GpuProcess, GpuProcessInventory,
                              ScalarValue, Unit, is_gpu_id)
from .observation import Availability, ByteValue, Coverage, QueryStatus, SourceKind
from .observation_ports import RawObservationBatch

_NA = ("N/A", "[N/A]", "[Not Supported]", "Not Supported")
_MAX_ROWS = 1024


def _error(status: ResultStatus, code: str) -> Result:
    return Result(status, issue=ValidationIssue(code, "$.resource.gpu", code))


def _rows(batch: RawObservationBatch, source: SourceKind, columns: int) -> Result:
    if type(batch) is not RawObservationBatch or batch.stamp.source is not source:
        return _error(ResultStatus.INVALID, "GPU_SOURCE")
    if batch.query_status is not QueryStatus.OK:
        return _error({QueryStatus.NOT_SUPPORTED: ResultStatus.UNSUPPORTED,
                       QueryStatus.MALFORMED: ResultStatus.INVALID,
                       QueryStatus.FAILED: ResultStatus.FAILED}.get(
                           batch.query_status, ResultStatus.UNKNOWN), batch.query_status.value)
    if not is_gpu_id(batch.stamp.scope_id):
        return _error(ResultStatus.INVALID, "GPU_SCOPE")
    try:
        text = batch.raw.decode("ascii").replace("\r\n", "\n")
    except UnicodeDecodeError:
        return _error(ResultStatus.INVALID, "GPU_ENCODING")
    if any(ord(ch) < 32 and ch != "\n" or ord(ch) == 127 for ch in text):
        return _error(ResultStatus.INVALID, "GPU_CONTROL")
    # Empty bytes (or one newline) from a complete query means complete empty only for processes.
    lines = text.removesuffix("\n").split("\n") if text not in ("", "\n") else []
    if len(lines) > _MAX_ROWS:
        return _error(ResultStatus.INVALID, "GPU_ROW_LIMIT")
    rows = tuple(tuple(field.strip(" ") for field in line.split(",")) for line in lines)
    if any(len(row) != columns or any('"' in field for field in row) for row in rows):
        return _error(ResultStatus.INVALID, "GPU_ROW_FORMAT")
    if any(row[0] != batch.stamp.scope_id for row in rows):
        return _error(ResultStatus.INVALID, "GPU_SCOPE_MISMATCH")
    return Result(ResultStatus.OK, rows)


def _availability(raw: str) -> Availability:
    if raw in _NA:
        return Availability.UNSUPPORTED
    if raw == "":
        return Availability.UNKNOWN
    return Availability.INVALID


def _bytes(raw: str, stamp) -> ByteValue:
    if re.fullmatch(r"[0-9]{1,19}", raw):
        number = int(raw)
        if number <= INT_MAX // (2**20):
            return ByteValue(number * 2**20, EstimateState.MEASURED, Availability.KNOWN, stamp)
    state = _availability(raw)
    return ByteValue(None, EstimateState.UNAVAILABLE, state, stamp, "SMI_" + state.value)


def _scalar(raw: str, unit: Unit, digits: int, stamp) -> ScalarValue:
    # Exact fixed point: no binary float, no exponent, no rounding or unit guessing.
    pattern = r"(-?)([0-9]{1,19})" + (rf"(?:\.([0-9]{{1,{digits}}}))?" if digits else "")
    matched = re.fullmatch(pattern, raw)
    if matched:
        sign, whole = matched.group(1, 2)
        fraction = (matched.group(3) or "") if digits else ""
        number = int(whole) * 10**digits + (int(fraction.ljust(digits, "0")) if fraction else 0)
        number = -number if sign else number
        lower = INT_MIN if unit is Unit.MILLI_CELSIUS else 0
        upper = 10000 if unit is Unit.BASIS_POINTS else INT_MAX
        if lower <= number <= upper and (not sign or unit is Unit.MILLI_CELSIUS):
            return ScalarValue(number, unit, Availability.KNOWN, stamp)
    return ScalarValue(None, unit, _availability(raw), stamp)


def parse_device(batch: RawObservationBatch) -> Result[DeviceObservation]:
    """UUID,driver,ATS,total MiB,used MiB,util %,power W,temp C,clock MHz."""
    read = _rows(batch, SourceKind.DEVICE, 9)
    if read.status is not ResultStatus.OK:
        return read
    if len(read.value) != 1:
        return _error(ResultStatus.UNKNOWN if not read.value else ResultStatus.INVALID, "DEVICE_COUNT")
    device, driver, ats, total, used, util, power, temp, clock = read.value[0]
    stamp = batch.stamp
    driver_state = (Availability.KNOWN if re.fullmatch(r"[0-9]{1,8}(?:\.[0-9]{1,8}){1,3}", driver)
                    else _availability(driver))
    ats_mode = {"ATS": AtsMode.ATS, "HMM": AtsMode.HMM, "None": AtsMode.NONE}.get(ats, AtsMode.UNKNOWN)
    ats_state = Availability.KNOWN if ats_mode is not AtsMode.UNKNOWN else _availability(ats)
    large, small = _bytes(total, stamp), _bytes(used, stamp)
    if large.value is not None and small.value is not None and small.value > large.value:
        large = small = ByteValue(None, EstimateState.UNAVAILABLE, Availability.INVALID, stamp, "MEMORY_ORDER")
    scalars = (_scalar(util, Unit.BASIS_POINTS, 2, stamp),
               _scalar(power, Unit.MILLI_WATTS, 3, stamp),
               _scalar(temp, Unit.MILLI_CELSIUS, 3, stamp),
               _scalar(clock, Unit.MEGAHERTZ, 0, stamp))
    states = (driver_state, ats_state, large.availability, small.availability,
              *(v.availability for v in scalars))
    coverage = (Coverage.COMPLETE if batch.coverage is Coverage.COMPLETE
                and all(state is Availability.KNOWN for state in states) else Coverage.PARTIAL)
    return Result(ResultStatus.OK, DeviceObservation(
        device, driver if driver_state is Availability.KNOWN else None, driver_state, ats_mode, ats_state,
        large, small, *scalars, coverage, stamp))


def parse_gpu_processes(batch: RawObservationBatch) -> Result[GpuProcessInventory]:
    """UUID,pid,used MiB. No PID/name-based ownership; never infer idle."""
    read = _rows(batch, SourceKind.GPU_PROCESSES, 3)
    if read.status is not ResultStatus.OK:
        return read
    rows = []
    seen = set()
    for device, raw_pid, raw_memory in read.value:
        if not re.fullmatch(r"[0-9]{1,10}", raw_pid) or not 0 < int(raw_pid) <= 2**31 - 1:
            return _error(ResultStatus.INVALID, "GPU_PID")
        pid = int(raw_pid)
        if pid in seen:
            return _error(ResultStatus.INVALID, "GPU_DUPLICATE_PID")
        seen.add(pid)
        rows.append(GpuProcess(device, pid, _bytes(raw_memory, batch.stamp)))
    coverage = (Coverage.COMPLETE if batch.coverage is Coverage.COMPLETE
                and all(row.reported_memory.availability is Availability.KNOWN for row in rows)
                else Coverage.PARTIAL)
    return Result(ResultStatus.OK, GpuProcessInventory(
        batch.stamp.scope_id, tuple(rows), coverage, batch.stamp))
