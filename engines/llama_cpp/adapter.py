"""Independent CA03 synthetic llama.cpp adapter. No subprocess, network or SDK."""
from __future__ import annotations

from dataclasses import dataclass

from core.contracts.engine import (
    BackendKind, CapabilityMatrix, DiscoveryResult, EngineDescriptor, EngineValidatedRecipe,
    EstimateState, ExpectedIdentity, GenerationEvidence, HealthEvidence, LaunchPlan,
    MetricSample, Observation, PlanScope, ResourceEstimate, SampleTime, StopPlan, StopReason,
    build_stop_plan, build_synthetic_launch_plan, descriptor_from_recipe, failure, require,
    validate_engine_recipe,
)
from core.contracts.engine_ports import (
    CancellationToken, Clock, Deadline, DiscoveryReader, InventoryReader, MetricReader,
    ProbeRequest, ProbeTransport,
)
from core.contracts.identity import ArtifactCheck, ValidatedRecipe
from core.contracts.recipe import Result, ResultStatus, ValidationPolicy
from engines.base import collect_metrics, discover_engine, generation_probe, health_probe, observe_engine

from .extension import EXTENSIONS, FAMILY, FLAGS, MATRIX, VERSION, launch_tokens, validate_extension


@dataclass(frozen=True, slots=True)
class LlamaCppAdapter:
    """Explicit binding to one synthetic image descriptor; no default/fallback."""
    descriptor: EngineDescriptor

    def __post_init__(self):
        require(type(self.descriptor) is EngineDescriptor
                and self.descriptor.family == FAMILY and self.descriptor.adapter_version == VERSION
                and self.descriptor.platform == "linux-arm64"
                and self.descriptor.backend_kind is BackendKind.IMAGE, "LLAMACPP_DESCRIPTOR")

    def _bound(self, expected: ExpectedIdentity) -> bool:
        return (type(expected) is ExpectedIdentity and expected.generation_bound
                and expected.engine_digest == self.descriptor.engine_digest)

    def discover(self, query: EngineDescriptor, inventory: DiscoveryReader,
                 deadline: Deadline, clock: Clock) -> Result[DiscoveryResult]:
        if type(query) is not EngineDescriptor or query != self.descriptor:
            return failure(ResultStatus.UNSUPPORTED, "LLAMACPP_DESCRIPTOR_MISMATCH")
        return discover_engine(query, inventory, deadline, clock)

    def capabilities(self, descriptor: EngineDescriptor) -> Result[CapabilityMatrix]:
        if type(descriptor) is not EngineDescriptor or descriptor != self.descriptor:
            return failure(ResultStatus.UNSUPPORTED, "LLAMACPP_DESCRIPTOR_MISMATCH")
        return Result(ResultStatus.OK, MATRIX)

    def validate_recipe(self, recipe: ValidatedRecipe,
                        policy: ValidationPolicy) -> Result[EngineValidatedRecipe]:
        descriptor = descriptor_from_recipe(recipe)
        if descriptor.status is not ResultStatus.OK:
            return Result(descriptor.status, issue=descriptor.issue)
        if descriptor.value != self.descriptor:
            return failure(ResultStatus.UNSUPPORTED, "LLAMACPP_DESCRIPTOR_MISMATCH")
        return validate_engine_recipe(recipe, FAMILY, policy, EXTENSIONS)

    def estimate_resources(self, validated: EngineValidatedRecipe,
                           profile: tuple[ResourceEstimate, ...]) -> Result[tuple[ResourceEstimate, ...]]:
        # Total context and slot count are separate declarations. Do not infer
        # per-slot capacity, GPU allocation or draft/KV memory from GGUF bytes.
        if (type(validated) is not EngineValidatedRecipe
                or validated.descriptor != self.descriptor):
            return failure(ResultStatus.INVALID, "LLAMACPP_ESTIMATE_INPUT")
        try:
            declared = descriptor_from_recipe(validated.recipe)
            if (declared.status is not ResultStatus.OK or declared.value != self.descriptor
                    or not validate_extension(validated.recipe.body)
                    or type(profile) is not tuple
                    or not all(type(x) is ResourceEstimate for x in profile)):
                return failure(ResultStatus.INVALID, "LLAMACPP_ESTIMATE_INPUT")
            values = validated.recipe.body.fields["resources"]["estimates"]
            if len(profile) != len(values) or {x.name for x in profile} != set(values):
                return failure(ResultStatus.UNKNOWN, "LLAMACPP_PROFILE_INCOMPLETE")
            for item in profile:
                row = values[item.name]
                state = (EstimateState.ESTIMATED if row["state"] == "estimated"
                         else EstimateState.UNAVAILABLE)
                if (item.value, item.unit, item.source_id, item.state) != (
                        row["value"], row["unit"], row["source_id"], state):
                    return failure(ResultStatus.INVALID, "LLAMACPP_PROFILE_MISMATCH")
            return Result(ResultStatus.OK, tuple(sorted(profile, key=lambda x: x.name)))
        except (AttributeError, KeyError, TypeError, ValueError):
            return failure(ResultStatus.INVALID, "LLAMACPP_ESTIMATE_INPUT")

    def build_launch_plan(self, validated: EngineValidatedRecipe, artifact_check: Result[ArtifactCheck],
                          scope: PlanScope, policy: ValidationPolicy) -> Result[LaunchPlan]:
        if type(validated) is not EngineValidatedRecipe or validated.descriptor != self.descriptor:
            return failure(ResultStatus.INVALID, "LLAMACPP_PLAN_INPUT")
        checked = self.validate_recipe(validated.recipe, policy)
        if checked.status is not ResultStatus.OK:
            return Result(checked.status, issue=checked.issue)
        if checked.value != validated:
            return failure(ResultStatus.INVALID, "LLAMACPP_VALIDATED_MISMATCH")
        return build_synthetic_launch_plan(
            checked.value, artifact_check, scope, launch_tokens(checked.value.recipe.body),
            policy=policy, extensions=EXTENSIONS, allowed_flags=FLAGS,
        )

    def observe(self, expected: ExpectedIdentity, inventory: InventoryReader,
                deadline: Deadline, clock: Clock, max_age_ns: int) -> Result[Observation]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "LLAMACPP_IDENTITY_UNBOUND")
        return observe_engine(expected, inventory, deadline, clock, max_age_ns)

    def health(self, expected: ExpectedIdentity, transport: ProbeTransport, deadline: Deadline,
               cancel: CancellationToken, clock: Clock) -> Result[HealthEvidence]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "LLAMACPP_IDENTITY_UNBOUND")
        return health_probe(expected, transport, deadline, cancel, clock)

    def generation_probe(self, expected: ExpectedIdentity, request: ProbeRequest,
                         transport: ProbeTransport, deadline: Deadline, cancel: CancellationToken,
                         clock: Clock) -> Result[GenerationEvidence]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "LLAMACPP_IDENTITY_UNBOUND")
        return generation_probe(expected, request, transport, deadline, cancel, clock)

    def stop_plan(self, expected: ExpectedIdentity, observation: Observation, now: SampleTime,
                  max_age_ns: int, policy_id: str, reason: StopReason) -> Result[StopPlan]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "LLAMACPP_IDENTITY_UNBOUND")
        return build_stop_plan(expected, observation, now, max_age_ns, policy_id, reason)

    def collect_metrics(self, expected: ExpectedIdentity, reader: MetricReader,
                        deadline: Deadline, clock: Clock,
                        max_age_ns: int) -> Result[tuple[MetricSample, ...]]:
        if not self._bound(expected):
            return failure(ResultStatus.BLOCKED, "LLAMACPP_IDENTITY_UNBOUND")
        return collect_metrics(expected, reader, deadline, clock, max_age_ns)
