"""동일 boot/host/monotonic domain의 관측 신선도. 실제 시간/IO 호출 없음."""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from core.contracts.engine import SampleTime, freshness, is_id, is_uint, require
from core.contracts.engine_ports import MAX_TIMEOUT_NS
from core.contracts.recipe import Result, ResultStatus, ValidationIssue
from .observation import ObservationStamp, SourceKind
from .host_observation import SwapCounters
from .observation import Coverage


class FreshnessState(StrEnum):
    FRESH = "FRESH"
    STALE = "STALE"
    UNKNOWN = "UNKNOWN"
    INVALID = "INVALID"


@dataclass(frozen=True, slots=True)
class ClockContext:
    host_id: str
    boot_id: str
    now: SampleTime

    def __post_init__(self):
        require(is_id(self.host_id) and is_id(self.boot_id)
                and type(self.now) is SampleTime, "CLOCK_CONTEXT")


@dataclass(frozen=True, slots=True)
class FreshnessPolicy:
    fast_age_ns: int = 5_000_000_000
    slow_age_ns: int = 30_000_000_000
    max_span_ns: int = 2_000_000_000
    per_read_ns: int = 1_000_000_000
    total_ns: int = MAX_TIMEOUT_NS

    def __post_init__(self):
        require(is_uint(self.fast_age_ns, 5_000_000_000)
                and is_uint(self.slow_age_ns, 30_000_000_000)
                and is_uint(self.max_span_ns, 2_000_000_000)
                and is_uint(self.per_read_ns, 1_000_000_000)
                and is_uint(self.total_ns, MAX_TIMEOUT_NS)
                and 0 < self.per_read_ns <= self.total_ns
                and 0 < self.max_span_ns <= self.total_ns, "FRESHNESS_POLICY")

    def max_age(self, source: SourceKind) -> int:
        require(type(source) is SourceKind, "FRESHNESS_SOURCE")
        return self.slow_age_ns if source in (SourceKind.FILESYSTEM, SourceKind.PLE_META,
                                              SourceKind.CACHE_META) else self.fast_age_ns


@dataclass(frozen=True, slots=True)
class FreshnessVerdict:
    state: FreshnessState
    age_ns: int | None
    reason: str

    def __post_init__(self):
        require(type(self.state) is FreshnessState and is_id(self.reason)
                and (self.age_ns is None or is_uint(self.age_ns)), "FRESHNESS_VERDICT")
        require(self.state is not FreshnessState.FRESH or self.age_ns is not None,
                "FRESHNESS_AGE")


def evaluate_freshness(stamp: ObservationStamp, context: ClockContext,
                       policy: FreshnessPolicy) -> FreshnessVerdict:
    if (type(stamp) is not ObservationStamp or type(context) is not ClockContext
            or type(policy) is not FreshnessPolicy):
        return FreshnessVerdict(FreshnessState.INVALID, None, "BAD_INPUT")
    if stamp.host_id != context.host_id:
        return FreshnessVerdict(FreshnessState.INVALID, None, "HOST_MISMATCH")
    if stamp.boot_id != context.boot_id:
        return FreshnessVerdict(FreshnessState.UNKNOWN, None, "BOOT_MISMATCH")
    # P1 future/domain mismatch UNKNOWN; malformed interval rejected at stamp creation.
    limit = policy.max_age(stamp.source)
    end = freshness(stamp.finished, context.now, limit)
    if end.status not in (ResultStatus.OK, ResultStatus.STALE):
        return FreshnessVerdict(FreshnessState.UNKNOWN, None, "CLOCK_UNBOUND")
    age = context.now.monotonic_ns - stamp.started.monotonic_ns
    if stamp.finished.monotonic_ns - stamp.started.monotonic_ns > policy.max_span_ns:
        return FreshnessVerdict(FreshnessState.INVALID, age, "SAMPLE_SPAN")
    start = freshness(stamp.started, context.now, limit)
    if start.status is ResultStatus.STALE:
        return FreshnessVerdict(FreshnessState.STALE, age, "SAMPLE_STALE")
    if start.status is not ResultStatus.OK:
        return FreshnessVerdict(FreshnessState.UNKNOWN, None, "CLOCK_UNBOUND")
    return FreshnessVerdict(FreshnessState.FRESH, age, "CURRENT")


@dataclass(frozen=True, slots=True)
class SwapDelta:
    elapsed_ns: int
    in_bytes: int
    out_bytes: int

    def __post_init__(self):
        require(is_uint(self.elapsed_ns) and self.elapsed_ns > 0
                and is_uint(self.in_bytes) and is_uint(self.out_bytes), "SWAP_DELTA")


def _error(status, code):
    return Result(status, issue=ValidationIssue(code, "$.resource.swap", code))


def swap_delta(previous: SwapCounters, current: SwapCounters, context: ClockContext,
               policy: FreshnessPolicy) -> Result[SwapDelta]:
    """완전한 같은 source/boot/domain/단위의 비중첩 samples만 차분한다."""
    if (type(previous) is not SwapCounters or type(current) is not SwapCounters
            or type(context) is not ClockContext or type(policy) is not FreshnessPolicy):
        return _error(ResultStatus.INVALID, "DELTA_INPUT")
    a, b = previous.stamp, current.stamp
    if ((a.host_id, a.boot_id, a.source_id, a.scope_id, a.provider_version, a.started.clock_domain)
            != (b.host_id, b.boot_id, b.source_id, b.scope_id, b.provider_version, b.started.clock_domain)
            or a.collection_id == b.collection_id):
        return _error(ResultStatus.UNKNOWN, "DELTA_IDENTITY")
    if (a.finished.monotonic_ns >= b.started.monotonic_ns
            or a.finished.monotonic_ns >= b.finished.monotonic_ns):
        return _error(ResultStatus.UNKNOWN, "DELTA_INTERVAL")
    for sample in (previous, current):
        verdict = evaluate_freshness(sample.stamp, context, policy)
        if verdict.state is not FreshnessState.FRESH:
            return _error(ResultStatus.STALE if verdict.state is FreshnessState.STALE
                          else ResultStatus.INVALID if verdict.state is FreshnessState.INVALID
                          else ResultStatus.UNKNOWN, verdict.reason)
        if sample.coverage is not Coverage.COMPLETE:
            return _error(ResultStatus.UNKNOWN, "DELTA_PARTIAL")
    if previous.page_size.value != current.page_size.value:
        return _error(ResultStatus.UNKNOWN, "DELTA_PAGE_SIZE")
    values = (current.swap_in_bytes.value - previous.swap_in_bytes.value,
              current.swap_out_bytes.value - previous.swap_out_bytes.value)
    if any(value < 0 for value in values):
        return _error(ResultStatus.UNKNOWN, "DELTA_RESET_OR_ROLLOVER")
    return Result(ResultStatus.OK, SwapDelta(b.finished.monotonic_ns - a.finished.monotonic_ns,
                                            *values))
