"""P2.2 합성 메모리 정책과 exact profile identity의 값 계약."""
from __future__ import annotations

from dataclasses import dataclass, fields
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping

from core.compatibility.legacy_profiles import LegacyProfile, ProfileSourcePin
from core.contracts.engine import EstimateState, PlanScope, digest, is_digest, is_id, is_uint, require
from .freshness import FreshnessPolicy
from .observation import SourceKind


class MemoryMode(StrEnum):
    FIXED = "FIXED"
    ADAPTIVE = "ADAPTIVE"
    PROFILED = "PROFILED"


@dataclass(frozen=True, slots=True)
class LegacyMemoryInput:
    """기존 엔진별 installer/recipe의 선언 입력. byte bound, 실측 또는 exact key가 아니다."""

    profile: LegacyProfile
    installer_source: ProfileSourcePin
    serve: Mapping[str, int | float | str]
    switches: Mapping[str, bool]
    mem_fraction_bp: int | None  # SGLang 전용
    default_flash_tier: str | None = None
    ple_file_rss_budget_gb: int | None = None  # 원본 env의 GB 표기, byte 상한 아님

    engine_family: str = "sglang"
    gpu_memory_utilization_bp: int | None = None  # vLLM 전용
    context_conditional: bool = False  # vLLM 1m overrides 성공 조건

    def __post_init__(self):
        object.__setattr__(self, "serve", MappingProxyType(dict(self.serve)))
        object.__setattr__(self, "switches", MappingProxyType(dict(self.switches)))


@dataclass(frozen=True, slots=True)
class MemoryPolicy:
    mode: MemoryMode
    version: int
    required_fields: tuple[SourceKind, ...]
    supported_arch: tuple[str, ...]
    os_reserve_bytes: int
    pressure_floor_bytes: int
    margin_bytes: int
    margin_bp: int
    max_age_policy: FreshnessPolicy
    exclusive: bool
    scope: PlanScope
    approval_ref: str

    def __post_init__(self):
        require(type(self.mode) is MemoryMode and is_uint(self.version)
                and self.version > 0, "MEMORY_POLICY_VERSION")
        require(type(self.required_fields) is tuple and len(self.required_fields) > 0
                and all(type(x) is SourceKind for x in self.required_fields)
                and len(set(self.required_fields)) == len(self.required_fields),
                "MEMORY_POLICY_FIELDS")
        require(type(self.supported_arch) is tuple and len(self.supported_arch) > 0
                and all(is_id(x) for x in self.supported_arch)
                and len(set(self.supported_arch)) == len(self.supported_arch),
                "MEMORY_POLICY_ARCH")
        require(all(is_uint(x) for x in (self.os_reserve_bytes, self.pressure_floor_bytes,
                                        self.margin_bytes))
                and is_uint(self.margin_bp, 10_000), "MEMORY_POLICY_BOUND")
        # 이 단계의 정책은 실제 운영이나 non-exclusive 승인을 표현하지 않는다.
        require(type(self.max_age_policy) is FreshnessPolicy and self.exclusive is True
                and self.scope is PlanScope.SYNTHETIC and is_id(self.approval_ref),
                "MEMORY_POLICY_SCOPE")

    @property
    def policy_digest(self) -> str:
        age = self.max_age_policy
        return digest({"mode": self.mode.value, "version": self.version,
                       "required_fields": sorted(x.value for x in self.required_fields),
                       "supported_arch": sorted(self.supported_arch),
                       "os_reserve_bytes": self.os_reserve_bytes,
                       "pressure_floor_bytes": self.pressure_floor_bytes,
                       "margin_bytes": self.margin_bytes, "margin_bp": self.margin_bp,
                       "max_age_policy": {f.name: getattr(age, f.name) for f in fields(age)},
                       "exclusive": self.exclusive, "scope": self.scope.value,
                       "approval_ref": self.approval_ref})


