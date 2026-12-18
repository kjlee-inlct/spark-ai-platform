"""Own SGLang-inspired synthetic adapter. No subprocess, network or SDK."""
from __future__ import annotations

from dataclasses import dataclass

from core.contracts.engine import (
    BackendKind, CapabilityMatrix, DiscoveryResult, EngineDescriptor, EngineValidatedRecipe,
    EngineCapabilityExtension, EngineExtensionKey, EstimateState, ExtensionResourceEstimate,
    ExtensionResourceProfile, ExtensionResourceSpec, ExtensionResourceUnit,
    ExpectedIdentity, GenerationEvidence, HealthEvidence, LaunchPlan, Support,
    MetricSample, Observation, PlanScope, ResourceEstimate, SampleTime, StopPlan, StopReason,
    build_stop_plan, build_synthetic_launch_plan, descriptor_from_recipe, failure, require,
    validate_engine_recipe, validate_extension_resources,
)
from core.contracts.engine_ports import (
    CancellationToken, Clock, Deadline, DiscoveryReader, InventoryReader, MetricReader,
    ProbeRequest, ProbeTransport,
)
from core.contracts.identity import ArtifactCheck, ValidatedRecipe
from core.contracts.recipe import Result, ResultStatus, ValidationPolicy
from engines.base import (
    collect_metrics, discover_engine, generation_probe, health_probe,
    match_declared_resource_profile, observe_engine,
)

from .extension import (FAMILY, FLAGS, MATRIX, PROFILE_KIND, PROFILE_SOURCE,
                        extensions_for, launch_tokens, validator_for)


