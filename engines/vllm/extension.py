"""CA02 vLLM synthetic profile v1: strict family validation, no engine import.

This profile is deliberately narrower than the real vLLM feature set.
"""
from __future__ import annotations

from core.contracts.engine import Support, CapabilityMatrix, is_uint
from core.contracts.recipe import CAPABILITIES, ExtensionValidators, RecipeBody

FAMILY = "vllm"
VERSION = "1"
FLAGS = frozenset({
    "--revision", "--served-model-name", "--max-model-len", "--max-num-seqs",
    "--gpu-memory-utilization", "--kv-cache-dtype",
})
STATES = {
    "generation": Support.SUPPORTED, "streaming": Support.SUPPORTED,
    "tools": Support.UNKNOWN, "embeddings": Support.UNSUPPORTED,
    "vision": Support.UNSUPPORTED, "speculative_decoding": Support.UNKNOWN,
    "ple": Support.UNKNOWN, "context": Support.SUPPORTED, "logprobs": Support.UNKNOWN,
}
MATRIX = CapabilityMatrix("text", 1, tuple((k, STATES[k]) for k in CAPABILITIES))


def declared_argv(data):
    """Exact v1 declaration, not a passthrough command line.

    GMU is an integer basis-point value in the declaration.
    """
    return (
        {"kind": "executable", "value": "vllm"},
        {"kind": "literal", "value": "serve"},
        {"kind": "reference", "value": "model"},
        {"kind": "option", "name": "--revision", "value": "model_revision"},
        {"kind": "option", "name": "--served-model-name", "value": "served_alias"},
        {"kind": "option", "name": "--max-model-len", "value": data["max_model_len"]},
        {"kind": "option", "name": "--max-num-seqs", "value": data["max_num_seqs"]},
        {"kind": "option", "name": "--gpu-memory-utilization", "value": data["gmu_basis_points"]},
        {"kind": "option", "name": "--kv-cache-dtype", "value": data["kv_dtype"]},
    )


def validate_extension(body: RecipeBody) -> bool:
    """Independent CA02 callback for the P1.1 strict parser."""
    if type(body) is not RecipeBody:
        return False
    try:
        fields = body.fields
        engine, model, settings = (fields[k] for k in ("engine", "model", "settings"))
        extension = fields["extensions"]
        data = extension["data"]
        required = {"max_model_len", "max_num_seqs", "gmu_basis_points", "kv_dtype"}
        if (fields["trust_class"] != "synthetic"
                or engine["family"] != FAMILY or engine["adapter_version"] != VERSION
                or engine["platform"] != "linux-arm64" or "image_digest" not in engine
                or extension["family"] != FAMILY or extension["schema_version"] != 1
                or not required <= set(data)
                or set(data) - required - {"mtp", "ple_mode"}):
            return False
        # Explicitly off is permitted; unsupported MTP/PLE are never silently dropped.
        if ("mtp" in data and data["mtp"] is not False
                or "ple_mode" in data and data["ple_mode"] != "off"):
            return False
        if (model["format"] != "safetensors" or model["source"]["kind"] != "repo"
                or not model["source"]["repo_id"].startswith("synthetic/")
                or any(k in model for k in ("tokenizer", "draft", "ple", "view"))):
            return False
        if (not all(is_uint(data[k]) and data[k] > 0 for k in ("max_model_len", "max_num_seqs"))
                or not is_uint(data["gmu_basis_points"], 10000)
                or data["gmu_basis_points"] == 0 or data["kv_dtype"] != "fp8"):
            return False
        if (settings["context_tokens"] != {"mode": "numeric", "value": data["max_model_len"]}
                or settings["concurrency"] != {"mode": "numeric", "value": data["max_num_seqs"]}
                or settings["argv"] != declared_argv(data)
                or settings["bind_policy"] != "loopback"
                or dict(settings["env"]) not in ({}, {"SYNTHETIC_MODE": "test"})
                or fields["orchestration"]["gpu_mode"] != "exclusive"
                or fields["resources"]["policy"] != "fixed"):
            return False
        caps = {"kind": MATRIX.kind, "version": MATRIX.version,
                **{k: v.value for k, v in MATRIX.entries}}
        if fields["capabilities"] != caps:
            return False
        estimates = fields["resources"]["estimates"]
        for name, key, unit in (("context", "max_model_len", "tokens"),
                                ("slots", "max_num_seqs", "slots"),
                                ("gmu", "gmu_basis_points", "basis_points")):
            estimate = estimates.get(name)
            if (estimate is None or estimate["state"] != "estimated"
                    or estimate["unit"] != unit or estimate["value"] != data[key]):
                return False
        # Other estimates remain explicit declarations, not derived memory capacity.
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


EXTENSIONS = ExtensionValidators(((FAMILY, 1, validate_extension),))


def launch_tokens(body: RecipeBody) -> tuple[str, ...]:
    """Construct logical tokens from validated fields, not raw user argv."""
    if not validate_extension(body):
        raise ValueError("VLLM_EXTENSION_INVALID")
    fields = body.fields
    data = fields["extensions"]["data"]
    gmu = data["gmu_basis_points"]
    return (
        "vllm", "serve", "MODEL_REF", "--revision", fields["model"]["immutable_revision"],
        "--served-model-name", fields["settings"]["served_alias"],
        "--max-model-len", str(data["max_model_len"]),
        "--max-num-seqs", str(data["max_num_seqs"]),
        "--gpu-memory-utilization", f"{gmu // 10000}.{gmu % 10000:04d}",
        "--kv-cache-dtype", data["kv_dtype"],
    )