@dataclass(frozen=True, slots=True)
class MemoryProfileKey:
    recipe_digest: str
    engine_digest: str
    engine_version: str
    model_manifest_digest: str
    draft_manifest_digest: str | None
    platform: str
    device_class: str
    driver_digest: str
    backend_digest: str
    allocator_digest: str
    quant_digest: str
    kv_config_digest: str
    # context/concurrency/page/graph/autotune/PLE/flags 각각 명시된 canonical 입력.
    execution_config_digest: str

    def __post_init__(self):
        require(all(is_digest(x) for x in (self.recipe_digest, self.engine_digest,
                    self.model_manifest_digest, self.driver_digest, self.backend_digest,
                    self.allocator_digest, self.quant_digest, self.kv_config_digest,
                    self.execution_config_digest))
                and (self.draft_manifest_digest is None or is_digest(self.draft_manifest_digest)),
                "MEMORY_PROFILE_DIGEST")
        require(all(is_id(x) for x in (self.engine_version, self.platform, self.device_class)),
                "MEMORY_PROFILE_ID")

    @property
    def profile_digest(self) -> str:
        return digest({f.name: getattr(self, f.name) for f in fields(self)})


class ComponentKind(StrEnum):
    WEIGHTS = "WEIGHTS"
    DRAFT_WEIGHTS = "DRAFT_WEIGHTS"
    KV = "KV"
    RECURRENT = "RECURRENT"
    PLE_RESIDENT = "PLE_RESIDENT"
    PAGE_CACHE_DELTA = "PAGE_CACHE_DELTA"
    ACTIVATIONS = "ACTIVATIONS"
    GRAPH = "GRAPH"
    ALLOCATOR_TRANSIENT = "ALLOCATOR_TRANSIENT"
    ENGINE_OVERHEAD = "ENGINE_OVERHEAD"
    HOST_INCREMENTAL = "HOST_INCREMENTAL"


class ComponentSemantics(StrEnum):
    ADDITIONAL = "ADDITIONAL"
    INCLUSIVE = "INCLUSIVE"
    EXCLUDED = "EXCLUDED"


STANDARD_PHASES = ("LOAD_WEIGHTS", "LOAD_DRAFT", "PREPARE_PLE", "ALLOCATE_KV",
                   "CAPTURE_GRAPH", "WARMUP", "SERVE")


def _ids(values: object) -> bool:
    return (type(values) is tuple and 0 < len(values) <= 256
            and all(is_id(x) for x in values) and len(set(values)) == len(values))


@dataclass(frozen=True, slots=True)
class MemoryComponent:
    component_id: str
    kind: ComponentKind
    upper_bytes: int | None
    provenance: EstimateState
    phases: tuple[str, ...] | None
    domain_id: str
    backing_id: str | None
    semantics: ComponentSemantics
    applicable: bool
    reason: str
    source_ref: str
    assumption_ref: str
    lifetime_ref: str | None = None

    def __post_init__(self):
        require(is_id(self.component_id) and type(self.kind) is ComponentKind
                and type(self.provenance) is EstimateState and is_id(self.domain_id)
                and (self.backing_id is None or is_id(self.backing_id))
                and type(self.semantics) is ComponentSemantics and type(self.applicable) is bool
                and is_id(self.reason) and is_digest(self.source_ref)
                and is_digest(self.assumption_ref), "MEMORY_COMPONENT_ID")
        require((self.upper_bytes is None and self.provenance is EstimateState.UNAVAILABLE)
                or (is_uint(self.upper_bytes) and self.provenance is not EstimateState.UNAVAILABLE),
                "MEMORY_COMPONENT_BOUND")
        require((self.phases is None and self.lifetime_ref is None)
                or (_ids(self.phases) and is_digest(self.lifetime_ref)), "MEMORY_COMPONENT_LIFETIME")
        if not self.applicable:
            require(self.semantics is ComponentSemantics.EXCLUDED and self.upper_bytes is None
                    and self.phases is None and self.backing_id is None, "MEMORY_COMPONENT_EXCLUDED")
        else:
            require(self.semantics is not ComponentSemantics.EXCLUDED, "MEMORY_COMPONENT_APPLICABLE")

    @property
    def component_digest(self) -> str:
        value = {f.name: getattr(self, f.name) for f in fields(self)}
        for name in ("kind", "provenance", "semantics"):
            value[name] = value[name].value
        value["phases"] = sorted(self.phases) if self.phases is not None else None
        return digest(value)


