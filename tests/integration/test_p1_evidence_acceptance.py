"""Minimum P1 acceptance-ledger negative tests (synthetic, no engine effects)."""
from dataclasses import replace
import json
from pathlib import Path
import sys
import unittest

TESTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TESTS))
from p1_acceptance import (AcceptanceRun, CaseKey, CaseOutcome, RunContext,
                           SPY_NAMES, Status, collect_outcomes,
                           evaluate_acceptance, load_manifest)


class LedgerAcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.raw = json.loads((TESTS / "fixtures/p1/acceptance_manifest.json").read_text(encoding="utf-8"))
        self.specs = load_manifest(self.raw)
        self.identity = {self.specs[0].key: "sha256:" + "a" * 64,
                         self.specs[1].key: "sha256:" + "b" * 64}
        self.context = RunContext(
            "test-run", "1"*40, "2"*40, "3"*40, "3.12", "isolated-cpu",
            (("python3", "-m", "unittest"),), (0,), "ledger-v1", "fake-env",
            "2026-12-19T00:00:00+00:00")
        self.outcomes = tuple(CaseOutcome(spec.key, Status.PASS, spec.expected_assertions,
                                          100, self.identity[spec.key]) for spec in self.specs)
        self.spies = dict.fromkeys(SPY_NAMES, 0)

    def evaluate(self, outcomes=None, *, specs=None, identity=None, context=None, spies=None):
        run = collect_outcomes(self.context if context is None else context,
                               self.outcomes if outcomes is None else outcomes,
                               self.spies if spies is None else spies)
        return evaluate_acceptance(run, self.specs if specs is None else specs,
                                   self.identity if identity is None else identity, self.context)

    def test_exact_independent_inventory(self):
        result = self.evaluate()
        self.assertEqual(result.status, Status.PASS)
        self.assertEqual((result.required_count, result.actual_count), (2, 2))
        self.assertEqual(result.reasons, ())

    def test_missing_empty_and_unexpected(self):
        self.assertIn("MISSING_CASE", self.evaluate(self.outcomes[:1]).reasons)
        self.assertIn("EMPTY_RUN", self.evaluate(()).reasons)
        unexpected = replace(self.outcomes[0], key=CaseKey("HARNESS", "extra", "fake"))
        self.assertIn("UNEXPECTED_CASE", self.evaluate(self.outcomes + (unexpected,)).reasons)

    def test_duplicate_manifest_and_outcomes(self):
        self.assertEqual(self.evaluate(specs=self.specs + self.specs).status, Status.BLOCKED)
        result = self.evaluate(self.outcomes + self.outcomes)
        self.assertEqual(result.status, Status.FAIL)
        self.assertIn("DUPLICATE_CASE", result.reasons)

    def test_fail_skip_not_run_blocked_never_pass(self):
        for status in (Status.FAIL, Status.SKIPPED, Status.NOT_RUN, Status.BLOCKED):
            with self.subTest(status=status):
                bad = replace(self.outcomes[0], status=status)
                self.assertIn("REQUIRED_CASE_NOT_PASS", self.evaluate((bad, self.outcomes[1])).reasons)

    def test_assertion_count_is_exact_and_positive(self):
        for count in (0, 1, 3):
            bad = replace(self.outcomes[0], assertion_count=count)
            self.assertIn("ASSERTION_COUNT_MISMATCH", self.evaluate((bad, self.outcomes[1])).reasons)
        malformed = replace(self.outcomes[0], assertion_count=True)
        self.assertIn("INVALID_OUTCOME", self.evaluate((malformed, self.outcomes[1])).reasons)

    def test_independent_identity(self):
        bad = replace(self.outcomes[0], identity="sha256:" + "c"*64)
        self.assertIn("IDENTITY_MISMATCH", self.evaluate((bad, self.outcomes[1])).reasons)
        self.assertEqual(self.evaluate(identity={}).status, Status.BLOCKED)
        invalid = replace(self.outcomes[0], identity="sha256:bad")
        self.assertIn("INVALID_OUTCOME", self.evaluate((invalid, self.outcomes[1])).reasons)

    def test_stale_identity_and_exit(self):
        stale = replace(self.context, tested_tree="4"*40)
        self.assertEqual(self.evaluate(context=stale).status, Status.BLOCKED)
        nonzero = replace(self.context, exit_codes=(1,))
        run = collect_outcomes(nonzero, self.outcomes, self.spies)
        self.assertIn("NONZERO_EXIT", evaluate_acceptance(run, self.specs, self.identity, nonzero).reasons)

    def test_spy_absent_and_nonzero(self):
        missing = dict(self.spies)
        missing.pop("network")
        self.assertIn("INCOMPLETE_SPIES", self.evaluate(spies=missing).reasons)
        self.assertIn("FORBIDDEN_EFFECT", self.evaluate(spies={**self.spies, "docker": 1}).reasons)
        self.assertIn("INVALID_SPIES", self.evaluate(spies={**self.spies, "docker": False}).reasons)

    def test_manifest_shape_and_empty(self):
        for raw in ({}, {**self.raw, "cases": []}, {**self.raw, "schema_version": True},
                    {**self.raw, "scope": "LIVE"}):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    load_manifest(raw)
        for change in ({"expected_assertions": 0}, {"expected_status": "SKIPPED"},
                       {"unexpected": 1}, {"requirement_ids": "R1"}):
            with self.subTest(change=change):
                with self.assertRaises(ValueError):
                    load_manifest({**self.raw, "cases": [{**self.raw["cases"][0], **change}]})
        with self.assertRaises(ValueError):
            load_manifest({**self.raw, "cases": self.raw["cases"] * 2})

    def test_preserves_prior_outcomes_and_freezes_spies(self):
        failed = replace(self.outcomes[0], status=Status.FAIL, error_code="TEST_FAILED")
        prior = collect_outcomes(self.context, (failed, self.outcomes[1]), self.spies)
        self.spies["docker"] = 1
        self.assertIn(("docker", 0), prior.spies)
        self.assertIs(prior.cases[0].status, Status.FAIL)
        self.assertEqual(self.outcomes[0].status, Status.PASS)
        self.assertNotEqual(prior.cases, self.outcomes)


if __name__ == "__main__":
    unittest.main()
