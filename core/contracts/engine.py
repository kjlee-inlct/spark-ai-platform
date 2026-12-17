"""Engine 공통 값 계약. 선언/관측/실행 권한은 서로 다르다."""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import StrEnum
from typing import Mapping

from .identity import ValidatedRecipe, canonical_json_bytes, recipe_digest
from .recipe import CAPABILITIES, INT_MAX, RESOURCE_UNITS, Result, ResultStatus, ValidationIssue


def failure(status: ResultStatus, code: str) -> Result:
    """외부 원문, 경로, credential을 오류에 포함하지 않는다."""
    if status is ResultStatus.OK:
        raise ValueError("failure cannot be OK")
    return Result(status, issue=ValidationIssue(code, "$.engine", code))


def digest(value: object) -> str:
    return "sha256:" + hashlib.sha256(canonical_json_bytes(value)).hexdigest()


def is_digest(value: object) -> bool:
    return type(value) is str and re.fullmatch(r"sha256:[0-9a-f]{64}", value) is not None


def is_id(value: object) -> bool:
    return type(value) is str and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", value) is not None


def is_uint(value: object, maximum: int = INT_MAX) -> bool:
    return type(value) is int and 0 <= value <= maximum


def require(condition: bool, code: str) -> None:
    if not condition:
        raise ValueError(code)


class BackendKind(StrEnum):
    IMAGE = "image"
    NATIVE = "native"


@dataclass(frozen=True, slots=True)
class EngineDescriptor:
    family: str
    adapter_version: str
    platform: str
    backend_kind: BackendKind
    backend_digest: str

    def __post_init__(self):
        require(all(is_id(x) for x in (self.family, self.adapter_version, self.platform)),
                "ENGINE_DESCRIPTOR_ID")
        require(type(self.backend_kind) is BackendKind and is_digest(self.backend_digest),
                "ENGINE_DESCRIPTOR_BACKEND")

    @property
    def engine_digest(self) -> str:
        # P1.1 EvidenceIdentity와 동일한 원래 engine object의 canonical hash.
        key = "image_digest" if self.backend_kind is BackendKind.IMAGE else "native_runtime_digest"
        return digest({"family": self.family, "adapter_version": self.adapter_version,
                       "platform": self.platform, key: self.backend_digest})


def descriptor_from_recipe(recipe: ValidatedRecipe) -> Result[EngineDescriptor]:
    """검증된 선언의 descriptor만 추출; backend 존재/권리/호환성은 별도."""
    try:
        if type(recipe) is not ValidatedRecipe:
            return failure(ResultStatus.INVALID, "RECIPE_TYPE")
        if not is_digest(recipe.digest) or recipe_digest(recipe.body) != recipe.digest:
            return failure(ResultStatus.INVALID, "RECIPE_DIGEST")
        engine = recipe.body.fields["engine"]
        if not isinstance(engine, Mapping):
            raise ValueError("engine")
        keys = set(engine)
        common = {"family", "adapter_version", "platform"}
        if keys == common | {"image_digest"}:
            kind, key = BackendKind.IMAGE, "image_digest"
        elif keys == common | {"native_runtime_digest"}:
            kind, key = BackendKind.NATIVE, "native_runtime_digest"
        else:
            raise ValueError("engine union")
        result = EngineDescriptor(engine["family"], engine["adapter_version"],
                                  engine["platform"], kind, engine[key])
        return Result(ResultStatus.OK, result)
    except (AttributeError, KeyError, TypeError, ValueError):
        return failure(ResultStatus.INVALID, "ENGINE_DESCRIPTOR_INVALID")


class Support(StrEnum):
    SUPPORTED = "SUPPORTED"
    UNSUPPORTED = "UNSUPPORTED"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class CapabilityMatrix:
    kind: str
    version: int
    entries: tuple[tuple[str, Support], ...]

    def __post_init__(self):
        require(is_id(self.kind) and is_uint(self.version) and self.version > 0,
                "CAPABILITY_VERSION")
        require(type(self.entries) is tuple and all(
            type(item) is tuple and len(item) == 2 and type(item[0]) is str
            and type(item[1]) is Support for item in self.entries), "CAPABILITY_TYPE")
        names = tuple(name for name, _ in self.entries)
        require(len(names) == len(CAPABILITIES) and set(names) == set(CAPABILITIES),
                "CAPABILITY_COVERAGE")

    def demand(self, name: str) -> Result[Support]:
        state = next((v for k, v in self.entries if k == name), None)
        if state is Support.SUPPORTED:
            return Result(ResultStatus.OK, state)
        if state is Support.UNSUPPORTED:
            return failure(ResultStatus.UNSUPPORTED, "CAPABILITY_UNSUPPORTED")
        return failure(ResultStatus.UNKNOWN, "CAPABILITY_UNKNOWN")


