"""Recipe 입력의 엄격한 JSON 경계. 구문 성공은 schema/운영 수용이 아니다."""

from __future__ import annotations

import json
import re
import unicodedata
from decimal import Decimal
from dataclasses import dataclass, field
from types import MappingProxyType
from enum import StrEnum
from typing import TYPE_CHECKING, Generic, Mapping, Protocol, TypeVar

if TYPE_CHECKING:
    from .artifact_formats import ArtifactFormatRegistry

MAX_BYTES = 1024 * 1024
MAX_DEPTH = 32
MAX_NODES = 100_000
MAX_STRING = 65_536
INT_MIN = -(2**63)
INT_MAX = 2**63 - 1
DECIMAL_TEXT = re.compile(r"(?:0|[1-9][0-9]*)(?:\.[0-9]*[1-9])?")


@dataclass(frozen=True, slots=True)
class ValidationIssue:
    code: str
    field_path: str
    safe_message: str


@dataclass(frozen=True, slots=True)
class ParsedDocument:
    """구문 검증된 snapshot. ValidatedRecipe 또는 실행 권한이 아님."""
    root: Mapping[str, object]


@dataclass(frozen=True, slots=True)
class JsonResult:
    value: ParsedDocument | None
    issue: ValidationIssue | None


class _Rejected(ValueError):
    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


def _reject(code: str) -> None:
    raise _Rejected(code)


def _integer(token: str) -> int:
    # int() 자체의 환경별 digit 제한에 의존하지 않는다.
    if len(token.lstrip("-")) > 19:
        _reject("INTEGER_RANGE")
    value = int(token)
    if not INT_MIN <= value <= INT_MAX:
        _reject("INTEGER_RANGE")
    return value


def _noninteger(_: str) -> None:
    _reject("NON_INTEGER_NUMBER")


