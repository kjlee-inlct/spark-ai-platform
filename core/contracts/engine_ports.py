"""주입 전용 읽기/합성 probe 계약. 실제 I/O 구현을 포함하지 않는다."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from .engine import ExpectedIdentity, Observation, SampleTime, is_id, is_uint, require
from .recipe import Result

MAX_TIMEOUT_NS = 5_000_000_000
DEFAULT_TIMEOUT_NS = 1_000_000_000
MAX_REQUEST_BYTES = 4096
MAX_RESPONSE_BYTES = 65536
MAX_GENERATION_TOKENS = 16


@dataclass(frozen=True, slots=True)
class Deadline:
    clock_domain: str
    start_ns: int
    end_ns: int

    def __post_init__(self):
        require(is_id(self.clock_domain) and is_uint(self.start_ns) and is_uint(self.end_ns)
                and 0 < self.end_ns - self.start_ns <= MAX_TIMEOUT_NS, "DEADLINE_RANGE")

    def active(self, now: SampleTime) -> bool:
        return (type(now) is SampleTime and now.clock_domain == self.clock_domain
                and self.start_ns <= now.monotonic_ns < self.end_ns)


class Clock(Protocol):
    def sample(self) -> SampleTime:
        """동일 domain monotonic 값과 UTC를 함께 제공."""
        ...


class CancellationToken(Protocol):
    def is_cancelled(self) -> bool: ...


class InventoryReader(Protocol):
    def read(self, expected: ExpectedIdentity, deadline: Deadline) -> Result[Observation]:
        """호출자는 전후 deadline 확인, provider 자체도 bounded 반환 책임."""
        ...


@dataclass(frozen=True, slots=True)
class ProbeRequest:
    identity: ExpectedIdentity
    kind: str
    payload: bytes
    max_tokens: int

    def __post_init__(self):
        require(type(self.identity) is ExpectedIdentity and self.identity.generation_bound,
                "PROBE_IDENTITY")
        require(type(self.kind) is str and self.kind in ("health", "generation")
                and type(self.payload) is bytes and len(self.payload) <= MAX_REQUEST_BYTES,
                "PROBE_REQUEST")
        require(is_uint(self.max_tokens, MAX_GENERATION_TOKENS)
                and ((self.kind == "health" and self.max_tokens == 0 and not self.payload)
                     or (self.kind == "generation" and self.max_tokens > 0 and bool(self.payload))),
                "PROBE_TOKENS")


@dataclass(frozen=True, slots=True)
class ProbeReply:
    identity: ExpectedIdentity
    kind: str
    payload: bytes
    sampled_at: SampleTime

    def __post_init__(self):
        require(type(self.identity) is ExpectedIdentity and self.identity.generation_bound
                and type(self.kind) is str and self.kind in ("health", "generation")
                and type(self.payload) is bytes and len(self.payload) <= MAX_RESPONSE_BYTES
                and type(self.sampled_at) is SampleTime, "PROBE_REPLY")


class ProbeTransport(Protocol):
    def request(self, request: ProbeRequest, deadline: Deadline,
                cancel: CancellationToken) -> Result[ProbeReply]:
        """provider는 deadline/cancel을 준수해야 하며 실제 transport는 후속 Task."""
        ...
