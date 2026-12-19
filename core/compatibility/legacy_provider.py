"""Legacy recipe port: 명시적인 합성 fixture만 허용하는 immutable 조회 snapshot."""
from __future__ import annotations

import re
from dataclasses import dataclass
from types import MappingProxyType
from typing import Protocol

from core.contracts.engine import EngineDescriptor, EngineValidatedRecipe, descriptor_from_recipe
from core.contracts.engine_ports import EngineAdapter
from core.contracts.identity import ValidatedRecipe, parse_recipe
from core.contracts.recipe import ExtensionValidators, Result, ResultStatus, ValidationPolicy
from .legacy_catalog import LegacyCatalog
from .legacy_profiles import (
    ContextMode, LegacyProfile, ProfileRules, SelectionKind, reject, resolve_alias, resolve_profile, resolve_target,
)

_DIGEST = re.compile(r"sha256:[0-9a-f]{64}")
_ALIAS = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}")
# 허용한 자체 합성 대표만. 기존 Lane/실제 engine 지원 목록은 아니다.
_FIXTURE_FAMILIES = MappingProxyType({
    "flash-local": ("vllm", "vllm"),
    "flash-unsloth": ("llamacpp", "llamacpp"),
    "flash-unsloth-iq3": ("llamacpp", "llamacpp"),
    "stock": ("sglang", "sglang-synthetic"),
    "flash": ("sglang", "sglang-synthetic"),
})


class AdapterSelector(Protocol):
    """Trusted composition의 P1.2 PluginCatalog와 구조적으로 호환."""
    def new_recipe_validators(self, *, include_experimental: bool = False) -> ExtensionValidators: ...
    def resolve(self, descriptor: EngineDescriptor, *, include_experimental: bool = False) -> Result[EngineAdapter]: ...


@dataclass(frozen=True, slots=True)
class FixtureBinding:
    target: str
    mode: str
    memory_class: str
    expected_digest: str
    recipe_bytes: bytes


@dataclass(frozen=True, slots=True)
class _Entry:
    profile: LegacyProfile
    recipe: ValidatedRecipe


def _digest(value):
    return type(value) is str and _DIGEST.fullmatch(value) is not None


def _alias(value):
    return type(value) is str and _ALIAS.fullmatch(value) is not None


def _key(profile):
    return (profile.target, profile.context_mode.value, profile.memory_class)


@dataclass(frozen=True, slots=True, init=False)
class LegacyRecipeProvider:
    """RecipeProvider 구조 계약. 실제 registry/activation/launch 인터페이스 없음."""
    _catalog: LegacyCatalog
    _rules: ProfileRules
    _aliases: MappingProxyType
    _digests: MappingProxyType
    _selections: MappingProxyType

    @classmethod
    def _snapshot(cls, catalog, rules, aliases, digests, selections):
        instance = object.__new__(cls)
        object.__setattr__(instance, "_catalog", catalog)
        object.__setattr__(instance, "_rules", rules)
        for field, data in (("_aliases", aliases), ("_digests", digests), ("_selections", selections)):
            object.__setattr__(instance, field, MappingProxyType(dict(data)))
        return instance

    def resolve(self, alias: str) -> Result[ValidatedRecipe]:
        """합성 전용 alias만 조회; 실제 alias로 합성 recipe를 반환하지 않는다."""
        if not _alias(alias):
            return reject("ALIAS_INPUT")
        entry = self._aliases.get(alias)
        if entry is not None:
            return Result(ResultStatus.OK, entry.recipe)
        candidate = resolve_alias(alias, self._catalog)
        if candidate.status is ResultStatus.OK:
            target = candidate.value.selection.descriptor.target
            if target not in _FIXTURE_FAMILIES:
                return reject("TARGET_UNSUPPORTED", ResultStatus.UNSUPPORTED)
            return reject("ACTUAL_RECIPE_UNVERIFIED", ResultStatus.BLOCKED)
        return candidate

    def get_by_digest(self, digest: str) -> Result[ValidatedRecipe]:
        if not _digest(digest):
            return reject("DIGEST_INPUT")
        entry = self._digests.get(digest)
        if entry is None:
            return reject("DIGEST_UNKNOWN", ResultStatus.UNKNOWN)
        return Result(ResultStatus.OK, entry.recipe)

    def select(self, profile: LegacyProfile, expected_digest: str, *, synthetic: bool) -> Result[ValidatedRecipe]:
        """명시 target/profile/digest 일치 시에만 synthetic 선언을 반환."""
        if (type(synthetic) is not bool or type(profile) is not LegacyProfile or not _digest(expected_digest)
                or not _alias(profile.target) or type(profile.context_mode) is not ContextMode
                or type(profile.memory_class) is not str or profile.memory_class not in ("64", "128")):
            return reject("SELECTION_INPUT")
        if not synthetic:
            return reject("ACTUAL_RECIPE_UNVERIFIED", ResultStatus.BLOCKED)
        if profile.selection_kind is not SelectionKind.EXPLICIT:
            return reject("EXPLICIT_TARGET_REQUIRED", ResultStatus.BLOCKED)
        if profile.catalog_source != self._catalog.provenance:
            return reject("PROFILE_SOURCE_COMMIT", ResultStatus.STALE)
        if profile.target not in _FIXTURE_FAMILIES:
            return reject("TARGET_UNSUPPORTED", ResultStatus.UNSUPPORTED)
        entry = self._selections.get(_key(profile))
        if entry is None:
            return reject("PROFILE_FIXTURE_UNAVAILABLE", ResultStatus.UNKNOWN)
        if entry.profile != profile or entry.recipe.digest != expected_digest:
            return reject("SELECTION_IDENTITY_MISMATCH", ResultStatus.STALE)
        return Result(ResultStatus.OK, entry.recipe)


