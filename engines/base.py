"""명시적인 adapter 등록/선택. 자동 import, fallback 또는 실행 없음."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Generic, TypeVar

from core.contracts.engine import (
    DiscoveryResult, EngineDescriptor, EngineValidatedRecipe, EstimateState, ExpectedIdentity,
    GenerationEvidence, HealthEvidence,
    MetricSample, Observation, Presence, ResourceEstimate, SampleTime, descriptor_from_recipe,
    failure, freshness, is_id, is_uint,
    match_generation, require,
)
from core.contracts.engine_ports import (
    CancellationToken, Clock, Deadline, DiscoveryReader, InventoryReader, MetricReader,
    ProbeReply, ProbeRequest, ProbeTransport,
)
from core.contracts.recipe import RecipeBody, Result, ResultStatus, parse_strict_json

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class AdapterRegistry(Generic[T]):
    """trusted composition root가 주입하는 exact family/version 등록표."""
    entries: tuple[tuple[str, str, T], ...]

    def __post_init__(self):
        require(type(self.entries) is tuple and all(
            type(item) is tuple and len(item) == 3 and is_id(item[0])
            and is_id(item[1]) and item[2] is not None for item in self.entries),
            "ADAPTER_ENTRY")
        require(len({item[:2] for item in self.entries}) == len(self.entries),
                "ADAPTER_DUPLICATE")

    def resolve(self, family: str, version: str) -> Result[T]:
        if not is_id(family) or not is_id(version):
            return failure(ResultStatus.INVALID, "ADAPTER_ID")
        for f, v, adapter in self.entries:
            if (f, v) == (family, version):
                return Result(ResultStatus.OK, adapter)
        return failure(ResultStatus.UNSUPPORTED, "ADAPTER_UNREGISTERED")


def match_declared_resource_profile(
    validated: EngineValidatedRecipe, descriptor: EngineDescriptor,
    profile: tuple[ResourceEstimate, ...], validator: Callable[[RecipeBody], bool],
    error_prefix: str,
) -> Result[tuple[ResourceEstimate, ...]]:
    """Shared exact declaration/profile comparison; no cross-family inference.

    Concrete adapters supply their existing independent validator and fixed
    error prefix. Do not interpret context, slots, GMU or memory here.
    """
    if (type(validated) is not EngineValidatedRecipe
            or validated.descriptor != descriptor):
        return failure(ResultStatus.INVALID, error_prefix + "_ESTIMATE_INPUT")
    try:
        declared = descriptor_from_recipe(validated.recipe)
        if (declared.status is not ResultStatus.OK or declared.value != descriptor
                or not validator(validated.recipe.body)
                or type(profile) is not tuple
                or not all(type(item) is ResourceEstimate for item in profile)):
            return failure(ResultStatus.INVALID, error_prefix + "_ESTIMATE_INPUT")
        values = validated.recipe.body.fields["resources"]["estimates"]
        if len(profile) != len(values) or {item.name for item in profile} != set(values):
            return failure(ResultStatus.UNKNOWN, error_prefix + "_PROFILE_INCOMPLETE")
        for item in profile:
            row = values[item.name]
            state = (EstimateState.ESTIMATED if row["state"] == "estimated"
                     else EstimateState.UNAVAILABLE)
            if (item.value, item.unit, item.source_id, item.state) != (
                    row["value"], row["unit"], row["source_id"], state):
                return failure(ResultStatus.INVALID, error_prefix + "_PROFILE_MISMATCH")
        return Result(ResultStatus.OK, tuple(sorted(profile, key=lambda item: item.name)))
    except (AttributeError, KeyError, TypeError, ValueError):
        return failure(ResultStatus.INVALID, error_prefix + "_ESTIMATE_INPUT")


def _boundary(deadline: Deadline, clock: Clock, cancel: CancellationToken | None) -> Result[SampleTime]:
    """전후 guard; 동기 provider를 강제 interrupt하는 실행기는 아니다."""
    try:
        if type(deadline) is not Deadline:
            return failure(ResultStatus.INVALID, "DEADLINE_TYPE")
        if cancel is not None:
            state = cancel.is_cancelled()
            if type(state) is not bool:
                return failure(ResultStatus.INVALID, "CANCEL_STATE")
            if state:
                return failure(ResultStatus.BLOCKED, "CANCELLED")
        now = clock.sample()
        if type(now) is not SampleTime or now.clock_domain != deadline.clock_domain:
            return failure(ResultStatus.UNKNOWN, "CLOCK_DOMAIN")
        if not deadline.active(now):
            return failure(ResultStatus.BLOCKED, "DEADLINE_EXPIRED")
        return Result(ResultStatus.OK, now)
    except Exception:
        return failure(ResultStatus.FAILED, "BOUNDARY_FAILED")


def _guarded(call: Callable[[], Result[T]], deadline: Deadline, clock: Clock,
             cancel: CancellationToken | None = None) -> Result[tuple[T, SampleTime, SampleTime]]:
    before = _boundary(deadline, clock, cancel)
    if before.status is not ResultStatus.OK:
        return Result(before.status, issue=before.issue)
    try:
        response = call()
    except Exception:
        # Provider raw exception text is untrusted. Still perform the after guard.
        response = failure(ResultStatus.FAILED, "PROVIDER_FAILED")
    after = _boundary(deadline, clock, cancel)
    if after.status is not ResultStatus.OK:
        return Result(after.status, issue=after.issue)
    if after.value.monotonic_ns < before.value.monotonic_ns:
        return failure(ResultStatus.UNKNOWN, "CLOCK_REGRESSION")
    if type(response) is not Result or type(response.status) is not ResultStatus:
        return failure(ResultStatus.INVALID, "PROVIDER_RESULT")
    if response.status is not ResultStatus.OK:
        if response.value is not None:
            return failure(ResultStatus.INVALID, "PROVIDER_FAILURE_VALUE")
        return failure(response.status, "PROVIDER_REJECTED")
    if response.value is None or response.issue is not None:
        return failure(ResultStatus.INVALID, "PROVIDER_SUCCESS_SHAPE")
    return Result(ResultStatus.OK, (response.value, before.value, after.value))


def _pass_failure(result: Result) -> Result:
    return Result(result.status, issue=result.issue)


def discover_engine(query: EngineDescriptor, reader: DiscoveryReader,
                    deadline: Deadline, clock: Clock) -> Result[DiscoveryResult]:
    if type(query) is not EngineDescriptor:
        return failure(ResultStatus.INVALID, "DISCOVERY_QUERY")
    result = _guarded(lambda: reader.discover(query, deadline), deadline, clock)
    if result.status is not ResultStatus.OK:
        return _pass_failure(result)
    observed, before, after = result.value
    if type(observed) is not DiscoveryResult or observed.declared != query:
        return failure(ResultStatus.INVALID, "DISCOVERY_REPLY")
    stamp = freshness(observed.sampled_at, after, after.monotonic_ns - before.monotonic_ns)
    if stamp.status is not ResultStatus.OK:
        return _pass_failure(stamp)
    if observed.presence is Presence.PRESENT and observed.observed != query:
        return failure(ResultStatus.STALE, "DISCOVERY_MISMATCH")
    return Result(ResultStatus.OK, observed)


def observe_engine(expected: ExpectedIdentity, reader: InventoryReader, deadline: Deadline,
                   clock: Clock, max_age_ns: int) -> Result[Observation]:
    if (type(expected) is not ExpectedIdentity or not expected.generation_bound
            or not is_uint(max_age_ns)):
        return failure(ResultStatus.INVALID, "OBSERVE_INPUT")
    result = _guarded(lambda: reader.read(expected, deadline), deadline, clock)
    if result.status is not ResultStatus.OK:
        return _pass_failure(result)
    observed, _, now = result.value
    if type(observed) is not Observation or observed.expected != expected:
        return failure(ResultStatus.INVALID, "OBSERVE_REPLY")
    stamp = freshness(observed.sampled_at, now, max_age_ns)
    if stamp.status is not ResultStatus.OK:
        return _pass_failure(stamp)
    if observed.presence is Presence.PRESENT:
        identity = match_generation(expected, observed.observed)
        if identity.status is not ResultStatus.OK:
            return _pass_failure(identity)
    elif observed.observed is not None:
        return failure(ResultStatus.INVALID, "OBSERVE_PRESENCE")
    return Result(ResultStatus.OK, observed)


def _probe(expected: ExpectedIdentity, request: ProbeRequest, transport: ProbeTransport,
           deadline: Deadline, cancel: CancellationToken, clock: Clock) -> Result:
    if (type(request) is not ProbeRequest or type(expected) is not ExpectedIdentity
            or not expected.generation_bound or request.identity != expected or cancel is None):
        return failure(ResultStatus.INVALID, "PROBE_INPUT")
    result = _guarded(lambda: transport.request(request, deadline, cancel),
                      deadline, clock, cancel)
    if result.status is not ResultStatus.OK:
        return _pass_failure(result)
    reply, before, after = result.value
    if type(reply) is not ProbeReply or reply.kind != request.kind:
        return failure(ResultStatus.INVALID, "PROBE_REPLY_KIND")
    identity = match_generation(expected, reply.identity)
    if identity.status is not ResultStatus.OK:
        return _pass_failure(identity)
    stamp = freshness(reply.sampled_at, after, after.monotonic_ns - before.monotonic_ns)
    if stamp.status is not ResultStatus.OK:
        return _pass_failure(stamp)
    parsed = parse_strict_json(reply.payload)
    if parsed.issue is not None:
        return failure(ResultStatus.INVALID, "PROBE_REPLY_JSON")
    return Result(ResultStatus.OK, (parsed.value.root, reply.sampled_at))


def health_probe(expected: ExpectedIdentity, transport: ProbeTransport, deadline: Deadline,
                 cancel: CancellationToken, clock: Clock) -> Result[HealthEvidence]:
    if type(expected) is not ExpectedIdentity or not expected.generation_bound:
        return failure(ResultStatus.INVALID, "HEALTH_IDENTITY")
    result = _probe(expected, ProbeRequest(expected, "health", b"", 0),
                    transport, deadline, cancel, clock)
    if result.status is not ResultStatus.OK:
        return _pass_failure(result)
    body, sampled_at = result.value
    if set(body) != {"healthy"} or type(body["healthy"]) is not bool:
        return failure(ResultStatus.INVALID, "HEALTH_SHAPE")
    # A false health observation remains explicit; neither value is READY.
    return Result(ResultStatus.OK, HealthEvidence(expected, body["healthy"], sampled_at))


def generation_probe(expected: ExpectedIdentity, request: ProbeRequest, transport: ProbeTransport,
                     deadline: Deadline, cancel: CancellationToken, clock: Clock) -> Result[GenerationEvidence]:
    if type(request) is not ProbeRequest or request.kind != "generation":
        return failure(ResultStatus.INVALID, "GENERATION_REQUEST")
    result = _probe(expected, request, transport, deadline, cancel, clock)
    if result.status is not ResultStatus.OK:
        return _pass_failure(result)
    body, sampled_at = result.value
    # Synthetic wire shape only; actual token counting/protocol belongs to P4/P9.
    if (set(body) != {"generated_tokens", "text"}
            or not is_uint(body["generated_tokens"], request.max_tokens)
            or body["generated_tokens"] == 0 or type(body["text"]) is not str
            or not body["text"].strip()):
        return failure(ResultStatus.INVALID, "GENERATION_SHAPE")
    return Result(ResultStatus.OK, GenerationEvidence(expected, body["generated_tokens"], sampled_at))


def collect_metrics(expected: ExpectedIdentity, reader: MetricReader, deadline: Deadline,
                    clock: Clock, max_age_ns: int) -> Result[tuple[MetricSample, ...]]:
    if (type(expected) is not ExpectedIdentity or not expected.generation_bound
            or not is_uint(max_age_ns)):
        return failure(ResultStatus.INVALID, "METRIC_INPUT")
    result = _guarded(lambda: reader.read(expected, deadline), deadline, clock)
    if result.status is not ResultStatus.OK:
        return _pass_failure(result)
    samples, _, now = result.value
    if type(samples) is not tuple or not samples or not all(type(x) is MetricSample for x in samples):
        return failure(ResultStatus.INVALID, "METRIC_REPLY")
    if len({x.name for x in samples}) != len(samples):
        return failure(ResultStatus.INVALID, "METRIC_DUPLICATE")
    for value in samples:
        matched = match_generation(expected, value.identity)
        if matched.status is not ResultStatus.OK:
            return _pass_failure(matched)
        age = freshness(value.sampled_at, now, max_age_ns)
        if age.status is not ResultStatus.OK:
            return _pass_failure(age)
    return Result(ResultStatus.OK, samples)