def _pairs(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            _reject("DUPLICATE_KEY")
        result[key] = value
    return result


def _string(value: str) -> str:
    if len(value) > MAX_STRING:
        _reject("STRING_LIMIT")
    if any(0xD800 <= ord(c) <= 0xDFFF for c in value):
        _reject("INVALID_UNICODE")
    if not unicodedata.is_normalized("NFC", value):
        _reject("NON_NFC")
    return value


def _depth_guard(text: str) -> None:
    """decoder 재귀 진입 전에 문자열 밖 container 깊이를 제한한다."""
    depth = 0
    quoted = escaped = False
    for char in text:
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
        elif char == '"':
            quoted = True
        elif char in "[{":
            depth += 1
            if depth > MAX_DEPTH:
                _reject("DEPTH_LIMIT")
        elif char in "]}":
            depth -= 1
            if depth < 0:
                _reject("INVALID_JSON")


def _freeze(root: object) -> object:
    count = 0

    def visit(value: object) -> object:
        nonlocal count
        count += 1
        if count > MAX_NODES:
            _reject("NODE_LIMIT")
        if isinstance(value, dict):
            # 키도 aggregate node 및 문자열 제한에 포함한다.
            return MappingProxyType({visit(k): visit(v) for k, v in value.items()})
        if isinstance(value, list):
            return tuple(visit(v) for v in value)
        if isinstance(value, str):
            return _string(value)
        return value

    return visit(root)


def parse_strict_json(raw: bytes) -> JsonResult:
    """UTF-8 bytes만 수용하고 입력 원문/키/값을 오류에 노출하지 않는다."""
    try:
        if type(raw) is not bytes:
            _reject("INPUT_TYPE")
        if len(raw) > MAX_BYTES:
            _reject("INPUT_LIMIT")
        text = raw.decode("utf-8", errors="strict")
        if text.startswith("\ufeff"):
            _reject("INVALID_JSON")
        _depth_guard(text)
        root = json.loads(
            text, object_pairs_hook=_pairs, parse_int=_integer,
            parse_float=_noninteger, parse_constant=_noninteger,
        )
        if not isinstance(root, dict):
            _reject("ROOT_TYPE")
        return JsonResult(ParsedDocument(_freeze(root)), None)
    except _Rejected as exc:
        code = exc.code
    except UnicodeError:
        code = "INVALID_UNICODE"
    except RecursionError:
        code = "DEPTH_LIMIT"
    except ValueError:
        code = "INVALID_JSON"
    return JsonResult(None, ValidationIssue(code, "$", "Recipe JSON input rejected"))


# 2B: strict schema boundary; digest comparison belongs to identity (step 3).
# These values describe a candidate, never authority to resolve secrets or run an engine.

T = TypeVar("T")


class ResultStatus(StrEnum):
    OK = "OK"
    INVALID = "INVALID"
    UNSUPPORTED = "UNSUPPORTED"
    UNKNOWN = "UNKNOWN"
    STALE = "STALE"
    BLOCKED = "BLOCKED"
    FAILED = "FAILED"


@dataclass(frozen=True, slots=True)
class Result(Generic[T]):
    status: ResultStatus
    value: T | None = None
    issue: ValidationIssue | None = None


@dataclass(frozen=True, slots=True)
class RecipeBody:
    """Schema-checked immutable data; not a resolved or activated recipe."""
    fields: Mapping[str, object]


@dataclass(frozen=True, slots=True)
class SchemaRecipe:
    """Declared digest is only syntax-checked here; identity must compare it."""
    body: RecipeBody
    declared_digest: str | None


@dataclass(frozen=True, slots=True)
class ValueRule:
    """Trusted policy rule for a typed option/env value, never raw passthrough."""
    kind: str  # integer, boolean, enum, reference, bounded decimal string
    choices: tuple[str, ...] = ()
    minimum: int = 0
    maximum: int = INT_MAX
    decimal_minimum: str | None = None
    decimal_maximum: str | None = None

    def __post_init__(self):
        object.__setattr__(self, "choices", tuple(self.choices))
        if self.kind == "decimal":
            bounds = (self.decimal_minimum, self.decimal_maximum)
            if (any(type(s) is not str or len(s) > 32 or DECIMAL_TEXT.fullmatch(s) is None for s in bounds)
                    or Decimal(bounds[0]) > Decimal(bounds[1])):
                raise ValueError("decimal policy requires canonical, ordered bounds")
        elif self.decimal_minimum is not None or self.decimal_maximum is not None:
            raise ValueError("decimal bounds require a decimal rule")


@dataclass(frozen=True, slots=True)
class ValidationPolicy:
    """Caller-owned allowlists. Never construct these from an imported recipe."""
    trust_classes: frozenset[str] = frozenset({"synthetic"})
    roots: frozenset[str] = frozenset()
    mount_pairs: frozenset[tuple[str, str]] = frozenset()
    executables: frozenset[tuple[str, str]] = frozenset()
    literals: frozenset[tuple[str, str]] = frozenset()
    options: tuple[tuple[str, str, ValueRule], ...] = ()
    env: tuple[tuple[str, str, ValueRule], ...] = ()
    secret_refs: frozenset[str] = frozenset()
    platforms: frozenset[str] = frozenset()
    bind_policies: frozenset[str] = frozenset({"loopback"})
    orchestration_policies: frozenset[str] = frozenset()
    gpu_modes: frozenset[str] = frozenset({"exclusive"})
    # None selects the existing built-ins. An explicit snapshot is trusted,
    # transient configuration, not part of a Recipe or canonical identity.
    format_registry: ArtifactFormatRegistry | None = field(default=None, repr=False)

    def __post_init__(self):
        for name in ("trust_classes", "roots", "secret_refs", "platforms",
                     "bind_policies", "orchestration_policies", "gpu_modes"):
            object.__setattr__(self, name, frozenset(getattr(self, name)))
        for name in ("mount_pairs", "executables", "literals"):
            object.__setattr__(self, name,
                               frozenset(tuple(x) for x in getattr(self, name)))
        for name in ("options", "env"):
            rules = tuple(tuple(x) for x in getattr(self, name))
            if len({x[:2] for x in rules}) != len(rules):
                raise ValueError("duplicate policy rule")
            object.__setattr__(self, name, rules)


class ExtensionValidator(Protocol):
    def __call__(self, body: RecipeBody) -> bool:
        """Trusted pure callback: exactly True iff all extension data is valid."""
        ...


@dataclass(frozen=True, slots=True)
class ExtensionValidators:
    entries: tuple[tuple[str, int, ExtensionValidator], ...] = ()

    def __post_init__(self):
        entries = tuple(tuple(x) for x in self.entries)
        if len({x[:2] for x in entries}) != len(entries):
            raise ValueError("duplicate extension validator")
        object.__setattr__(self, "entries", entries)

    def get(self, family: str, version: int) -> ExtensionValidator | None:
        return next((fn for f, v, fn in self.entries
                     if (f, v) == (family, version)), None)


class _SchemaRejected(ValueError):
    def __init__(self, code: str, path: str,
                 status: ResultStatus = ResultStatus.INVALID):
        self.issue = ValidationIssue(code, path, "Recipe schema input rejected")
        self.status = status
        super().__init__(code)


def _bad(code: str, path: str,
         status: ResultStatus = ResultStatus.INVALID) -> None:
    raise _SchemaRejected(code, path, status)


def _obj(value, path, required, optional=()):
    if not isinstance(value, Mapping):
        _bad("OBJECT_TYPE", path)
    if set(value) - set(required) - set(optional):
        # Unknown key may contain a secret. Use only the known parent path.
        _bad("UNKNOWN_FIELD", path)
    if set(required) - set(value):
        _bad("MISSING_FIELD", path)
    return value


def _array(value, path, *, nonempty=False):
    if type(value) is not tuple:
        _bad("ARRAY_TYPE", path)
    if nonempty and not value:
        _bad("EMPTY_ARRAY", path)
    return value


def _int(value, path, lo=0, hi=INT_MAX):
    if type(value) is not int:
        _bad("INTEGER_TYPE", path)
    if not lo <= value <= hi:
        _bad("INTEGER_RANGE", path)
    return value


def _bool(value, path):
    if type(value) is not bool:
        _bad("BOOLEAN_TYPE", path)
    return value


def _pattern(value, path, pattern):
    if type(value) is not str or re.fullmatch(pattern, value) is None:
        _bad("INVALID_IDENTIFIER", path)
    return value


def _id(value, path):
    return _pattern(value, path, r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}")


def _enum(value, path, choices, *, blocked=False):
    if type(value) is not str or value not in choices:
        _bad("POLICY_DENIED" if blocked else "INVALID_ENUM", path,
             ResultStatus.BLOCKED if blocked else ResultStatus.INVALID)
    return value


def _pin(value, path):
    return _pattern(value, path, r"(?:[0-9a-f]{40}|[0-9a-f]{64})")


def _digest(value, path):
    return _pattern(value, path, r"sha256:[0-9a-f]{64}")


def _path(value, path):
    # Portable logical relative path; actual symlink/ownership is a later port.
    if type(value) is not str or not 1 <= len(value) <= 4096:
        _bad("UNSAFE_PATH", path)
    if any(not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]{0,254}", part)
           or part.endswith(".") for part in value.split("/")):
        _bad("UNSAFE_PATH", path)
    return value


