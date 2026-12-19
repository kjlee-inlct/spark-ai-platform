"""읽기 전용 target/alias/profile 선언 경계. 설치·관측·실행 권한이 아니다."""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping

from core.contracts.recipe import MAX_BYTES, Result, ResultStatus, ValidationIssue
from .legacy_catalog import LegacyCatalog, LegacyTargetDescriptor, SourceProvenance

_TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}")
_SHA = re.compile(r"[0-9a-f]{40}")
ROOT = "install.sh"
LOCAL = "lanes/install-flash-local.sh"
UNSLOTH = "lanes/install-flash-unsloth.sh"
NATIVE = "systemd/qwen38-sglang.service.template"
ONE_M = "systemd/qwen38-sglang-1m.service.template"
CLASS_64 = "systemd/qwen38-sglang-64.service.template"
FLASH = "systemd/qwen38-flash-launch.sh.template"
PROFILE_PATHS = (ROOT, LOCAL, UNSLOTH, NATIVE, ONE_M, CLASS_64, FLASH)


class ContextMode(StrEnum):
    NATIVE = "native"
    ONE_M = "1m"
    CLASS_64 = "64"
    UNKNOWN = "unknown"


class SelectionKind(StrEnum):
    EXPLICIT = "EXPLICIT"
    LEGACY_DEFAULT = "LEGACY_DEFAULT"
    UNSPECIFIED = "UNSPECIFIED"


class Completeness(StrEnum):
    DECLARATION = "DECLARATION"
    PARTIAL = "PARTIAL"


def reject(code, status=ResultStatus.INVALID):
    return Result(status, issue=ValidationIssue(code, "$.legacy", "Legacy selection rejected"))


def _token(value):
    return type(value) is str and _TOKEN.fullmatch(value) is not None


def _sha(value):
    return type(value) is str and _SHA.fullmatch(value) is not None


@dataclass(frozen=True, slots=True)
class ProfileSourcePin:
    path: str
    source_sha: str
    blob: str

    def __post_init__(self):
        if type(self.path) is not str or self.path not in PROFILE_PATHS or not _sha(self.source_sha) or not _sha(self.blob):
            raise ValueError("PROFILE_SOURCE_PIN")


@dataclass(frozen=True, slots=True)
class ProfileSource:
    pin: ProfileSourcePin
    raw: bytes


@dataclass(frozen=True, slots=True)
class TargetSelection:
    descriptor: LegacyTargetDescriptor
    selection_kind: SelectionKind
    default_source: ProfileSourcePin | None = None


@dataclass(frozen=True, slots=True)
class CandidateIdentity:
    """후보 target 및 public alias. Recipe digest/observed identity가 아니다."""
    alias: str
    selection: TargetSelection


@dataclass(frozen=True, slots=True)
class LegacyProfile:
    target: str
    context_mode: ContextMode
    memory_class: str
    selection_kind: SelectionKind
    context_tokens: int | None  # per-request; omitted native is not zero
    concurrency: int | None
    source: ProfileSourcePin
    completeness: Completeness
    catalog_source: SourceProvenance


@dataclass(frozen=True, slots=True)
class _Rule:
    context_tokens: int | None
    concurrency: int | None
    source: ProfileSourcePin
    completeness: Completeness = Completeness.DECLARATION


@dataclass(frozen=True, slots=True)
class ProfileRules:
    """Verified snapshot of relevant declared defaults; caller owns source trust."""
    catalog_source: SourceProvenance
    root_targets: tuple[str, ...]
    root_default: str
    unsloth_default: str
    root_pin: ProfileSourcePin
    unsloth_pin: ProfileSourcePin
    rules: Mapping[tuple[str, ContextMode], _Rule]

    def __post_init__(self):
        if type(self.root_targets) is not tuple:
            raise ValueError("ROOT_TARGETS")
        object.__setattr__(self, "rules", MappingProxyType(dict(self.rules)))


def _blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw,
                        usedforsecurity=False).hexdigest()


