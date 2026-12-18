"""Engine 공통 값 계약. 선언/관측/실행 권한은 서로 다르다."""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import StrEnum
from typing import Mapping

from .identity import ArtifactCheck, ValidatedRecipe, canonical_json_bytes, parse_recipe, recipe_digest
from .recipe import (
    CAPABILITIES, INT_MAX, RESOURCE_UNITS, ExtensionValidators, Result, ResultStatus,
    ValidationIssue, ValidationPolicy,
)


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


MAX_OPTIONAL_ENTRIES = 64


class Support(StrEnum):
    SUPPORTED = "SUPPORTED"
    UNSUPPORTED = "UNSUPPORTED"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class CapabilityMatrix:
    kind: str
    version: int
    entries: tuple[tuple[str, Support], ...]
    # Optional, explicitly selected family/version-bound descriptions. They do
    # not change the nine required common entries or the v1 Recipe body.
    extensions: tuple[EngineCapabilityExtension, ...] = ()

    def __post_init__(self):
        require(is_id(self.kind) and is_uint(self.version) and self.version > 0,
                "CAPABILITY_VERSION")
        require(type(self.entries) is tuple and all(
            type(item) is tuple and len(item) == 2 and type(item[0]) is str
            and type(item[1]) is Support for item in self.entries), "CAPABILITY_TYPE")
        names = tuple(name for name, _ in self.entries)
        require(len(names) == len(CAPABILITIES) and set(names) == set(CAPABILITIES),
                "CAPABILITY_COVERAGE")
        require(type(self.extensions) is tuple
                and len(self.extensions) <= MAX_OPTIONAL_ENTRIES
                and all(type(item) is EngineCapabilityExtension for item in self.extensions),
                "CAPABILITY_EXTENSION_TYPE")
        keys = tuple(item.key for item in self.extensions)
        require(len(set(keys)) == len(keys)
                and len({key.descriptor for key in keys}) <= 1,
                "CAPABILITY_EXTENSION_SCOPE")

    def extension(self, key: EngineExtensionKey) -> Result[EngineCapabilityExtension]:
        """Only an exact descriptor / namespace / schema version is selected."""
        if type(key) is not EngineExtensionKey:
            return failure(ResultStatus.INVALID, "EXTENSION_KEY")
        value = next((item for item in self.extensions if item.key == key), None)
        if value is None:
            return failure(ResultStatus.UNKNOWN, "CAPABILITY_EXTENSION_UNKNOWN")
        return Result(ResultStatus.OK, value)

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


# The optional profile plane is deliberately independent of the v1 resource
# estimate tuple. No family-specific name or unit is admitted into that tuple.


@dataclass(frozen=True, slots=True)
class EngineExtensionKey:
    descriptor: EngineDescriptor
    kind: str
    version: int

    def __post_init__(self):
        require(type(self.descriptor) is EngineDescriptor and is_id(self.kind)
                and is_uint(self.version) and self.version > 0, "EXTENSION_KEY")


class ExtensionResourceUnit(StrEnum):
    BYTES = "bytes"
    BASIS_POINTS = "basis_points"
    THREADS = "threads"


@dataclass(frozen=True, slots=True)
class ExtensionResourceSpec:
    name: str
    unit: ExtensionResourceUnit

    def __post_init__(self):
        require(is_id(self.name) and self.name not in RESOURCE_UNITS
                and self.name not in CAPABILITIES
                and type(self.unit) is ExtensionResourceUnit, "EXTENSION_RESOURCE_SPEC")


@dataclass(frozen=True, slots=True)
class EngineCapabilityExtension:
    """Trusted adapter's namespaced optional capability and resource schema.

    The key includes the exact descriptor (family, adapter version, platform,
    backend identity), kind and extension schema version, not just a name.
    A declaration of support is not observed compatibility or run authority.
    """
    key: EngineExtensionKey
    capabilities: tuple[tuple[str, Support], ...] = ()
    resources: tuple[ExtensionResourceSpec, ...] = ()

    def __post_init__(self):
        require(type(self.key) is EngineExtensionKey
                and type(self.capabilities) is tuple and type(self.resources) is tuple
                and 0 < len(self.capabilities) + len(self.resources) <= MAX_OPTIONAL_ENTRIES
                and all(type(item) is tuple and len(item) == 2 and is_id(item[0])
                        and item[0] not in CAPABILITIES and item[0] not in RESOURCE_UNITS
                        and type(item[1]) is Support for item in self.capabilities)
                and all(type(item) is ExtensionResourceSpec for item in self.resources),
                "CAPABILITY_EXTENSION_SCHEMA")
        names = tuple(name for name, _ in self.capabilities) + tuple(
            item.name for item in self.resources)
        require(len(set(names)) == len(names), "CAPABILITY_EXTENSION_DUPLICATE")

    def demand(self, name: str) -> Result[Support]:
        if not is_id(name):
            return failure(ResultStatus.INVALID, "EXTENSION_CAPABILITY_NAME")
        state = next((value for key, value in self.capabilities if key == name), None)
        if state is Support.SUPPORTED:
            return Result(ResultStatus.OK, state)
        if state is Support.UNSUPPORTED:
            return failure(ResultStatus.UNSUPPORTED, "CAPABILITY_UNSUPPORTED")
        return failure(ResultStatus.UNKNOWN, "CAPABILITY_UNKNOWN")


