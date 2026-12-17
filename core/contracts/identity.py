"""Canonical Recipe identity and read-only, injected artifact verification.

No repository lookup, path opening, download, secret resolution or execution.
A digest identifies a declaration, not permission, availability or readiness.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import re
import unicodedata
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from typing import Iterable, Mapping, Protocol

from .recipe import (
    INT_MAX, INT_MIN, MAX_BYTES, MAX_DEPTH, MAX_NODES, MAX_STRING,
    ExtensionValidators, RecipeBody, Result, ResultStatus, ValidationIssue,
    ValidationPolicy, _SchemaRejected, _model, parse_strict_json,
    validate_recipe_schema,
)

MAX_CHUNK_BYTES = 1024 * 1024
MAX_INDEX_BYTES = MAX_BYTES
_MAPPING_TYPES = (dict, MappingProxyType)


def canonical_json_bytes(value: object) -> bytes:
    """v1 strict canonical JSON for trusted data values, including plan bodies.

    This is serialization, not schema validation. Exact supported Python
    container types only; no custom object hooks or float coercion.
    """
    nodes = 0

    def normalize(item, depth):
        nonlocal nodes
        nodes += 1
        if nodes > MAX_NODES:
            raise ValueError("canonical node limit")
        kind = type(item)
        if item is None or kind is bool:
            return item
        if kind is int:
            if not INT_MIN <= item <= INT_MAX:
                raise ValueError("canonical integer range")
            return item
        if kind is str:
            if (len(item) > MAX_STRING or not unicodedata.is_normalized("NFC", item)
                    or any(0xD800 <= ord(c) <= 0xDFFF for c in item)):
                raise ValueError("canonical string rejected")
            return item
        if kind in _MAPPING_TYPES or kind in (list, tuple):
            if depth >= MAX_DEPTH:
                raise ValueError("canonical depth limit")
            if kind in _MAPPING_TYPES:
                result = {}
                for key, val in item.items():
                    if type(key) is not str:
                        raise ValueError("canonical key type")
                    result[normalize(key, depth + 1)] = normalize(val, depth + 1)
                return result
            return [normalize(val, depth + 1) for val in item]
        raise ValueError("canonical unsupported type")

    raw = json.dumps(normalize(value, 0), sort_keys=True, ensure_ascii=False,
                     separators=(",", ":"), allow_nan=False).encode("utf-8")
    if len(raw) > MAX_BYTES:
        raise ValueError("canonical byte limit")
    return raw


def canonical_bytes(body: RecipeBody) -> bytes:
    """Serialize the complete v1 body. Use parse_recipe on untrusted bytes."""
    if type(body) is not RecipeBody or body.fields.get("canonical_version") != 1:
        raise ValueError("unsupported canonical body")
    return canonical_json_bytes(body.fields)


def _sha(raw: bytes) -> str:
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def recipe_digest(body: RecipeBody) -> str:
    return _sha(canonical_bytes(body))


@dataclass(frozen=True, slots=True)
class ArtifactDescriptor:
    role: str
    path: str
    size_bytes: int
    sha256: str
    revision: str


@dataclass(frozen=True, slots=True)
class ComponentManifest:
    scope: str
    source: Mapping[str, object]
    revision: str
    format: str
    artifacts: tuple[ArtifactDescriptor, ...]


@dataclass(frozen=True, slots=True)
class ArtifactManifest:
    """Identity-bound model declaration, including all auxiliary components."""
    model: Mapping[str, object]
    components: tuple[ComponentManifest, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ValidatedRecipe:
    """Schema, digest and manifest declaration checked; bytes not yet verified."""
    body: RecipeBody
    digest: str
    manifest: ArtifactManifest


class _IdentityRejected(ValueError):
    def __init__(self, code, path, status=ResultStatus.INVALID):
        self.issue = ValidationIssue(code, path, "Recipe identity rejected")
        self.status = status
        super().__init__(code)


def _bad(code, path, status=ResultStatus.INVALID):
    raise _IdentityRejected(code, path, status)


def local_manifest_digest(source: Mapping[str, object], format: str,
                          artifacts: Iterable[Mapping[str, object]]) -> str:
    """Local pin excludes its own manifest_digest and each repeated revision.

    Ordered descriptor list, source root/path/kind and format remain bound.
    """
    payload = {
        "source": {k: v for k, v in source.items() if k != "manifest_digest"},
        "format": format,
        "artifacts": [{k: v for k, v in a.items() if k != "revision"}
                      for a in artifacts],
    }
    return _sha(canonical_json_bytes(payload))


_SPLIT_GGUF = re.compile(r"(.+)-([0-9]{5})-of-([0-9]{5})\.gguf")


def _completeness(component: ComponentManifest, path: str) -> None:
    entries = component.artifacts
    roles = [a.role for a in entries]
    if len({a.path for a in entries}) != len(entries):
        _bad("DUPLICATE_ARTIFACT_PATH", path)
    if any(a.size_bytes == 0 for a in entries):
        _bad("EMPTY_ARTIFACT", path)
    if component.scope in {"tokenizer", "ple", "view"}:
        if any(a.role != component.scope for a in entries):
            _bad("ARTIFACT_ROLE_CONFLICT", path)
        # These auxiliary formats are opaque here; no vendor parsing implied.
        return
    if component.format == "safetensors":
        single_roles = {"weights"} if component.scope == "model" else {"weights", "draft"}
        if len(entries) == 1 and roles[0] in single_roles:
            if not entries[0].path.endswith(".safetensors"):
                _bad("ARTIFACT_FORMAT", path)
            return
        if (roles.count("index") != 1 or roles.count("shard") < 1
                or set(roles) != {"index", "shard"}):
            _bad("INCOMPLETE_SAFETENSORS", path)
        for a in entries:
            if a.role == "index":
                if not a.path.endswith(".json") or a.size_bytes > MAX_INDEX_BYTES:
                    _bad("INVALID_INDEX_DESCRIPTOR", path)
            elif not a.path.endswith(".safetensors"):
                _bad("ARTIFACT_FORMAT", path)
        return
    if component.format == "gguf":
        if any(not a.path.endswith(".gguf") for a in entries):
            _bad("ARTIFACT_FORMAT", path)
        single_roles = {"weights", "part"} if component.scope == "model" else {"weights", "part", "draft"}
        split = [_SPLIT_GGUF.fullmatch(a.path) for a in entries]
        if len(entries) == 1 and split[0] is None and roles[0] in single_roles:
            return
        if any(m is None for m in split) or set(roles) != {"part"}:
            _bad("INCOMPLETE_GGUF", path)
        prefix = split[0][1]
        count = int(split[0][3])
        if (count < 2 or len(entries) != count
                or any(m[1] != prefix or int(m[3]) != count for m in split)
                or {int(m[2]) for m in split} != set(range(1, count + 1))):
            _bad("INCOMPLETE_GGUF", path)
        return
    _bad("UNSUPPORTED_ARTIFACT_FORMAT", path, ResultStatus.UNSUPPORTED)


def _manifest(model: Mapping[str, object], policy: ValidationPolicy) -> ArtifactManifest:
    # Reparse a canonical copy before constructing ports, even for a trusted
    # caller that constructed an ArtifactManifest directly.
    raw = canonical_json_bytes(model)
    parsed = parse_strict_json(raw)
    if parsed.issue is not None:
        _bad("INVALID_MANIFEST", "$.body.model")
    model = parsed.value.root
    _model(model, "$.body.model", policy)
    components = []
    seen = set()
    for scope in ("model", "tokenizer", "draft", "ple", "view"):
        if scope != "model" and scope not in model:
            continue
        item = model if scope == "model" else model[scope]
        loc = "$.body.model" if scope == "model" else "$.body.model." + scope
        source = item["source"]
        revision = item["immutable_revision"]
        if source["kind"] == "owned_local":
            expected = local_manifest_digest(source, item["format"], item["artifacts"])
            if not hmac.compare_digest(revision, expected):
                _bad("LOCAL_MANIFEST_DIGEST_MISMATCH", loc)
        entries = tuple(ArtifactDescriptor(**a) for a in item["artifacts"])
        component = ComponentManifest(scope, source, revision, item["format"], entries)
        _completeness(component, loc)
        for a in entries:
            # Same physical source/path cannot carry conflicting roles, even
            # if an auxiliary descriptor names it. Distinct revisions may share a path.
            if source["kind"] == "repo":
                key = ("repo", source["repo_id"], revision, a.path)
            else:
                key = ("owned_local", source["root_id"], source["relative_path"] + "/" + a.path)
            if key in seen:
                _bad("DUPLICATE_ARTIFACT_PATH", loc)
            seen.add(key)
        components.append(component)
    return ArtifactManifest(model, tuple(components), _sha(raw))


def parse_recipe(raw: bytes, policy: ValidationPolicy,
                 extensions: ExtensionValidators) -> Result[ValidatedRecipe]:
    """Validate untrusted bytes, declaration completeness and optional digest."""
    schema = validate_recipe_schema(raw, policy, extensions)
    if schema.status != ResultStatus.OK:
        return Result(schema.status, issue=schema.issue)
    try:
        body = schema.value.body
        digest = recipe_digest(body)
        if (schema.value.declared_digest is not None
                and not hmac.compare_digest(schema.value.declared_digest, digest)):
            _bad("RECIPE_DIGEST_MISMATCH", "$.declared_digest")
        manifest = _manifest(body.fields["model"], policy)
        return Result(ResultStatus.OK, ValidatedRecipe(body, digest, manifest))
    except (_IdentityRejected, _SchemaRejected) as exc:
        return Result(exc.status, issue=exc.issue)
    except (ValueError, TypeError, RecursionError, UnicodeError):
        return Result(ResultStatus.INVALID,
                      issue=ValidationIssue("CANONICAL_INVALID", "$.body",
                                            "Recipe identity rejected"))


class ArtifactReadState(StrEnum):
    PRESENT = "PRESENT"
    ABSENT = "ABSENT"
    UNKNOWN = "UNKNOWN"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True, slots=True)
class ArtifactRequest:
    scope: str
    source: Mapping[str, object]
    format: str
    descriptor: ArtifactDescriptor


@dataclass(frozen=True, slots=True)
class ArtifactRead:
    state: ArtifactReadState
    observed: ArtifactRequest | None = None
    chunks: Iterable[bytes] = ()


class ArtifactReader(Protocol):
    def read(self, request: ArtifactRequest) -> ArtifactRead:
        """Trusted bounded reader, validated scope, exact observed identity.

        ABSENT/UNKNOWN/BLOCKED are explicit, no fetch or fallback. Provider
        owns root/symlink/no-follow/TOCTOU and closes any underlying handles.
        P1 only uses isolated synthetic readers. For a returned ArtifactRead,
        the verifier owns close() on its chunks and any distinct iterator.
        An unopened generator must not depend on entering its body to release
        resources acquired by read(). Invalid response types remain the
        provider's responsibility.
        """
        ...


@dataclass(frozen=True, slots=True)
class ArtifactCheck:
    manifest_digest: str
    artifact_count: int
    size_bytes: int
    # No readiness, evidence level or hardware scope asserted by byte equality.


def _index_members(raw: bytes, component: ComponentManifest,
                   descriptor: ArtifactDescriptor, loc: str) -> None:
    parsed = parse_strict_json(raw)
    if parsed.issue is not None:
        _bad("INVALID_INDEX", loc)
    index = parsed.value.root
    weight_map = index.get("weight_map")
    if (set(index) - {"metadata", "weight_map"} or not isinstance(weight_map, Mapping)
            or not weight_map or ("metadata" in index and not isinstance(index["metadata"], Mapping))):
        _bad("INVALID_INDEX", loc)
    prefix = descriptor.path.rpartition("/")[0]
    prefix = prefix + "/" if prefix else ""
    if any(type(value) is not str for value in weight_map.values()):
        _bad("INVALID_INDEX", loc)
    actual = {prefix + value for value in weight_map.values()}
    expected = {a.path for a in component.artifacts if a.role == "shard"}
    if actual != expected:
        _bad("INDEX_SHARD_MISMATCH", loc)


def _verify_one(reader: ArtifactReader, component: ComponentManifest,
                descriptor: ArtifactDescriptor, loc: str) -> int:
    req = ArtifactRequest(component.scope, component.source, component.format, descriptor)
    chunks = stream = None
    try:
        response = reader.read(req)
        if type(response) is not ArtifactRead:
            _bad("INVALID_READER_RESPONSE", loc, ResultStatus.FAILED)
        # Claim cleanup ownership before checking status/identity, but never
        # iterate a response whose scope or identity has not been accepted.
        chunks = response.chunks
        if type(response.state) is not ArtifactReadState:
            _bad("INVALID_READER_RESPONSE", loc, ResultStatus.FAILED)
        if response.state == ArtifactReadState.ABSENT:
            _bad("ARTIFACT_ABSENT", loc)
        if response.state == ArtifactReadState.UNKNOWN:
            _bad("ARTIFACT_UNAVAILABLE", loc, ResultStatus.UNKNOWN)
        if response.state == ArtifactReadState.BLOCKED:
            _bad("ARTIFACT_SCOPE_BLOCKED", loc, ResultStatus.BLOCKED)
        if type(response.observed) is not ArtifactRequest or response.observed != req:
            _bad("ARTIFACT_IDENTITY_MISMATCH", loc, ResultStatus.STALE)
        digest = hashlib.sha256()
        size = 0
        index = bytearray() if descriptor.role == "index" else None
        stream = iter(chunks)
        for chunk in stream:
            if type(chunk) is not bytes or not 0 < len(chunk) <= MAX_CHUNK_BYTES:
                _bad("INVALID_ARTIFACT_CHUNK", loc, ResultStatus.FAILED)
            size += len(chunk)
            if size > descriptor.size_bytes:
                _bad("ARTIFACT_SIZE_MISMATCH", loc)
            digest.update(chunk)
            if index is not None:
                index.extend(chunk)
        if size != descriptor.size_bytes:
            _bad("ARTIFACT_SIZE_MISMATCH", loc)
        if not hmac.compare_digest(digest.hexdigest(), descriptor.sha256):
            _bad("ARTIFACT_HASH_MISMATCH", loc)
        if index is not None:
            _index_members(bytes(index), component, descriptor, loc)
        return size
    except _IdentityRejected:
        raise
    except OSError:
        _bad("ARTIFACT_UNAVAILABLE", loc, ResultStatus.UNKNOWN)
    except Exception:
        _bad("ARTIFACT_READER_FAILED", loc, ResultStatus.FAILED)
    finally:
        # Release both distinct resources, including pre-iteration rejection
        # and iter() failure. A close failure must not escape as a raw error
        # or prevent attempting to close the other resource.
        cleanup_failed = False
        resources = (stream,) if stream is chunks else (stream, chunks)
        for resource in resources:
            if resource is None:
                continue
            try:
                close = getattr(resource, "close", None)
                if callable(close):
                    close()
            except Exception:
                cleanup_failed = True
        if cleanup_failed:
            _bad("ARTIFACT_READER_CLOSE_FAILED", loc, ResultStatus.FAILED)


def verify_artifacts(manifest: ArtifactManifest, reader: ArtifactReader,
                     policy: ValidationPolicy) -> Result[ArtifactCheck]:
    """Recheck declaration/scope before any reader call, then hash streamed bytes.

    An OK only means the injected reader supplied matching scoped bytes.
    It never proves model rights, actual device compatibility or readiness.
    """
    try:
        if type(manifest) is not ArtifactManifest:
            _bad("INVALID_MANIFEST", "$.body.model")
        checked = _manifest(manifest.model, policy)
        if checked != manifest:
            _bad("MANIFEST_IDENTITY_MISMATCH", "$.body.model")
        count = size = 0
        for i, component in enumerate(checked.components):
            for j, descriptor in enumerate(component.artifacts):
                loc = f"$.manifest.components[{i}].artifacts[{j}]"
                size += _verify_one(reader, component, descriptor, loc)
                count += 1
        return Result(ResultStatus.OK, ArtifactCheck(checked.digest, count, size))
    except (_IdentityRejected, _SchemaRejected) as exc:
        return Result(exc.status, issue=exc.issue)
    except (ValueError, TypeError, RecursionError, UnicodeError):
        return Result(ResultStatus.INVALID,
                      issue=ValidationIssue("INVALID_MANIFEST", "$.body.model",
                                            "Recipe identity rejected"))
