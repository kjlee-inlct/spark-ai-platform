"""RA-04 evidence-only and RA-08 negative coverage; no fake authority/CAS."""
from dataclasses import replace
from pathlib import Path
import sys
import unittest

TESTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TESTS))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from p1_acceptance import CaseKey, SPY_NAMES, Status
from p2_acceptance import (canonical, decode, evaluate_receipt, load_cases,
                           run_resource_cases, validate_transfer_inventory)
from test_p2_resource_acceptance import (MANIFEST, FIXTURE, INVENTORY, context, read_input)


class EvidenceAcceptanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ctx = context()
        cls.receipt = run_resource_cases(MANIFEST, FIXTURE, cls.ctx, INVENTORY, read_input)

    def evaluate(self, receipt=None, manifest=MANIFEST, fixture=FIXTURE, expected_context=None,
                 inventory=INVENTORY):
        return evaluate_receipt(self.receipt if receipt is None else receipt, manifest, fixture,
                                self.ctx if expected_context is None else expected_context, inventory)

    def test_exact_inherited_inventory_and_ra_scope(self):
        actual = validate_transfer_inventory(INVENTORY, read_input)
        self.assertEqual(actual, {"inherited_groups":31, "inherited_variants":220,
                                  "inherited_deferred":139,"inherited_blocked":81,
                                  "ra_groups":8,"ra_variants":15,"ra_deferred":8,
                                  "ra_blocked":7,"p9_result":"NOT_RUN"})
        self.assertEqual(self.evaluate().status, Status.PASS)

    def test_inventory_pin_missing_duplicate_and_route_promotion_rejected(self):
        for field in ("groups", "duplicate", "route", "path", "pin", "actual", "malformed", "ra08-route"):
            with self.subTest(field=field):
                raw = decode(INVENTORY)
                if field == "groups":
                    raw["inherited_groups"].pop()
                elif field == "duplicate":
                    raw["inherited_groups"][-1] = raw["inherited_groups"][0]
                elif field == "route":
                    raw["inherited_groups"][0]["variants"][0]["routes"] = ["P9.2"]
                elif field == "path":
                    raw["inherited_groups"][0]["path"] = "/etc/passwd"
                elif field == "pin":
                    raw["indexes"][0]["sha256"] = "sha256:" + "0"*64
                elif field == "malformed":
                    raw["inherited_groups"][0] = None
                elif field == "ra08-route":
                    raw["ra_groups"][-1]["variants"][0]["routes"] = ["P9.2"]
                else:
                    raw["inherited_groups"][-1]["variants"][-1]["result"] = "PASS"
                with self.assertRaises(ValueError):
                    validate_transfer_inventory(canonical(raw), read_input)

    def test_ra04_blocked_cas_cannot_become_case_or_selector(self):
        for change in ("state", "selector", "representative", "p9_pass", "owner"):
            with self.subTest(change=change):
                raw = decode(INVENTORY)
                row = next(g for g in raw["ra_groups"] if g["group"] == "RA-04")["variants"][1]
                if change == "state":
                    row["disposition"] = "TEST_DEFERRED"
                elif change == "selector":
                    row["command_argv"] = ["python3", "-c", "pass"]
                elif change == "representative":
                    row["representative_commands"] = [["python3", "-c", "pass"]]
                elif change == "p9_pass":
                    row["p9_result"] = "PASS"
                else:
                    row["followup_review_tasks"] = ["P2.4"]
                with self.assertRaises(ValueError):
                    validate_transfer_inventory(canonical(raw), read_input)
        raw = decode(MANIFEST)
        raw["cases"][0]["group_id"] = "RA-04"
        raw["cases"][0]["variant_id"] = "ra-04-actual-feature"
        with self.assertRaises(ValueError):
            load_cases(canonical(raw))

    def test_manifest_empty_missing_duplicate_wrong_scope_or_injected_command(self):
        for mutation in ("empty", "missing", "duplicate", "scope", "command", "assertions"):
            with self.subTest(mutation=mutation):
                raw = decode(MANIFEST)
                if mutation == "empty":
                    raw["cases"] = []
                elif mutation == "missing":
                    raw["cases"].pop()
                elif mutation == "duplicate":
                    raw["cases"].append(raw["cases"][0])
                elif mutation == "scope":
                    raw["scope"] = "LIVE"
                elif mutation == "command":
                    raw["cases"][0]["command_argv"] = ["python3", "-c", "pass"]
                else:
                    raw["cases"][0]["expected_assertions"] = 1
                with self.assertRaises(ValueError):
                    load_cases(canonical(raw))
        with self.assertRaises(ValueError):
            decode(b'{"scope":"SOURCE_ONLY","scope":"LIVE"}')

    def test_missing_duplicate_unexpected_outcomes(self):
        cases = self.receipt.cases
        for mutated, reason in (((), "EMPTY_RUN"), (cases[:-1], "MISSING_CASE"),
                                (cases+cases[:1], "DUPLICATE_CASE"),
                                (cases+(replace(cases[0], key=CaseKey("RA-04","fake","fake")),),
                                 "UNEXPECTED_CASE")):
            result = self.evaluate(replace(self.receipt, cases=mutated))
            self.assertEqual(result.status, Status.FAIL)
            self.assertIn(reason, result.reasons)

    def test_fail_skip_blocked_not_run_and_wrong_assertion_count(self):
        cases = self.receipt.cases
        for status in (Status.FAIL, Status.SKIPPED, Status.BLOCKED, Status.NOT_RUN):
            result = self.evaluate(replace(self.receipt, cases=(replace(cases[0], status=status),)+cases[1:]))
            self.assertEqual(result.status, Status.FAIL)
            self.assertIn("REQUIRED_CASE_NOT_PASS", result.reasons)
        result = self.evaluate(replace(self.receipt, cases=(replace(cases[0], assertion_count=0),)+cases[1:]))
        self.assertIn("ASSERTION_COUNT_MISMATCH", result.reasons)

    def test_wrong_input_sha_tree_scope_and_fixture_identity(self):
        for ctx in (replace(self.ctx,input_sha="1"*40),replace(self.ctx,tested_tree="2"*40),
                    replace(self.ctx,scope="LIVE"),replace(self.ctx,base_sha="3"*40)):
            self.assertEqual(self.evaluate(expected_context=ctx).status, Status.BLOCKED)
        raw = decode(FIXTURE)
        raw["raw"]["mem"] += "\n"
        result = self.evaluate(fixture=canonical(raw))
        self.assertIn("IDENTITY_MISMATCH", result.reasons)
        raw = decode(INVENTORY)
        raw["p9_result"] = "PASS"
        result = self.evaluate(inventory=canonical(raw))
        self.assertIn("IDENTITY_MISMATCH", result.reasons)

    def test_spies_and_exit_status(self):
        for spies in (self.receipt.spies[:-1],self.receipt.spies+self.receipt.spies[:1],
                      tuple((k,1 if k=="host_write" else 0) for k in SPY_NAMES)):
            self.assertEqual(self.evaluate(replace(self.receipt,spies=spies)).status, Status.FAIL)
        ctx = replace(self.ctx,exit_codes=(1,))
        result = self.evaluate(replace(self.receipt,context=ctx),expected_context=ctx)
        self.assertIn("NONZERO_EXIT", result.reasons)
