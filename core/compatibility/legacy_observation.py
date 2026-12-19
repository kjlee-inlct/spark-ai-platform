"""Legacy read-only observation projection. 주입된 합성 증거만; 실제 운영 권한 없음."""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Protocol

from core.contracts.engine import (
    ExpectedIdentity, GenerationEvidence, HealthEvidence, Observation, Presence,
    SampleTime, current_owned, freshness, is_id, is_uint, match_generation,
)
from core.contracts.recipe import Result, ResultStatus, ValidationIssue
from .legacy_catalog import LegacyLaneDescriptor, SourceProvenance

_MAX_NOTE = 65_536
_MAX_UNIT = 262_144


class ReadState(StrEnum):
    PRESENT = "PRESENT"
    MISSING = "MISSING"
    UNAVAILABLE = "UNAVAILABLE"


class NoteState(StrEnum):
    MISSING = "MISSING"
    EMPTY = "EMPTY"
    DAMAGED = "DAMAGED"
    PRESENT = "PRESENT"
    UNKNOWN = "UNKNOWN"


class PortState(StrEnum):
    UNIT_LITERAL = "UNIT_LITERAL"
    DISPLAY_FALLBACK = "DISPLAY_FALLBACK"
    OBSERVED = "OBSERVED"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class TextSample:
    state: ReadState
    source_id: str
    sampled_at: SampleTime
    raw: bytes | None = field(default=None, repr=False)


@dataclass(frozen=True, slots=True)
class StateSample:
    presence: Presence
    source_id: str
    sampled_at: SampleTime


@dataclass(frozen=True, slots=True)
class StateEvidence:
    presence: Presence
    status: ResultStatus
    source_id: str | None = None
    sampled_at: SampleTime | None = None


@dataclass(frozen=True, slots=True)
class NoteEvidence:
    state: NoteState
    status: ResultStatus
    source_id: str | None = None
    sampled_at: SampleTime | None = None


@dataclass(frozen=True, slots=True)
class PortEvidence:
    member: int
    value: int | None
    state: PortState
    status: ResultStatus
    source_id: str | None = None
    sampled_at: SampleTime | None = None
    identity: ExpectedIdentity | None = None


@dataclass(frozen=True, slots=True)
class EndpointSample:
    """합성 socket/owner 증거. unit의 문자열이나 display 값을 넣는 포트가 아니다."""
    member: int
    port: int
    observation: Observation


@dataclass(frozen=True, slots=True)
class LegacyObservationInput:
    lane_id: str
    unit: TextSample
    dropins: StateSample
    installed: StateSample | None = None
    prepared: StateSample | None = None
    desired: StateSample | None = None
    boot_enabled: StateSample | None = None
    pending: StateSample | None = None
    prepare_note: TextSample | None = None
    pending_needs: TextSample | None = None
    pending_base: TextSample | None = None
    in_place_launcher: TextSample | None = None  # Flash uses launcher, never unit fallback.
    process: Observation | None = None
    health: HealthEvidence | None = None
    generation: GenerationEvidence | None = None
    endpoints: tuple[EndpointSample, ...] = ()


class LegacyObservationReader(Protocol):
    """Trusted fake reader; deadline is its read-only bounded contract, not a shell timeout."""
    def read(self, lane: LegacyLaneDescriptor, expected: ExpectedIdentity,
             deadline: SampleTime) -> LegacyObservationInput | None: ...


@dataclass(frozen=True, slots=True)
class LegacySnapshot:
    lane_id: str
    expected: ExpectedIdentity
    installed: StateEvidence
    prepared: StateEvidence
    desired: StateEvidence
    boot_enabled: StateEvidence
    pending: StateEvidence
    prepare_note: NoteEvidence
    pending_needs: NoteEvidence
    pending_base: NoteEvidence
    pending_base_match: StateEvidence
    process_presence: StateEvidence
    health: StateEvidence
    generation: StateEvidence
    declared_ports: tuple[int, ...]
    declaration_source: SourceProvenance
    display_ports: tuple[PortEvidence, ...]
    observed_endpoints: tuple[PortEvidence, ...]
    projected_at: SampleTime


def _reject(status, code):
    return Result(status, issue=ValidationIssue(code, "$.legacy.observation", code))