class OverlapKind(StrEnum):
    SHARED = "SHARED"
    INCLUSIVE = "INCLUSIVE"


@dataclass(frozen=True, slots=True)
class OverlapProof:
    kind: OverlapKind
    member_ids: tuple[str, ...]
    profile_digest: str
    plan_input_digest: str
    member_digest: str
    evidence_ref: str
    parent_id: str | None = None

    def __post_init__(self):
        require(type(self.kind) is OverlapKind and _ids(self.member_ids)
                and len(self.member_ids) >= 2 and all(is_digest(x) for x in (
                    self.profile_digest, self.plan_input_digest, self.member_digest, self.evidence_ref)),
                "MEMORY_OVERLAP_PROOF")
        require((self.kind is OverlapKind.SHARED and self.parent_id is None)
                or (self.kind is OverlapKind.INCLUSIVE and is_id(self.parent_id)
                    and self.parent_id in self.member_ids),
                "MEMORY_OVERLAP_PARENT")


def overlap_member_digest(components: tuple[MemoryComponent, ...]) -> str:
    """증거를 정확한 구성요소 bound/lifetime에 연결; 자료의 실측 진실성을 인증하지 않음."""
    require(type(components) is tuple and len(components) >= 2
            and all(type(c) is MemoryComponent for c in components)
            and len({c.component_id for c in components}) == len(components), "MEMORY_OVERLAP_MEMBERS")
    return digest(sorted(c.component_digest for c in components))


@dataclass(frozen=True, slots=True)
class DemandEstimate:
    """계산 결과 값; admission/예약 권한이 아님. 생성은 summarize_demand의 책임."""
    profile_key: MemoryProfileKey
    policy_digest: str
    plan_input_digest: str
    mode: MemoryMode
    architecture: str
    domain_id: str
    components: tuple[MemoryComponent, ...]
    overlap_proofs: tuple[OverlapProof, ...]
    phase_bounds: tuple[tuple[str, int], ...]
    peak_bytes: int
    policy_margin_bytes: int
    required_bytes: int
    scope: PlanScope

    def __post_init__(self):
        require(type(self.profile_key) is MemoryProfileKey and is_digest(self.policy_digest)
                and is_digest(self.plan_input_digest) and type(self.mode) is MemoryMode
                and is_id(self.architecture) and is_id(self.domain_id) and self.scope is PlanScope.SYNTHETIC,
                "MEMORY_DEMAND_ID")
        require(type(self.components) is tuple and all(type(c) is MemoryComponent for c in self.components)
                and type(self.overlap_proofs) is tuple
                and all(type(p) is OverlapProof for p in self.overlap_proofs), "MEMORY_DEMAND_COMPONENTS")
        require(type(self.phase_bounds) is tuple and len(self.phase_bounds) > 0
                and all(type(p) is tuple and len(p) == 2 and is_id(p[0]) and is_uint(p[1])
                        for p in self.phase_bounds), "MEMORY_DEMAND_PHASES")
        require(len({p[0] for p in self.phase_bounds}) == len(self.phase_bounds)
                and set(STANDARD_PHASES).issubset(p[0] for p in self.phase_bounds)
                and all(is_uint(x) for x in (self.peak_bytes, self.policy_margin_bytes, self.required_bytes))
                and self.peak_bytes == max(p[1] for p in self.phase_bounds)
                and self.required_bytes == self.peak_bytes + self.policy_margin_bytes,
                "MEMORY_DEMAND_TOTAL")