def _one(pattern, text):
    found = re.findall(pattern, text, re.M)
    if len(found) != 1:
        raise ValueError("DECLARATION_SHAPE")
    return found[0]


def _positive(value):
    if not re.fullmatch(r"[1-9][0-9]{0,8}", value):
        raise ValueError("DECLARATION_INTEGER")
    return int(value)


def _assignment(text, name):
    return _one(r'^' + re.escape(name) + r'="([^"\r\n]*)"$', text)


def _flag(text, name, *, optional=False):
    # 기존 template의 non-comment literal flag만. shell을 해석하지 않는다.
    body = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))
    found = re.findall(r"(?<!\S)" + re.escape(name) + r"\s+([^\s\\]+)", body)
    if not found and optional:
        return None
    if len(found) != 1:
        raise ValueError("DECLARATION_FLAG")
    return _positive(found[0])


def load_profile_rules(catalog: LegacyCatalog, sources: tuple[ProfileSource, ...],
                       expected: tuple[ProfileSourcePin, ...]) -> Result[ProfileRules]:
    """고정된 관련 원문 bytes만 읽는다. 기대 pin은 외부 trusted composition에서 주입."""
    if type(catalog) is not LegacyCatalog or type(sources) is not tuple or type(expected) is not tuple:
        return reject("PROFILE_SOURCE_SHAPE")
    if any(type(pin) is not ProfileSourcePin for pin in expected):
        return reject("PROFILE_SOURCE_PIN")
    pins = {p.path: p for p in expected}
    if len(pins) != len(expected) or set(pins) != set(PROFILE_PATHS):
        return reject("PROFILE_SOURCE_PIN")
    if any(p.source_sha != catalog.provenance.source_sha for p in pins.values()):
        return reject("PROFILE_SOURCE_COMMIT", ResultStatus.STALE)
    inputs = {}
    for part in sources:
        if type(part) is not ProfileSource or type(part.pin) is not ProfileSourcePin or type(part.raw) is not bytes:
            return reject("PROFILE_SOURCE_SHAPE")
        path = part.pin.path
        if path in inputs:
            return reject("PROFILE_SOURCE_DUPLICATE")
        if len(part.raw) > MAX_BYTES:
            return reject("PROFILE_INPUT_LIMIT")
        if part.pin != pins[path] or _blob(part.raw) != pins[path].blob:
            return reject("PROFILE_SOURCE_MISMATCH", ResultStatus.STALE)
        try:
            inputs[path] = part.raw.decode("utf-8")
        except UnicodeError:
            return reject("PROFILE_SOURCE_ENCODING")
    if set(inputs) != set(PROFILE_PATHS):
        return reject("PROFILE_SOURCE_MISSING", ResultStatus.UNKNOWN)
    try:
        root, local, unsloth = (inputs[p] for p in (ROOT, LOCAL, UNSLOTH))
        root_default = _one(r'^MODEL_CHOICE="\$\{MODEL_CHOICE:-([a-z0-9-]+)\}"$', root)
        case = root.split('case "$MODEL_CHOICE" in\n', 1)[1].split("\nesac", 1)[0]
        root_targets = tuple(re.findall(r"^  ([a-z0-9-]+)\)", case, re.M))
        if (not root_targets or len(set(root_targets)) != len(root_targets)
                or root_default not in root_targets
                or any(t not in catalog.target_index for t in root_targets)):
            raise ValueError("ROOT_TARGETS")
        unsloth_default = _assignment(unsloth, "FLASH_UNSLOTH_DEFAULT")
        if catalog.target_index[unsloth_default].lane_id != "flash-unsloth":
            raise ValueError("UNSLOTH_DEFAULT")
        rules = {}
        for mode, path in ((ContextMode.NATIVE, NATIVE), (ContextMode.ONE_M, ONE_M), (ContextMode.CLASS_64, CLASS_64)):
            tokens = _flag(inputs[path], "--context-length", optional=True)
            if (tokens is None) != (mode is not ContextMode.ONE_M):
                raise ValueError("CONTEXT_DECLARATION")
            rules["27b", mode] = _Rule(tokens, _flag(inputs[path], "--max-running-requests"), pins[path])
        rules["flash", ContextMode.NATIVE] = _Rule(
            _flag(inputs[FLASH], "--context-length"), None, pins[FLASH], Completeness.PARTIAL)
        native_local = _positive(_one(r'^  local maxlen=([0-9]+) yarn="" rc=0$', local))
        one_m_local = _positive(_one(r'^      0\) maxlen=([0-9]+)$', local))
        seqs = _positive(_assignment(local, "FLASH_LOCAL_SEQS"))
        rules["flash-local", ContextMode.NATIVE] = _Rule(native_local, seqs, pins[LOCAL])
        rules["flash-local", ContextMode.ONE_M] = _Rule(one_m_local, seqs, pins[LOCAL])
        native_gguf = _positive(_assignment(unsloth, "FLASH_UNSLOTH_CTX"))
        one_m_gguf = _positive(_one(r'^  if \[ "\$FLASH_UNSLOTH_CONTEXT" = 1m \]; then n="\$n1m"; c=([0-9]+); factor=4; type=q8_0; fi$', unsloth))
        slots1m = _positive(_assignment(unsloth, "FLASH_UNSLOTH_1M_SLOTS"))
        for target, var in (("flash-unsloth", "FLASH_UNSLOTH_SLOTS"),
                            ("flash-unsloth-iq3", "FLASH_UNSLOTH_IQ3_SLOTS")):
            if catalog.target_index[target].lane_id != "flash-unsloth":
                raise ValueError("UNSLOTH_TARGET")
            rules[target, ContextMode.NATIVE] = _Rule(native_gguf, _positive(_assignment(unsloth, var)), pins[UNSLOTH])
            rules[target, ContextMode.ONE_M] = _Rule(one_m_gguf, slots1m, pins[UNSLOTH])
        return Result(ResultStatus.OK, ProfileRules(catalog.provenance, root_targets, root_default,
                      unsloth_default, pins[ROOT], pins[UNSLOTH], rules))
    except (ValueError, KeyError, IndexError):
        return reject("PROFILE_DECLARATION_SHAPE")


