"""P1.1-2B synthetic fixtures: schema only, no artifact/engine proof."""

import copy
import json
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from core.contracts.recipe import (
    ExtensionValidators, ResultStatus, ValidationPolicy, ValueRule,
    validate_recipe_schema,
)

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "p1" / "recipe"


def fixture(family="vllm"):
    return json.loads((FIXTURES / f"fx-{family}-01.json").read_bytes())


def encode(value):
    return json.dumps(value, ensure_ascii=False).encode()


def vllm_stub(body):
    b = body.fields
    x = b["extensions"]["data"]
    return (
        b["model"]["format"] == "safetensors"
        and set(x) == {"max_model_len", "max_num_seqs", "gmu_basis_points", "kv_dtype"}
        and all(type(x[k]) is int and x[k] > 0 for k in
                ("max_model_len", "max_num_seqs", "gmu_basis_points"))
        and x["gmu_basis_points"] <= 10000
        and x["kv_dtype"] in ("fp8", "bf16")
        and b["settings"]["context_tokens"] == {"mode": "numeric", "value": x["max_model_len"]}
        and b["settings"]["concurrency"] == {"mode": "numeric", "value": x["max_num_seqs"]}
    )


def llama_stub(body):
    b = body.fields
    x = b["extensions"]["data"]
    return (
        b["model"]["format"] == "gguf"
        and set(x) == {"context_tokens", "slots", "kv_type_k", "kv_type_v", "load_mode", "spec_type"}
        and type(x["context_tokens"]) is int and x["context_tokens"] > 0
        and type(x["slots"]) is int and x["slots"] > 0
        and x["kv_type_k"] in ("q8", "f16") and x["kv_type_v"] in ("q8", "f16")
        and x["load_mode"] in ("lazy", "eager") and x["spec_type"] == "draft"
        and "draft" in b["model"]
        and b["settings"]["context_tokens"] == {"mode": "numeric", "value": x["context_tokens"]}
        and b["settings"]["concurrency"] == {"mode": "numeric", "value": x["slots"]}
    )


POLICY = ValidationPolicy(
    roots={"fixture-root"},
    mount_pairs={("fixture-root", "model-dir")},
    executables={("vllm", "vllm"), ("llamacpp", "llama-server")},
    literals={("vllm", "serve"), ("vllm", "model")},
    options=(
        ("vllm", "--revision", ValueRule("reference", ("model_revision",))),
        ("vllm", "--max-model-len", ValueRule("integer", minimum=1)),
        ("llamacpp", "-m", ValueRule("reference", ("first_part",))),
        ("llamacpp", "-c", ValueRule("integer", minimum=1)),
        ("llamacpp", "-md", ValueRule("reference", ("draft",))),
    ),
    env=(("vllm", "SYNTHETIC_MODE", ValueRule("enum", ("test",))),),
    secret_refs={"backend-auth"},
    platforms={"linux-arm64"},
    orchestration_policies={"fixture-exclusive"},
)
EXTENSIONS = ExtensionValidators((("vllm", 1, vllm_stub), ("llamacpp", 1, llama_stub)))


