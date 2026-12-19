"""P1 runner exercises real child execution and fail-closed collection."""
from dataclasses import replace
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TESTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TESTS))
from p1_acceptance import CaseKey, RunContext, SPY_NAMES, Status, load_manifest
from p1_acceptance_runner import (
    EXPECTED_IDENTITIES, MANIFEST, REGISTRY, Probe, _decode_worker,
    _strict_json, execute_case, execute_registered, report_path, supervise,
)


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.specs = load_manifest(_strict_json(MANIFEST.read_bytes()))
        self.context = RunContext("test-run", "1"*40, "2"*40, "3"*40,
                                  "3.12", "isolated", (), (), "v1", "fake-env",
                                  "2026-12-19T00:00:00+00:00")

    def test_independent_registered_execution(self):
        run, result = execute_registered(self.specs, self.context)
        self.assertIs(result.status, Status.PASS)
        self.assertEqual(result.actual_count, 2)
        self.assertEqual(run.context.exit_codes, (0, 0))
        self.assertEqual({c.key: c.identity for c in run.cases}, EXPECTED_IDENTITIES)
        self.assertEqual([c.assertion_count for c in run.cases], [2, 2])
        self.assertTrue(all(c.duration_ns > 0 for c in run.cases))
        self.assertEqual(dict(run.spies), dict.fromkeys(SPY_NAMES, 0))

    def test_registry_not_selected_by_manifest(self):
        run, result = execute_registered(self.specs[:1], self.context)
        self.assertNotEqual(result.status, Status.PASS)
        self.assertEqual(len(run.cases), len(REGISTRY))
        run, result = execute_registered((), self.context)
        self.assertIs(result.status, Status.BLOCKED)
        self.assertEqual(len(run.cases), len(REGISTRY))

    def test_timeout_is_real_and_no_fake_identity_or_zero_spies(self):
        outcome, spies, code = supervise(0, timeout=0.000001)
        self.assertEqual(code, 124)
        self.assertIs(outcome.status, Status.BLOCKED)
        self.assertEqual(outcome.error_code, "CASE_TIMEOUT")
        self.assertIsNone(outcome.identity)
        self.assertIsNone(spies)

    def test_expired_whole_run_preserves_not_run_cases(self):
        run, result = execute_registered(self.specs, self.context, run_timeout=0)
        self.assertNotEqual(result.status, Status.PASS)
        self.assertEqual(run.context.exit_codes, (124, 124))
        self.assertTrue(all(c.status is Status.NOT_RUN for c in run.cases))
        self.assertEqual(run.spies, ())

    def test_assertion_measurement_and_exception(self):
        key = REGISTRY[0][0]
        def callback(probe):
            probe.identify(b"ledger-fixture-a")
            probe.check(True)
            probe.check(False)
        outcome, _ = execute_case(key, callback)
        self.assertEqual(outcome.assertion_count, 2)
        self.assertIs(outcome.status, Status.FAIL)

    def test_swallowed_failure_and_spy_cannot_pass(self):
        def callback(probe):
            probe.identify(b"ledger-fixture-a")
            try:
                probe.effect("docker")
            except PermissionError:
                pass
            probe.check(True)
        outcome, counts = execute_case(REGISTRY[0][0], callback)
        self.assertIs(outcome.status, Status.FAIL)
        self.assertEqual(counts["docker"], 1)

    def test_no_checks_no_identity_and_skip(self):
        key = REGISTRY[0][0]
        def empty(probe):
            probe.identify(b"ledger-fixture-a")
        def missing(probe):
            probe.check(True)
        def skip(probe):
            raise unittest.SkipTest("never report raw diagnostic")
        for callback, expected in ((empty, Status.FAIL), (missing, Status.FAIL),
                                   (skip, Status.SKIPPED)):
            outcome, _ = execute_case(key, callback)
            self.assertIs(outcome.status, expected)
            self.assertTrue(outcome.valid())

    def test_worker_rejects_malformed_receipts(self):
        key = REGISTRY[0][0]
        for raw in ('{}', '{"outcome": {}, "spies": {}}',
                    '{"outcome": {}, "outcome": {}, "spies": {}}'):
            with self.assertRaises(ValueError):
                _decode_worker(raw, key)

    def test_report_must_be_new_temp_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "result.json"
            self.assertEqual(report_path(path), path.resolve())
            path.write_text("old", encoding="utf-8")
            with self.assertRaises(ValueError):
                report_path(path)
            self.assertEqual(path.read_text(encoding="utf-8"), "old")
        with self.assertRaises(ValueError):
            report_path(TESTS / "not-created.json")

    def test_audit_guard_blocks_before_actual_effect(self):
        # A disposable interpreter permits an irreversible hook without
        # affecting the unittest process. Calls must be refused pre-effect.
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "must-not-exist"
            snippet = """
import json, socket, subprocess, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from p1_acceptance_runner import Probe, install_audit_guard
probe = Probe()
install_audit_guard(probe)
for operation in (lambda: socket.socket(), lambda: open(sys.argv[2], 'w'),
                  lambda: subprocess.Popen([sys.executable, '-V'])):
    try:
        operation()
    except PermissionError:
        pass
print(json.dumps(probe.spies))
"""
            child = subprocess.run([sys.executable, "-B", "-c", snippet,
                                    str(TESTS), str(target)], capture_output=True,
                                   text=True, timeout=10, check=True)
            counts = json.loads(child.stdout)
            self.assertEqual((counts["network"], counts["host_write"], counts["subprocess"]),
                             (1, 1, 1))
            self.assertFalse(target.exists())

    def test_expected_checks_not_derived_from_actual(self):
        changed = (replace(self.specs[0], expected_assertions=3), self.specs[1])
        _, result = execute_registered(changed, self.context)
        self.assertIs(result.status, Status.FAIL)
        self.assertIn("ASSERTION_COUNT_MISMATCH", result.reasons)


if __name__ == "__main__":
    unittest.main()
