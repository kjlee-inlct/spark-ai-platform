"""Narrow synthetic-only native text profiles. Version 2 is a separate opt-in."""
from core.contracts.engine import CapabilityMatrix, Support, is_uint
from core.contracts.recipe import CAPABILITIES, ExtensionValidators, RecipeBody

from .format import FORMAT

FAMILY = "sglang-synthetic"
EXECUTABLE = "sglang-fixture"
FLAGS = frozenset({"--fixture-context", "--fixture-slots", "--fixture-static-fraction",
                   "--fixture-profile"})
STATES = {
    "generation": Support.SUPPORTED, "streaming": Support.SUPPORTED,
    "tools": Support.UNKNOWN, "embeddings": Support.UNSUPPORTED,
    "vision": Support.UNSUPPORTED, "speculative_decoding": Support.UNKNOWN,
    "ple": Support.UNKNOWN, "context": Support.SUPPORTED, "logprobs": Support.UNKNOWN,
}
MATRIX = CapabilityMatrix("text", 1, tuple((k, STATES[k]) for k in CAPABILITIES))
PROFILE_KIND = "synthetic-native-text"
PROFILE_SOURCE = "sglang-fixture"


def declared_argv(data):
    return (
        {"kind": "executable", "value": EXECUTABLE},
        {"kind": "reference", "value": "model"},
        {"kind": "option", "name": "--fixture-context", "value": data["context_tokens"]},
        {"kind": "option", "name": "--fixture-slots", "value": data["running_requests"]},
        {"kind": "option", "name": "--fixture-static-fraction",
         "value": data["static_memory_fraction_bp"]},
        {"kind": "option", "name": "--fixture-profile", "value": data["profile_revision"]},
    )


def _validate(body: RecipeBody, version: str, revision: int) -> bool:
    if type(body) is not RecipeBody:
        return False
    try:
        fields = body.fields
        engine, model, settings = (fields[k] for k in ("engine", "model", "settings"))
        ext, resources = fields["extensions"], fields["resources"]
        data = ext["data"]
        if (fields["trust_class"] != "synthetic" or engine["family"] != FAMILY
                or engine["adapter_version"] != version or engine["platform"] != "linux-arm64"
                or "native_runtime_digest" not in engine or "image_digest" in engine
                or ext["family"] != FAMILY or ext["schema_version"] != 1
                or set(data) != {"profile_revision", "context_tokens", "running_requests",
                                 "static_memory_fraction_bp"}
                or type(data["profile_revision"]) is not int or data["profile_revision"] != revision
                or not is_uint(data["context_tokens"], 1000000) or data["context_tokens"] == 0
                or not is_uint(data["running_requests"], 64) or data["running_requests"] == 0
                or not is_uint(data["static_memory_fraction_bp"], 10000)
                or data["static_memory_fraction_bp"] == 0):
            return False
        if (model["format"] != FORMAT or model["quantization"] != "synthetic"
                or model["source"]["kind"] != "repo"
                or not model["source"]["repo_id"].startswith("synthetic/")
                or any(k in model for k in ("tokenizer", "draft", "ple", "view"))
                or settings["context_tokens"] != {"mode": "numeric", "value": data["context_tokens"]}
                or settings["concurrency"] != {"mode": "numeric", "value": data["running_requests"]}
                or settings["argv"] != declared_argv(data) or settings["bind_policy"] != "loopback"
                or dict(settings["env"]) != {} or settings["secret_refs"] != ()
                or fields["orchestration"]["gpu_mode"] != "exclusive"
                or resources["policy"] != "fixed"):
            return False
        if fields["capabilities"] != {"kind": MATRIX.kind, "version": MATRIX.version,
                                      **{k: v.value for k, v in MATRIX.entries}}:
            return False
        estimates = resources["estimates"]
        # Static fraction is not GMU. No conversion, measured capacity or
        # implied reservation; only exact declared context/slots and unknown KV.
        return estimates == {
            "context": {"state": "estimated", "value": data["context_tokens"],
                        "unit": "tokens", "source_id": PROFILE_SOURCE},
            "slots": {"state": "estimated", "value": data["running_requests"],
                      "unit": "slots", "source_id": PROFILE_SOURCE},
            "kv": {"state": "unavailable", "value": None, "unit": "bytes",
                   "source_id": PROFILE_SOURCE},
        }
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def validate_v1(body: RecipeBody) -> bool:
    return _validate(body, "1", 1)


def validate_v2(body: RecipeBody) -> bool:
    return _validate(body, "2", 2)


def validator_for(version: str):
    if version == "1":
        return validate_v1
    if version == "2":
        return validate_v2
    raise ValueError("SGLANG_SYNTHETIC_VERSION")


def extensions_for(version: str) -> ExtensionValidators:
    return ExtensionValidators(((FAMILY, 1, validator_for(version)),))


def launch_tokens(body: RecipeBody, version: str) -> tuple[str, ...]:
    if not validator_for(version)(body):
        raise ValueError("SGLANG_SYNTHETIC_EXTENSION")
    data = body.fields["extensions"]["data"]
    # Own logical tokens, never real native launch flags or module names.
    return (EXECUTABLE, "MODEL_REF", "--fixture-context", str(data["context_tokens"]),
            "--fixture-slots", str(data["running_requests"]),
            "--fixture-static-fraction", str(data["static_memory_fraction_bp"]),
            "--fixture-profile", str(data["profile_revision"]))