def resolve_target(target: str, catalog: LegacyCatalog) -> Result[TargetSelection]:
    if type(catalog) is not LegacyCatalog or not _token(target):
        return reject("TARGET_INPUT")
    found = catalog.target_index.get(target)
    if found is None:
        if any(l.lane_id == target and not l.targets for l in catalog.lanes):
            return reject("SIDE_NO_SWITCH_TARGET", ResultStatus.UNSUPPORTED)
        return reject("TARGET_UNKNOWN", ResultStatus.UNKNOWN)
    return Result(ResultStatus.OK, TargetSelection(found, SelectionKind.EXPLICIT))


def resolve_alias(alias: str, catalog: LegacyCatalog,
                  explicit_target: str | None = None) -> Result[CandidateIdentity]:
    if not _token(alias) or type(catalog) is not LegacyCatalog:
        return reject("ALIAS_INPUT")
    matches = tuple(t for t in catalog.target_index.values() if alias in (t.lane.served, t.lane.provider))
    if explicit_target is not None:
        resolved = resolve_target(explicit_target, catalog)
        if resolved.status is not ResultStatus.OK:
            return resolved
        if resolved.value.descriptor not in matches:
            return reject("ALIAS_TARGET_MISMATCH")
        return Result(ResultStatus.OK, CandidateIdentity(alias, resolved.value))
    if not matches:
        return reject("ALIAS_UNKNOWN", ResultStatus.UNKNOWN)
    if len(matches) != 1:
        return reject("ALIAS_AMBIGUOUS")
    # 한 후보도 Recipe/activation 선택은 아님.
    return Result(ResultStatus.OK, CandidateIdentity(alias, TargetSelection(matches[0], SelectionKind.UNSPECIFIED)))


