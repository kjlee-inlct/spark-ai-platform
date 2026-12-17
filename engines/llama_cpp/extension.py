"""CA03 llama.cpp 합성 profile v1. 실제 GGUF parser나 SDK를 사용하지 않는다."""
from __future__ import annotations

import re

from core.contracts.engine import CapabilityMatrix, Support, is_uint
from core.contracts.recipe import CAPABILITIES, ExtensionValidators, RecipeBody

FAMILY = "llamacpp"
VERSION = "1"
FLAGS = frozenset({"-m", "--alias", "-c", "--parallel", "--cache-type-k",
                   "--cache-type-v", "--mmap", "-md"})
MATRIX = CapabilityMatrix("text", 1, tuple((key, state) for key, state in zip(
    CAPABILITIES,
    (Support.SUPPORTED, Support.SUPPORTED, Support.UNSUPPORTED,
     Support.UNSUPPORTED, Support.UNSUPPORTED, Support.SUPPORTED,
     Support.UNSUPPORTED, Support.SUPPORTED, Support.UNKNOWN), strict=True,
)))


def declared_argv(data):
    """정확한 CA03 선언. model/draft는 symbolic reference이다."""
    tokens = (
        {"kind": "executable", "value": "llama-server"},
        {"kind": "option", "name": "-m", "value": "first_part"},
        {"kind": "option", "name": "--alias", "value": "served_alias"},
        {"kind": "option", "name": "-c", "value": data["context_tokens"]},
        {"kind": "option", "name": "--parallel", "value": data["slots"]},
        {"kind": "option", "name": "--cache-type-k", "value": data["kv_type_k"]},
        {"kind": "option", "name": "--cache-type-v", "value": data["kv_type_v"]},
        {"kind": "option", "name": "--mmap", "value": True},
    )
    if data["spec_type"] == "draft":
        tokens += ({"kind": "option", "name": "-md", "value": "draft"},)
    return tokens


def _synthetic_gguf(model):
    return (model["format"] == "gguf" and model["source"]["kind"] == "repo"
            and model["source"]["repo_id"].startswith("synthetic/"))


def _split_four(model):
    """독립 합성 fixture는 정확한 4-part set만 허용. 실제 GGUF parsing 아님."""
    parts = model["artifacts"]
    if len(parts) != 4 or any(part["role"] != "part" for part in parts):
        return False
    matches = [re.fullmatch(r"([A-Za-z0-9_.-]+)-([0-9]{5})-of-00004\.gguf",
                            part["path"]) for part in parts]
    if any(match is None for match in matches):
        return False
    return (len({match.group(1) for match in matches}) == 1
            and {match.group(2) for match in matches} == {"00001", "00002", "00003", "00004"})


def validate_extension(body: RecipeBody) -> bool:
    """P1.1 callback: CA02와 공유하지 않는 GGUF/slot/draft 검사."""
    if type(body) is not RecipeBody:
        return False
    try:
        fields = body.fields
        engine, model, settings = (fields[k] for k in ("engine", "model", "settings"))
        ext = fields["extensions"]
        data = ext["data"]
        if (fields["trust_class"] != "synthetic" or engine["family"] != FAMILY
                or engine["adapter_version"] != VERSION or engine["platform"] != "linux-arm64"
                or "image_digest" not in engine or ext["family"] != FAMILY
                or ext["schema_version"] != 1
                or set(data) != {"context_tokens", "slots", "kv_type_k", "kv_type_v",
                                 "load_mode", "spec_type"}):
            return False
        if (not _synthetic_gguf(model) or not _split_four(model)
                or any(k in model for k in ("tokenizer", "ple", "view"))
                or not is_uint(data["context_tokens"]) or data["context_tokens"] == 0
                or not is_uint(data["slots"]) or not 0 < data["slots"] <= data["context_tokens"]
                or data["kv_type_k"] != "q8" or data["kv_type_v"] != "q8"
                or data["load_mode"] != "lazy" or data["spec_type"] not in ("draft", "none")):
            return False
        draft = model.get("draft")
        if data["spec_type"] == "draft":
            if (draft is None or not _synthetic_gguf(draft)
                    or len(draft["artifacts"]) != 1
                    or draft["artifacts"][0]["role"] != "draft"
                    or draft["source"] == model["source"]):
                return False
        elif draft is not None:
            return False
        if (settings["context_tokens"] != {"mode": "numeric", "value": data["context_tokens"]}
                or settings["concurrency"] != {"mode": "numeric", "value": data["slots"]}
                or settings["argv"] != declared_argv(data) or settings["env"]
                or settings["bind_policy"] != "loopback"
                or fields["orchestration"]["gpu_mode"] != "exclusive"
                or fields["resources"]["policy"] != "fixed"):
            return False
        caps = {"kind": MATRIX.kind, "version": MATRIX.version,
                **{k: v.value for k, v in MATRIX.entries}}
        if fields["capabilities"] != caps:
            return False
        estimates = fields["resources"]["estimates"]
        # context는 전체 토큰, slots는 동시 slot 수. per-slot 용량/GMU 추론 금지.
        if "gmu" in estimates or "ple" in estimates:
            return False
        for name, key, unit in (("context", "context_tokens", "tokens"),
                                ("slots", "slots", "slots")):
            row = estimates.get(name)
            if (row is None or row["state"] != "estimated" or row["unit"] != unit
                    or row["value"] != data[key]):
                return False
        if draft is not None and "draft" not in estimates:
            return False
        if draft is None and "draft" in estimates and estimates["draft"]["state"] != "unavailable":
            return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


EXTENSIONS = ExtensionValidators(((FAMILY, 1, validate_extension),))


def launch_tokens(body: RecipeBody) -> tuple[str, ...]:
    """CA03 논리 argv. 실제 path/secret 해석 및 실행은 후속 Runtime 책임."""
    if not validate_extension(body):
        raise ValueError("LLAMACPP_EXTENSION_INVALID")
    fields = body.fields
    data = fields["extensions"]["data"]
    tokens = (
        "llama-server", "-m", "FIRST_PART", "--alias", fields["settings"]["served_alias"],
        "-c", str(data["context_tokens"]), "--parallel", str(data["slots"]),
        "--cache-type-k", data["kv_type_k"], "--cache-type-v", data["kv_type_v"], "--mmap",
    )
    if data["spec_type"] == "draft":
        tokens += ("-md", "DRAFT_REF")
    return tokens