class RecipeSchemaTests(unittest.TestCase):
    def validate(self, data, policy=POLICY, extensions=EXTENSIONS):
        return validate_recipe_schema(encode(data), policy, extensions)

    def reject(self, data, code, status=ResultStatus.INVALID, **kwargs):
        result = self.validate(data, **kwargs)
        self.assertEqual(result.status, status)
        self.assertIsNone(result.value)
        self.assertEqual(result.issue.code, code)
        self.assertNotIn("private_marker", repr(result))

    def test_distinct_valid_fixtures_and_immutable_body(self):
        first, second = [self.validate(fixture(f)) for f in ("vllm", "llamacpp")]
        for result in (first, second):
            self.assertEqual(result.status, ResultStatus.OK)
            self.assertIsNone(result.issue)
            self.assertIsNone(result.value.declared_digest)
            with self.assertRaises(TypeError):
                result.value.body.fields["model"]["artifacts"][0]["path"] = "evil"
        self.assertNotEqual(first.value.body.fields["engine"], second.value.body.fields["engine"])

    def test_missing_unknown_and_version(self):
        for key in ("model", "engine", "settings", "extensions", "provenance"):
            data = fixture()
            del data["body"][key]
            self.reject(data, "MISSING_FIELD")
        for target in ("root", "body", "model", "settings"):
            data = fixture()
            loc = data if target == "root" else data["body"] if target == "body" else data["body"][target]
            loc["private_marker"] = "private_marker"
            self.reject(data, "UNKNOWN_FIELD")
        data = fixture()
        data["body"]["schema_version"] = 2
        self.reject(data, "UNSUPPORTED_VERSION", ResultStatus.UNSUPPORTED)

    def test_numeric_fields_not_coerced(self):
        for bad, code in ((True, "INTEGER_TYPE"), ("4096", "INTEGER_TYPE"),
                          (None, "INTEGER_TYPE"), (0, "INTEGER_RANGE"), (-1, "INTEGER_RANGE")):
            data = fixture()
            data["body"]["settings"]["context_tokens"]["value"] = bad
            self.reject(data, code)
        for bad in (0, 65536, -1):
            data = fixture()
            data["body"]["settings"]["port"] = bad
            self.reject(data, "INTEGER_RANGE")

    def test_caller_bounded_decimal_option_preserves_native_fraction(self):
        from core.contracts.identity import parse_recipe, recipe_digest

        rule = ValueRule("decimal", decimal_minimum="0.3", decimal_maximum="0.95")
        policy = replace(POLICY, options=POLICY.options + (("vllm", "--mem-fraction-static", rule),))
        extensions = ExtensionValidators((("vllm", 1, lambda body: True),))
        data = fixture()
        option = {"kind": "option", "name": "--mem-fraction-static", "value": "0.85"}
        data["body"]["settings"]["argv"].append(option)
        first = self.validate(data, policy, extensions)
        self.assertEqual(first.status, ResultStatus.OK)
        self.assertEqual(first.value.body.fields["settings"]["argv"][-1]["value"], "0.85")
        digest = recipe_digest(first.value.body)
        self.assertEqual(parse_recipe(encode(data), policy, extensions).value.digest, digest)
        option["value"] = "0.86"
        second = self.validate(data, policy, extensions)
        self.assertEqual(second.status, ResultStatus.OK)
        self.assertNotEqual(digest, recipe_digest(second.value.body))
        for bad in ("0.850", "0.0", "1e0", "NaN", "0.85 ", "-0.85", True):
            option["value"] = bad
            self.reject(data, "DECIMAL_FORMAT", policy=policy, extensions=extensions)
        option["value"] = 0.85
        self.reject(data, "NON_INTEGER_NUMBER", policy=policy, extensions=extensions)
        for bad in ("0.29", "0.96"):
            option["value"] = bad
            self.reject(data, "DECIMAL_RANGE", policy=policy, extensions=extensions)
        with self.assertRaises(ValueError):
            ValueRule("decimal", decimal_minimum="0.95", decimal_maximum="0.3")

    def test_native_default_distinct_no_fallback(self):
        # Generic schema checks; engine-specific acceptance belongs to P1.2.
        ext = ExtensionValidators((("vllm", 1, lambda body: True),))
        results = []
        for mode in ("native", "default"):
            data = fixture()
            data["body"]["settings"]["context_tokens"] = {"mode": mode}
            results.append(self.validate(data, extensions=ext))
        self.assertTrue(all(r.status == ResultStatus.OK for r in results))
        self.assertNotEqual(results[0].value.body.fields, results[1].value.body.fields)
        data = fixture()
        data["body"]["settings"]["context_tokens"] = {"mode": "native", "value": 0}
        self.reject(data, "UNEXPECTED_VALUE", extensions=ext)
        data["body"]["settings"]["context_tokens"] = {"mode": "numeric"}
        self.reject(data, "MISSING_FIELD", extensions=ext)

    def test_mutable_pin_digest_and_engine_union(self):
        for bad in ("main", "latest", "", "A"*40):
            data = fixture()
            data["body"]["model"]["immutable_revision"] = bad
            self.reject(data, "INVALID_IDENTIFIER")
        data = fixture()
        data["body"]["engine"]["image_digest"] = "latest"
        self.reject(data, "INVALID_IDENTIFIER")
        data = fixture()
        engine = data["body"]["engine"]
        engine["native_runtime_digest"] = "sha256:" + "a"*64
        self.reject(data, "ENGINE_IDENTITY_UNION")
        del engine["image_digest"]
        self.assertEqual(self.validate(data).status, ResultStatus.OK)
        del engine["native_runtime_digest"]
        self.reject(data, "ENGINE_IDENTITY_UNION")
        data = fixture()
        data["body"]["model"]["artifacts"][0]["revision"] = "f"*40
        self.reject(data, "ARTIFACT_PIN_MISMATCH")

    def test_declared_digest_is_not_verified_at_schema_boundary(self):
        data = fixture()
        data["declared_digest"] = "sha256:" + "f"*64
        result = self.validate(data)
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value.declared_digest, data["declared_digest"])
        data["declared_digest"] = None
        self.reject(data, "INVALID_IDENTIFIER")

    def test_local_root_and_manifest_binding(self):
        data = fixture()
        model = data["body"]["model"]
        rev = "sha256:" + "a"*64
        model["source"] = {"kind": "owned_local", "root_id": "fixture-root",
                           "relative_path": "model", "manifest_digest": rev}
        model["immutable_revision"] = rev
        for artifact in model["artifacts"]:
            artifact["revision"] = rev
        self.assertEqual(self.validate(data).status, ResultStatus.OK)
        model["source"]["root_id"] = "unknown"
        self.reject(data, "POLICY_DENIED", ResultStatus.BLOCKED)
        model["source"]["root_id"] = "fixture-root"
        model["source"]["manifest_digest"] = "sha256:" + "b"*64
        self.reject(data, "MANIFEST_PIN_MISMATCH")

    def test_paths_and_mounts(self):
        for bad in ("../x", "/x", "x/../y", "x//y", "C:/x", "x\\y", "x/%2e%2e", "x/.", "x/.."):
            data = fixture()
            data["body"]["model"]["artifacts"][0]["path"] = bad
            self.reject(data, "UNSAFE_PATH")
        data = fixture()
        data["body"]["settings"]["mounts"][0]["read_only"] = False
        self.reject(data, "MOUNT_DENIED", ResultStatus.BLOCKED)
        data = fixture()
        data["body"]["settings"]["mounts"][0]["target_id"] = "unapproved"
        self.reject(data, "MOUNT_DENIED", ResultStatus.BLOCKED)

    def test_argv_and_env_and_secret_denied(self):
        for token, code, status in (
            ({"kind": "literal", "value": "private_marker"}, "POLICY_DENIED", ResultStatus.BLOCKED),
            ({"kind": "option", "name": "--trust-remote-code", "value": True}, "UNSAFE_OPTION", ResultStatus.BLOCKED),
            ({"kind": "option", "name": "--unknown", "value": 1}, "POLICY_DENIED", ResultStatus.BLOCKED),
            ({"kind": "option", "name": "--revision", "value": "main"}, "DUPLICATE_OPTION", ResultStatus.INVALID),
        ):
            data = fixture()
            data["body"]["settings"]["argv"].append(token)
            self.reject(data, code, status)
        data = fixture()
        data["body"]["settings"]["argv"][3]["value"] = "main"
        self.reject(data, "POLICY_DENIED", ResultStatus.BLOCKED)
        for name in ("HF_TOKEN", "API_KEY", "LD_PRELOAD", "PYTHONPATH"):
            data = fixture()
            data["body"]["settings"]["env"][name] = "private_marker"
            self.reject(data, "UNSAFE_ENV", ResultStatus.BLOCKED)
        data = fixture()
        data["body"]["settings"]["env"]["SYNTHETIC_MODE"] = "private_marker"
        self.reject(data, "POLICY_DENIED", ResultStatus.BLOCKED)
        data = fixture()
        data["body"]["settings"]["secret_refs"] = ["private_marker"]
        self.reject(data, "POLICY_DENIED", ResultStatus.BLOCKED)

    def test_trust_platform_and_orchestration_policy(self):
        for section, key, val in (
            (None, "trust_class", "unapproved"),
            ("engine", "platform", "unapproved"),
            ("settings", "bind_policy", "public"),
            ("orchestration", "gpu_mode", "multi_resident"),
        ):
            data = fixture()
            target = data["body"] if section is None else data["body"][section]
            target[key] = val
            self.reject(data, "POLICY_DENIED", ResultStatus.BLOCKED)

    def test_extension_dispatch_and_redacted_failure(self):
        data = fixture()
        self.reject(data, "UNSUPPORTED_EXTENSION", ResultStatus.UNSUPPORTED,
                    extensions=ExtensionValidators())
        data["body"]["extensions"]["family"] = "llamacpp"
        self.reject(data, "EXTENSION_FAMILY_MISMATCH")
        data = fixture()
        data["body"]["extensions"]["data"]["gmu_basis_points"] = True
        self.reject(data, "EXTENSION_INVALID")
        data = fixture()
        data["body"]["extensions"]["data"]["private_marker"] = True
        self.reject(data, "EXTENSION_INVALID")
        def broken(body):
            raise RuntimeError("private_marker")
        self.reject(fixture(), "EXTENSION_FAILED", ResultStatus.FAILED,
                    extensions=ExtensionValidators((("vllm", 1, broken),)))
        self.reject(fixture(), "EXTENSION_INVALID",
                    extensions=ExtensionValidators((("vllm", 1, lambda body: 1),)))

    def test_resource_unknown_zero_and_units(self):
        data = fixture()
        estimate = data["body"]["resources"]["estimates"]["kv"]
        estimate["value"] = 0
        self.reject(data, "UNKNOWN_VALUE")
        estimate["state"] = "estimated"
        self.assertEqual(self.validate(data).status, ResultStatus.OK)
        estimate["unit"] = "tokens"
        self.reject(data, "INVALID_ENUM")

    def test_no_io_during_validation(self):
        good = encode(fixture())
        invalid = copy.deepcopy(fixture())
        invalid["body"]["settings"]["secret_refs"] = ["private_marker"]
        invalid = encode(invalid)
        with patch("builtins.open", side_effect=AssertionError("I/O")) as file_spy, \
             patch("socket.socket", side_effect=AssertionError("network")) as net_spy, \
             patch("subprocess.Popen", side_effect=AssertionError("process")) as proc_spy:
            self.assertEqual(validate_recipe_schema(good, POLICY, EXTENSIONS).status, ResultStatus.OK)
            self.assertEqual(validate_recipe_schema(invalid, POLICY, EXTENSIONS).status, ResultStatus.BLOCKED)
            for spy in (file_spy, net_spy, proc_spy):
                spy.assert_not_called()


if __name__ == "__main__":
    unittest.main()
