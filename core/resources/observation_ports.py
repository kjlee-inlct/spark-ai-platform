"""합성 reader 입력 계약. 실제 IO 구현 또는 source 측 권한은 포함하지 않는다."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from core.contracts.engine import is_id, require
from core.contracts.engine_ports import CancellationToken, Deadline, MAX_RESPONSE_BYTES
from core.contracts.recipe import Result
from .observation import Coverage, ObservationStamp, QueryStatus, SourceKind


@dataclass(frozen=True, slots=True)
class ObservationRequest:
    source: SourceKind
    source_id: str
    host_id: str
    boot_id: str
    collection_id: str
    scope_id: str

    def __post_init__(self):
        require(type(self.source) is SourceKind and all(is_id(v) for v in (
            self.source_id, self.host_id, self.boot_id, self.collection_id, self.scope_id
        )), "OBSERVATION_REQUEST")


@dataclass(frozen=True, slots=True)
class RawObservationBatch:
    stamp: ObservationStamp
    query_status: QueryStatus
    coverage: Coverage
    raw: bytes | None = field(default=None, repr=False)

    def __post_init__(self):
        require(type(self.stamp) is ObservationStamp and type(self.query_status) is QueryStatus
                and type(self.coverage) is Coverage, "RAW_BATCH_TYPE")
        if self.query_status is QueryStatus.OK:
            require(self.coverage in (Coverage.COMPLETE, Coverage.PARTIAL)
                    and type(self.raw) is bytes and len(self.raw) <= MAX_RESPONSE_BYTES,
                    "RAW_BATCH_BOUNDS")
        else:
            # 오류의 stdout/원문은 안전한 완료 증거로 해석하지 않는다.
            require(self.coverage is Coverage.UNAVAILABLE and self.raw is None,
                    "RAW_BATCH_FAILURE")

    def matches(self, request: ObservationRequest) -> bool:
        return type(request) is ObservationRequest and (
            self.stamp.source, self.stamp.source_id, self.stamp.host_id,
            self.stamp.boot_id, self.stamp.collection_id, self.stamp.scope_id
        ) == (request.source, request.source_id, request.host_id,
              request.boot_id, request.collection_id, request.scope_id)


class ObservationReader(Protocol):
    def read(self, request: ObservationRequest, deadline: Deadline,
             cancel: CancellationToken) -> Result[RawObservationBatch]:
        """합성 provider가 bounded 반환을 준수해야 한다. 실제 강제 timeout 아님."""
        ...
