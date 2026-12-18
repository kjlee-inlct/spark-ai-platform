"""5B-2: explicit format snapshot, v1 compatibility and bounded pure callbacks."""
import builtins
import hashlib
import importlib
import socket
import subprocess
import unittest
from dataclasses import FrozenInstanceError, replace
from unittest.mock import Mock, patch

from core.contracts.artifact_formats import (
    DEFAULT_FORMAT_REGISTRY, ArtifactFormatRegistry, FormatHandler, FormatIssue, MetadataRule,
)
from core.contracts.engine import PlanScope, descriptor_from_recipe, validate_engine_recipe
from core.contracts.identity import ArtifactRead, ArtifactReadState, canonical_bytes, parse_recipe, verify_artifacts
from core.contracts.recipe import MAX_BYTES, ExtensionValidators, ResultStatus
from core.contracts.recipe_provider import RevisionDecision, guard_revision
from engines.llama_cpp.adapter import LlamaCppAdapter
from engines.llama_cpp.extension import EXTENSIONS as LLAMA_EXTENSIONS
from engines.vllm.adapter import VllmAdapter
from engines.vllm.extension import EXTENSIONS as VLLM_EXTENSIONS
from test_engine_llama_cpp import LLAMA_POLICY
from test_engine_vllm import VLLM_POLICY, FIXTURES as ENGINE_FIXTURES
from test_recipe_body import EXTENSIONS, POLICY, encode, fixture
from test_recipe_identity import FakeReader, payloads

# Test-only inline bytes exercise the extension boundary; 5C owns the
# separate third engine/format integration. No vendor support implied.
NAME = "synthetic-format-test"
RAW = b"format-v1"
PATH = "header.test"
TEST_EXTENSIONS = ExtensionValidators((("vllm", 1, lambda body: True),))


def declaration(raw=RAW, role="weights"):
    data = fixture()
    model = data["body"]["model"]
    model["format"] = NAME
    model["artifacts"] = [{
        "role": role, "path": PATH, "size_bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "revision": model["immutable_revision"],
    }]
    return data


def handler(metadata=None, *, scope="model", manifest=None, bound=16):
    if metadata is None:
        metadata = lambda raw, component, descriptor: (
            None if raw == RAW else FormatIssue.FORMAT_METADATA_INVALID)
    if manifest is None:
        manifest = lambda component: (
            None if len(component.artifacts) == 1 else FormatIssue.FORMAT_MANIFEST_INVALID)
    return FormatHandler(scope, NAME, frozenset({"weights"}), manifest,
                         (MetadataRule("weights", bound, metadata),))


def policy_with(*handlers):
    return replace(POLICY, format_registry=ArtifactFormatRegistry(
        DEFAULT_FORMAT_REGISTRY.entries + handlers))


def parse(data, policy, extensions=TEST_EXTENSIONS):
    return parse_recipe(encode(data), policy, extensions)


