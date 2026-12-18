"""Explicit plugin registration, exact versions and safe retirement."""
import builtins
import importlib
import json
import socket
import subprocess
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import Mock, patch

from core.contracts.engine import descriptor_from_recipe
from core.contracts.identity import parse_recipe
from core.contracts.recipe import ResultStatus
from engines.registry import CONTRACT_VERSION, EnginePlugin, PluginCatalog, PluginState
from engines.vllm.adapter import VllmAdapter
from engines.vllm.plugin import PLUGIN as VLLM
from engines.llama_cpp.adapter import LlamaCppAdapter
from engines.llama_cpp.plugin import PLUGIN as LLAMA
from test_engine_vllm import VLLM_POLICY
from test_engine_llama_cpp import LLAMA_POLICY

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "p1" / "engines"


class PluginCatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = PluginCatalog((VLLM, LLAMA))
        self.raw = {f: (ROOT / f"fx-{f}-engine-01.json").read_bytes()
                    for f in ("vllm", "llamacpp")}
        self.policies = {"vllm": VLLM_POLICY, "llamacpp": LLAMA_POLICY}
        self.recipes = {f: self.parse(f, self.catalog) for f in self.raw}
        for result in self.recipes.values():
            self.assertEqual(result.status, ResultStatus.OK, result.issue)
        self.desc = {f: descriptor_from_recipe(r.value).value for f, r in self.recipes.items()}

    def parse(self, family, catalog, *, raw=None, historical=False, experimental=False):
        validators = (catalog.historical_validators() if historical else
                      catalog.new_recipe_validators(include_experimental=experimental))
        return parse_recipe(self.raw[family] if raw is None else raw,
                            self.policies[family], validators)

    def test_builtin_registration_and_exact_descriptor(self):
        for family, cls in (("vllm", VllmAdapter), ("llamacpp", LlamaCppAdapter)):
            desc = self.desc[family]
            result = self.catalog.resolve(desc)
            self.assertEqual(result.status, ResultStatus.OK, result.issue)
            self.assertIs(type(result.value), cls)
            self.assertEqual(result.value.descriptor, desc)
        self.assertEqual(self.catalog.resolve(replace(self.desc["vllm"], adapter_version="2")).status,
                         ResultStatus.UNSUPPORTED)
        self.assertEqual(self.catalog.resolve(replace(self.desc["vllm"], family="unregistered")).status,
                         ResultStatus.UNSUPPORTED)

    def test_duplicates_invalid_metadata_and_no_factory_on_registration(self):
        factory = Mock()
        plugin = replace(VLLM, factory=factory)
        catalog = PluginCatalog((plugin, LLAMA))
        self.assertEqual(self.parse("vllm", catalog).status, ResultStatus.OK)
        factory.assert_not_called()
        with self.assertRaises(ValueError):
            PluginCatalog((VLLM, replace(VLLM, state=PluginState.DISABLED)))
        with self.assertRaises(ValueError):
            replace(VLLM, extension_schema_version=True)
        with self.assertRaises(ValueError):
            replace(VLLM, state=PluginState.RETIRED)
        with self.assertRaises(ValueError):
            replace(VLLM, validator=None)

    def test_lifecycle_blocks_new_selection_preserves_historical_validation(self):
        original = self.recipes["vllm"].value
        for state in (PluginState.DEPRECATED, PluginState.DISABLED, PluginState.RETIRED):
            with self.subTest(state=state):
                factory = Mock()
                plugin = replace(VLLM, state=state,
                                 factory=None if state is PluginState.RETIRED else factory)
                catalog = PluginCatalog((plugin, LLAMA))
                self.assertEqual(catalog.describe("vllm", "1").value.state, state)
                self.assertEqual(catalog.resolve(self.desc["vllm"]).status, ResultStatus.BLOCKED)
                self.assertNotEqual(self.parse("vllm", catalog).status, ResultStatus.OK)
                historical = self.parse("vllm", catalog, historical=True)
                self.assertEqual(historical.status, ResultStatus.OK, historical.issue)
                self.assertEqual(historical.value, original)
                self.assertEqual(catalog.resolve(self.desc["llamacpp"]).status, ResultStatus.OK)
                factory.assert_not_called()
        self.assertEqual(self.catalog.resolve(self.desc["vllm"]).status, ResultStatus.OK)

    def test_retired_code_absent_and_metadata_still_readable(self):
        tombstone = replace(VLLM, state=PluginState.RETIRED, factory=None, validator=None)
        catalog = PluginCatalog((tombstone, LLAMA))
        self.assertEqual(catalog.describe("vllm", "1").value, tombstone)
        self.assertEqual(catalog.resolve(self.desc["vllm"]).status, ResultStatus.BLOCKED)
        self.assertNotEqual(self.parse("vllm", catalog, historical=True).status, ResultStatus.OK)
        # Stored bytes/digest/receipt are not a responsibility of the catalog.
        self.assertEqual(self.recipes["vllm"].value.digest,
                         self.parse("vllm", self.catalog).value.digest)

    def test_experimental_and_incompatible_contract(self):
        candidate = replace(VLLM, state=PluginState.EXPERIMENTAL)
        catalog = PluginCatalog((candidate, LLAMA))
        self.assertEqual(catalog.resolve(self.desc["vllm"]).status, ResultStatus.BLOCKED)
        self.assertEqual(catalog.resolve(self.desc["vllm"], include_experimental=True).status,
                         ResultStatus.OK)
        self.assertNotEqual(self.parse("vllm", catalog).status, ResultStatus.OK)
        self.assertEqual(self.parse("vllm", catalog, experimental=True).status, ResultStatus.OK)
        incompatible = PluginCatalog((replace(VLLM, contract_version=CONTRACT_VERSION+1),))
        self.assertEqual(incompatible.resolve(self.desc["vllm"]).status, ResultStatus.UNSUPPORTED)
        self.assertNotEqual(self.parse("vllm", incompatible).status, ResultStatus.OK)

    def test_two_adapter_versions_same_extension_schema_no_fallback(self):
        data = json.loads(self.raw["vllm"])
        data["body"]["engine"]["adapter_version"] = "2"
        raw = json.dumps(data).encode()
        first = Mock(wraps=VLLM.validator)
        second = Mock(return_value=True)
        second_factory = Mock(side_effect=ValueError("private detail"))
        catalog = PluginCatalog((replace(VLLM, validator=first),
                                 replace(VLLM, adapter_version="2", validator=second,
                                         factory=second_factory)))
        out = self.parse("vllm", catalog, raw=raw)
        self.assertEqual(out.status, ResultStatus.OK, out.issue)
        first.assert_not_called()
        second.assert_called_once()
        second_factory.assert_not_called()
        failed = catalog.resolve(descriptor_from_recipe(out.value).value)
        self.assertEqual(failed.status, ResultStatus.FAILED)
        self.assertNotIn("private detail", repr(failed))
        data["body"]["engine"]["adapter_version"] = "3"
        second.reset_mock()
        self.assertNotEqual(self.parse("vllm", catalog, raw=json.dumps(data).encode()).status,
                            ResultStatus.OK)
        first.assert_not_called()
        second.assert_not_called()

    def test_malformed_factory_and_validator_redacted(self):
        other = self.catalog.resolve(self.desc["llamacpp"]).value
        factory = Mock(return_value=other)
        catalog = PluginCatalog((replace(VLLM, factory=factory),))
        result = catalog.resolve(self.desc["vllm"])
        self.assertEqual(result.status, ResultStatus.INVALID)
        self.assertIsNone(result.value)
        for bad in (Mock(return_value=1), Mock(side_effect=RuntimeError("private detail"))):
            catalog = PluginCatalog((replace(VLLM, validator=bad),))
            result = self.parse("vllm", catalog)
            self.assertNotEqual(result.status, ResultStatus.OK)
            self.assertNotIn("private detail", repr(result))

    def test_catalog_does_not_import_or_execute_plugin_by_name(self):
        # Patch pre-imported objects: string targets use importlib during mock setup.
        with patch.object(importlib, "import_module", side_effect=AssertionError("dynamic import")) as imp, \
             patch.object(subprocess, "Popen", side_effect=AssertionError("process")) as proc, \
             patch.object(socket, "socket", side_effect=AssertionError("network")) as net, \
             patch.object(builtins, "open", side_effect=AssertionError("file access")) as io:
            self.assertEqual(self.catalog.resolve(self.desc["vllm"]).status, ResultStatus.OK)
            self.assertEqual(self.parse("llamacpp", self.catalog).status, ResultStatus.OK)
            self.assertEqual(self.catalog.resolve(replace(self.desc["vllm"], family="unregistered")).status,
                             ResultStatus.UNSUPPORTED)
            for spy in (imp, proc, net, io):
                spy.assert_not_called()