@dataclass(frozen=True, slots=True)
class ExtensionResourceEstimate:
    name: str
    value: int | None
    unit: ExtensionResourceUnit
    source_id: str
    state: EstimateState
    sampled_at: SampleTime
    assumption_id: str

    def __post_init__(self):
        require(is_id(self.name) and self.name not in RESOURCE_UNITS
                and self.name not in CAPABILITIES and type(self.unit) is ExtensionResourceUnit,
                "EXTENSION_RESOURCE_UNIT")
        require(is_id(self.source_id) and is_id(self.assumption_id)
                and type(self.sampled_at) is SampleTime and type(self.state) is EstimateState,
                "RESOURCE_PROVENANCE")
        if self.state is EstimateState.UNAVAILABLE:
            require(self.value is None, "RESOURCE_UNKNOWN_VALUE")
        else:
            require(is_uint(self.value, 10000 if self.unit is ExtensionResourceUnit.BASIS_POINTS
                            else INT_MAX), "RESOURCE_VALUE")


@dataclass(frozen=True, slots=True)
class ExtensionResourceProfile:
    """Injected optional declaration profile, never a common resource tuple."""
    key: EngineExtensionKey
    identity: ExpectedIdentity
    estimates: tuple[ExtensionResourceEstimate, ...]

    def __post_init__(self):
        require(type(self.key) is EngineExtensionKey
                and type(self.identity) is ExpectedIdentity
                and self.identity.engine_digest == self.key.descriptor.engine_digest
                and self.identity.plan_digest is None
                and type(self.estimates) is tuple
                and len(self.estimates) <= MAX_OPTIONAL_ENTRIES
                and all(type(item) is ExtensionResourceEstimate for item in self.estimates),
                "EXTENSION_PROFILE_INPUT")
        require(len({item.name for item in self.estimates}) == len(self.estimates),
                "EXTENSION_PROFILE_DUPLICATE")


def validate_extension_resources(
    matrix: CapabilityMatrix, key: EngineExtensionKey, expected: ExpectedIdentity,
    profile: ExtensionResourceProfile,
) -> Result[tuple[ExtensionResourceEstimate, ...]]:
    """Check exact optional schema and declaration identity, not resource sizing.

    The caller supplies the already validated declaration identity; this does
    not prove estimates, freshness, reservation or runtime compatibility.
    Measured operational evidence belongs to a later observation contract.
    """
    if (type(matrix) is not CapabilityMatrix or type(key) is not EngineExtensionKey
            or type(expected) is not ExpectedIdentity or expected.plan_digest is not None
            or expected.engine_digest != key.descriptor.engine_digest
            or type(profile) is not ExtensionResourceProfile):
        return failure(ResultStatus.INVALID, "EXTENSION_PROFILE_INPUT")
    if profile.key != key or profile.identity != expected:
        return failure(ResultStatus.STALE, "EXTENSION_PROFILE_IDENTITY")
    found = matrix.extension(key)
    if found.status is not ResultStatus.OK:
        return Result(found.status, issue=found.issue)
    specs = {item.name: item.unit for item in found.value.resources}
    if not specs:
        return failure(ResultStatus.UNKNOWN, "EXTENSION_RESOURCES_UNKNOWN")
    names = {item.name for item in profile.estimates}
    if names - set(specs):
        return failure(ResultStatus.UNSUPPORTED, "EXTENSION_RESOURCE_UNREGISTERED")
    if names != set(specs):
        return failure(ResultStatus.UNKNOWN, "EXTENSION_PROFILE_INCOMPLETE")
    if any(item.unit is not specs[item.name] or item.state is EstimateState.MEASURED
           for item in profile.estimates):
        return failure(ResultStatus.INVALID, "EXTENSION_PROFILE_MISMATCH")
    return Result(ResultStatus.OK, tuple(sorted(profile.estimates, key=lambda item: item.name)))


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