@dataclass(frozen=True, slots=True)
class SGLangSyntheticAdapter:
    """Explicit binding to one synthetic native descriptor; no default/fallback."""
    descriptor: EngineDescriptor

    def __post_init__(self):
        require(type(self.descriptor) is EngineDescriptor
                and self.descriptor.family == FAMILY and self.descriptor.adapter_version in ("1", "2")
                and self.descriptor.platform == "linux-arm64"
                and self.descriptor.backend_kind is BackendKind.NATIVE, "SGLANG_SYNTHETIC_DESCRIPTOR")

    def _bound(self, expected: ExpectedIdentity) -> bool:
        return (type(expected) is ExpectedIdentity and expected.generation_bound
                and expected.engine_digest == self.descriptor.engine_digest)

    def discover(self, query: EngineDescriptor, inventory: DiscoveryReader,
                 deadline: Deadline, clock: Clock) -> Result[DiscoveryResult]:
        if type(query) is not EngineDescriptor or query != self.descriptor:
            return failure(ResultStatus.UNSUPPORTED, "SGLANG_SYNTHETIC_DESCRIPTOR_MISMATCH")
        return discover_engine(query, inventory, deadline, clock)

    def capabilities(self, descriptor: EngineDescriptor) -> Result[CapabilityMatrix]:
        if type(descriptor) is not EngineDescriptor or descriptor != self.descriptor:
            return failure(ResultStatus.UNSUPPORTED, "SGLANG_SYNTHETIC_DESCRIPTOR_MISMATCH")
        extension = EngineCapabilityExtension(
            self.profile_key,
            (("synthetic_chunked_prefill", Support.SUPPORTED), ("dflash", Support.UNKNOWN)),
            (ExtensionResourceSpec("static_memory_fraction", ExtensionResourceUnit.BASIS_POINTS),
             ExtensionResourceSpec("cpu_threads", ExtensionResourceUnit.THREADS)),
        )
        return Result(ResultStatus.OK, CapabilityMatrix(
            MATRIX.kind, MATRIX.version, MATRIX.entries, (extension,)))

    @property
    def profile_key(self) -> EngineExtensionKey:
        return EngineExtensionKey(self.descriptor, PROFILE_KIND, 1)

    def validate_optional_resources(
        self, validated: EngineValidatedRecipe, profile: ExtensionResourceProfile,
        policy: ValidationPolicy,
    ) -> Result[tuple[ExtensionResourceEstimate, ...]]:
        """Check optional declaration against the same revalidated recipe.

        This is an additional family method, not a new common Engine operation.
        """
        if type(validated) is not EngineValidatedRecipe or validated.descriptor != self.descriptor:
            return failure(ResultStatus.INVALID, "SGLANG_SYNTHETIC_PROFILE_INPUT")
        checked = self.validate_recipe(validated.recipe, policy)
        if checked.status is not ResultStatus.OK:
            return Result(checked.status, issue=checked.issue)
        if checked.value != validated:
            return failure(ResultStatus.INVALID, "SGLANG_SYNTHETIC_VALIDATED_MISMATCH")
        recipe = checked.value.recipe
        identity = ExpectedIdentity(recipe.digest, self.descriptor.engine_digest, recipe.manifest.digest)
        result = validate_extension_resources(self.capabilities(self.descriptor).value,
                                              self.profile_key, identity, profile)
        if result.status is not ResultStatus.OK:
            return result
        rows = {item.name: (item.value, item.state, item.source_id) for item in result.value}
        if rows != {
            "static_memory_fraction": (recipe.body.fields["extensions"]["data"]["static_memory_fraction_bp"],
                                       EstimateState.ESTIMATED, PROFILE_SOURCE),
            "cpu_threads": (None, EstimateState.UNAVAILABLE, PROFILE_SOURCE),
        }:
            return failure(ResultStatus.INVALID, "SGLANG_SYNTHETIC_PROFILE_MISMATCH")
        return result

    def validate_recipe(self, recipe: ValidatedRecipe,
                        policy: ValidationPolicy) -> Result[EngineValidatedRecipe]:
        descriptor = descriptor_from_recipe(recipe)
        if descriptor.status is not ResultStatus.OK:
            return Result(descriptor.status, issue=descriptor.issue)
        if descriptor.value != self.descriptor:
            return failure(ResultStatus.UNSUPPORTED, "SGLANG_SYNTHETIC_DESCRIPTOR_MISMATCH")
        return validate_engine_recipe(recipe, FAMILY, policy, extensions_for(self.descriptor.adapter_version))

    def estimate_resources(self, validated: EngineValidatedRecipe,
                           profile: tuple[ResourceEstimate, ...]) -> Result[tuple[ResourceEstimate, ...]]:
        # No memory formula, native fallback or reservation. Profile must match
        # every declared estimate including provenance and explicit unavailable values.
        return match_declared_resource_profile(
            validated, self.descriptor, profile, validator_for(self.descriptor.adapter_version), "SGLANG_SYNTHETIC",
        )

    def build_launch_plan(self, validated: EngineValidatedRecipe, artifact_check: Result[ArtifactCheck],
                          scope: PlanScope, policy: ValidationPolicy) -> Result[LaunchPlan]:
        if type(validated) is not EngineValidatedRecipe or validated.descriptor != self.descriptor:
            return failure(ResultStatus.INVALID, "SGLANG_SYNTHETIC_PLAN_INPUT")
        checked = self.validate_recipe(validated.recipe, policy)
        if checked.status is not ResultStatus.OK:
            return Result(checked.status, issue=checked.issue)
        if checked.value != validated:
            return failure(ResultStatus.INVALID, "SGLANG_SYNTHETIC_VALIDATED_MISMATCH")
        return build_synthetic_launch_plan(
            checked.value, artifact_check, scope, launch_tokens(checked.value.recipe.body, self.descriptor.adapter_version),
            policy=policy, extensions=extensions_for(self.descriptor.adapter_version), allowed_flags=FLAGS,
        )

    def observe(self, expected: ExpectedIdentity, inventory: InventoryReader,
                deadline: Deadline, clock: Clock, max_age_ns: int) -> Result[Observation]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "SGLANG_SYNTHETIC_IDENTITY_UNBOUND")
        return observe_engine(expected, inventory, deadline, clock, max_age_ns)

    def health(self, expected: ExpectedIdentity, transport: ProbeTransport, deadline: Deadline,
               cancel: CancellationToken, clock: Clock) -> Result[HealthEvidence]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "SGLANG_SYNTHETIC_IDENTITY_UNBOUND")
        return health_probe(expected, transport, deadline, cancel, clock)

    def generation_probe(self, expected: ExpectedIdentity, request: ProbeRequest,
                         transport: ProbeTransport, deadline: Deadline, cancel: CancellationToken,
                         clock: Clock) -> Result[GenerationEvidence]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "SGLANG_SYNTHETIC_IDENTITY_UNBOUND")
        return generation_probe(expected, request, transport, deadline, cancel, clock)

    def stop_plan(self, expected: ExpectedIdentity, observation: Observation, now: SampleTime,
                  max_age_ns: int, policy_id: str, reason: StopReason) -> Result[StopPlan]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "SGLANG_SYNTHETIC_IDENTITY_UNBOUND")
        return build_stop_plan(expected, observation, now, max_age_ns, policy_id, reason)

    def collect_metrics(self, expected: ExpectedIdentity, reader: MetricReader,
                        deadline: Deadline, clock: Clock,
                        max_age_ns: int) -> Result[tuple[MetricSample, ...]]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "SGLANG_SYNTHETIC_IDENTITY_UNBOUND")
        return collect_metrics(expected, reader, deadline, clock, max_age_ns)
