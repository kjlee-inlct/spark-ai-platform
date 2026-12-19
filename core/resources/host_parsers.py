"""Synthetic key=value normalization schema for host sources. No live IO."""
from __future__ import annotations

import re

from core.contracts.engine import EstimateState, is_digest, is_id
from core.contracts.recipe import INT_MAX, Result, ResultStatus, ValidationIssue
from .host_observation import (CacheObservation, CacheState, CgroupObservation, CountValue,
                               LimitKind, MemoryLimit, PleObservation, StorageObservation, SwapCounters)
from .observation import Availability, ByteValue, Coverage, QueryStatus, SourceKind
from .observation_ports import RawObservationBatch

_NA = ("N/A", "[N/A]", "UNSUPPORTED")
SWAP_KEYS = ("page_size", "pswpin", "pswpout")
CGROUP_KEYS = ("cgroup_id", "version", "memory.current", "memory.max", "io.read_bytes", "io.write_bytes")
FILESYSTEM_KEYS = ("root_scope", "fs_id", "mount_id", "f_frsize", "f_blocks", "f_bavail", "f_favail")
PLE_KEYS = ("path_ref", "file_id", "expected_manifest", "logical_bytes", "allocated_bytes", "resident_bytes")
CACHE_KEYS = ("artifact_ref", "state", "reported_digest")


def _error(status, code):
    return Result(status, issue=ValidationIssue(code, "$.resource.host", code))


def _fields(batch, source, keys):
    if type(batch) is not RawObservationBatch or batch.stamp.source is not source:
        return _error(ResultStatus.INVALID, "HOST_SOURCE")
    if batch.query_status is not QueryStatus.OK:
        return _error({QueryStatus.NOT_SUPPORTED: ResultStatus.UNSUPPORTED,
                       QueryStatus.MALFORMED: ResultStatus.INVALID,
                       QueryStatus.FAILED: ResultStatus.FAILED}.get(
                           batch.query_status, ResultStatus.UNKNOWN), batch.query_status.value)
    try:
        text = batch.raw.decode("ascii").replace("\r\n", "\n")
    except UnicodeDecodeError:
        return _error(ResultStatus.INVALID, "HOST_ENCODING")
    if any(ord(ch) < 32 and ch != "\n" or ord(ch) == 127 for ch in text):
        return _error(ResultStatus.INVALID, "HOST_CONTROL")
    fields = {}
    lines = text.removesuffix("\n").split("\n") if text else []
    if len(lines) > len(keys):
        return _error(ResultStatus.INVALID, "HOST_FIELD_COUNT")
    for line in lines:
        key, sep, raw = line.partition("=")
        if not sep or key not in keys or key in fields or len(raw) > 128:
            return _error(ResultStatus.INVALID, "HOST_FIELD")
        fields[key] = raw
    return Result(ResultStatus.OK, fields)


def _unavailable(stamp, availability, reason):
    return ByteValue(None, EstimateState.UNAVAILABLE, availability, stamp, reason)


def _number(raw, stamp, *, count=False, positive=False):
    value = None
    if type(raw) is str and re.fullmatch(r"[0-9]{1,19}", raw):
        number = int(raw)
        if (0 if not positive else 1) <= number <= INT_MAX:
            value = number
    if value is not None:
        return (CountValue(value, Availability.KNOWN, stamp) if count else
                ByteValue(value, EstimateState.MEASURED, Availability.KNOWN, stamp))
    state = (Availability.UNKNOWN if raw in (None, "") else
             Availability.UNSUPPORTED if raw in _NA else Availability.INVALID)
    return (CountValue(None, state, stamp, state.value) if count else
            _unavailable(stamp, state, state.value))


def _product(size, count):
    stamp = size.stamp
    if size.value is None or count.value is None:
        states = (size.availability, count.availability)
        state = next((s for s in (Availability.INVALID, Availability.UNSUPPORTED, Availability.UNKNOWN)
                      if s in states), Availability.UNKNOWN)
        return _unavailable(stamp, state, "PRODUCT_" + state.value)
    if count.value > INT_MAX // size.value:  # positive size required by parser
        return _unavailable(stamp, Availability.INVALID, "PRODUCT_OVERFLOW")
    return ByteValue(size.value * count.value, EstimateState.MEASURED, Availability.KNOWN, stamp)


def _coverage(batch, *fields, extra=True):
    return (Coverage.COMPLETE if batch.coverage is Coverage.COMPLETE and extra
            and all(field.availability is Availability.KNOWN for field in fields)
            else Coverage.PARTIAL)


def _scope(fields, key, stamp, *ids):
    """Missing identity is unknown, malformed or mismatch is invalid."""
    values = (fields.get(key), *(fields.get(name) for name in ids))
    if any(v in (None, "", *_NA) for v in values):
        return _error(ResultStatus.UNKNOWN, "HOST_ID_UNKNOWN")
    if any(not is_id(v) for v in values) or values[0] != stamp.scope_id:
        return _error(ResultStatus.INVALID, "HOST_ID_MISMATCH")
    return None


