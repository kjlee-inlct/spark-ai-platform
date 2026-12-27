"""P2.4 concrete synthetic RO cases; not RA/P9 product readiness."""
from dataclasses import replace
from functools import lru_cache
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

TESTS = Path(__file__).resolve().parents[1]
ROOT = TESTS.parent
sys.path.insert(0, str(TESTS))
from p1_acceptance import RunContext, Status
from p2_acceptance import BASE, TREE, EXPECTED_CASES, evaluate_receipt, run_resource_cases
from p2_resource_cases import REGISTRY

FIXTURES = TESTS / "fixtures/p2/acceptance"
MANIFEST = (FIXTURES / "acceptance_manifest.json").read_bytes()
FIXTURE = (FIXTURES / "fake_gb10.json").read_bytes()
INVENTORY = (FIXTURES / "transfer_inventory.json").read_bytes()


@lru_cache(maxsize=40)
def read_input(path):
    # Historical repository metadata only; invoked outside worker spy boundary.
    # The adapter passes only fixed allowlisted paths at the immutable BASE.
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"],
                                   cwd=ROOT, timeout=10)


def context():
    # Exact historical input fixture context, NOT a claim that working tree/CI
    # is this commit. CI and local execution receipts are tracked separately.
    return RunContext("p2-ro-test-context", BASE, TREE, BASE, "3.12", "isolated-cpu",
                      (("python3", "-m", "unittest", "discover", "-s", "tests/integration",
                        "-p", "test_p2_resource_acceptance.py", "-v"),), (0,),
                      "p2-ro-v1", "synthetic-read-only", "2026-12-27T00:00:00+00:00")


class ResourceAcceptanceTests(unittest.TestCase):
    def test_fixed_source_only_cases(self):
        ctx = context()
        run = run_resource_cases(MANIFEST, FIXTURE, ctx, INVENTORY, read_input)
        result = evaluate_receipt(run, MANIFEST, FIXTURE, ctx, INVENTORY)
        self.assertEqual([(c.key.group_id, c.status, c.assertion_count) for c in run.cases],
                         [(key.group_id, Status.PASS, n) for key, n in EXPECTED_CASES.items()])
        self.assertEqual(result.status, Status.PASS, result.reasons)
        self.assertEqual(result.required_count, 5)
        self.assertEqual(result.actual_count, 5)
        self.assertEqual(sum(c.assertion_count for c in run.cases), 27)
        self.assertTrue(all(n == 0 for _, n in run.spies))
        self.assertEqual(set(REGISTRY), set(EXPECTED_CASES))

    def test_effect_attempt_is_counted_and_refused(self):
        key = next(iter(EXPECTED_CASES))

        def forbidden(probe, fake):
            # socket.socket is intercepted before a real socket can be created.
            import socket
            try:
                socket.socket()
            except PermissionError:
                pass
            probe.check(True)

        ctx = context()
        with patch.dict(REGISTRY, {key: forbidden}):
            run = run_resource_cases(MANIFEST, FIXTURE, ctx, INVENTORY, read_input)
        self.assertEqual(dict(run.spies)["network"], 1)
        self.assertEqual(run.cases[0].status, Status.FAIL)
        assessment = evaluate_receipt(run, MANIFEST, FIXTURE, ctx, INVENTORY)
        self.assertEqual(assessment.status, Status.FAIL)
        self.assertIn("FORBIDDEN_EFFECT", assessment.reasons)

    def test_assertion_failure_cannot_produce_pass(self):
        key = next(iter(EXPECTED_CASES))

        def false_expectation(probe, fake):
            probe.check(False)

        ctx = context()
        with patch.dict(REGISTRY, {key: false_expectation}):
            run = run_resource_cases(MANIFEST, FIXTURE, ctx, INVENTORY, read_input)
        self.assertEqual(run.cases[0].status, Status.FAIL)
        self.assertEqual(run.cases[0].assertion_count, 1)
        self.assertEqual(evaluate_receipt(run, MANIFEST, FIXTURE, ctx, INVENTORY).status, Status.FAIL)
