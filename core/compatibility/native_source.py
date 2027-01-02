"""Read-only P1 projection of the Recipe already parsed by Alzeo's native reader.

This is a declaration adapter, not a second recipe parser or a launch provider.
It deliberately has no artifact manifest, served alias or runtime generation.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from core.contracts.engine import BackendKind, EngineDescriptor
from core.contracts.recipe import Result, ResultStatus, ValidationIssue

_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,31}")
_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9_][A-Za-z0-9_.-]*")
_REV = re.compile(r"[0-9a-f]{40}")
_IMAGE = re.compile(r"[^\s@]+@sha256:([0-9a-f]{64})")
_NATIVE_IMAGE = re.compile(r"[a-z0-9][a-z0-9._/-]*(:[A-Za-z0-9._-]+|@sha256:[0-9a-f]{64})")


def native_image_descriptor(image: str, family: str) -> EngineDescriptor | None:
    """Typed declaration only when the image reference itself contains a digest."""
    if type(image) is not str or type(family) is not str:
        return None
    pin = _IMAGE.fullmatch(image)
    if pin is None:
        return None
    return EngineDescriptor(family, "native-1", "linux-arm64", BackendKind.IMAGE,
                            "sha256:" + pin.group(1))


def _reject(code: str, status: ResultStatus = ResultStatus.INVALID):
    return Result(status, issue=ValidationIssue(code, "$.native", "Native source binding rejected"))


@dataclass(frozen=True, slots=True)
class RepoRevision:
    repo: str
    revision: str

    def __post_init__(self):
        if (type(self.repo) is not str or _REPO.fullmatch(self.repo) is None
                or type(self.revision) is not str or _REV.fullmatch(self.revision) is None):
            raise ValueError("NATIVE_REPO_REVISION")


@dataclass(frozen=True, slots=True)
class NativeSourceBinding:
    selection_id: str
    lane: str
    model: RepoRevision
    drafter_relation: str
    drafter: RepoRevision | None
    engine: EngineDescriptor | None

    def public(self) -> dict:
        """JSON-safe declaration consumed by the native Cockpit Recipe row."""
        engine = self.engine
        return {
            "scope": "native_source_declaration", "selection_id": self.selection_id,
            "lane": self.lane,
            "model": {"repo": self.model.repo, "revision": self.model.revision},
            "drafter_relation": self.drafter_relation,
            "drafter": ({"repo": self.drafter.repo, "revision": self.drafter.revision}
                        if self.drafter else None),
            "engine": ({"family": engine.family, "adapter_version": engine.adapter_version,
                        "platform": engine.platform, "backend_kind": engine.backend_kind.value,
                        "backend_digest": engine.backend_digest, "engine_digest": engine.engine_digest}
                       if engine else None),
            "artifact_selection_complete": False, "generation_bound": False,
        }


def bind_native(recipe: Mapping[str, object]) -> Result[NativeSourceBinding]:
    """Copy native validated source values into immutable P1 types, without I/O.

    The caller retains Alzeo's validate() as the full native schema gate. This
    function also rejects malformed source fields if used independently.
    """
    try:
        if not isinstance(recipe, Mapping):
            return _reject("NATIVE_RECIPE_TYPE")
        name, lane = recipe.get("id"), recipe.get("lane")
        if (type(name) is not str or _ID.fullmatch(name) is None
                or lane not in ("27b", "flash")):
            return _reject("NATIVE_SELECTION")
        model = recipe["model"]
        if not isinstance(model, Mapping):
            return _reject("NATIVE_MODEL")
        source = RepoRevision(model["repo"], model["revision"])
        dr = recipe.get("drafter") or {"algorithm": "none"}
        if not isinstance(dr, Mapping):
            return _reject("NATIVE_DRAFTER")
        algorithm = dr.get("algorithm")
        if algorithm == "DFLASH":
            draft = RepoRevision(dr["repo"], dr["revision"])
            relation = "separate_revision"
        elif algorithm == "NEXTN" and dr.get("repo") in (None, "") and dr.get("revision") in (None, ""):
            draft, relation = None, "model_revision"
        elif algorithm == "none" and dr.get("repo") in (None, "") and dr.get("revision") in (None, ""):
            draft, relation = None, "none"
        else:
            return _reject("NATIVE_DRAFTER_RELATION")
        engine = recipe["engine"]
        if not isinstance(engine, Mapping) or engine.get("family") != "sglang":
            return _reject("NATIVE_ENGINE")
        image = engine.get("image")
        if (type(image) is not str or _NATIVE_IMAGE.fullmatch(image) is None
                or image.endswith(":latest")):
            return _reject("NATIVE_IMAGE")
        descriptor = native_image_descriptor(image, "sglang")
        return Result(ResultStatus.OK, NativeSourceBinding(name, lane, source, relation, draft, descriptor))
    except (KeyError, TypeError, ValueError):
        return _reject("NATIVE_SOURCE_INVALID")


@dataclass(frozen=True, slots=True)
class NativeSourceProvider:
    """Alias index of the same built-ins the native Recipe reader returned."""
    bindings: Mapping[str, NativeSourceBinding]

    def resolve(self, selection_id: str) -> Result[NativeSourceBinding]:
        if type(selection_id) is not str or _ID.fullmatch(selection_id) is None:
            return _reject("NATIVE_SELECTION")
        value = self.bindings.get(selection_id)
        return Result(ResultStatus.OK, value) if value else _reject("NATIVE_SELECTION_UNKNOWN", ResultStatus.UNKNOWN)


def load_native_source_provider(recipes: tuple[Mapping[str, object], ...]) -> Result[NativeSourceProvider]:
    """Keep caller order, reject duplicate IDs, and never synthesize a default."""
    if type(recipes) is not tuple or not recipes:
        return _reject("NATIVE_PROVIDER_INPUT")
    bindings: dict[str, NativeSourceBinding] = {}
    for recipe in recipes:
        result = bind_native(recipe)
        if result.status is not ResultStatus.OK:
            return result
        binding = result.value
        if binding.selection_id in bindings:
            return _reject("NATIVE_SELECTION_DUPLICATE", ResultStatus.BLOCKED)
        bindings[binding.selection_id] = binding
    return Result(ResultStatus.OK, NativeSourceProvider(MappingProxyType(bindings)))