@dataclass(frozen=True, slots=True)
class EngineValidatedRecipe:
    """Family validator가 재검증한 선언. 실행 허가 또는 byte 확인이 아니다."""
    recipe: ValidatedRecipe
    descriptor: EngineDescriptor


def validate_engine_recipe(recipe: ValidatedRecipe, family: str, policy: ValidationPolicy,
                           extensions: ExtensionValidators) -> Result[EngineValidatedRecipe]:
    """직접 조립한 선언/manifest를 그대로 신뢰하지 않고 P1.1 parser로 재검증."""
    if type(recipe) is not ValidatedRecipe or not is_id(family):
        return failure(ResultStatus.INVALID, "ENGINE_RECIPE_INPUT")
    try:
        raw = canonical_json_bytes({"body": recipe.body.fields, "declared_digest": recipe.digest})
        parsed = parse_recipe(raw, policy, extensions)
        if parsed.status is not ResultStatus.OK:
            return Result(parsed.status, issue=parsed.issue)
        if parsed.value != recipe:
            return failure(ResultStatus.INVALID, "RECIPE_SNAPSHOT_MISMATCH")
        descriptor = descriptor_from_recipe(parsed.value)
        if descriptor.status is not ResultStatus.OK:
            return Result(descriptor.status, issue=descriptor.issue)
        if descriptor.value.family != family:
            return failure(ResultStatus.UNSUPPORTED, "ENGINE_FAMILY_MISMATCH")
        return Result(ResultStatus.OK, EngineValidatedRecipe(parsed.value, descriptor.value))
    except (AttributeError, KeyError, TypeError, ValueError, RecursionError):
        return failure(ResultStatus.INVALID, "ENGINE_RECIPE_INVALID")


class PlanScope(StrEnum):
    SYNTHETIC = "SYNTHETIC"


@dataclass(frozen=True, slots=True)
class ScopedMount:
    root_id: str
    relative_path: str
    target_id: str
    read_only: bool

    def __post_init__(self):
        require(is_id(self.root_id) and is_id(self.target_id)
                and type(self.read_only) is bool and self.read_only, "PLAN_MOUNT")
        require(type(self.relative_path) is str and len(self.relative_path) <= 4096
                and all(re.fullmatch(r"[A-Za-z0-9_.-]+", part) and part not in (".", "..")
                        for part in self.relative_path.split("/")), "PLAN_MOUNT_PATH")


def _argv_token(token: object) -> bool:
    # 공통 구문 한계. 실제 family allowlist 및 값의 의미 검증은 별도.
    return type(token) is str and len(token) <= 256 and re.fullmatch(
        r"(?:-{1,2}[A-Za-z][A-Za-z0-9_-]*|[A-Za-z0-9][A-Za-z0-9_.:-]*)", token
    ) is not None


_DENIED_FLAGS = frozenset({"trust-remote-code", "remote-code", "api-key", "api-key-file",
                           "token", "password", "secret", "hook", "shell"})