class FormatRegistryTests(unittest.TestCase):
    def check(self, result, code, status=ResultStatus.INVALID):
        self.assertEqual(result.status, status, result.issue)
        self.assertEqual(result.issue.code, code)
        self.assertIsNone(result.value)
        self.assertNotIn("private_marker", repr(result))

    def test_exact_registration_shape_duplicate_and_immutability(self):
        entry = handler()
        for invalid in (lambda: ArtifactFormatRegistry((entry, entry)),
                        lambda: ArtifactFormatRegistry([entry]),
                        lambda: replace(entry, scope="tokenizer"),
                        lambda: replace(entry, format="bad/name"),
                        lambda: replace(entry, roles=frozenset({"not-v1"})),
                        lambda: replace(entry, metadata=entry.metadata * 2),
                        lambda: replace(entry, metadata=(MetadataRule("index", 1, Mock()),)),
                        lambda: MetadataRule("weights", True, Mock()),
                        lambda: MetadataRule("weights", MAX_BYTES + 1, Mock())):
            with self.assertRaises(ValueError):
                invalid()
        registry = ArtifactFormatRegistry((entry, handler(scope="draft")))
        self.assertIs(registry.get("model", NAME), entry)
        self.assertIsNone(registry.get("model", NAME.upper()))
        self.assertIsNone(registry.get("tokenizer", NAME))
        with self.assertRaises(FrozenInstanceError):
            registry.entries = ()
        self.check(parse(declaration(), replace(POLICY, format_registry=object())),
                   "INVALID_FORMAT_REGISTRY", ResultStatus.FAILED)

    def test_unknown_scope_and_reserved_builtin_override(self):
        for policy in (POLICY, policy_with(handler(scope="draft"))):
            self.check(parse(declaration(), policy),
                       "UNSUPPORTED_ARTIFACT_FORMAT", ResultStatus.UNSUPPORTED)
        original = DEFAULT_FORMAT_REGISTRY.get("model", "safetensors")
        forged = replace(original, validate_manifest=lambda component: None)
        policy = replace(POLICY, format_registry=ArtifactFormatRegistry((forged,)))
        self.check(parse(fixture(), policy, EXTENSIONS),
                   "FORMAT_BUILTIN_OVERRIDE", ResultStatus.BLOCKED)
        empty = replace(POLICY, format_registry=ArtifactFormatRegistry(()))
        self.check(parse(fixture(), empty, EXTENSIONS),
                   "UNSUPPORTED_ARTIFACT_FORMAT", ResultStatus.UNSUPPORTED)

    def test_default_and_explicit_builtin_v1_golden_identity(self):
        explicit = policy_with()
        for family in ("vllm", "llamacpp"):
            with self.subTest(family=family):
                old = parse(fixture(family), POLICY, EXTENSIONS).value
                new = parse(fixture(family), explicit, EXTENSIONS).value
                self.assertEqual(canonical_bytes(old.body), canonical_bytes(new.body))
                self.assertEqual(old.digest, new.digest)
                self.assertEqual(old.manifest.digest, new.manifest.digest)
                self.assertEqual(old.manifest.components, new.manifest.components)
                a = verify_artifacts(old.manifest, FakeReader(payloads(family)), POLICY)
                b = verify_artifacts(new.manifest, FakeReader(payloads(family)), explicit)
                self.assertEqual(a.status, ResultStatus.OK)
                self.assertEqual(b.status, ResultStatus.OK)
                self.assertEqual(a.value, replace(b.value, format_registry=None))
                self.assertIs(b.value.format_registry, explicit.format_registry)

    def test_custom_handler_exact_scope_role_metadata_and_no_effect(self):
        meta = Mock(return_value=None)
        manifest = Mock(return_value=None)
        policy = policy_with(handler(meta, manifest=manifest))
        data = declaration()
        reader = FakeReader({"model/" + PATH: RAW})
        with patch.object(importlib, "import_module", side_effect=AssertionError("import")) as imp, \
             patch.object(subprocess, "Popen", side_effect=AssertionError("process")) as proc, \
             patch.object(socket, "socket", side_effect=AssertionError("network")) as net, \
             patch.object(builtins, "open", side_effect=AssertionError("file")) as io:
            parsed = parse(data, policy)
            self.assertEqual(parsed.status, ResultStatus.OK, parsed.issue)
            checked = verify_artifacts(parsed.value.manifest, reader, policy)
            self.assertEqual(checked.status, ResultStatus.OK, checked.issue)
            for spy in (imp, proc, net, io):
                spy.assert_not_called()
        self.assertEqual(manifest.call_count, 2)
        self.assertEqual(meta.call_count, 1)
        self.assertEqual(meta.call_args.args[0], RAW)
        self.assertEqual(meta.call_args.args[1].scope, "model")
        self.assertEqual(meta.call_args.args[2].role, "weights")
        self.assertEqual(len(reader.calls), 1)
        self.assertEqual(checked.value.size_bytes, len(RAW))
        self.assertIs(checked.value.format_registry, policy.format_registry)
        self.check(parse(declaration(role="index"), policy), "ARTIFACT_ROLE_CONFLICT")
        self.check(parse(declaration(raw=b"x"*17), policy), "FORMAT_METADATA_LIMIT")
        self.check(parse(declaration(raw=b""), policy), "EMPTY_ARTIFACT")

    def test_common_manifest_guards_cannot_be_bypassed(self):
        manifest = Mock(return_value=None)
        meta = Mock(return_value=None)
        policy = policy_with(handler(meta, manifest=manifest))
        data = declaration()
        data["body"]["model"]["artifacts"][0]["path"] = "../outside"
        self.check(parse(data, policy), "UNSAFE_PATH")
        data = declaration()
        data["body"]["model"]["artifacts"][0]["revision"] = "0"*40
        self.check(parse(data, policy), "ARTIFACT_PIN_MISMATCH")
        data = declaration()
        model = data["body"]["model"]
        model["artifacts"].append(dict(model["artifacts"][0]))
        self.check(parse(data, policy), "DUPLICATE_ARTIFACT_PATH")
        data = declaration()
        model = data["body"]["model"]
        pin = "sha256:" + "0"*64
        model.update(source={"kind": "owned_local", "root_id": "fixture-root",
                             "relative_path": "models", "manifest_digest": pin},
                     immutable_revision=pin)
        model["artifacts"][0]["revision"] = pin
        self.check(parse(data, policy), "LOCAL_MANIFEST_DIGEST_MISMATCH")
        manifest.assert_not_called()
        meta.assert_not_called()

    def test_hash_size_and_reader_scope_before_metadata(self):
        meta = Mock(return_value=None)
        policy = policy_with(handler(meta))
        parsed = parse(declaration(), policy).value
        for raw, code in ((b"short", "ARTIFACT_SIZE_MISMATCH"),
                          (b"x"*len(RAW), "ARTIFACT_HASH_MISMATCH"),
                          (RAW+b"x", "ARTIFACT_SIZE_MISMATCH")):
            self.check(verify_artifacts(parsed.manifest, FakeReader({"model/" + PATH: raw}), policy),
                       code)
        stale = FakeReader({}, lambda req: ArtifactRead(
            ArtifactReadState.PRESENT, replace(req, scope="draft"), (RAW,)))
        self.check(verify_artifacts(parsed.manifest, stale, policy),
                   "ARTIFACT_IDENTITY_MISMATCH", ResultStatus.STALE)
        meta.assert_not_called()

    def test_callback_rejection_and_cleanup(self):
        for bad, status, code in ((FormatIssue.FORMAT_METADATA_INVALID, ResultStatus.INVALID,
                                   "FORMAT_METADATA_INVALID"),
                                  ("private_marker", ResultStatus.FAILED, "FORMAT_HANDLER_FAILED"),
                                  (RuntimeError("private_marker"), ResultStatus.FAILED, "FORMAT_HANDLER_FAILED")):
            with self.subTest(code=code, bad=type(bad)):
                callback = Mock(side_effect=bad) if isinstance(bad, Exception) else Mock(return_value=bad)
                policy = policy_with(handler(callback))
                parsed = parse(declaration(), policy).value
                events = []
                class Chunks:
                    def __iter__(self):
                        return iter((RAW,))
                    def close(self):
                        events.append("closed")
                reader = FakeReader({}, lambda req: ArtifactRead(ArtifactReadState.PRESENT, req, Chunks()))
                self.check(verify_artifacts(parsed.manifest, reader, policy), code, status)
                self.assertEqual(events, ["closed"])
        policy = policy_with(handler(manifest=Mock(side_effect=RuntimeError("private_marker"))))
        self.check(parse(declaration(), policy), "FORMAT_HANDLER_FAILED", ResultStatus.FAILED)

    def test_opaque_auxiliary_behavior_unchanged(self):
        data = fixture()
        model = data["body"]["model"]
        aux = declaration()["body"]["model"]
        aux.pop("quantization")
        aux["source"]["repo_id"] = "synthetic/tokenizer"
        aux["artifacts"][0]["role"] = "tokenizer"
        model["tokenizer"] = aux
        spy = Mock(return_value=None)
        policy = policy_with(handler(spy))
        parsed = parse(data, policy, EXTENSIONS)
        self.assertEqual(parsed.status, ResultStatus.OK, parsed.issue)
        checked = verify_artifacts(parsed.value.manifest, FakeReader({
            **payloads(), "tokenizer/" + PATH: RAW}), policy)
        self.assertEqual(checked.status, ResultStatus.OK, checked.issue)
        spy.assert_not_called()
        aux["artifacts"][0]["role"] = "weights"
        self.check(parse(data, policy, EXTENSIONS), "ARTIFACT_ROLE_CONFLICT")

    def test_snapshot_mismatch_before_reader_revision_and_engine_reparse(self):
        first, second = policy_with(), policy_with()
        data = fixture()
        parsed = parse(data, first, EXTENSIONS).value
        reader = FakeReader(payloads())
        for mismatch in (POLICY, second):
            self.check(verify_artifacts(parsed.manifest, reader, mismatch),
                       "MANIFEST_IDENTITY_MISMATCH")
            self.check(guard_revision(parsed, parsed, mismatch, EXTENSIONS),
                       "RECIPE_IDENTITY_MISMATCH")
            self.check(validate_engine_recipe(parsed, "vllm", mismatch, EXTENSIONS),
                       "RECIPE_SNAPSHOT_MISMATCH")
        self.assertEqual(reader.calls, [])
        self.assertEqual(guard_revision(parsed, parsed, first, EXTENSIONS).value,
                         RevisionDecision.IDENTICAL)
        self.assertEqual(validate_engine_recipe(parsed, "vllm", first, EXTENSIONS).status, ResultStatus.OK)

    def test_real_adapters_same_registry_plan_and_cross_snapshot_check_denial(self):
        for family, base, extensions, cls in (
            ("vllm", VLLM_POLICY, VLLM_EXTENSIONS, VllmAdapter),
            ("llamacpp", LLAMA_POLICY, LLAMA_EXTENSIONS, LlamaCppAdapter),
        ):
            with self.subTest(family=family):
                raw = (ENGINE_FIXTURES / f"fx-{family}-engine-01.json").read_bytes()
                policy = replace(base, format_registry=ArtifactFormatRegistry(DEFAULT_FORMAT_REGISTRY.entries))
                old = parse_recipe(raw, base, extensions).value
                explicit = parse_recipe(raw, policy, extensions).value
                adapter = cls(descriptor_from_recipe(explicit).value)
                valid = adapter.validate_recipe(explicit, policy).value
                old_valid = adapter.validate_recipe(old, base).value
                check = verify_artifacts(explicit.manifest, FakeReader(payloads(family)), policy)
                old_check = verify_artifacts(old.manifest, FakeReader(payloads(family)), base)
                out = adapter.build_launch_plan(valid, check, PlanScope.SYNTHETIC, policy)
                old_out = adapter.build_launch_plan(old_valid, old_check, PlanScope.SYNTHETIC, base)
                self.assertEqual(out.status, ResultStatus.OK, out.issue)
                self.assertEqual(old_out.status, ResultStatus.OK, old_out.issue)
                self.assertEqual(out.value.plan_digest, old_out.value.plan_digest)
                self.check(adapter.build_launch_plan(valid, old_check, PlanScope.SYNTHETIC, policy),
                           "PLAN_ARTIFACT_MISMATCH", ResultStatus.STALE)
                self.check(adapter.build_launch_plan(valid, check, PlanScope.SYNTHETIC, base),
                           "RECIPE_SNAPSHOT_MISMATCH")


if __name__ == "__main__":
    unittest.main()