def parse_swap_counters(batch: RawObservationBatch) -> Result[SwapCounters]:
    read = _fields(batch, SourceKind.SWAP_COUNTERS, SWAP_KEYS)
    if read.status is not ResultStatus.OK:
        return read
    f, stamp = read.value, batch.stamp
    size = _number(f.get("page_size"), stamp, positive=True)
    incoming = _number(f.get("pswpin"), stamp, count=True)
    outgoing = _number(f.get("pswpout"), stamp, count=True)
    a, b = _product(size, incoming), _product(size, outgoing)
    return Result(ResultStatus.OK, SwapCounters(size, incoming, outgoing, a, b,
                  _coverage(batch, size, incoming, outgoing, a, b), stamp))


def parse_cgroup(batch: RawObservationBatch) -> Result[CgroupObservation]:
    read = _fields(batch, SourceKind.CGROUP, CGROUP_KEYS)
    if read.status is not ResultStatus.OK:
        return read
    f, stamp = read.value, batch.stamp
    problem = _scope(f, "cgroup_id", stamp)
    if problem is not None:
        return problem
    version = f.get("version")
    if version != "2":
        return _error(ResultStatus.UNSUPPORTED if version == "1" else
                      ResultStatus.UNKNOWN if version in (None, "", *_NA) else ResultStatus.INVALID,
                      "CGROUP_VERSION")
    current = _number(f.get("memory.current"), stamp)
    maximum = f.get("memory.max")
    if maximum == "max":
        limit = MemoryLimit(LimitKind.UNLIMITED, _unavailable(stamp, Availability.UNSUPPORTED, "UNLIMITED"))
    else:
        value = _number(maximum, stamp)
        limit = MemoryLimit(LimitKind.NUMERIC if value.value is not None else LimitKind.UNKNOWN, value)
    a, b = (_number(f.get(key), stamp) for key in ("io.read_bytes", "io.write_bytes"))
    return Result(ResultStatus.OK, CgroupObservation(f["cgroup_id"], current, limit, a, b,
                  _coverage(batch, current, a, b, extra=limit.kind is not LimitKind.UNKNOWN), stamp))


def parse_filesystem(batch: RawObservationBatch) -> Result[StorageObservation]:
    read = _fields(batch, SourceKind.FILESYSTEM, FILESYSTEM_KEYS)
    if read.status is not ResultStatus.OK:
        return read
    f, stamp = read.value, batch.stamp
    problem = _scope(f, "root_scope", stamp, "fs_id", "mount_id")
    if problem is not None:
        return problem
    size = _number(f.get("f_frsize"), stamp, positive=True)
    blocks = _number(f.get("f_blocks"), stamp, count=True)
    avail = _number(f.get("f_bavail"), stamp, count=True)
    total, free = _product(size, blocks), _product(size, avail)
    if blocks.value is not None and avail.value is not None and avail.value > blocks.value:
        total = free = _unavailable(stamp, Availability.INVALID, "FILESYSTEM_ORDER")
    inodes = _number(f.get("f_favail"), stamp, count=True)
    return Result(ResultStatus.OK, StorageObservation(f["fs_id"], f["mount_id"], f["root_scope"],
                  total, free, inodes, _coverage(batch, total, free, inodes), stamp))


def parse_ple(batch: RawObservationBatch) -> Result[PleObservation]:
    read = _fields(batch, SourceKind.PLE_META, PLE_KEYS)
    if read.status is not ResultStatus.OK:
        return read
    f, stamp = read.value, batch.stamp
    problem = _scope(f, "path_ref", stamp, "file_id")
    if problem is not None:
        return problem
    manifest = f.get("expected_manifest")
    if manifest in (None, "", *_NA):
        manifest = None
    elif not is_digest(manifest):
        return _error(ResultStatus.INVALID, "PLE_MANIFEST")
    logical, allocated, resident = (_number(f.get(key), stamp) for key in
                                     ("logical_bytes", "allocated_bytes", "resident_bytes"))
    return Result(ResultStatus.OK, PleObservation(f["path_ref"], f["file_id"], manifest,
                  logical, allocated, resident,
                  _coverage(batch, logical, allocated, resident, extra=manifest is not None), stamp))


def parse_cache(batch: RawObservationBatch) -> Result[CacheObservation]:
    read = _fields(batch, SourceKind.CACHE_META, CACHE_KEYS)
    if read.status is not ResultStatus.OK:
        return read
    f, stamp = read.value, batch.stamp
    problem = _scope(f, "artifact_ref", stamp)
    if problem is not None:
        return problem
    raw_state, digest = f.get("state"), f.get("reported_digest")
    if raw_state in (None, "", *_NA):
        state = CacheState.UNKNOWN
    elif raw_state in ("DECLARED", "RESOLVED", "UNKNOWN"):
        state = CacheState(raw_state)
    else:
        return _error(ResultStatus.INVALID, "CACHE_STATE")
    if digest in (None, "", *_NA):
        digest = None
    elif not is_digest(digest):
        return _error(ResultStatus.INVALID, "CACHE_DIGEST")
    if (state is CacheState.RESOLVED) != (digest is not None):
        return _error(ResultStatus.INVALID, "CACHE_RESOLUTION")
    return Result(ResultStatus.OK, CacheObservation(f["artifact_ref"], state, digest,
                  _coverage(batch, extra=state is CacheState.RESOLVED), stamp))