@dataclass(frozen=True, slots=True)
class LaunchPlan:
    """합성 계획 only. 직접 생성한 값도 운영 실행권/receipt가 아니다."""
    recipe_digest: str
    engine_digest: str
    model_manifest_digest: str
    argv: tuple[str, ...]
    env: tuple[tuple[str, int | bool | str], ...]
    mounts: tuple[ScopedMount, ...]
    port: int
    bind_policy: str
    secret_refs: tuple[str, ...]
    policy_id: str
    scope: PlanScope
    artifact_count: int
    artifact_size_bytes: int
    schema_version: int = 1

    def __post_init__(self):
        require(all(is_digest(x) for x in (self.recipe_digest, self.engine_digest,
                                           self.model_manifest_digest)), "PLAN_IDENTITY")
        require(type(self.schema_version) is int and self.schema_version == 1
                and self.scope is PlanScope.SYNTHETIC, "PLAN_SCHEMA_SCOPE")
        require(type(self.argv) is tuple and 0 < len(self.argv) <= 128
                and all(_argv_token(x) for x in self.argv)
                and not self.argv[0].startswith("-"), "PLAN_ARGV")
        require(all(x.lstrip("-").lower().replace("_", "-") not in _DENIED_FLAGS
                    for x in self.argv if x.startswith("-")), "PLAN_UNSAFE_FLAG")
        require(type(self.env) is tuple and all(
            type(x) is tuple and len(x) == 2 and type(x[0]) is str
            and re.fullmatch(r"[A-Z_][A-Z0-9_]{0,63}", x[0])
            and not any(k in x[0] for k in ("TOKEN", "SECRET", "PASSWORD", "API_KEY",
                                            "CREDENTIAL", "PRELOAD", "PYTHONPATH"))
            and (type(x[1]) is bool or is_uint(x[1]) or is_id(x[1]))
            for x in self.env), "PLAN_ENV")
        require(len({x[0] for x in self.env}) == len(self.env), "PLAN_ENV_DUPLICATE")
        require(type(self.mounts) is tuple and all(type(x) is ScopedMount for x in self.mounts)
                and len({x.target_id for x in self.mounts}) == len(self.mounts), "PLAN_MOUNTS")
        require(is_uint(self.port, 65535) and self.port > 0 and self.bind_policy == "loopback",
                "PLAN_PORT")
        require(type(self.secret_refs) is tuple and all(is_id(x) for x in self.secret_refs)
                and len(set(self.secret_refs)) == len(self.secret_refs)
                and is_id(self.policy_id), "PLAN_POLICY")
        require(is_uint(self.artifact_count) and self.artifact_count > 0
                and is_uint(self.artifact_size_bytes), "PLAN_ARTIFACT_COUNT")

    def canonical_body(self) -> dict:
        return {
            "schema_version": self.schema_version, "scope": self.scope.value,
            "recipe_digest": self.recipe_digest, "engine_digest": self.engine_digest,
            "model_manifest_digest": self.model_manifest_digest, "argv": self.argv,
            "env": self.env, "mounts": tuple(
                (m.root_id, m.relative_path, m.target_id, m.read_only) for m in self.mounts),
            "port": self.port, "bind_policy": self.bind_policy, "secret_refs": self.secret_refs,
            "policy_id": self.policy_id, "artifact_count": self.artifact_count,
            "artifact_size_bytes": self.artifact_size_bytes,
        }

    @property
    def plan_digest(self) -> str:
        return digest(self.canonical_body())

    def expected_identity(self) -> ExpectedIdentity:
        return ExpectedIdentity(self.recipe_digest, self.engine_digest,
                                self.model_manifest_digest, self.plan_digest)


def build_synthetic_launch_plan(
    validated: EngineValidatedRecipe, artifact_check: Result[ArtifactCheck],
    scope: PlanScope, argv: tuple[str, ...], *, policy: ValidationPolicy,
    extensions: ExtensionValidators, allowed_flags: frozenset[str],
) -> Result[LaunchPlan]:
    """Trusted family builder의 구조화 token만 받는다. 임의 argv 실행 API 아님.

    P1.1 ArtifactCheck는 injected reader의 byte 일치 결과이며 서명된 증거가 아니다.
    이 함수는 선언과 정확하게 연결하고 실제 provider/권한/TOCTOU는 후속 책임이다.
    """
    if type(validated) is not EngineValidatedRecipe or scope is not PlanScope.SYNTHETIC:
        return failure(ResultStatus.BLOCKED, "PLAN_SCOPE_OR_INPUT")
    try:
        rechecked = validate_engine_recipe(validated.recipe, validated.descriptor.family,
                                           policy, extensions)
        if rechecked.status is not ResultStatus.OK:
            return Result(rechecked.status, issue=rechecked.issue)
        if rechecked.value != validated:
            return failure(ResultStatus.INVALID, "ENGINE_VALIDATED_MISMATCH")
        recipe = rechecked.value.recipe
        if recipe.body.fields["trust_class"] != "synthetic":
            return failure(ResultStatus.BLOCKED, "PLAN_NOT_SYNTHETIC")
        if (type(artifact_check) is not Result or artifact_check.status is not ResultStatus.OK
                or artifact_check.issue is not None or type(artifact_check.value) is not ArtifactCheck):
            return failure(ResultStatus.BLOCKED, "PLAN_ARTIFACT_UNVERIFIED")
        check = artifact_check.value
        descriptors = tuple(x for c in recipe.manifest.components for x in c.artifacts)
        if (check.format_registry is not recipe.manifest.format_registry
                or check.manifest_digest != recipe.manifest.digest
                or not is_uint(check.artifact_count) or not is_uint(check.size_bytes)
                or check.artifact_count != len(descriptors)
                or check.size_bytes != sum(x.size_bytes for x in descriptors)):
            return failure(ResultStatus.STALE, "PLAN_ARTIFACT_MISMATCH")
        settings = recipe.body.fields["settings"]
        if (type(argv) is not tuple or not argv or not all(_argv_token(x) for x in argv)
                or argv[0] != settings["argv"][0]["value"]
                or type(allowed_flags) is not frozenset
                or any(x not in allowed_flags for x in argv if x.startswith("-"))):
            return failure(ResultStatus.BLOCKED, "PLAN_ARGV_NOT_ALLOWED")
        plan = LaunchPlan(
            recipe.digest, validated.descriptor.engine_digest, recipe.manifest.digest, argv,
            tuple(sorted(settings["env"].items())),
            tuple(ScopedMount(**x) for x in settings["mounts"]), settings["port"],
            settings["bind_policy"], tuple(settings["secret_refs"]),
            recipe.body.fields["orchestration"]["policy_id"], scope,
            check.artifact_count, check.size_bytes,
        )
        # Canonical serialization must also succeed before returning a plan.
        plan.plan_digest
        return Result(ResultStatus.OK, plan)
    except (AttributeError, KeyError, TypeError, ValueError, RecursionError):
        return failure(ResultStatus.INVALID, "PLAN_INVALID")


