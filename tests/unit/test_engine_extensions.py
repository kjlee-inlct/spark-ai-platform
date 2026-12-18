"""5B-3: exact optional namespace and common-profile compatibility, no engine I/O."""
import builtins
import importlib
import socket
import subprocess
import unittest
from dataclasses import FrozenInstanceError, replace
from unittest.mock import patch

from core.contracts.engine import (
    MAX_OPTIONAL_ENTRIES, BackendKind, CapabilityMatrix, EngineCapabilityExtension,
    EngineDescriptor, EngineExtensionKey, EstimateState, ExpectedIdentity,
    ExtensionResourceEstimate, ExtensionResourceProfile, ExtensionResourceSpec,
    ExtensionResourceUnit, ResourceEstimate, Support, validate_extension_resources,
)
from core.contracts.recipe import CAPABILITIES, RESOURCE_UNITS, ResultStatus
from test_engine_contract import D, E, M, P, sample
from test_recipe_body import EXTENSIONS, POLICY, encode, fixture
from core.contracts.identity import parse_recipe
import test_engine_vllm
import test_engine_llama_cpp


def make_values():
    # Inline synthetic metadata only, not a third concrete adapter or actual
    # SGLang feature claim. Static fraction is explicitly NOT common GMU.
    descriptor = EngineDescriptor("synthetic-extension-test", "1", "linux-arm64",
                                  BackendKind.IMAGE, D)
    key = EngineExtensionKey(descriptor, "synthetic-profile", 1)
    identity = ExpectedIdentity(E, descriptor.engine_digest, M)
    ext = EngineCapabilityExtension(
        key,
        (("synthetic_feature", Support.SUPPORTED),
         ("optional_probe", Support.UNKNOWN),
         ("not_supported", Support.UNSUPPORTED)),
        (ExtensionResourceSpec("static_memory_fraction", ExtensionResourceUnit.BASIS_POINTS),
         ExtensionResourceSpec("cpu_threads", ExtensionResourceUnit.THREADS)),
    )
    matrix = CapabilityMatrix("text", 1, tuple(
        (name, Support.UNKNOWN) for name in CAPABILITIES), (ext,))
    estimates = (
        ExtensionResourceEstimate("static_memory_fraction", 6000, ExtensionResourceUnit.BASIS_POINTS,
                                  "fixture", EstimateState.ESTIMATED, sample(), "assumption"),
        ExtensionResourceEstimate("cpu_threads", None, ExtensionResourceUnit.THREADS,
                                  "fixture", EstimateState.UNAVAILABLE, sample(), "assumption"),
    )
    return key, identity, ext, matrix, ExtensionResourceProfile(key, identity, estimates)