def _source(value, path, policy):
    if not isinstance(value, Mapping):
        _bad("OBJECT_TYPE", path)
    kind = _enum(value.get("kind"), path+".kind", {"repo", "owned_local"})
    if kind == "repo":
        _obj(value, path, ("kind", "repo_id"))
        _pattern(value["repo_id"], path+".repo_id",
                 r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}/[A-Za-z0-9][A-Za-z0-9_.-]{0,95}")
    else:
        _obj(value, path, ("kind", "root_id", "relative_path", "manifest_digest"))
        _enum(value["root_id"], path+".root_id", policy.roots, blocked=True)
        _path(value["relative_path"], path+".relative_path")
        _digest(value["manifest_digest"], path+".manifest_digest")
    return kind


ARTIFACT_ROLES = frozenset({"index", "shard", "part", "weights", "tokenizer",
                            "draft", "ple", "view", "mmproj"})


def _model(value, path, policy, *, auxiliary=False):
    required = ("source", "immutable_revision", "format", "artifacts")
    optional = ()
    if not auxiliary:
        required += ("quantization",)
        optional = ("tokenizer", "draft", "ple", "view")
    _obj(value, path, required, optional)
    kind = _source(value["source"], path+".source", policy)
    revision = value["immutable_revision"]
    if kind == "repo":
        _pin(revision, path+".immutable_revision")
    else:
        _digest(revision, path+".immutable_revision")
        if revision != value["source"]["manifest_digest"]:
            _bad("MANIFEST_PIN_MISMATCH", path+".immutable_revision")
    _id(value["format"], path+".format")
    if not auxiliary:
        _id(value["quantization"], path+".quantization")
    for i, item in enumerate(_array(value["artifacts"], path+".artifacts", nonempty=True)):
        loc = f"{path}.artifacts[{i}]"
        _obj(item, loc, ("role", "path", "size_bytes", "sha256", "revision"))
        _enum(item["role"], loc+".role", ARTIFACT_ROLES)
        _path(item["path"], loc+".path")
        _int(item["size_bytes"], loc+".size_bytes")
        _pattern(item["sha256"], loc+".sha256", r"[0-9a-f]{64}")
        if item["revision"] != revision:
            _bad("ARTIFACT_PIN_MISMATCH", loc+".revision")
    # Completeness, uniqueness, manifest digest and byte integrity: step 3.
    for key in optional:
        if key in value:
            _model(value[key], path+"."+key, policy, auxiliary=True)


