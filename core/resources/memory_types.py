"""P2.2 합성 메모리 정책과 exact profile identity의 값 계약."""
from __future__ import annotations

from dataclasses import dataclass, fields
from enum import StrEnum

from core.contracts.engine import PlanScope, digest, is_digest, is_id, is_uint, require
from .freshness import FreshnessPolicy
from .observation import SourceKind


class MemoryMode(StrEnum):
    FIXED = "FIXED"
    ADAPTIVE = "ADAPTIVE"
    PROFILED = "PROFILED"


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
