"""Native Cockpit Recipe snapshot: invalid input never becomes a JSON authority."""
import importlib.util
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve()
DASH = HERE.parents[1]
REPO = HERE.parents[2]
ENV_BEFORE = dict(os.environ)


class RecipeSnapshot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="cockpit-recipes-"))
        (cls.tmp / "config" / "recipes").mkdir(parents=True)
        (cls.tmp / "config" / "api-key").write_text("test-only\n")
        os.environ.update(
            HOME=str(cls.tmp), COCKPIT_DRY_RUN="1",
            COCKPIT_CONFIG_DIR=str(cls.tmp / "config"), COCKPIT_REPO_DIR=str(REPO),
            COCKPIT_SYSTEMD_DIR=str(cls.tmp / "units"), COCKPIT_PORT="0",
            COCKPIT_AGENT_PORT="0", COCKPIT_AUTOHEAL="0",
        )
        (cls.tmp / "units").mkdir()
        sys.path.insert(0, str(DASH))
        spec = importlib.util.spec_from_file_location("cockpit_recipe_snapshot_under_test",
                                                       DASH / "cockpit.py")
        cls.cp = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.cp)

    @classmethod
    def tearDownClass(cls):
        os.environ.clear()
        os.environ.update(ENV_BEFORE)
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def setUp(self):
        self.cp.RECIPES_CACHE.update(ts=0.0, data=None)
        for path in (self.tmp / "config" / "recipes").glob("*.json"):
            path.unlink()

    def test_native_provider_binding_reaches_the_actual_recipe_rows(self):
        rp = self.cp.rp
        stock = rp.builtin("stock", rp.parse_assignments((REPO / "install.sh").read_text()),
                           rp.load_templates(REPO))
        custom = {**stock, "id": "my-stock", "builtin": False,
                  "engine": {**stock["engine"], "image": "example/engine:reviewed"}}
        (self.tmp / "config" / "recipes" / "my-stock.json").write_text(json.dumps(custom))
        with (mock.patch.object(self.cp, "registry_snapshot", return_value={"images": [], "models": []}),
              mock.patch.object(self.cp, "box_info", return_value={"cls": "128"})):
            snapshot = self.cp.recipes_snapshot(max_age=0.0)
        self.assertEqual(len(snapshot["builtin"]), 9)
        for row in snapshot["builtin"]:
            with self.subTest(recipe=row["recipe"]["id"]):
                binding = row["native_source_binding"]
                self.assertEqual(binding["selection_id"], row["recipe"]["id"])
                self.assertEqual(binding["model"], row["recipe"]["model"])
                self.assertEqual(binding["drafter_relation"],
                                 row["declared_component_sources"]["drafter_relation"])
                self.assertFalse(binding["generation_bound"])
        self.assertEqual(snapshot["builtin"][0]["native_decimal_options"]["--mem-fraction-static"], "0.5")
        self.assertEqual(snapshot["builtin"][6]["native_decimal_options"]["--mem-fraction-static"], "0.85")
        custom_row = snapshot["custom"][0]
        self.assertEqual(custom_row["native_source_binding"]["selection_id"], "my-stock")
        self.assertIsNone(custom_row["native_source_binding"]["engine"])  # tag has no digest

    def test_served_alias_requires_current_engine_reply_and_unique_installed_recipe(self):
        rp = self.cp.rp
        stock = rp.builtin("stock", rp.parse_assignments((REPO / "install.sh").read_text()),
                           rp.load_templates(REPO))
        model, draft = stock["model"], stock["drafter"]
        alias = "actual-live-alias"
        invocation = self.tmp / "units" / "source-only-27b.service"
        invocation.write_text(
            f"# --served-model-name ignored-comment\n  {stock['engine']['image']} \\\n"
            f"  python3 -m sglang.launch_server \\\n"
            f"    --model-path {model['repo']} --revision {model['revision']} \\\n"
            f"    --served-model-name {alias} --speculative-algorithm DFLASH \\\n"
            f"    --speculative-draft-model-path {draft['repo']} \\\n"
            f"    --speculative-draft-model-revision {draft['revision']} \\\n"
            f"    --chat-template /out/chat-template-sglang.jinja \\\n"
            f"    --config /out/engine-secrets.yaml\n")
        sample = {"data": {"info": {"served_model_name": alias, "model_path": model["repo"],
                                    "revision": model["revision"]},
                           "_autofit_activation": ("qwen38-sglang.service", "100")},
                  "ts": time.time()}

        def read(sample_row):
            self.cp.RECIPES_CACHE.update(ts=0.0, data=None)
            with (mock.patch.object(self.cp, "INSTALLED_INVOCATION", {"27b": invocation}),
                  mock.patch.object(self.cp, "autofit_activation",
                                    return_value=("qwen38-sglang.service", "100")),
                  mock.patch.dict(self.cp.STATE, {"engine_info": sample_row}),
                  mock.patch.object(self.cp, "registry_snapshot", return_value={"images": [], "models": []}),
                  mock.patch.object(self.cp, "box_info", return_value={"cls": "128"})):
                return self.cp.recipes_snapshot(max_age=0.0)

        self.assertEqual(rp.served_alias_from_text(invocation.read_text()), alias)
        row = next(x for x in read(sample)["builtin"] if x["recipe"]["id"] == "stock")
        self.assertEqual(row["native_served_observation"]["served_alias"], alias)
        self.assertTrue(row["native_served_observation"]["matched"])
        self.assertFalse(row["native_served_observation"]["generation_bound"])
        inventory = row["native_invocation_inputs"]
        self.assertTrue(inventory["source_match"])
        self.assertEqual([x["role"] for x in inventory["components"]], ["model", "drafter"])
        self.assertEqual([x["role"] for x in inventory["local_inputs"]],
                         ["chat_template", "engine_config"])
        self.assertFalse(inventory["artifact_selection_complete"])
        self.assertFalse(inventory["bytes_verified"])
        for stale in ({**sample, "ts": time.time() - 70},
                      {**sample, "data": {**sample["data"], "_autofit_activation":
                                              ("qwen38-sglang.service", "99")}},
                      {**sample, "data": {**sample["data"], "info":
                                              {**sample["data"]["info"], "revision": "0" * 40}}}):
            observed = next(x for x in read(stale)["builtin"] if x["recipe"]["id"] == "stock")
            self.assertFalse((observed["native_served_observation"] or {}).get("matched"))
        duplicate = {**stock, "id": "custom-stock", "builtin": False}
        (self.tmp / "config" / "recipes" / "custom-stock.json").write_text(json.dumps(duplicate))
        rows = read(sample)
        self.assertFalse(next(x for x in rows["builtin"] if x["recipe"]["id"] == "stock")
                         ["native_served_observation"]["matched"])
        self.assertFalse(rows["custom"][0]["native_served_observation"]["matched"])

    def test_native_telemetry_uses_current_activation_and_never_cached_authority(self):
        unit, enter = "qwen38-sglang.service", "100"
        activation = (unit, enter)
        now = time.monotonic_ns()
        fast = {"activation": activation, "mono_ns": now - 1_000_000,
                "ts": time.time(), "data": {"healthy": True,
                    "load": [{"num_reqs": 2, "num_waiting_reqs": 1}]}}
        metrics = {"activation": activation, "mono_ns": now - 1_000_000,
                   "ts": time.time(), "data": {"lane": unit, "read": True,
                       "engine": "sglang", "requests": 3, "generated_tokens": 42,
                       "watched_s": 5.0}}
        stock = self.cp.rp.builtin("stock", self.cp.rp.parse_assignments((REPO / "install.sh").read_text()),
                                   self.cp.rp.load_templates(REPO))
        alias = "observed-alias"
        row = {"native_source_binding": {"lane": "27b", "model": stock["model"]},
               "native_served_observation": {"matched": True, "served_alias": alias}}
        cached = {"builtin": [row], "custom": []}
        info = {"ts": time.time(), "data": {"_autofit_activation": activation,
                "info": {"served_model_name": alias, "model_path": stock["model"]["repo"],
                         "revision": stock["model"]["revision"]}}}
        self.cp.RECIPES_CACHE.update(ts=time.time(), data=cached)
        with (mock.patch.object(self.cp, "autofit_activation", return_value=activation),
              mock.patch.dict(self.cp.STATE, {"engine_info": info,
                                              "engine_fast": fast, "engine_metrics": metrics})):
            result = self.cp.recipes_snapshot()
            self.assertEqual(result["native_telemetry"]["generated_tokens"], 42)
            self.assertEqual(result["native_telemetry"]["running"], 2)
            self.assertFalse(result["native_telemetry"]["generation_bound"])
            self.assertNotIn("native_telemetry", cached)  # no cached readiness
            for key, changed in (("activation", (unit, "101")),
                                 ("mono_ns", now - 16_000_000_000)):
                with mock.patch.dict(metrics, {key: changed}):
                    self.assertIsNone(self.cp.recipes_snapshot()["native_telemetry"])
            with mock.patch.dict(info["data"]["info"], {"served_model_name": "other"}):
                self.assertIsNone(self.cp.recipes_snapshot()["native_telemetry"])
            with mock.patch.dict(fast["data"], {"load": None}):
                self.assertIsNone(self.cp.recipes_snapshot()["native_telemetry"])
            with mock.patch.dict(metrics["data"], {"read": False}):
                self.assertIsNone(self.cp.recipes_snapshot()["native_telemetry"])
            with mock.patch.dict(metrics["data"], {"requests": float("inf")}):
                self.assertIsNone(self.cp.recipes_snapshot()["native_telemetry"])

    def test_sampler_marks_only_stable_native_activation(self):
        unit = "qwen38-sglang.service"
        with (mock.patch.object(self.cp, "autofit_activation",
                                side_effect=[(unit, "10"), (unit, "11")]),
              mock.patch.object(self.cp.time, "sleep", side_effect=InterruptedError)):
            with self.assertRaises(InterruptedError):
                self.cp.sampler(1, {"engine_fast": lambda: {"healthy": True}})
        self.assertNotIn("activation", self.cp.STATE["engine_fast"])
        with (mock.patch.object(self.cp, "autofit_activation", return_value=(unit, "11")),
              mock.patch.object(self.cp.time, "sleep", side_effect=InterruptedError)):
            with self.assertRaises(InterruptedError):
                self.cp.sampler(1, {"engine_fast": lambda: {"healthy": True}})
        self.assertEqual(self.cp.STATE["engine_fast"]["activation"], (unit, "11"))
        self.assertGreater(self.cp.STATE["engine_fast"]["mono_ns"], 0)

    def test_explicit_native_recipe_revision_audit_reads_model_and_drafter(self):
        rp = self.cp.rp
        native = rp.builtin("stock", rp.parse_assignments((REPO / "install.sh").read_text()),
                            rp.load_templates(REPO))
        self.assertEqual(rp.validate(native), [])
        components = rp.declared_component_sources(native)["components"]
        self.assertEqual([c["scope"] for c in components], ["model", "drafter"])
        cache = self.tmp / "audit-cache"
        responses = {}
        for index, component in enumerate(components):
            repo, rev = component["repo"], component["revision"]
            base = cache / "hub" / ("models--" + repo.replace("/", "--"))
            snap = base / "snapshots" / rev
            blob = base / "blobs" / "weight"
            blob.parent.mkdir(parents=True, exist_ok=True)
            weight = f"weight-{index}".encode()
            blob.write_bytes(weight)
            snap.mkdir(parents=True)
            (snap / "model.safetensors").symlink_to(blob)
            siblings = [{"rfilename": "model.safetensors", "size": len(weight),
                         "lfs": {"sha256": hashlib.sha256(weight).hexdigest(), "size": len(weight)}}]
            if index == 0:
                config = b"{}"
                config_blob = base / "blobs" / "config"
                config_blob.write_bytes(config)
                (snap / "config.json").symlink_to(config_blob)
                digest = hashlib.sha1(b"blob 2\0" + config).hexdigest()
                siblings.append({"rfilename": "config.json", "size": 2, "blobId": digest})
            responses[(repo, rev)] = {"sha": rev, "siblings": siblings}

        def reply(repo, rev):
            return responses[(repo, rev)]

        with (mock.patch.object(self.cp, "lane_caches", return_value=[str(cache)]),
              mock.patch.object(self.cp, "_hub_revision_json", side_effect=reply)):
            result = self.cp.observe_native_recipe_revisions("stock", str(cache))
            self.assertTrue(result["all_source_files_match"])
            self.assertFalse(result["artifact_selection_complete"])
            self.assertFalse(result["bytes_verified"])
            self.assertEqual([x["role"] for x in result["components"]], ["model", "drafter"])
            # A changed drafter with the same size cannot retain a whole-Recipe verdict.
            drafter = components[1]
            (cache / "hub" / ("models--" + drafter["repo"].replace("/", "--")) / "blobs" / "weight").write_bytes(b"WRONG!!!")
            self.assertFalse(self.cp.observe_native_recipe_revisions("stock", str(cache))["all_source_files_match"])
            # A response about another revision cannot authorize any byte read.
            responses[(components[0]["repo"], components[0]["revision"])]["sha"] = "b" * 40
            with mock.patch.object(self.cp.rg, "verify_hub_revision_bytes", side_effect=AssertionError("byte read")):
                self.assertFalse(self.cp.observe_native_recipe_revisions("stock", str(cache))["all_source_files_match"])
            responses[(components[0]["repo"], components[0]["revision"])]["sha"] = components[0]["revision"]
            responses[(components[1]["repo"], components[1]["revision"])]["sha"] = "b" * 40
            with mock.patch.object(self.cp.rg, "verify_hub_revision_bytes", side_effect=AssertionError("byte read")):
                self.assertFalse(self.cp.observe_native_recipe_revisions("stock", str(cache))["all_source_files_match"])
            responses[(components[1]["repo"], components[1]["revision"])]["sha"] = components[1]["revision"]
            responses[(components[1]["repo"], components[1]["revision"])]["siblings"][0]["lfs"]["sha256"] = "bad"
            with mock.patch.object(self.cp.rg, "verify_hub_revision_bytes", side_effect=AssertionError("byte read")):
                self.assertFalse(self.cp.observe_native_recipe_revisions("stock", str(cache))["all_source_files_match"])

        with mock.patch.object(self.cp, "_hub_revision_json", side_effect=AssertionError("Hub call")):
            self.assertFalse(self.cp.observe_native_recipe_revisions("stock", str(self.tmp / "other"))["all_source_files_match"])

    def test_revision_metadata_reader_is_bounded_and_rejects_duplicate_keys(self):
        with mock.patch.object(self.cp.urllib.request, "urlopen",
                               return_value=io.BytesIO(b'{"sha":"a","sha":"b"}')):
            with self.assertRaises(ValueError):
                self.cp._hub_revision_json("o/m", "a" * 40)
        with mock.patch.object(self.cp.urllib.request, "urlopen",
                               return_value=io.BytesIO(b"x" * (16 * 1024 * 1024 + 1))):
            with self.assertRaises(ValueError):
                self.cp._hub_revision_json("o/m", "a" * 40)

    def test_out_of_scope_weight_link_makes_native_presence_unknown(self):
        recipe = {"model": {"repo": "o/m"}}
        registry = {"models": [{"repo_id": "o/m", "revisions": [
            {"rev": "a" * 40, "scan_complete": True,
             "weight_link_scope_complete": False}]}]}
        with mock.patch.object(self.cp.rp, "presence", return_value={"model": True, "drafter": None}):
            self.assertIsNone(self.cp.recipe_presence(recipe, registry)["model"])

    def test_native_presence_is_order_independent_across_two_caches(self):
        rp = self.cp.rp
        native = rp.builtin("flash", rp.parse_assignments((REPO / "install.sh").read_text()),
                            rp.load_templates(REPO))
        repo, rev = native["model"]["repo"], native["model"]["revision"]
        full = {"repo_id": repo, "cache": "cache-b", "scan_complete": True,
                "revisions": [{"rev": rev, "complete": True, "scan_complete": True,
                               "weight_link_scope_complete": True}]}
        partial = {"repo_id": repo, "cache": "cache-a", "scan_complete": True,
                   "revisions": [{"rev": rev, "complete": False, "scan_complete": True,
                                  "weight_link_scope_complete": True}]}
        for models in ([partial, full], [full, partial]):
            with self.subTest(models=models):
                state = self.cp.recipe_presence(native, {"images": [], "models": models})
                self.assertIs(state["model"], True)

    def test_installed_lane_cache_presence_is_distinct_from_on_box_presence(self):
        rp = self.cp.rp
        native = rp.builtin("flash", rp.parse_assignments((REPO / "install.sh").read_text()),
                            rp.load_templates(REPO))
        repo, rev = native["model"]["repo"], native["model"]["revision"]
        cache_a, cache_b = str(self.tmp / "cache-a"), str(self.tmp / "cache-b")
        registry = {"images": [], "caches": [cache_a, cache_b], "managed_repos": [repo],
                    "models": [{"repo_id": repo, "cache": cache_a,
                                "revisions": [{"rev": rev, "complete": False}]},
                               {"repo_id": repo, "cache": cache_b,
                                "revisions": [{"rev": rev, "complete": True}]}]}
        lane_text = self.tmp / "installed-flash.sh"
        with (mock.patch.object(self.cp, "INSTALLED_INVOCATION", {"flash": lane_text}),
              mock.patch.object(self.cp, "registry_snapshot", return_value=registry),
              mock.patch.object(self.cp, "box_info", return_value={"cls": "128"})):
            for path, expected in ((cache_a, False), (cache_b, True)):
                with self.subTest(path=path):
                    lane_text.write_text(f"-v {path}:/root/.cache/huggingface --model-path {repo}")
                    self.cp.RECIPES_CACHE.update(ts=0.0, data=None)
                    row = next(item for item in self.cp.recipes_snapshot(max_age=0.0)["builtin"]
                               if item["recipe"]["id"] == "flash")
                    self.assertIs(row["presence"]["model"], True)
                    scoped = row["lane_cache_presence"]
                    self.assertEqual(scoped["caches"], [path])
                    self.assertIs(scoped["model"], expected)
                    self.assertFalse(scoped["bytes_verified"])
                    self.assertFalse(scoped["artifact_selection_complete"])
            registry["cache_scan_incomplete"] = True
            self.cp.RECIPES_CACHE.update(ts=0.0, data=None)
            row = next(item for item in self.cp.recipes_snapshot(max_age=0.0)["builtin"]
                       if item["recipe"]["id"] == "flash")
            self.assertIsNone(row["lane_cache_presence"]["model"])

    def test_unobserved_or_uninstalled_lane_cache_is_unknown(self):
        native = self.cp.rp.builtin(
            "flash", self.cp.rp.parse_assignments((REPO / "install.sh").read_text()),
            self.cp.rp.load_templates(REPO))
        registry = {"caches": [str(self.tmp / "cache-a")], "models": [],
                    "managed_repos": [native["model"]["repo"]]}
        unknown = self.cp.recipe_lane_cache_presence(native, registry, None)
        self.assertIsNone(unknown["model"])
        self.assertEqual(unknown["caches"], [])
        missing_scan = self.cp.recipe_lane_cache_presence(
            native, registry, f"-v {self.tmp / 'cache-b'}:/root/.cache/huggingface")
        self.assertIsNone(missing_scan["model"])
        observed_empty = self.cp.recipe_lane_cache_presence(
            native, registry, f"-v {self.tmp / 'cache-a'}:/root/.cache/huggingface")
        self.assertIs(observed_empty["model"], False)

    def test_dflash_drafter_in_other_cache_is_not_in_the_installed_lane(self):
        rp = self.cp.rp
        native = rp.builtin("stock", rp.parse_assignments((REPO / "install.sh").read_text()),
                            rp.load_templates(REPO))
        cache_a, cache_b = str(self.tmp / "cache-a"), str(self.tmp / "cache-b")
        model, drafter = native["model"], native["drafter"]
        registry = {"caches": [cache_a, cache_b],
                    "managed_repos": [model["repo"], drafter["repo"]],
                    "models": [{"repo_id": model["repo"], "cache": cache_a,
                                "revisions": [{"rev": model["revision"], "complete": True}]},
                               {"repo_id": drafter["repo"], "cache": cache_b,
                                "revisions": [{"rev": drafter["revision"], "complete": True}]}]}
        self.assertIs(self.cp.recipe_presence(native, registry)["drafter"], True)
        lane = self.cp.recipe_lane_cache_presence(
            native, registry, f"-v {cache_a}:/root/.cache/huggingface")
        self.assertIs(lane["model"], True)
        self.assertIs(lane["drafter"], False)

    def test_commented_cache_cannot_make_installed_lane_present(self):
        rp = self.cp.rp
        native = rp.builtin("flash", rp.parse_assignments((REPO / "install.sh").read_text()),
                            rp.load_templates(REPO))
        repo, rev = native["model"]["repo"], native["model"]["revision"]
        cache_a, cache_b = str(self.tmp / "commented-cache"), str(self.tmp / "live-cache")
        registry = {"images": [], "caches": [cache_a, cache_b], "managed_repos": [repo],
                    "models": [{"repo_id": repo, "cache": cache_a,
                                "revisions": [{"rev": rev, "complete": True}]}]}
        text = (f"# -v {cache_a}:/root/.cache/huggingface\n"
                f"-v {cache_b}:/root/.cache/huggingface")
        self.assertIs(self.cp.recipe_presence(native, registry)["model"], True)
        scoped = self.cp.recipe_lane_cache_presence(native, registry, text)
        self.assertEqual(scoped["caches"], [cache_b])
        self.assertIs(scoped["model"], False)

    def snapshot(self):
        with (mock.patch.object(self.cp, "INSTALLED_INVOCATION", {}),
              mock.patch.object(self.cp, "registry_snapshot",
                                return_value={"images": [], "models": [], "managed_repos": []}),
              mock.patch.object(self.cp, "box_info", return_value={"cls": "128"}),
              mock.patch.object(self.cp, "recipe_presence",
                                return_value={"image": False, "model": False,
                                              "drafter": None, "downloading": False})):
            return self.cp.recipes_snapshot(max_age=0.0)

    def test_invalid_custom_numeric_values_are_errors_not_json_payload(self):
        rp = self.cp.rp
        assigns = rp.parse_assignments((REPO / "install.sh").read_text())
        native = rp.builtin("flash", assigns, rp.load_templates(REPO))
        native["id"] = "custom-flash"
        native["serve"]["mem_fraction"] = 0.85
        folder = self.tmp / "config" / "recipes"
        (folder / "valid.json").write_text(json.dumps(native))
        no_draft = {**native, "id": "custom-no-draft",
                    "drafter": {"algorithm": "none", "repo": None, "revision": None}}
        (folder / "no-draft.json").write_text(json.dumps(no_draft))
        (folder / "overflow.json").write_text(json.dumps(native).replace(
            '"mem_fraction": 0.85', '"mem_fraction": 1e309'))
        bad = dict(native)
        bad["serve"] = {**native["serve"], "context_length": 262144.5}
        (folder / "fractional.json").write_text(json.dumps(bad))
        data = self.snapshot()
        json.dumps(data, allow_nan=False)
        rows = {r["file"]: r for r in data["custom"]}
        self.assertEqual(rows["valid.json"]["errors"], [])
        self.assertEqual(rows["valid.json"]["recipe"]["serve"]["mem_fraction"], 0.85)
        self.assertEqual(rows["valid.json"]["native_decimal_options"], {"--mem-fraction-static": "0.85"})
        sources = rows["valid.json"]["declared_component_sources"]
        self.assertEqual(sources["scope"], "declared_repo_revisions")
        self.assertEqual(sources["components"], [{"scope": "model", **native["model"]}])
        self.assertEqual(sources["drafter_relation"], "model_revision")
        self.assertFalse(sources["artifact_selection_complete"])
        self.assertFalse(sources["bytes_verified"])
        self.assertEqual(rows["no-draft.json"]["declared_component_sources"]["drafter_relation"], "none")
        for name in ("overflow.json", "fractional.json"):
            self.assertIsNone(rows[name]["recipe"])
            self.assertTrue(rows[name]["errors"])
            self.assertNotIn("native_decimal_options", rows[name])
            self.assertNotIn("declared_component_sources", rows[name])

    def test_invalid_source_keys_are_errors_without_declared_sources(self):
        rp = self.cp.rp
        assigns = rp.parse_assignments((REPO / "install.sh").read_text())
        native = rp.builtin("flash", assigns, rp.load_templates(REPO))
        folder = self.tmp / "config" / "recipes"
        for name, model in (("repo-dot", {"repo": "a/..", "revision": "a" * 40}),
                            ("revision-newline", {"repo": "a/b", "revision": "a" * 40 + "\n"})):
            (folder / f"{name}.json").write_text(json.dumps({**native, "id": name, "model": model}))
        rows = {r["file"]: r for r in self.snapshot()["custom"]}
        for name in ("repo-dot", "revision-newline"):
            row = rows[f"{name}.json"]
            self.assertIsNone(row["recipe"])
            self.assertTrue(row["errors"])
            self.assertNotIn("declared_component_sources", row)

    def test_builtin_dflash_sources_are_exactly_the_two_declared_revisions(self):
        data = self.snapshot()
        rows = {r["recipe"]["id"]: r for r in data["builtin"]}
        stock = rows["stock"]
        self.assertEqual(stock["declared_component_sources"]["components"], [
            {"scope": "model", **stock["recipe"]["model"]},
            {"scope": "drafter", "repo": stock["recipe"]["drafter"]["repo"],
             "revision": stock["recipe"]["drafter"]["revision"]}])
        self.assertEqual(stock["declared_component_sources"]["drafter_relation"], "separate_revision")
        flash = rows["flash"]
        self.assertEqual(flash["declared_component_sources"]["components"], [
            {"scope": "model", **flash["recipe"]["model"]}])
        self.assertFalse(flash["declared_component_sources"]["artifact_selection_complete"])
        self.assertEqual(flash["declared_component_sources"]["drafter_relation"], "model_revision")

    def test_invalid_builtin_is_visible_without_nonfinite_payload(self):
        original = self.cp.rp.parse_assignments
        with mock.patch.object(self.cp.rp, "parse_assignments",
                               side_effect=lambda text: {**original(text),
                                                         "FLASH_MEM_FRACTION": "nan"}):
            data = self.snapshot()
        json.dumps(data, allow_nan=False)
        invalid = [row for row in data["builtin"] if row.get("errors")]
        self.assertTrue(invalid)
        self.assertTrue(any(row["recipe"]["id"] == "flash" for row in invalid))
        for row in invalid:
            self.assertEqual(set(row["recipe"]), {"id", "lane", "builtin"})
            self.assertNotIn("native_decimal_options", row)
            self.assertNotIn("declared_component_sources", row)
            self.assertFalse(row["installed"])
            self.assertIsNone(row["drift"])
            self.assertIn("finite number expected", row["errors"][0])

    def test_invalid_utf8_and_oversize_custom_do_not_fail_snapshot(self):
        folder = self.tmp / "config" / "recipes"
        (folder / "invalid-utf8.json").write_bytes(b"\xff")
        (folder / "oversize.json").write_bytes(b" " * (self.cp.rp.MAX_CUSTOM_BYTES + 1))
        (folder / "deep.json").write_text("[" * 2000 + "0" + "]" * 2000)
        data = self.snapshot()
        json.dumps(data, allow_nan=False)
        rows = {r["file"]: r for r in data["custom"]}
        for name in ("invalid-utf8.json", "oversize.json", "deep.json"):
            self.assertIsNone(rows[name]["recipe"])
            self.assertTrue(rows[name]["errors"])


if __name__ == "__main__":
    unittest.main()
