"""순수 bytes parser: 실제 /proc, GPU, 파일 시스템을 읽지 않는다."""
from __future__ import annotations

import re

from core.contracts.engine import EstimateState
from core.contracts.recipe import INT_MAX, Result, ResultStatus, ValidationIssue
from .observation import Availability, ByteValue, Coverage, HostMemory, MEMINFO_KEYS, QueryStatus, SourceKind
from .observation_ports import RawObservationBatch


def _reject(status: ResultStatus, code: str) -> Result:
    return Result(status, issue=ValidationIssue(code, "$.resource.meminfo", code))


def parse_meminfo(batch: RawObservationBatch) -> Result[HostMemory]:
    """고정 meminfo 필드만 읽는다. OK는 diagnostic parse, admission 아님."""
    if type(batch) is not RawObservationBatch or batch.stamp.source is not SourceKind.MEMINFO:
        return _reject(ResultStatus.INVALID, "MEMINFO_SOURCE")
    stamp = batch.stamp

    def unavailable(reason: str, availability: Availability = Availability.UNKNOWN) -> ByteValue:
        return ByteValue(None, EstimateState.UNAVAILABLE, availability, stamp, reason)

    if batch.query_status is not QueryStatus.OK:
        state = (Availability.UNSUPPORTED if batch.query_status is QueryStatus.NOT_SUPPORTED
                 else Availability.INVALID if batch.query_status is QueryStatus.MALFORMED
                 else Availability.UNKNOWN)
        values = tuple(unavailable(batch.query_status.value, state) for _ in MEMINFO_KEYS)
        return Result(ResultStatus.OK, HostMemory(*values, Coverage.UNAVAILABLE, stamp))

    # Batch validator caps bytes; strict ASCII and control character boundary.
    try:
        text = batch.raw.decode("ascii")
    except UnicodeDecodeError:
        return _reject(ResultStatus.INVALID, "MEMINFO_ENCODING")
    if any(ord(ch) < 32 and ch not in "\t\r\n" or ord(ch) == 127 for ch in text):
        return _reject(ResultStatus.INVALID, "MEMINFO_CONTROL")
    fields = {}
    for line in text.splitlines():
        key, sep, raw = line.partition(":")
        # Unknown kernel fields intentionally ignored; never coerce them.
        if key not in MEMINFO_KEYS:
            possible = line.split(None, 1)[0] if line.split(None, 1) else ""
            if not sep and possible in MEMINFO_KEYS:
                key = possible
                raw = ""
            else:
                continue
        if key in fields:
            fields[key] = unavailable("DUPLICATE_FIELD", Availability.INVALID)
            continue
        match = re.fullmatch(r"[ \t]*([0-9]{1,19})[ \t]+kB[ \t]*", raw)
        if not match:
            fields[key] = unavailable("MEMINFO_FORMAT", Availability.INVALID)
            continue
        kib = int(match.group(1))
        if kib > INT_MAX // 1024:
            fields[key] = unavailable("MEMINFO_OVERFLOW", Availability.INVALID)
            continue
        kind = EstimateState.ESTIMATED if key == "MemAvailable" else EstimateState.MEASURED
        fields[key] = ByteValue(kib * 1024, kind, Availability.KNOWN, stamp)

    for total, available in (("MemTotal", "MemAvailable"), ("SwapTotal", "SwapFree")):
        a, b = fields.get(total), fields.get(available)
        if a is not None and b is not None and a.value is not None and b.value is not None and b.value > a.value:
            fields[total] = fields[available] = unavailable("MEMINFO_INCONSISTENT", Availability.INVALID)
    values = tuple(fields.get(key, unavailable("MISSING_FIELD")) for key in MEMINFO_KEYS)
    coverage = (Coverage.COMPLETE if batch.coverage is Coverage.COMPLETE
                and all(v.availability is Availability.KNOWN for v in values)
                else Coverage.PARTIAL)
    return Result(ResultStatus.OK, HostMemory(*values, coverage, stamp))