@dataclass(frozen=True, slots=True)
class ExpectedIdentity:
    recipe_digest: str
    engine_digest: str
    model_manifest_digest: str
    plan_digest: str | None = None
    workload_id: str | None = None
    owner_id: str | None = None
    generation_id: str | None = None

    def __post_init__(self):
        require(all(is_digest(x) for x in (self.recipe_digest, self.engine_digest,
                                           self.model_manifest_digest)), "IDENTITY_DIGEST")
        require(self.plan_digest is None or is_digest(self.plan_digest), "PLAN_DIGEST")
        runtime = (self.workload_id, self.owner_id, self.generation_id)
        require(all(x is None for x in runtime) or
                (self.plan_digest is not None and all(is_id(x) for x in runtime)),
                "GENERATION_IDENTITY")

    @property
    def generation_bound(self) -> bool:
        return self.plan_digest is not None and self.generation_id is not None


def match_generation(expected: ExpectedIdentity, observed: ExpectedIdentity | None) -> Result[ExpectedIdentity]:
    if (type(expected) is not ExpectedIdentity or not expected.generation_bound
            or type(observed) is not ExpectedIdentity or not observed.generation_bound):
        return failure(ResultStatus.UNKNOWN, "IDENTITY_UNBOUND")
    if expected != observed:
        return failure(ResultStatus.STALE, "IDENTITY_MISMATCH")
    return Result(ResultStatus.OK, expected)


@dataclass(frozen=True, slots=True)
class SampleTime:
    """UTC는 기록용, freshness는 동일 clock domain의 monotonic ns만 사용."""
    utc: datetime
    monotonic_ns: int
    clock_domain: str

    def __post_init__(self):
        require(type(self.utc) is datetime and self.utc.utcoffset() == timedelta(0),
                "SAMPLE_UTC")
        require(is_uint(self.monotonic_ns) and is_id(self.clock_domain), "SAMPLE_CLOCK")


def freshness(sample: SampleTime, now: SampleTime, max_age_ns: int) -> Result[int]:
    if (type(sample) is not SampleTime or type(now) is not SampleTime
            or not is_uint(max_age_ns)):
        return failure(ResultStatus.INVALID, "FRESHNESS_INPUT")
    if sample.clock_domain != now.clock_domain or sample.monotonic_ns > now.monotonic_ns:
        return failure(ResultStatus.UNKNOWN, "CLOCK_UNBOUND")
    age = now.monotonic_ns - sample.monotonic_ns
    if age > max_age_ns:
        return failure(ResultStatus.STALE, "SAMPLE_STALE")
    return Result(ResultStatus.OK, age)


class EstimateState(StrEnum):
    ESTIMATED = "ESTIMATED"
    MEASURED = "MEASURED"
    UNAVAILABLE = "UNAVAILABLE"


@dataclass(frozen=True, slots=True)
class ResourceEstimate:
    name: str
    value: int | None
    unit: str
    source_id: str
    state: EstimateState
    sampled_at: SampleTime
    assumption_id: str

    def __post_init__(self):
        require(type(self.name) is str and self.name in RESOURCE_UNITS
                and self.unit == RESOURCE_UNITS[self.name], "RESOURCE_UNIT")
        require(is_id(self.source_id) and is_id(self.assumption_id)
                and type(self.sampled_at) is SampleTime and type(self.state) is EstimateState,
                "RESOURCE_PROVENANCE")
        if self.state is EstimateState.UNAVAILABLE:
            require(self.value is None, "RESOURCE_UNKNOWN_VALUE")
        else:
            require(is_uint(self.value, 10000 if self.name == "gmu" else INT_MAX),
                    "RESOURCE_VALUE")


class Presence(StrEnum):
    PRESENT = "PRESENT"
    ABSENT = "ABSENT"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class Observation:
    expected: ExpectedIdentity
    observed: ExpectedIdentity | None
    presence: Presence
    source_id: str
    sampled_at: SampleTime

    def __post_init__(self):
        require(type(self.expected) is ExpectedIdentity
                and (self.observed is None or type(self.observed) is ExpectedIdentity)
                and type(self.presence) is Presence and is_id(self.source_id)
                and type(self.sampled_at) is SampleTime, "OBSERVATION_TYPE")
        require(self.presence is not Presence.PRESENT or self.observed is not None,
                "PRESENT_WITHOUT_IDENTITY")


def current_owned(expected: ExpectedIdentity, observation: Observation,
                  now: SampleTime, max_age_ns: int) -> Result[ExpectedIdentity]:
    """정확 generation의 최신 PRESENT 증거만 반환. 실제 stop 권한 없음."""
    if type(observation) is not Observation or type(expected) is not ExpectedIdentity:
        return failure(ResultStatus.INVALID, "OBSERVATION_TYPE")
    if observation.expected != expected:
        return failure(ResultStatus.STALE, "EXPECTED_MISMATCH")
    if observation.presence is not Presence.PRESENT:
        return failure(ResultStatus.UNKNOWN, "PRESENCE_UNCONFIRMED")
    age = freshness(observation.sampled_at, now, max_age_ns)
    if age.status is not ResultStatus.OK:
        return Result(age.status, issue=age.issue)
    return match_generation(expected, observation.observed)
