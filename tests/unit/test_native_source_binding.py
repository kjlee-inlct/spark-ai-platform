"""The existing Alzeo reader is the source of a read-only P1 declaration."""
import unittest
from pathlib import Path

from core.compatibility.native_source import (
    bind_native, declared_native_inputs, load_native_source_provider, observe_native_serving,
)
from core.contracts.recipe import ResultStatus
from dashboard import recipes as rp

ROOT = Path(__file__).resolve().parents[2]


class NativeSourceBindingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assignments = rp.parse_assignments((ROOT / "install.sh").read_text())
        cls.recipes = rp.builtins(assignments, rp.load_templates(ROOT))

    def test_all_builtin_aliases_resolve_their_original_sources(self):
        for recipe in self.recipes:
            self.assertEqual(rp.validate(recipe), [])
        loaded = load_native_source_provider(tuple(self.recipes))
        self.assertEqual(loaded.status, ResultStatus.OK, loaded.issue)
        self.assertEqual(set(loaded.value.bindings), set(rp.BUILTIN_IDS))
        for recipe in self.recipes:
            with self.subTest(recipe=recipe["id"]):
                binding = loaded.value.resolve(recipe["id"]).value
                public = binding.public()
                self.assertEqual(public["selection_id"], recipe["id"])
                self.assertEqual(public["model"], recipe["model"])
                self.assertEqual(public["engine"]["backend_digest"],
                                 recipe["engine"]["image"].split("@", 1)[1])
                self.assertEqual(public["scope"], "native_source_declaration")
                self.assertFalse(public["artifact_selection_complete"])
                self.assertFalse(public["generation_bound"])
                if recipe["lane"] == "27b":
                    self.assertEqual(public["drafter_relation"], "separate_revision")
                    self.assertEqual(public["drafter"], {k: recipe["drafter"][k]
                                                          for k in ("repo", "revision")})
                else:
                    self.assertEqual(public["drafter_relation"], "model_revision")
                    self.assertIsNone(public["drafter"])
        self.assertEqual(loaded.value.resolve("absent").status, ResultStatus.UNKNOWN)

    def test_duplicate_and_malformed_sources_fail_without_default_selection(self):
        recipe = self.recipes[0]
        self.assertEqual(load_native_source_provider((recipe, recipe)).status, ResultStatus.BLOCKED)
        self.assertEqual(load_native_source_provider(()).status, ResultStatus.INVALID)
        self.assertEqual(bind_native({**recipe, "model": {**recipe["model"], "revision": "main"}}).status,
                         ResultStatus.INVALID)
        self.assertEqual(bind_native({**recipe, "drafter": {"algorithm": "NEXTN", "repo": "other/model"}}).status,
                         ResultStatus.INVALID)
        self.assertEqual(bind_native({**recipe, "engine": {**recipe["engine"], "image": "not-an-image"}}).status,
                         ResultStatus.INVALID)
        self.assertEqual(bind_native({**recipe, "engine": {**recipe["engine"], "image": "example:tag"}}).value.public()[
            "engine"], None)

    def test_provider_keeps_a_source_snapshot_after_native_input_changes(self):
        original = self.recipes[0]
        recipe = {**original, "model": dict(original["model"])}
        provider = load_native_source_provider((recipe,)).value
        expected = original["model"]["revision"]
        recipe["model"]["revision"] = "0" * 40
        self.assertEqual(provider.resolve(original["id"]).value.model.revision, expected)

    def test_installed_source_requires_exact_drafter_image_and_observed_alias(self):
        recipe = self.recipes[0]
        binding = bind_native(recipe).value
        installed = {key: dict(recipe[key]) for key in ("model", "engine", "drafter")}
        observed = {"served_model_name": "live-alias", "model_path": binding.model.repo,
                    "revision": binding.model.revision}
        good = observe_native_serving(binding, installed, "live-alias", observed)
        self.assertTrue(good["matched"])
        self.assertEqual(good["served_alias"], "live-alias")
        self.assertFalse(good["generation_bound"])
        for field, value in (("revision", None), ("model_path", "other/model"),
                             ("served_model_name", "stock")):
            with self.subTest(field=field):
                self.assertFalse(observe_native_serving(
                    binding, installed, "live-alias", {**observed, field: value})["matched"])
        self.assertFalse(observe_native_serving(binding, installed, None, observed)["matched"])
        for key, field, value in (("model", "revision", "0" * 40),
                                  ("drafter", "revision", "0" * 40),
                                  ("engine", "image", "example/engine:tag")):
            with self.subTest(key=key):
                wrong = {**installed, key: {**installed[key], field: value}}
                self.assertFalse(observe_native_serving(binding, wrong, "live-alias", observed)["matched"])

    def test_invocation_inventory_keeps_repo_revisions_and_local_inputs_separate(self):
        for recipe in (self.recipes[0], self.recipes[6]):
            with self.subTest(recipe=recipe["id"]):
                binding = bind_native(recipe).value
                installed = {key: dict(recipe[key]) for key in ("model", "engine", "drafter")}
                paths = ({"role": "chat_template", "path": "/out/chat-template.jinja",
                          "selection": "explicit"},)
                result = declared_native_inputs(binding, installed, paths)
                self.assertTrue(result["source_match"])
                self.assertEqual([x["role"] for x in result["components"]],
                                 ["model", "drafter"] if recipe["lane"] == "27b" else ["model"])
                self.assertEqual(result["local_inputs"], list(paths))
                self.assertFalse(result["artifact_selection_complete"])
                self.assertFalse(result["bytes_verified"])
                self.assertFalse(declared_native_inputs(binding, installed, None)["source_match"])
                changed = {**installed, "model": {**installed["model"], "revision": "0" * 40}}
                self.assertFalse(declared_native_inputs(binding, changed, paths)["source_match"])
                for invalid in (
                    ({"role": "chat_template", "path": "/out/../secret", "selection": "explicit"},),
                    ({"role": "ple_output", "path": "/ple", "selection": "explicit"},),
                    ({"role": [], "path": "/out/a", "selection": "explicit"},),
                    ({"role": "chat_template", "path": "/out/a", "selection": []},),
                    ({"role": "chat_template", "path": [], "selection": "explicit"},),
                    ({"role": "chat_template", "path": "/out/a", "selection": "explicit"},
                     {"role": "chat_template", "path": "/out/b", "selection": "explicit"}),
                    (dict(paths[0]), dict(paths[0])),
                ):
                    with self.subTest(invalid=invalid):
                        refused = declared_native_inputs(binding, installed, invalid)
                        self.assertFalse(refused["source_match"])
                        self.assertEqual(refused["local_inputs"], [])


if __name__ == "__main__":
    unittest.main()