def installer_default(scope: str, catalog: LegacyCatalog, rules: ProfileRules) -> Result[TargetSelection]:
    """새 설치의 선언 default만. installed/env/recommended 상태를 모르는 resolver fallback 아님."""
    if type(rules) is not ProfileRules or type(catalog) is not LegacyCatalog:
        return reject("PROFILE_INPUT")
    if rules.catalog_source != catalog.provenance:
        return reject("PROFILE_SOURCE_COMMIT", ResultStatus.STALE)
    if scope == "root":
        target, pin = rules.root_default, rules.root_pin
    elif scope == "flash-unsloth":
        target, pin = rules.unsloth_default, rules.unsloth_pin
    else:
        return reject("INSTALLER_DEFAULT_UNSUPPORTED", ResultStatus.UNSUPPORTED)
    result = resolve_target(target, catalog)
    if result.status is not ResultStatus.OK:
        return result
    return Result(ResultStatus.OK, TargetSelection(result.value.descriptor, SelectionKind.LEGACY_DEFAULT, pin))


def resolve_profile(selection: TargetSelection, mode: str, memory_class: str,
                    catalog: LegacyCatalog, rules: ProfileRules) -> Result[LegacyProfile]:
    """명시 mode/class의 선언 projection만; forced class는 physical admission이 아니다."""
    if (type(selection) is not TargetSelection or type(selection.descriptor) is not LegacyTargetDescriptor
            or type(selection.selection_kind) is not SelectionKind or type(catalog) is not LegacyCatalog
            or type(rules) is not ProfileRules):
        return reject("PROFILE_INPUT")
    if rules.catalog_source != catalog.provenance or catalog.target_index.get(selection.descriptor.target) != selection.descriptor:
        return reject("PROFILE_SOURCE_COMMIT", ResultStatus.STALE)
    if selection.selection_kind is SelectionKind.UNSPECIFIED:
        return reject("EXPLICIT_TARGET_REQUIRED", ResultStatus.BLOCKED)
    if type(memory_class) is not str or memory_class not in ("64", "128"):
        return reject("MEMORY_CLASS_UNKNOWN", ResultStatus.UNKNOWN)
    if type(mode) is not str or mode not in ("native", "1m", "64"):
        return reject("CONTEXT_MODE_INPUT")
    context_mode = ContextMode(mode)
    desc = selection.descriptor
    if memory_class == "64" and not desc.declared_fits_64:
        return reject("DECLARED_64_EXCLUDED", ResultStatus.BLOCKED)
    if (context_mode is ContextMode.CLASS_64) != (memory_class == "64" and desc.lane_id == "27b"):
        return reject("CONTEXT_CLASS_MISMATCH")
    key = desc.target if desc.lane_id == "flash-unsloth" else desc.lane_id
    rule = rules.rules.get((key, context_mode))
    if rule is None:
        return reject("PROFILE_UNSUPPORTED", ResultStatus.UNSUPPORTED)
    return Result(ResultStatus.OK, LegacyProfile(desc.target, context_mode, memory_class,
        selection.selection_kind, rule.context_tokens, rule.concurrency, rule.source,
        rule.completeness, catalog.provenance))


def check_recipe_context(profile: LegacyProfile, serve: dict | MappingProxyType | None) -> Result[LegacyProfile]:
    """검증 성공한 선언의 context_length만 대조; 읽기 실패를 native로 바꾸지 않는다."""
    if type(profile) is not LegacyProfile:
        return reject("PROFILE_INPUT")
    if serve is None:
        return reject("PROFILE_UNAVAILABLE", ResultStatus.UNKNOWN)
    if type(serve) not in (dict, MappingProxyType):
        return reject("PROFILE_INPUT")
    if "context_length" not in serve:
        if profile.context_tokens is None:
            return Result(ResultStatus.OK, profile)
        return reject("CONTEXT_MISSING", ResultStatus.UNKNOWN)
    value = serve["context_length"]
    if type(value) is not int or not 0 < value <= 2**31-1:
        return reject("CONTEXT_VALUE")
    if value != profile.context_tokens:
        return reject("CONTEXT_MISMATCH")
    return Result(ResultStatus.OK, profile)