def _engine(value, path, policy):
    _obj(value, path, ("family", "adapter_version", "platform"),
         ("image_digest", "native_runtime_digest"))
    family = _id(value["family"], path+".family")
    _id(value["adapter_version"], path+".adapter_version")
    _enum(value["platform"], path+".platform", policy.platforms, blocked=True)
    present = [key for key in ("image_digest", "native_runtime_digest") if key in value]
    if len(present) != 1:
        _bad("ENGINE_IDENTITY_UNION", path)
    _digest(value[present[0]], path+"."+present[0])
    return family


def _selection(value, path):
    _obj(value, path, ("mode",), ("value",))
    mode = _enum(value["mode"], path+".mode", {"numeric", "native", "default"})
    if mode == "numeric":
        if "value" not in value:
            _bad("MISSING_FIELD", path)
        _int(value["value"], path+".value", 1)
    elif "value" in value:
        _bad("UNEXPECTED_VALUE", path)


def _rule(rules, family, name, path):
    for f, key, rule in rules:
        if (f, key) == (family, name):
            return rule
    _bad("POLICY_DENIED", path, ResultStatus.BLOCKED)


def _typed_value(value, rule, path, *, env=False):
    if rule.kind == "integer":
        _int(value, path, rule.minimum, rule.maximum)
    elif rule.kind == "decimal" and not env:
        # v1 JSON stays integer-only. A caller-owned rule accepts a canonical
        # decimal string for native flags without quantizing or parsing a float.
        if type(value) is not str or len(value) > 32 or DECIMAL_TEXT.fullmatch(value) is None:
            _bad("DECIMAL_FORMAT", path)
        if not Decimal(rule.decimal_minimum) <= Decimal(value) <= Decimal(rule.decimal_maximum):
            _bad("DECIMAL_RANGE", path)
    elif rule.kind == "boolean":
        _bool(value, path)
    elif rule.kind == "enum":
        _enum(value, path, rule.choices, blocked=True)
    elif rule.kind == "reference" and not env:
        # Symbolic references to reviewed body fields, not path/string injection.
        _enum(value, path, rule.choices, blocked=True)
        _enum(value, path, {"model", "model_revision", "first_part", "draft",
                             "served_alias", "context", "concurrency"})
    else:
        _bad("UNSUPPORTED_RULE", path, ResultStatus.BLOCKED)


