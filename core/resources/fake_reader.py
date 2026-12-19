"""순수 scripted synthetic reader. OS, subprocess 및 실제 clock을 호출하지 않는다."""
from __future__ import annotations

from dataclasses import dataclass

from core.contracts.engine import require
from core.contracts.engine_ports import CancellationToken, Clock, Deadline
from core.contracts.recipe import Result, ResultStatus, ValidationIssue
from .observation import QueryStatus
from .observation_ports import ObservationRequest, RawObservationBatch


def _reject(status: ResultStatus, code: str) -> Result:
    return Result(status, issue=ValidationIssue(code, "$.resource.reader", code))


@dataclass(frozen=True, slots=True)
class ScriptedRead:
    request: ObservationRequest
    batch: RawObservationBatch

    def __post_init__(self):
        require(type(self.request) is ObservationRequest and type(self.batch) is RawObservationBatch
                and self.batch.matches(self.request), "SCRIPT_SCOPE")


class ScriptedObservationReader:
    """한 번 읽으면 다음 fixture로 이동; 요청 불일치/취소/만료는 소비하지 않음."""

    def __init__(self, script: tuple[ScriptedRead, ...], clock: Clock):
        require(type(script) is tuple and len(script) <= 1024
                and all(type(item) is ScriptedRead for item in script), "SCRIPT_TYPE")
        self._script = script
        self._clock = clock
        self._index = 0

    @property
    def consumed(self) -> int:
        return self._index

    def read(self, request: ObservationRequest, deadline: Deadline,
             cancel: CancellationToken) -> Result[RawObservationBatch]:
        if type(request) is not ObservationRequest or type(deadline) is not Deadline:
            return _reject(ResultStatus.INVALID, "READ_INPUT")
        try:
            if cancel.is_cancelled() is not False:
                return _reject(ResultStatus.UNKNOWN, "CANCELLED")
            if not deadline.active(self._clock.sample()):
                return _reject(ResultStatus.UNKNOWN, "DEADLINE")
        except Exception:
            return _reject(ResultStatus.UNKNOWN, "READ_CONTROL")
        if self._index == len(self._script):
            return _reject(ResultStatus.UNKNOWN, "SCRIPT_EXHAUSTED")
        item = self._script[self._index]
        if request != item.request:
            return _reject(ResultStatus.INVALID, "SCRIPT_REQUEST")
        stamp = item.batch.stamp
        try:
            if cancel.is_cancelled() is not False:
                return _reject(ResultStatus.UNKNOWN, "CANCELLED")
            now = self._clock.sample()
            if (not deadline.active(now) or stamp.started.clock_domain != deadline.clock_domain
                    or stamp.started.monotonic_ns < deadline.start_ns
                    or stamp.finished.monotonic_ns > now.monotonic_ns):
                return _reject(ResultStatus.UNKNOWN, "READ_INTERVAL")
        except Exception:
            return _reject(ResultStatus.UNKNOWN, "READ_CONTROL")
        self._index += 1
        if item.batch.query_status is not QueryStatus.OK:
            status = {QueryStatus.NOT_SUPPORTED: ResultStatus.UNSUPPORTED,
                      QueryStatus.MALFORMED: ResultStatus.INVALID,
                      QueryStatus.FAILED: ResultStatus.FAILED}.get(
                          item.batch.query_status, ResultStatus.UNKNOWN)
            return _reject(status, item.batch.query_status.value)
        return Result(ResultStatus.OK, item.batch)