def _source_ok(source, sampled):
    return is_id(source) and type(sampled) is SampleTime


def _unknown(status=ResultStatus.UNKNOWN):
    return StateEvidence(Presence.UNKNOWN, status)


def _presence(presence, source, sampled, now, max_age):
    if type(presence) is not Presence or not _source_ok(source, sampled):
        return _unknown(ResultStatus.INVALID)
    age = freshness(sampled, now, max_age)
    if age.status is not ResultStatus.OK:
        return StateEvidence(Presence.UNKNOWN, age.status, source, sampled)
    return StateEvidence(presence, ResultStatus.UNKNOWN if presence is Presence.UNKNOWN else ResultStatus.OK,
                         source, sampled)


def _state(sample, now, age):
    if sample is None:
        return _unknown()
    if type(sample) is not StateSample:
        return _unknown(ResultStatus.INVALID)
    return _presence(sample.presence, sample.source_id, sample.sampled_at, now, age)


def _text(sample, now, age, limit):
    """Return decoded temporary text, classification and safe source/time; never persist raw."""
    if sample is None:
        return (None, NoteEvidence(NoteState.UNKNOWN, ResultStatus.UNKNOWN))
    if (type(sample) is not TextSample or type(sample.state) is not ReadState
            or not _source_ok(sample.source_id, sample.sampled_at)):
        return (None, NoteEvidence(NoteState.DAMAGED, ResultStatus.INVALID))
    source, at = sample.source_id, sample.sampled_at
    fresh = freshness(at, now, age)
    if fresh.status is not ResultStatus.OK:
        return (None, NoteEvidence(NoteState.UNKNOWN, fresh.status, source, at))
    if sample.state is not ReadState.PRESENT:
        if sample.raw is not None:
            return (None, NoteEvidence(NoteState.DAMAGED, ResultStatus.INVALID, source, at))
        state = NoteState.MISSING if sample.state is ReadState.MISSING else NoteState.UNKNOWN
        return (None, NoteEvidence(state, ResultStatus.UNKNOWN, source, at))
    if type(sample.raw) is not bytes or len(sample.raw) > limit:
        return (None, NoteEvidence(NoteState.DAMAGED, ResultStatus.INVALID, source, at))
    try:
        text = sample.raw.decode("utf-8")
    except UnicodeError:
        return (None, NoteEvidence(NoteState.DAMAGED, ResultStatus.INVALID, source, at))
    if any((ord(c) < 32 and c not in "\r\n\t") or ord(c) == 127 for c in text):
        return (None, NoteEvidence(NoteState.DAMAGED, ResultStatus.INVALID, source, at))
    if not text.strip():
        return (None, NoteEvidence(NoteState.EMPTY, ResultStatus.UNKNOWN, source, at))
    return (text, NoteEvidence(NoteState.PRESENT, ResultStatus.OK, source, at))


def _literal_port(text):
    """A single direct literal ExecStart in [Service]; no systemd/shell expansion."""
    section = None
    starts = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", ";")):
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line
            continue
        if section != "[Service]":
            continue
        if line.endswith("\\"):
            return _reject(ResultStatus.UNKNOWN, "UNIT_CONTINUATION")
        if line.startswith("ExecStart") and "=" in line:
            key, value = line.split("=", 1)
            if key.strip() == "ExecStart":
                starts.append(value.strip())
    if len(starts) != 1 or not starts[0]:
        return _reject(ResultStatus.UNKNOWN, "UNIT_START_AMBIGUOUS")
    tokens = starts[0].split()
    if (not tokens or not tokens[0].startswith("/") or
            any(not re.fullmatch(r"[A-Za-z0-9_./:=@,+-]+", token) for token in tokens)
            or tokens[0].rsplit("/", 1)[-1] in ("sh", "bash", "dash", "zsh", "env", "docker", "podman")):
        return _reject(ResultStatus.UNKNOWN, "UNIT_NON_LITERAL")
    ports = []
    for i, token in enumerate(tokens):
        if token == "--port":
            ports.append(tokens[i + 1] if i + 1 < len(tokens) else "")
        elif token.startswith("--port="):
            ports.append(token.partition("=")[2])
    if not ports:
        return _reject(ResultStatus.UNKNOWN, "UNIT_PORT_MISSING")
    if len(ports) != 1:
        return _reject(ResultStatus.INVALID, "UNIT_PORT_AMBIGUOUS")
    if not re.fullmatch(r"[1-9][0-9]{0,4}", ports[0]) or int(ports[0]) > 65535:
        return _reject(ResultStatus.INVALID, "UNIT_PORT_RANGE")
    return Result(ResultStatus.OK, int(ports[0]))