def load_recipe_provider(catalog: LegacyCatalog, rules: ProfileRules, bindings: tuple[FixtureBinding, ...],
                         policy: ValidationPolicy, plugins: AdapterSelector) -> Result[LegacyRecipeProvider]:
    """원본 선언과 주입 fixture를 exact dispatch/strict parser로 대조 후 동결.

    Artifact manifest 선언 확인과 실제 bytes/운영 proof는 별개이다.
    """
    if (type(catalog) is not LegacyCatalog or type(rules) is not ProfileRules
            or type(bindings) is not tuple or type(policy) is not ValidationPolicy):
        return reject("PROVIDER_INPUT")
    if rules.catalog_source != catalog.provenance:
        return reject("PROFILE_SOURCE_COMMIT", ResultStatus.STALE)
    if not bindings:
        return reject("FIXTURE_UNAVAILABLE", ResultStatus.UNKNOWN)
    aliases, digests, selections = {}, {}, {}
    try:
        extensions = plugins.new_recipe_validators()
        if type(extensions) is not ExtensionValidators:
            return reject("VALIDATOR_SNAPSHOT")
        for row in bindings:
            if (type(row) is not FixtureBinding or not _alias(row.target) or not _digest(row.expected_digest)
                    or type(row.recipe_bytes) is not bytes):
                return reject("FIXTURE_INPUT")
            target = resolve_target(row.target, catalog)
            if target.status is not ResultStatus.OK:
                return target
            family = _FIXTURE_FAMILIES.get(row.target)
            lane = target.value.descriptor.lane
            if family is None or lane.kind != "text" or lane.engine_family != family[0]:
                return reject("TARGET_UNSUPPORTED", ResultStatus.UNSUPPORTED)
            selected = resolve_profile(target.value, row.mode, row.memory_class, catalog, rules)
            if selected.status is not ResultStatus.OK:
                return selected
            profile = selected.value
            result = parse_recipe(row.recipe_bytes, policy, extensions)
            if result.status is not ResultStatus.OK:
                return result
            recipe = result.value
            if recipe.digest != row.expected_digest:
                return reject("FIXTURE_DIGEST_MISMATCH", ResultStatus.STALE)
            body = recipe.body.fields
            alias = body["settings"]["served_alias"]
            # 합성 alias는 target/mode/class를 명시한다. 기존 served alias와 별도 namespace.
            if alias != f"legacy-fixture-{row.target}-{row.mode}-{row.memory_class}":
                return reject("FIXTURE_ALIAS_MISMATCH")
            if body["trust_class"] != "synthetic" or body["provenance"]["source_id"] != "self-fixture":
                return reject("FIXTURE_TRUST", ResultStatus.BLOCKED)
            if body["engine"]["family"] != family[1]:
                return reject("FIXTURE_FAMILY_MISMATCH", ResultStatus.UNSUPPORTED)
            if any(c.source.get("kind") != "repo" or not c.source.get("repo_id", "").startswith("synthetic/")
                   for c in recipe.manifest.components):
                return reject("FIXTURE_MODEL_SOURCE", ResultStatus.BLOCKED)
            # 선언값이 정해진 경우 합성 setting도 exact 일치. native omission은
            # 실제 모델 context를 아는 것이 아니므로 합성 numeric 값과 별개로 보존.
            context = profile.context_tokens
            # llama.cpp의 -c는 전체 slot pool이며 Legacy native는 per-request 선언이다.
            if family[1] == "llamacpp" and context is not None:
                if profile.concurrency is None:
                    return reject("FIXTURE_PROFILE_INCOMPLETE", ResultStatus.UNKNOWN)
                context *= profile.concurrency
            for name, declared in (("context_tokens", context), ("concurrency", profile.concurrency)):
                if declared is not None and body["settings"][name] != {"mode": "numeric", "value": declared}:
                    return reject("FIXTURE_PROFILE_MISMATCH")
            if row.target == "flash-local" and body["model"]["quantization"] != "nvfp4":
                return reject("FIXTURE_QUANT_MISMATCH")
            if row.target in ("flash-unsloth", "flash-unsloth-iq3"):
                if body["model"]["quantization"] != ("q4" if row.target == "flash-unsloth" else "iq3"):
                    return reject("FIXTURE_QUANT_MISMATCH")
            descriptor = descriptor_from_recipe(recipe)
            if descriptor.status is not ResultStatus.OK:
                return descriptor
            adapter = plugins.resolve(descriptor.value)
            if adapter.status is not ResultStatus.OK:
                return adapter
            verified = adapter.value.validate_recipe(recipe, policy)
            if verified.status is not ResultStatus.OK:
                return verified
            if (type(verified.value) is not EngineValidatedRecipe or verified.value.recipe != recipe
                    or verified.value.descriptor != descriptor.value):
                return reject("FIXTURE_ENGINE_MISMATCH")
            if alias in aliases or recipe.digest in digests or _key(profile) in selections:
                return reject("FIXTURE_DUPLICATE")
            entry = _Entry(profile, recipe)
            aliases[alias] = digests[recipe.digest] = selections[_key(profile)] = entry
        return Result(ResultStatus.OK, LegacyRecipeProvider._snapshot(catalog, rules, aliases, digests, selections))
    except Exception:
        # trusted callback 실패에도 원문/예외/secret을 반환하지 않는다.
        return reject("FIXTURE_PROVIDER_FAILED", ResultStatus.FAILED)