def _settings(value, path, policy, family):
    _obj(value, path, ("context_tokens", "concurrency", "served_alias", "argv",
                      "env", "mounts", "port", "bind_policy", "secret_refs"))
    for key in ("context_tokens", "concurrency"):
        _selection(value[key], path+"."+key)
    _id(value["served_alias"], path+".served_alias")
    _int(value["port"], path+".port", 1, 65535)
    _enum(value["bind_policy"], path+".bind_policy", policy.bind_policies, blocked=True)
    args = _array(value["argv"], path+".argv", nonempty=True)
    seen_options = set()
    for i, token in enumerate(args):
        loc = f"{path}.argv[{i}]"
        _obj(token, loc, ("kind", "value"), ("name",))
        kind = _enum(token["kind"], loc+".kind",
                     {"executable", "literal", "option", "reference"})
        if (i == 0) != (kind == "executable"):
            _bad("EXECUTABLE_POSITION", loc)
        if kind == "option":
            name = _pattern(token.get("name"), loc+".name", r"-{1,2}[A-Za-z][A-Za-z0-9_-]*")
            # Hard-deny remote-code and credential-related flags independently of policy.
            flag = name.lstrip("-").lower().replace("_", "-")
            if flag in {"trust-remote-code", "remote-code", "api-key", "api-key-file",
                        "token", "password", "secret", "hook", "shell"}:
                _bad("UNSAFE_OPTION", loc, ResultStatus.BLOCKED)
            if name in seen_options:
                _bad("DUPLICATE_OPTION", loc)
            seen_options.add(name)
            _typed_value(token["value"], _rule(policy.options, family, name, loc), loc+".value")
        else:
            if "name" in token:
                _bad("UNEXPECTED_FIELD", loc)
            if kind == "reference":
                _enum(token["value"], loc+".value",
                      {"model", "model_revision", "first_part", "draft",
                       "served_alias", "context", "concurrency"})
                # Positional reference must itself be approved by the caller.
                allowed = policy.literals
            else:
                _id(token["value"], loc+".value")
                allowed = policy.executables if kind == "executable" else policy.literals
            if (family, token["value"]) not in allowed:
                _bad("POLICY_DENIED", loc, ResultStatus.BLOCKED)
    # Env names are policy-selected; no arbitrary text or credentials.
    env = value["env"]
    if not isinstance(env, Mapping):
        _bad("OBJECT_TYPE", path+".env")
    for name, item in env.items():
        loc = path+".env"
        _pattern(name, loc, r"[A-Z_][A-Z0-9_]{0,63}")
        if any(mark in name for mark in ("TOKEN", "SECRET", "PASSWORD", "API_KEY", "CREDENTIAL",
                                         "PRELOAD", "PYTHONPATH")):
            _bad("UNSAFE_ENV", loc, ResultStatus.BLOCKED)
        _typed_value(item, _rule(policy.env, family, name, loc), loc, env=True)
    targets = set()
    for i, mount in enumerate(_array(value["mounts"], path+".mounts")):
        loc = f"{path}.mounts[{i}]"
        _obj(mount, loc, ("root_id", "relative_path", "target_id", "read_only"))
        root = _enum(mount["root_id"], loc+".root_id", policy.roots, blocked=True)
        target = _id(mount["target_id"], loc+".target_id")
        _path(mount["relative_path"], loc+".relative_path")
        if not _bool(mount["read_only"], loc+".read_only") or (root, target) not in policy.mount_pairs:
            _bad("MOUNT_DENIED", loc, ResultStatus.BLOCKED)
        if target in targets:
            _bad("DUPLICATE_MOUNT", loc)
        targets.add(target)
    refs = _array(value["secret_refs"], path+".secret_refs")
    for ref in refs:
        _enum(ref, path+".secret_refs", policy.secret_refs, blocked=True)
    if len(set(refs)) != len(refs):
        _bad("DUPLICATE_SECRET_REF", path+".secret_refs")


RESOURCE_UNITS = MappingProxyType({
    "weights": "bytes", "kv": "bytes", "recurrent": "bytes", "draft": "bytes",
    "graph": "bytes", "ple": "bytes", "ats": "bytes", "host": "bytes",
    "disk": "bytes", "transient": "bytes", "os_reserve": "bytes",
    "context": "tokens", "slots": "slots", "gmu": "basis_points",
})


def _resources(value, path):
    _obj(value, path, ("policy", "estimates"))
    _enum(value["policy"], path+".policy", {"fixed", "adaptive", "profiled"})
    estimates = _obj(value["estimates"], path+".estimates", (), RESOURCE_UNITS)
    for key, item in estimates.items():
        loc = path+".estimates."+key
        _obj(item, loc, ("state", "value", "unit", "source_id"))
        _enum(item["unit"], loc+".unit", {RESOURCE_UNITS[key]})
        state = _enum(item["state"], loc+".state", {"estimated", "unavailable"})
        _id(item["source_id"], loc+".source_id")
        if state == "unavailable":
            if item["value"] is not None:
                _bad("UNKNOWN_VALUE", loc)
        else:
            _int(item["value"], loc+".value", 0, 10000 if key == "gmu" else INT_MAX)


CAPABILITIES = ("generation", "streaming", "tools", "embeddings", "vision",
                "speculative_decoding", "ple", "context", "logprobs")