def _note_base(note, unit, now, age):
    text, info = _text(note, now, age, _MAX_NOTE)
    if info.status is not ResultStatus.OK:
        return info, _unknown(info.status)
    # Legacy .base stores the sha256 of the in-place unit/launcher; do not
    # guess or resolve it via real paths. Only a single exact hash is accepted.
    candidate = text.strip()
    if not re.fullmatch(r"[0-9a-f]{64}", candidate):
        return NoteEvidence(NoteState.DAMAGED, ResultStatus.INVALID, info.source_id, info.sampled_at), _unknown(ResultStatus.INVALID)
    _, unit_info = _text(unit, now, age, _MAX_UNIT)
    if unit_info.status is not ResultStatus.OK:
        return info, _unknown(unit_info.status)
    if candidate != hashlib.sha256(unit.raw).hexdigest():
        return info, StateEvidence(Presence.ABSENT, ResultStatus.STALE, info.source_id, info.sampled_at)
    return info, StateEvidence(Presence.PRESENT, ResultStatus.OK, info.source_id, info.sampled_at)


def _process(observation, expected, now, age):
    if observation is None:
        return _unknown()
    if type(observation) is not Observation:
        return _unknown(ResultStatus.INVALID)
    if observation.expected != expected:
        return _unknown(ResultStatus.STALE)
    evidence = _presence(observation.presence, observation.source_id, observation.sampled_at, now, age)
    if evidence.presence is Presence.PRESENT:
        checked = current_owned(expected, observation, now, age)
        if checked.status is not ResultStatus.OK:
            return _unknown(checked.status)
    elif evidence.presence is Presence.ABSENT and observation.observed is not None:
        return _unknown(ResultStatus.INVALID)
    return evidence


def _signal(signal, cls, expected, now, age, present):
    if signal is None:
        return _unknown()
    if type(signal) is not cls:
        return _unknown(ResultStatus.INVALID)
    matched = match_generation(expected, signal.identity)
    if matched.status is not ResultStatus.OK:
        return _unknown(matched.status)
    fresh = freshness(signal.sampled_at, now, age)
    if fresh.status is not ResultStatus.OK:
        return _unknown(fresh.status)
    return StateEvidence(Presence.PRESENT if present else Presence.ABSENT,
                         ResultStatus.OK, None, signal.sampled_at)


def _ports(lane, data, expected, now, age):
    text, unit_info = _text(data.unit, now, age, _MAX_UNIT)
    dropins = _state(data.dropins, now, age)
    port_status = unit_info.status
    literal = None
    if len(lane.declared_ports) != 1:
        port_status = ResultStatus.UNSUPPORTED  # per-member identity/effective config required
    elif port_status is ResultStatus.OK:
        if dropins.presence is not Presence.ABSENT or dropins.status is not ResultStatus.OK:
            port_status = dropins.status if dropins.status is not ResultStatus.OK else ResultStatus.UNKNOWN
        else:
            candidate = _literal_port(text)
            port_status, literal = candidate.status, candidate.value
    display = tuple(
        PortEvidence(i, literal if literal is not None else p,
                     PortState.UNIT_LITERAL if literal is not None else PortState.DISPLAY_FALLBACK,
                     port_status, unit_info.source_id if literal is not None else None,
                     unit_info.sampled_at if literal is not None else None)
        for i, p in enumerate(lane.declared_ports)
    )
    def unknown(status):
        return tuple(PortEvidence(i, None, PortState.UNKNOWN, status)
                     for i in range(len(lane.declared_ports)))
    if port_status is not ResultStatus.OK or literal is None:
        return display, unknown(port_status)
    if type(data.endpoints) is not tuple or len(data.endpoints) > 1:
        return display, unknown(ResultStatus.INVALID)
    if not data.endpoints:
        return display, unknown(ResultStatus.UNKNOWN)
    endpoint = data.endpoints[0]
    if (type(endpoint) is not EndpointSample or type(endpoint.member) is not int or endpoint.member != 0
            or not is_uint(endpoint.port, 65535) or endpoint.port == 0
            or type(endpoint.observation) is not Observation):
        return display, unknown(ResultStatus.INVALID)
    if endpoint.port != literal:
        return display, unknown(ResultStatus.STALE)
    process = _process(data.process, expected, now, age)
    if process.presence is not Presence.PRESENT or process.status is not ResultStatus.OK:
        return display, unknown(process.status if process.status is not ResultStatus.OK else ResultStatus.UNKNOWN)
    owned = current_owned(expected, endpoint.observation, now, age)
    if owned.status is not ResultStatus.OK:
        return display, unknown(owned.status)
    observed_at = endpoint.observation.sampled_at
    if observed_at.monotonic_ns < unit_info.sampled_at.monotonic_ns:
        return display, unknown(ResultStatus.STALE)
    return display, (PortEvidence(0, literal, PortState.OBSERVED, ResultStatus.OK,
                                  endpoint.observation.source_id, observed_at, owned.value),)


