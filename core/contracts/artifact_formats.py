"""Trusted, pure format checks; common pin, path, hash and reader stay in identity.

Only a trusted caller constructs a registry. Recipe format names are lookup
keys, never executable module names. No format-specific callback receives a
reader, filesystem path resolver or runtime authority.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from enum import StrEnum
from typing import TYPE_CHECKING, Callable, Mapping

from .recipe import ARTIFACT_ROLES, MAX_BYTES, parse_strict_json

if TYPE_CHECKING:
    from .identity import ArtifactDescriptor, ComponentManifest


MAX_INDEX_BYTES = MAX_BYTES
FORMAT_SCOPES = frozenset({"model", "draft"})


class FormatIssue(StrEnum):
    """Fixed, redacted rejection codes (no callback-supplied raw text)."""
    ARTIFACT_FORMAT = "ARTIFACT_FORMAT"
    INCOMPLETE_SAFETENSORS = "INCOMPLETE_SAFETENSORS"
    INVALID_INDEX_DESCRIPTOR = "INVALID_INDEX_DESCRIPTOR"
    INCOMPLETE_GGUF = "INCOMPLETE_GGUF"
    INVALID_INDEX = "INVALID_INDEX"
    INDEX_SHARD_MISMATCH = "INDEX_SHARD_MISMATCH"
    FORMAT_MANIFEST_INVALID = "FORMAT_MANIFEST_INVALID"
    FORMAT_METADATA_INVALID = "FORMAT_METADATA_INVALID"


ManifestValidator = Callable[["ComponentManifest"], FormatIssue | None]
MetadataValidator = Callable[[bytes, "ComponentManifest", "ArtifactDescriptor"], FormatIssue | None]


@dataclass(frozen=True, slots=True)
class MetadataRule:
    role: str
    max_bytes: int
    validate: MetadataValidator = field(repr=False)

    def __post_init__(self):
        if (type(self.role) is not str or self.role not in ARTIFACT_ROLES
                or type(self.max_bytes) is not int or not 0 < self.max_bytes <= MAX_BYTES
                or not callable(self.validate)):
            raise ValueError("invalid format metadata rule")


@dataclass(frozen=True, slots=True)
class FormatHandler:
    scope: str
    format: str
    roles: frozenset[str]
    validate_manifest: ManifestValidator = field(repr=False)
    metadata: tuple[MetadataRule, ...] = ()

    def __post_init__(self):
        if (type(self.scope) is not str or self.scope not in FORMAT_SCOPES
                or type(self.format) is not str
                or re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", self.format) is None
                or type(self.roles) is not frozenset or not self.roles
                or any(type(role) is not str for role in self.roles)
                or not self.roles <= ARTIFACT_ROLES
                or not callable(self.validate_manifest)
                or type(self.metadata) is not tuple
                or any(type(rule) is not MetadataRule or rule.role not in self.roles
                       for rule in self.metadata)):
            raise ValueError("invalid format handler")
        if len({rule.role for rule in self.metadata}) != len(self.metadata):
            raise ValueError("duplicate format metadata rule")

    def metadata_for(self, role: str) -> MetadataRule | None:
        return next((rule for rule in self.metadata if rule.role == role), None)


@dataclass(frozen=True, slots=True, eq=False)
class ArtifactFormatRegistry:
    """Immutable caller-owned snapshot; only exact (scope, format) matches.

    Identity equality is intentional: transient proof from one explicit
    registry cannot be reused with a different snapshot with the same names.
    """
    entries: tuple[FormatHandler, ...]

    def __post_init__(self):
        if (type(self.entries) is not tuple
                or any(type(entry) is not FormatHandler for entry in self.entries)):
            raise ValueError("invalid format registry")
        if len({(entry.scope, entry.format) for entry in self.entries}) != len(self.entries):
            raise ValueError("duplicate format registration")

    def get(self, scope: str, format: str) -> FormatHandler | None:
        return next((entry for entry in self.entries
                     if (entry.scope, entry.format) == (scope, format)), None)


def _safetensors(component: ComponentManifest) -> FormatIssue | None:
    entries = component.artifacts
    roles = [a.role for a in entries]
    single_roles = {"weights"} if component.scope == "model" else {"weights", "draft"}
    if len(entries) == 1 and roles[0] in single_roles:
        if not entries[0].path.endswith(".safetensors"):
            return FormatIssue.ARTIFACT_FORMAT
        return None
    if (roles.count("index") != 1 or roles.count("shard") < 1
            or set(roles) != {"index", "shard"}):
        return FormatIssue.INCOMPLETE_SAFETENSORS
    for a in entries:
        if a.role == "index":
            if not a.path.endswith(".json") or a.size_bytes > MAX_INDEX_BYTES:
                return FormatIssue.INVALID_INDEX_DESCRIPTOR
        elif not a.path.endswith(".safetensors"):
            return FormatIssue.ARTIFACT_FORMAT
    return None


_SPLIT_GGUF = re.compile(r"(.+)-([0-9]{5})-of-([0-9]{5})\.gguf")


def _gguf(component: ComponentManifest) -> FormatIssue | None:
    entries = component.artifacts
    roles = [a.role for a in entries]
    if any(not a.path.endswith(".gguf") for a in entries):
        return FormatIssue.ARTIFACT_FORMAT
    single_roles = {"weights", "part"} if component.scope == "model" else {"weights", "part", "draft"}
    split = [_SPLIT_GGUF.fullmatch(a.path) for a in entries]
    if len(entries) == 1 and split[0] is None and roles[0] in single_roles:
        return None
    if any(m is None for m in split) or set(roles) != {"part"}:
        return FormatIssue.INCOMPLETE_GGUF
    prefix = split[0][1]
    count = int(split[0][3])
    if (count < 2 or len(entries) != count
            or any(m[1] != prefix or int(m[3]) != count for m in split)
            or {int(m[2]) for m in split} != set(range(1, count + 1))):
        return FormatIssue.INCOMPLETE_GGUF
    return None


def _index_members(raw: bytes, component: ComponentManifest,
                   descriptor: ArtifactDescriptor) -> FormatIssue | None:
    parsed = parse_strict_json(raw)
    if parsed.issue is not None:
        return FormatIssue.INVALID_INDEX
    index = parsed.value.root
    weight_map = index.get("weight_map")
    if (set(index) - {"metadata", "weight_map"} or not isinstance(weight_map, Mapping)
            or not weight_map or ("metadata" in index and not isinstance(index["metadata"], Mapping))):
        return FormatIssue.INVALID_INDEX
    prefix = descriptor.path.rpartition("/")[0]
    prefix = prefix + "/" if prefix else ""
    if any(type(value) is not str for value in weight_map.values()):
        return FormatIssue.INVALID_INDEX
    actual = {prefix + value for value in weight_map.values()}
    expected = {a.path for a in component.artifacts if a.role == "shard"}
    if actual != expected:
        return FormatIssue.INDEX_SHARD_MISMATCH
    return None


_SAFETENSORS_INDEX = MetadataRule("index", MAX_INDEX_BYTES, _index_members)
DEFAULT_FORMAT_REGISTRY = ArtifactFormatRegistry((
    FormatHandler("model", "safetensors", frozenset({"weights", "index", "shard"}),
                  _safetensors, (_SAFETENSORS_INDEX,)),
    FormatHandler("draft", "safetensors", frozenset({"weights", "draft", "index", "shard"}),
                  _safetensors, (_SAFETENSORS_INDEX,)),
    FormatHandler("model", "gguf", frozenset({"weights", "part"}), _gguf),
    FormatHandler("draft", "gguf", frozenset({"weights", "part", "draft"}), _gguf),
))