def _body(value, policy, extensions):
    path = "$.body"
    _obj(value, path, ("schema_version", "canonical_version", "recipe_id", "revision",
                      "trust_class", "provenance", "model", "engine", "settings",
                      "resources", "capabilities", "orchestration", "verification_plan",
                      "extensions"))
    for key in ("schema_version", "canonical_version"):
        if _int(value[key], path+"."+key, 1) != 1:
            _bad("UNSUPPORTED_VERSION", path+"."+key, ResultStatus.UNSUPPORTED)
    _id(value["recipe_id"], path+".recipe_id")
    _id(value["revision"], path+".revision")
    _enum(value["trust_class"], path+".trust_class", policy.trust_classes, blocked=True)
    provenance = _obj(value["provenance"], path+".provenance",
                      ("source_id", "source_revision"))
    _id(provenance["source_id"], path+".provenance.source_id")
    _pin(provenance["source_revision"], path+".provenance.source_revision")
    _model(value["model"], path+".model", policy)
    family = _engine(value["engine"], path+".engine", policy)
    _settings(value["settings"], path+".settings", policy, family)
    _resources(value["resources"], path+".resources")
    cap = _obj(value["capabilities"], path+".capabilities", ("kind", "version", *CAPABILITIES))
    _id(cap["kind"], path+".capabilities.kind")
    _int(cap["version"], path+".capabilities.version", 1)
    for key in CAPABILITIES:
        _enum(cap[key], path+".capabilities."+key, {"SUPPORTED", "UNSUPPORTED", "UNKNOWN"})
    orch = _obj(value["orchestration"], path+".orchestration", ("policy_id", "gpu_mode"))
    _enum(orch["policy_id"], path+".orchestration.policy_id",
          policy.orchestration_policies, blocked=True)
    _enum(orch["gpu_mode"], path+".orchestration.gpu_mode", policy.gpu_modes, blocked=True)
    plan = _obj(value["verification_plan"], path+".verification_plan",
                ("plan_id", "test_version", "required_levels"))
    _id(plan["plan_id"], path+".verification_plan.plan_id")
    _id(plan["test_version"], path+".verification_plan.test_version")
    levels = _array(plan["required_levels"], path+".verification_plan.required_levels", nonempty=True)
    for level in levels:
        _int(level, path+".verification_plan.required_levels", 0, 8)
    if len(set(levels)) != len(levels):
        _bad("DUPLICATE_LEVEL", path+".verification_plan.required_levels")
    ext = _obj(value["extensions"], path+".extensions", ("family", "schema_version", "data"))
    if ext["family"] != family:
        _bad("EXTENSION_FAMILY_MISMATCH", path+".extensions.family")
    version = _int(ext["schema_version"], path+".extensions.schema_version", 1)
    if not isinstance(ext["data"], Mapping):
        _bad("OBJECT_TYPE", path+".extensions.data")
    validator = extensions.get(family, version)
    if validator is None:
        _bad("UNSUPPORTED_EXTENSION", path+".extensions", ResultStatus.UNSUPPORTED)
    body = RecipeBody(value)
    try:
        accepted = validator(body)
    except Exception:
        # A trusted callback error is not a successful validation or a raw log.
        _bad("EXTENSION_FAILED", path+".extensions", ResultStatus.FAILED)
    if accepted is not True:
        _bad("EXTENSION_INVALID", path+".extensions")
    return body


def validate_recipe_schema(raw: bytes, policy: ValidationPolicy,
                           extensions: ExtensionValidators) -> Result[SchemaRecipe]:
    """Validate data and policy only, before canonical digest/manifest verification.

    Extension callbacks and policy are trusted injected configuration, never
    selected by imported code. No I/O, secret resolution or fallback here.
    """
    parsed = parse_strict_json(raw)
    if parsed.issue is not None:
        return Result(ResultStatus.INVALID, issue=parsed.issue)
    try:
        envelope = _obj(parsed.value.root, "$", ("body",), ("declared_digest",))
        declared = envelope.get("declared_digest")
        if "declared_digest" in envelope:
            _digest(declared, "$.declared_digest")
        body = _body(envelope["body"], policy, extensions)
        return Result(ResultStatus.OK, SchemaRecipe(body, declared))
    except _SchemaRejected as exc:
        return Result(exc.status, issue=exc.issue)