class OptionalEngineExtensionTests(unittest.TestCase):
    def setUp(self):
        self.key, self.identity, self.ext, self.matrix, self.profile = make_values()

    def assert_status(self, result, status, code=None):
        self.assertEqual(result.status, status, result.issue)
        if status is not ResultStatus.OK:
            self.assertIsNone(result.value)
            if code is not None:
                self.assertEqual(result.issue.code, code)

    def test_common_shape_and_unknown_are_not_overridden(self):
        self.assertEqual(len(CAPABILITIES), 9)
        self.assertEqual(len(RESOURCE_UNITS), 14)
        self.assertEqual(len(self.matrix.entries), 9)
        self.assert_status(self.matrix.demand("synthetic_feature"), ResultStatus.UNKNOWN)
        self.assert_status(self.matrix.demand("static_memory_fraction"), ResultStatus.UNKNOWN)
        self.assert_status(self.matrix.demand("ple"), ResultStatus.UNKNOWN)
        self.assert_status(self.matrix.demand("generation"), ResultStatus.UNKNOWN)
        with self.assertRaises(ValueError):
            replace(self.matrix, entries=self.matrix.entries[:-1])
        old = CapabilityMatrix(self.matrix.kind, self.matrix.version, self.matrix.entries)
        self.assertEqual(old.extensions, ())
        self.assert_status(old.extension(self.key), ResultStatus.UNKNOWN)

    def test_namespace_exact_descriptor_kind_version_and_states(self):
        found = self.matrix.extension(self.key)
        self.assertEqual(found.value, self.ext)
        self.assert_status(found.value.demand("synthetic_feature"), ResultStatus.OK)
        self.assert_status(found.value.demand("optional_probe"), ResultStatus.UNKNOWN)
        self.assert_status(found.value.demand("not_supported"), ResultStatus.UNSUPPORTED)
        self.assert_status(found.value.demand("unregistered"), ResultStatus.UNKNOWN)
        self.assert_status(found.value.demand(None), ResultStatus.INVALID)
        for wrong in (replace(self.key, kind="other"), replace(self.key, version=2),
                      replace(self.key, descriptor=replace(self.key.descriptor, adapter_version="2")),
                      replace(self.key, descriptor=replace(self.key.descriptor, family="other")),
                      replace(self.key, descriptor=replace(self.key.descriptor, backend_digest=E)),
                      replace(self.key, descriptor=replace(self.key.descriptor, platform="linux-x86_64"))):
            self.assert_status(self.matrix.extension(wrong), ResultStatus.UNKNOWN)
        self.assert_status(self.matrix.extension("synthetic-profile"), ResultStatus.INVALID)
        second = replace(self.ext, key=replace(self.key, version=2))
        multi = replace(self.matrix, extensions=(self.ext, second))
        self.assertIs(multi.extension(second.key).value, second)
        self.assertIs(multi.extension(self.key).value, self.ext)

    def test_malformed_duplicate_reserved_and_cross_descriptor_schema(self):
        for bad in (
            lambda: replace(self.key, version=True),
            lambda: replace(self.key, kind="bad/name"),
            lambda: replace(self.ext, capabilities=(("generation", Support.SUPPORTED),)),
            lambda: replace(self.ext, capabilities=(("gmu", Support.SUPPORTED),)),
            lambda: replace(self.ext, capabilities=(("foo", "SUPPORTED"),)),
            lambda: replace(self.ext, capabilities=self.ext.capabilities * 2),
            lambda: replace(self.ext, resources=self.ext.resources * 2),
            lambda: replace(self.ext, capabilities=(("cpu_threads", Support.SUPPORTED),)),
            lambda: ExtensionResourceSpec("gmu", ExtensionResourceUnit.BASIS_POINTS),
            lambda: ExtensionResourceSpec("vision", ExtensionResourceUnit.THREADS),
            lambda: ExtensionResourceSpec("cpu_threads", "threads"),
            lambda: replace(self.ext, capabilities=(), resources=()),
            lambda: replace(self.ext, capabilities=tuple(
                (f"cap-{i}", Support.UNKNOWN) for i in range(MAX_OPTIONAL_ENTRIES+1))),
            lambda: replace(self.matrix, extensions=(self.ext, self.ext)),
            lambda: replace(self.matrix, extensions=(self.ext, replace(
                self.ext, key=replace(self.key, descriptor=replace(self.key.descriptor, family="other"))))),
            lambda: replace(self.matrix, extensions=[self.ext]),
        ):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    bad()
        with self.assertRaises(FrozenInstanceError):
            self.ext.key = self.key

    def test_resource_unit_value_state_provenance_and_exact_type(self):
        fraction, threads = self.profile.estimates
        self.assertEqual(fraction.value, 6000)
        self.assertIsNone(threads.value)
        self.assertEqual(replace(fraction, value=0).value, 0)
        self.assertEqual(replace(fraction, value=10000).value, 10000)
        for bad in (lambda: replace(fraction, value=10001),
                    lambda: replace(fraction, value=True),
                    lambda: replace(fraction, value=-1),
                    lambda: replace(fraction, unit="basis_points"),
                    lambda: replace(fraction, state=EstimateState.UNAVAILABLE),
                    lambda: replace(threads, value=0),
                    lambda: replace(threads, state=EstimateState.ESTIMATED),
                    lambda: replace(fraction, source_id="bad/source"),
                    lambda: replace(fraction, sampled_at=None),
                    lambda: replace(fraction, assumption_id="bad assumption"),
                    lambda: replace(fraction, name="gmu"),
                    lambda: ResourceEstimate("static_memory_fraction", 6000, "basis_points",
                                             "fixture", EstimateState.ESTIMATED, sample(), "fixture"),
                    lambda: replace(self.profile, estimates=(fraction, fraction)),
                    lambda: replace(self.profile, estimates=(ResourceEstimate(
                        "gmu", 6000, "basis_points", "fixture", EstimateState.ESTIMATED,
                        sample(), "assumption"),))):
            with self.assertRaises(ValueError):
                bad()

    def test_resource_profile_success_preserves_unknown_and_provenance(self):
        out = validate_extension_resources(self.matrix, self.key, self.identity, self.profile)
        self.assert_status(out, ResultStatus.OK)
        self.assertEqual(out.value, tuple(sorted(self.profile.estimates, key=lambda item: item.name)))
        self.assertIsNone(out.value[0].value)
        self.assertEqual(out.value[0].state, EstimateState.UNAVAILABLE)
        self.assertEqual(out.value[1].sampled_at, sample())
        self.assertEqual(out.value[1].assumption_id, "assumption")

    def test_profile_wrong_identity_kind_version_and_plan_rejected(self):
        for changed in (replace(self.profile, identity=replace(self.identity, recipe_digest=P)),
                        replace(self.profile, identity=replace(self.identity, model_manifest_digest=P)),
                        replace(self.profile, key=replace(self.key, kind="other")),
                        replace(self.profile, key=replace(self.key, version=2))):
            self.assert_status(validate_extension_resources(
                self.matrix, self.key, self.identity, changed), ResultStatus.STALE,
                "EXTENSION_PROFILE_IDENTITY")
        other = replace(self.key, descriptor=replace(self.key.descriptor, backend_digest=E))
        other_identity = replace(self.identity, engine_digest=other.descriptor.engine_digest)
        other_profile = replace(self.profile, key=other, identity=other_identity)
        self.assert_status(validate_extension_resources(
            self.matrix, self.key, self.identity, other_profile), ResultStatus.STALE)
        with self.assertRaises(ValueError):
            replace(self.profile, identity=replace(self.identity, plan_digest=P))
        self.assert_status(validate_extension_resources(
            self.matrix, self.key, replace(self.identity, plan_digest=P), self.profile),
            ResultStatus.INVALID, "EXTENSION_PROFILE_INPUT")

    def test_profile_incomplete_unregistered_unit_measured_and_no_schema(self):
        first, second = self.profile.estimates
        for profile, status, code in (
            (replace(self.profile, estimates=(first,)), ResultStatus.UNKNOWN, "EXTENSION_PROFILE_INCOMPLETE"),
            (replace(self.profile, estimates=(first, second, replace(second, name="other"))),
             ResultStatus.UNSUPPORTED, "EXTENSION_RESOURCE_UNREGISTERED"),
            (replace(self.profile, estimates=(replace(first, unit=ExtensionResourceUnit.BYTES), second)),
             ResultStatus.INVALID, "EXTENSION_PROFILE_MISMATCH"),
            (replace(self.profile, estimates=(replace(first, state=EstimateState.MEASURED), second)),
             ResultStatus.INVALID, "EXTENSION_PROFILE_MISMATCH"),
        ):
            self.assert_status(validate_extension_resources(
                self.matrix, self.key, self.identity, profile), status, code)
        empty = replace(self.matrix, extensions=())
        self.assert_status(validate_extension_resources(
            empty, self.key, self.identity, self.profile), ResultStatus.UNKNOWN)
        no_resources = replace(self.matrix, extensions=(replace(self.ext, resources=()),))
        self.assert_status(validate_extension_resources(
            no_resources, self.key, self.identity, replace(self.profile, estimates=())),
            ResultStatus.UNKNOWN, "EXTENSION_RESOURCES_UNKNOWN")

    def test_v1_recipe_rejects_extra_common_names_and_units(self):
        for modify in (
            lambda body: body["capabilities"].update(synthetic_feature="SUPPORTED"),
            lambda body: body["resources"]["estimates"].update(cpu_threads={
                "state": "estimated", "value": 2, "unit": "threads", "source_id": "fixture"}),
            lambda body: body["resources"]["estimates"]["weights"].update(unit="threads"),
        ):
            data = fixture()
            modify(data["body"])
            self.assert_status(parse_recipe(encode(data), POLICY, EXTENSIONS), ResultStatus.INVALID)

    def test_shared_profile_preserves_existing_family_results_and_codes(self):
        for cls, prefix in ((test_engine_vllm.VllmTests, "VLLM"),
                            (test_engine_llama_cpp.LlamaCppTests, "LLAMACPP")):
            case = cls()
            case.setUp()
            adapter, validated, profile = case.adapter, case.validated, case.profile()
            matrix = adapter.capabilities(adapter.descriptor).value
            self.assertEqual(matrix.extensions, ())
            self.assert_status(matrix.extension(self.key), ResultStatus.UNKNOWN)
            with patch.object(importlib, "import_module", side_effect=AssertionError("import")) as imp, \
                 patch.object(subprocess, "Popen", side_effect=AssertionError("process")) as proc, \
                 patch.object(socket, "socket", side_effect=AssertionError("net")) as net, \
                 patch.object(builtins, "open", side_effect=AssertionError("file")) as io:
                out = adapter.estimate_resources(validated, tuple(reversed(profile)))
                self.assert_status(out, ResultStatus.OK)
                self.assertEqual(out.value, tuple(sorted(profile, key=lambda item: item.name)))
                self.assert_status(adapter.estimate_resources(validated, profile[:-1]),
                                   ResultStatus.UNKNOWN, prefix+"_PROFILE_INCOMPLETE")
                self.assert_status(adapter.estimate_resources(validated, profile+profile[:1]),
                                   ResultStatus.UNKNOWN, prefix+"_PROFILE_INCOMPLETE")
                self.assert_status(adapter.estimate_resources(
                    validated, self.profile.estimates), ResultStatus.INVALID, prefix+"_ESTIMATE_INPUT")
                changed = (replace(profile[0], source_id="wrong"),) + profile[1:]
                self.assert_status(adapter.estimate_resources(validated, changed),
                                   ResultStatus.INVALID, prefix+"_PROFILE_MISMATCH")
                self.assert_status(adapter.estimate_resources(
                    replace(validated, descriptor=self.key.descriptor), profile),
                    ResultStatus.INVALID, prefix+"_ESTIMATE_INPUT")
                for spy in (imp, proc, net, io):
                    spy.assert_not_called()

    def test_optional_lookup_and_profile_validation_no_effect(self):
        with patch.object(importlib, "import_module", side_effect=AssertionError("import")) as imp, \
             patch.object(subprocess, "Popen", side_effect=AssertionError("process")) as proc, \
             patch.object(socket, "socket", side_effect=AssertionError("network")) as net, \
             patch.object(builtins, "open", side_effect=AssertionError("file")) as io:
            self.assert_status(self.matrix.extension(self.key), ResultStatus.OK)
            self.assert_status(validate_extension_resources(
                self.matrix, self.key, self.identity, self.profile), ResultStatus.OK)
            for spy in (imp, proc, net, io):
                spy.assert_not_called()


if __name__ == "__main__":
    unittest.main()