def read_snapshot(lane: LegacyLaneDescriptor, expected: ExpectedIdentity,
                  reader: LegacyObservationReader, *, now: SampleTime,
                  deadline: SampleTime, max_age_ns: int) -> Result[LegacySnapshot]:
    """Only synthetic injection; projection success is NOT readiness or authority."""
    if (type(lane) is not LegacyLaneDescriptor or type(expected) is not ExpectedIdentity
            or type(now) is not SampleTime or type(deadline) is not SampleTime
            or not is_uint(max_age_ns)):
        return _reject(ResultStatus.INVALID, "OBSERVATION_INPUT")
    if deadline.clock_domain != now.clock_domain or deadline.monotonic_ns <= now.monotonic_ns:
        return _reject(ResultStatus.UNKNOWN, "OBSERVATION_DEADLINE")
    try:
        data = reader.read(lane, expected, deadline)
    except Exception:
        return _reject(ResultStatus.UNKNOWN, "OBSERVATION_UNAVAILABLE")
    if data is None:
        return _reject(ResultStatus.UNKNOWN, "OBSERVATION_UNAVAILABLE")
    if type(data) is not LegacyObservationInput:
        return _reject(ResultStatus.INVALID, "OBSERVATION_SHAPE")
    if type(data.lane_id) is not str:
        return _reject(ResultStatus.INVALID, "OBSERVATION_SHAPE")
    if data.lane_id != lane.lane_id:
        return _reject(ResultStatus.STALE, "OBSERVATION_LANE_MISMATCH")
    prepared = _state(data.prepared, now, max_age_ns)
    _, note = _text(data.prepare_note, now, max_age_ns, _MAX_NOTE)
    # A missing/empty/damaged marker cannot certify an asserted prepare.
    # Conversely the presence of a note alone cannot make the lane prepared.
    if prepared.presence is Presence.PRESENT and note.status is not ResultStatus.OK:
        prepared = _unknown(note.status)
    _, needs = _text(data.pending_needs, now, max_age_ns, _MAX_NOTE)
    # Original pending_stale hashes the in-place launcher for Flash, not the service unit.
    base_input = data.in_place_launcher if lane.lane_id == "flash" else data.unit
    base, base_match = _note_base(data.pending_base, base_input, now, max_age_ns)
    display, endpoints = _ports(lane, data, expected, now, max_age_ns)
    health = _signal(data.health, HealthEvidence, expected, now, max_age_ns,
                     type(data.health) is HealthEvidence and data.health.healthy)
    generation = (_signal(data.generation, GenerationEvidence, expected, now, max_age_ns, True)
                  if lane.kind == "text" else _unknown(ResultStatus.UNSUPPORTED))
    return Result(ResultStatus.OK, LegacySnapshot(
        lane.lane_id, expected, _state(data.installed, now, max_age_ns), prepared,
        _state(data.desired, now, max_age_ns), _state(data.boot_enabled, now, max_age_ns),
        _state(data.pending, now, max_age_ns), note, needs, base, base_match,
        _process(data.process, expected, now, max_age_ns), health, generation,
        lane.declared_ports, lane.provenance, display, endpoints, now,
    ))