class StopReason(StrEnum):
    REQUESTED = "REQUESTED"
    SWITCH = "SWITCH"
    RECOVERY = "RECOVERY"


@dataclass(frozen=True, slots=True)
class StopPlan:
    identity: ExpectedIdentity
    policy_id: str
    reason: StopReason
    observed_at: SampleTime

    def __post_init__(self):
        require(type(self.identity) is ExpectedIdentity and self.identity.generation_bound
                and is_id(self.policy_id) and type(self.reason) is StopReason
                and type(self.observed_at) is SampleTime, "STOP_PLAN_TYPE")


def build_stop_plan(expected: ExpectedIdentity, observation: Observation, now: SampleTime,
                    max_age_ns: int, policy_id: str, reason: StopReason) -> Result[StopPlan]:
    if not is_id(policy_id) or type(reason) is not StopReason:
        return failure(ResultStatus.INVALID, "STOP_POLICY")
    checked = current_owned(expected, observation, now, max_age_ns)
    if checked.status is not ResultStatus.OK:
        return Result(checked.status, issue=checked.issue)
    return Result(ResultStatus.OK, StopPlan(checked.value, policy_id, reason, observation.sampled_at))


@dataclass(frozen=True, slots=True)
class DiscoveryResult:
    declared: EngineDescriptor
    observed: EngineDescriptor | None
    presence: Presence
    source_id: str
    sampled_at: SampleTime

    def __post_init__(self):
        require(type(self.declared) is EngineDescriptor
                and (self.observed is None or type(self.observed) is EngineDescriptor)
                and type(self.presence) is Presence and is_id(self.source_id)
                and type(self.sampled_at) is SampleTime, "DISCOVERY_TYPE")
        require((self.presence is Presence.PRESENT) == (self.observed is not None),
                "DISCOVERY_PRESENCE")


@dataclass(frozen=True, slots=True)
class HealthEvidence:
    identity: ExpectedIdentity
    healthy: bool
    sampled_at: SampleTime
    scope: PlanScope = PlanScope.SYNTHETIC

    def __post_init__(self):
        require(type(self.identity) is ExpectedIdentity and self.identity.generation_bound
                and type(self.healthy) is bool and type(self.sampled_at) is SampleTime
                and self.scope is PlanScope.SYNTHETIC, "HEALTH_EVIDENCE")


@dataclass(frozen=True, slots=True)
class GenerationEvidence:
    identity: ExpectedIdentity
    generated_tokens: int
    sampled_at: SampleTime
    scope: PlanScope = PlanScope.SYNTHETIC

    def __post_init__(self):
        require(type(self.identity) is ExpectedIdentity and self.identity.generation_bound
                and is_uint(self.generated_tokens, 16) and self.generated_tokens > 0
                and type(self.sampled_at) is SampleTime
                and self.scope is PlanScope.SYNTHETIC, "GENERATION_EVIDENCE")


# Narrow synthetic metric schema; no inferred GPU headroom or rate conversion.
METRIC_UNITS = (("resident_bytes", "bytes"), ("kv_bytes", "bytes"),
                ("active_slots", "slots"), ("generated_tokens", "tokens"),
                ("elapsed_ns", "ns"))


@dataclass(frozen=True, slots=True)
class MetricSample:
    name: str
    value: int | None
    unit: str
    source_id: str
    sampled_at: SampleTime
    identity: ExpectedIdentity
    state: EstimateState

    def __post_init__(self):
        require((self.name, self.unit) in METRIC_UNITS and is_id(self.source_id)
                and type(self.sampled_at) is SampleTime
                and type(self.identity) is ExpectedIdentity and self.identity.generation_bound
                and type(self.state) is EstimateState, "METRIC_TYPE")
        require(self.value is None if self.state is EstimateState.UNAVAILABLE
                else is_uint(self.value), "METRIC_VALUE")
