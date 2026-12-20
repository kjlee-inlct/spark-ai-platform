"""The Settings tab reads opencode's config the way opencode does.

collect_opencode() read it with json.loads: a config with a comment or a trailing comma,
which opencode reads (jsonc-parser), came out unreadable, and an unreadable one showed as
empty ("none", "not declared") on the page (found in review, 2026-09-24). This loads the
real cockpit with COCKPIT_DRY_RUN=1, a throwaway config dir and a throwaway HOME."""
import importlib.util
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve()
DASH = HERE.parents[1]
REPO = HERE.parents[2]

COMMENTED = """{
  // the lane the installer points at
  "model": "qwen38/qwen3.8-27b",
  "provider": {
    "qwen38": {"models": {"qwen3.8-27b": {"limit": {"context": 559000, "output": 186000},},},},
  },
}
"""


class TheConfigAsOpencodeReadsIt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        env, path = dict(os.environ), list(sys.path)
        cls.addClassCleanup(lambda: (os.environ.clear(), os.environ.update(env), sys.path.__setitem__(slice(None), path)))
        cls.tmp = Path(tempfile.mkdtemp(prefix="cockpit-oc-"))
        cls.addClassCleanup(shutil.rmtree, cls.tmp, True)
        (cls.tmp / "cfg").mkdir()
        (cls.tmp / "cfg" / "api-key").write_text("k\n")
        os.environ.update(HOME=str(cls.tmp), COCKPIT_DRY_RUN="1", COCKPIT_CONFIG_DIR=str(cls.tmp / "cfg"),
                          COCKPIT_REPO_DIR=str(REPO), COCKPIT_PORT="0", COCKPIT_AGENT_PORT="0", COCKPIT_AUTOHEAL="0")
        sys.path.insert(0, str(DASH))
        spec = importlib.util.spec_from_file_location("cockpit_oc_config_under_test", DASH / "cockpit.py")
        cls.cp = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.cp)
        cls.real = cls.tmp / ".config" / "opencode" / "opencode.json"
        cls.real.parent.mkdir(parents=True)

    def collect(self, text):
        self.real.write_text(text)
        out = self.cp.collect_opencode()
        return out.get("data", out)["real"]

    def test_fit_ignores_invalid_pool_readings(self):
        cp = self.cp
        self.real.write_text(COMMENTED)
        for pool in (True, 1.5, -1, "bad", 0, 900000, "900000"):
            with self.subTest(pool=pool), patch.dict(cp.STATE, {"engine_info": {"data": {
                    "info": {"max_total_num_tokens": pool, "served_model_name": "qwen3.8-27b",
                             "context_length": 1048576}}}}), patch.object(cp, "maybe_autofit") as auto:
                fit = cp.collect_opencode()["fit"]
                if pool in (900000, "900000"):
                    self.assertEqual(fit["pool"], 900000)
                    auto.assert_called_once()
                else:
                    self.assertIsNone(fit)
                    auto.assert_not_called()

    def test_autofit_requires_matching_unique_ready_lane(self):
        cp = self.cp
        q, f = "qwen38-sglang.service", "qwen38-flash.service"
        fit = {"served": "qwen3.8-27b", "ok": False, "_activation": (q, "1"), "pool": 900000, "window": 1048576}
        for states, starts in (({f: "ready"}, False), ({q: "ready", f: "ready"}, False),
                               ({q: "ready"}, True)):
            with self.subTest(states=states), patch.object(cp, "AUTOFIT", True), \
                    patch.object(cp, "LIFE", {"states": states, "enter": {q: "1", f: "2"}}), \
                    patch.object(cp, "AUTOFIT_DONE", {}), \
                    patch.object(cp, "autofit_pair", return_value=(100, 20)), \
                    patch.object(cp, "start_action", return_value=(202, {"job": "test-job"})) as action, \
                    patch.object(cp, "add_event"), patch.object(cp, "autofit_said"):
                outcome = cp.maybe_autofit(fit, states, 0)
                if starts:
                    self.assertEqual(outcome, "started")
                    action.assert_called_once_with("fit_opencode", {}, origin="autofit",
                                                   autofit_observation=(q, "1", "qwen3.8-27b", "900000", "1048576", "0"))
                    self.assertEqual(cp.AUTOFIT_DONE, {q: ("1", "test-job")})
                else:
                    action.assert_not_called()
                    self.assertEqual(cp.AUTOFIT_DONE, {})

    def test_autofit_rejects_previous_activation_of_same_lane(self):
        cp = self.cp
        q = "qwen38-sglang.service"
        old = {"served": "qwen3.8-27b", "ok": False, "_activation": (q, "1")}
        with patch.object(cp, "AUTOFIT", True), patch.object(cp, "LIFE", {"states": {q: "ready"}, "enter": {q: "2"}}), \
                patch.object(cp, "AUTOFIT_DONE", {}), patch.object(cp, "autofit_pair", return_value=(100, 20)), \
                patch.object(cp, "start_action", return_value=(202, {})) as action, \
                patch.object(cp, "add_event"), patch.object(cp, "autofit_said"):
            cp.maybe_autofit(old, {q: "ready"}, 0)
            action.assert_not_called()
            self.assertEqual(cp.AUTOFIT_DONE, {})

    def test_autofit_rejects_activation_change_during_pair_calculation(self):
        cp = self.cp
        q = "qwen38-sglang.service"
        old = {"served": "qwen3.8-27b", "ok": False, "_activation": (q, "1")}
        life = {"states": {q: "ready"}, "enter": {q: "1"}}
        def pair(*args):
            life["enter"][q] = "2"
            return (100, 20)
        with patch.object(cp, "AUTOFIT", True), patch.object(cp, "LIFE", life), \
                patch.object(cp, "AUTOFIT_DONE", {}), patch.object(cp, "autofit_pair", side_effect=pair), \
                patch.object(cp, "start_action", return_value=(202, {})) as action, \
                patch.object(cp, "add_event"), patch.object(cp, "autofit_said"):
            cp.maybe_autofit(old, {q: "ready"}, 0)
            action.assert_not_called()
            self.assertEqual(cp.AUTOFIT_DONE, {})

    def test_autofit_cli_refuses_changed_activation_or_pool_before_writes(self):
        cp = self.cp
        m = cp._oc_fit()
        q = "qwen38-sglang.service"
        from subprocess import CompletedProcess
        args = ["--restart-agent", "--autofit-observation", q, "1", "qwen3.8-27b", "900000", "1048576", "0"]
        info = {"max_total_num_tokens": 900000, "served_model_name": "qwen3.8-27b", "context_length": 1048576}
        for enters, pool, expected in ((["2"], 900000, 75), (["1", "2"], 900000, 75), (["1"], 800000, 75), (["1", "1"], 900000, 0)):
            with self.subTest(enters=enters, pool=pool):
                seen = iter(enters)
                def fake_run(argv, **kwargs):
                    if argv[:2] == ["systemctl", "show"] and argv[2] == q:
                        return CompletedProcess(argv, 0, stdout=f"ActiveState=active\nActiveEnterTimestampMonotonic={next(seen)}\n")
                    if argv[:2] == ["systemctl", "show"]:
                        return CompletedProcess(argv, 0, stdout="")
                    self.fail(f"unexpected write or restart: {argv}")
                with patch.object(m.subprocess, "run", side_effect=fake_run), \
                        patch.object(m, "engine_info", return_value={**info, "max_total_num_tokens": pool}), \
                        patch.object(m, "cap_for", return_value=None):
                    self.assertEqual(m.main((["--dry-run"] if expected == 0 else []) + args), expected)

    def test_collector_does_not_label_an_inflight_read_as_new_activation(self):
        cp = self.cp
        q = "qwen38-sglang.service"
        life = {"states": {q: "ready"}, "enter": {q: "1"}}
        data = {"info": {"max_total_num_tokens": 900000}}
        with patch.object(cp, "LIFE", life), patch.object(cp, "_collect_engine_info", return_value=dict(data)):
            self.assertEqual(cp.collect_engine_info()["_autofit_activation"], (q, "1"))
        def old_read():
            life["enter"][q] = "2"
            return dict(data)
        with patch.object(cp, "LIFE", life), patch.object(cp, "_collect_engine_info", side_effect=old_read):
            result = cp.collect_engine_info()
            self.assertIsNone(result["_autofit_activation"])
            self.assertEqual(result["info"], data["info"])

    def test_auto_job_guard_is_internal_and_manual_argv_is_unchanged(self):
        cp = self.cp
        q = "qwen38-sglang.service"
        observation = (q, "1", "qwen3.8-27b", "900000", "1048576", "0")
        with patch.object(cp, "LIFE", {"states": {q: "ready"}, "enter": {q: "2"}}), \
                patch.object(cp, "kolibri_serving", return_value=False), \
                patch.object(cp, "b12x_cannot", return_value=None), \
                patch.object(cp, "llamacpp_cannot", return_value=None), \
                patch.object(cp, "tensorfold_cannot", return_value=None), \
                patch.object(cp, "JOBS", {}), patch.object(cp, "JOB_CURRENT", {"id": None}), \
                patch.object(cp, "audit"), patch.object(cp, "add_event"), \
                patch.object(cp.threading, "Thread") as thread:
            code, _ = cp.start_action("fit_opencode", {}, origin="autofit", autofit_observation=observation)
            self.assertEqual(code, 409)
            thread.assert_not_called()
            self.assertFalse(cp.JOB_LOCK.locked())
            cp.LIFE["enter"][q] = "1"
            code, result = cp.start_action("fit_opencode", {}, origin="autofit", autofit_observation=observation)
            try:
                self.assertEqual(code, 202)
                self.assertEqual(result["argv"], cp.ACTIONS["fit_opencode"]["argv"]({}) +
                                 ["--autofit-observation", *observation])
                thread.assert_called_once()
            finally:
                if cp.JOB_LOCK.locked():
                    cp.JOB_LOCK.release()
            thread.reset_mock()
            code, result = cp.start_action("fit_opencode", {"autofit_observation": observation})
            try:
                self.assertEqual(code, 202)
                self.assertEqual(result["argv"], cp.ACTIONS["fit_opencode"]["argv"]({}))
                thread.assert_called_once()
            finally:
                if cp.JOB_LOCK.locked():
                    cp.JOB_LOCK.release()

    def test_stale_auto_job_is_retried_on_new_sample_but_success_is_not(self):
        cp = self.cp
        q = "qwen38-sglang.service"
        fit = {"served": "qwen3.8-27b", "ok": False, "_activation": (q, "1"),
               "pool": 900000, "window": 1048576}
        from types import SimpleNamespace
        for status, rc, starts in (("failed", 75, True), ("failed", 1, False), ("done", 0, False), ("running", None, False)):
            with self.subTest(status=status, rc=rc), patch.object(cp, "AUTOFIT", True), \
                    patch.object(cp, "LIFE", {"states": {q: "ready"}, "enter": {q: "1"}}), \
                    patch.object(cp, "AUTOFIT_DONE", {q: ("1", "old")}), \
                    patch.object(cp, "JOBS", {"old": SimpleNamespace(status=status, rc=rc)}), \
                    patch.object(cp, "autofit_pair", return_value=(100, 20)), \
                    patch.object(cp, "start_action", return_value=(202, {"job": "new"})) as action, \
                    patch.object(cp, "add_event"), patch.object(cp, "autofit_said"):
                result = cp.maybe_autofit(fit, {q: "ready"}, 0)
                self.assertEqual(action.called, starts)
                if starts:
                    self.assertEqual(cp.AUTOFIT_DONE[q], ("1", "new"))
                elif status == "running":
                    self.assertEqual(result, "fitting")

    def test_the_launcher_is_read_as_the_opencode_it_starts(self):
        # OpenCode 2's launcher, the default since v1.56.0, lifts no cap: the page read "output cap ?" (found 2026-11-30)
        oc = self.tmp / ".local" / "bin" / "oc"
        oc.parent.mkdir(parents=True, exist_ok=True)
        for text, want in (("#!/bin/bash\n# oc launcher installed by dgx-spark-qwen38: ...\n# This one starts OpenCode 2 (...)\n", (True, None, 2)),
                           ("#!/bin/bash\n# oc launcher installed by dgx-spark-qwen38\nexport OPENCODE_EXPERIMENTAL_OUTPUT_TOKEN_MAX=200000\n", (True, 200000, 1))):
            oc.write_text(text)
            out = self.cp.collect_opencode()
            got = out.get("data", out)["launcher"]
            self.assertEqual((got["ours"], got["cap"], got["major"]), want)
        oc.unlink()

    def test_comments_and_trailing_commas_are_read(self):
        real = self.collect(COMMENTED)
        self.assertNotIn("error", real)
        self.assertEqual(real["default"], "qwen38/qwen3.8-27b")
        self.assertEqual(real["limits"]["qwen38/qwen3.8-27b"], {"context": 559000, "output": 186000})

    def test_the_jsonc_beside_it_wins_as_opencode_merges_them(self):
        # opencode 2.3.2 on a home of its own (2026-11-30): the limit and the default of the .jsonc, the rest of the .json
        beside = self.real.with_suffix(".jsonc")
        self.addCleanup(beside.unlink, True)
        beside.write_text('// mine\n{"provider": {"qwen38": {"models": {"qwen3.8-27b": {"limit": {"context": 111000, "output": 1111}}}}}}')
        real = self.collect(COMMENTED)
        self.assertEqual((real["limits"]["qwen38/qwen3.8-27b"], real["default"]), ({"context": 111000, "output": 1111}, "qwen38/qwen3.8-27b"))
        beside.write_text('{"model": "openai/gpt-5"}')
        self.assertEqual(self.collect(COMMENTED)["default"], "openai/gpt-5")

    def test_the_input_is_read_where_it_is_declared_alone(self):
        # OpenCode 2's limits of the Qwen4 lane declare limit.input (oc-fit-limits.py v2_limits): read it there,
        # and only there, so every other lane's limits keep their shape (CI of v1.63, 2026-12-07)
        real = self.collect('{"provider": {"qwen4-35b": {"models": {"qwen4-35b-a3b": {"limit": '
                            '{"context": 1038000, "input": 973000, "output": 200000}}}}, "qwen38": {"models": '
                            '{"qwen3.8-27b": {"limit": {"context": 559000, "output": 186000}}}}}}')
        self.assertEqual(real["limits"]["qwen4-35b/qwen4-35b-a3b"], {"context": 1038000, "input": 973000, "output": 200000})
        self.assertEqual(real["limits"]["qwen38/qwen3.8-27b"], {"context": 559000, "output": 186000})

    def test_a_config_that_does_not_parse_says_so(self):
        real = self.collect('{"model": ')
        self.assertIn("error", real)
        self.assertIsNone(real["default"])

    def test_a_config_that_is_not_an_object_says_so(self):
        real = self.collect("[1, 2]")
        self.assertIn("not a JSON object", real["error"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
