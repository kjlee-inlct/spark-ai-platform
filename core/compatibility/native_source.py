"""Read-only P1 projection of the Recipe already parsed by Alzeo's native reader.

This is a declaration adapter, not a second recipe parser or a launch provider.
It deliberately has no artifact manifest or runtime generation. A served alias
can only be read from the installed invocation and checked against an engine reply.
"""
from __future__ import annotations

import re
import math
from dataclasses import dataclass
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Mapping

from core.contracts.engine import BackendKind, EngineDescriptor, SampleTime, freshness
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


def installed_source_matches(binding: NativeSourceBinding, installed: Mapping[str, object] | None) -> bool:
    """Exact declared source relationship, not a proof of what a process loaded."""
    if not isinstance(installed, Mapping) or binding.engine is None:
        return False
    model, drafter, engine = (installed.get(k) for k in ("model", "drafter", "engine"))
    if not all(isinstance(part, Mapping) for part in (model, drafter, engine)):
        return False
    expected_drafter = {"separate_revision": "DFLASH", "model_revision": "NEXTN",
                        "none": "none"}[binding.drafter_relation]
    if (model.get("repo") != binding.model.repo or model.get("revision") != binding.model.revision
            or engine.get("family") != binding.engine.family
            or engine.get("image") is None
            or native_image_descriptor(engine["image"], binding.engine.family) != binding.engine
            or drafter.get("algorithm") != expected_drafter):
        return False
    if binding.drafter_relation == "separate_revision":
        if drafter.get("repo") != binding.drafter.repo or drafter.get("revision") != binding.drafter.revision:
            return False
    elif drafter.get("repo") not in (None, "") or drafter.get("revision") not in (None, ""):
        return False
    return True


def declared_native_inputs(binding: NativeSourceBinding, installed: Mapping[str, object] | None,
                           local_inputs: tuple[Mapping[str, str], ...] | None) -> dict:
    """Inventory only explicit invocation inputs, including local and derived paths.

    The native parser owns the text and passes validated flag/path rows. This
    declaration cannot assert that SGLang selected every file inside a repo.
    """
    result = {"scope": "native_invocation_inputs", "selection_id": binding.selection_id,
              "source_match": False, "components": [], "local_inputs": [],
              "artifact_selection_complete": False, "bytes_verified": False}
    if not installed_source_matches(binding, installed) or type(local_inputs) is not tuple:
        return result
    if any(not isinstance(row, Mapping) or set(row) != {"role", "path", "selection"}
           or type(row.get("role")) is not str
           or row["role"] not in {"chat_template", "engine_config", "token_map", "ple_output"}
           or type(row.get("selection")) is not str
           or row["selection"] not in {"explicit", "conditional", "derived"}
           or (row.get("selection") != ("derived" if row.get("role") == "ple_output" else "explicit")
               and not (row.get("role") == "token_map" and row.get("selection") == "conditional"))
           or type(row.get("path")) is not str or len(row["path"]) > 512
           or not row["path"].startswith("/") or "//" in row["path"]
           or any(part in ("", ".", "..") or re.fullmatch(r"[A-Za-z0-9_.-]+", part) is None
                  for part in row["path"][1:].split("/")) for row in local_inputs):
        return result
    if (len({(row["role"], row["path"], row["selection"]) for row in local_inputs}) != len(local_inputs)
            or any(sum(row["role"] == role for row in local_inputs) > 1
                   for role in ("chat_template", "engine_config", "ple_output"))):
        return result
    result["source_match"] = True
    result["components"] = [{"role": "model", "repo": binding.model.repo,
                              "revision": binding.model.revision}]
    if binding.drafter is not None:
        result["components"].append({"role": "drafter", "repo": binding.drafter.repo,
                                     "revision": binding.drafter.revision})
    result["local_inputs"] = [dict(row) for row in local_inputs]
    return result


def observe_native_serving(binding: NativeSourceBinding, installed: Mapping[str, object] | None,
                           alias: str | None, observed: Mapping[str, object] | None) -> dict:
    """Compare three *existing* native reads; never infer an alias from Recipe ID.

    This is a current source/alias observation, not a verified load, owner,
    generation, artifact manifest or a health/metrics acceptance result.
    """
    result = {"scope": "native_served_observation", "selection_id": binding.selection_id,
              "served_alias": None, "matched": False, "generation_bound": False}
    if (not installed_source_matches(binding, installed) or not isinstance(observed, Mapping)
            or type(alias) is not str or not alias):
        return result
    if (observed.get("served_model_name") != alias
            or observed.get("model_path") != binding.model.repo
            or observed.get("revision") != binding.model.revision):
        return result
    result.update(served_alias=alias, matched=True)
    return result


def observe_native_telemetry(activation: tuple[str, str] | None,
                             fast: Mapping[str, object] | None,
                             metrics: Mapping[str, object] | None,
                             now_ns: int) -> dict | None:
    """Read the original samplers only within one current native activation.

    This is neither HealthEvidence nor MetricSample: there is no verified
    artifact/plan/owner/generation identity or synthetic plan scope.
    """
    lanes = {"qwen38-sglang.service": "27b", "qwen38-flash.service": "flash"}
    if (type(activation) is not tuple or len(activation) != 2
            or type(activation[0]) is not str or activation[0] not in lanes
            or type(activation[1]) is not str or not activation[1].isascii()
            or not activation[1].isdecimal() or int(activation[1]) <= 0
            or type(now_ns) is not int or now_ns < 0):
        return None

    def sampled(wrap, age_s):
        if not isinstance(wrap, Mapping) or wrap.get("activation") != activation:
            return None
        ts, ns, data = wrap.get("ts"), wrap.get("mono_ns"), wrap.get("data")
        if (type(ts) not in (int, float) or not math.isfinite(ts) or ts < 0
                or type(ns) is not int or ns < 0 or not isinstance(data, Mapping)
                or data.get("error") is not None):
            return None
        try:
            sample = SampleTime(datetime.fromtimestamp(ts, timezone.utc), ns, "cockpit_process")
            now = SampleTime(datetime.now(timezone.utc), now_ns, "cockpit_process")
            if freshness(sample, now, int(age_s * 1e9)).status is not ResultStatus.OK:
                return None
        except (OverflowError, OSError, TypeError, ValueError):
            return None
        return data

    health, counter = sampled(fast, 5), sampled(metrics, 15)
    if health is None or counter is None:
        return None
    load = health.get("load")
    if (type(health.get("healthy")) is not bool
            or type(load) is not list or not load or type(load[0]) is not dict
            or any(type(load[0].get(key)) is not int or load[0][key] < 0
                   for key in ("num_reqs", "num_waiting_reqs"))
            or counter.get("lane") != activation[0] or counter.get("read") is not True
            or counter.get("engine") != "sglang"):
        return None
    requests = counter.get("requests")
    generated = counter.get("generated_tokens")
    watched = counter.get("watched_s")
    if (requests is not None and (type(requests) is not int or requests < 0)) or (
            generated is not None and (type(generated) is not int or generated < 0)) or (
            type(watched) not in (int, float) or not math.isfinite(watched) or watched < 0):
        return None
    return {"scope": "native_telemetry_observation", "lane": lanes[activation[0]],
            "unit": activation[0], "activation": activation[1],
            "healthy": health["healthy"], "running": load[0]["num_reqs"],
            "waiting": load[0]["num_waiting_reqs"], "requests": requests,
            "generated_tokens": generated, "watched_s": watched,
            "generation_bound": False, "artifact_verified": False}
