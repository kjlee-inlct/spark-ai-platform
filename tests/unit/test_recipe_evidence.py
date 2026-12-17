"""Evidence and pure revision guard regressions, synthetic only."""
import unittest
from dataclasses import replace
from unittest.mock import patch

from core.contracts.identity import parse_recipe
from core.contracts.recipe import ResultStatus
from core.contracts.recipe_provider import RevisionDecision, guard_revision
from core.verification.evidence import (
    EvidenceExpectation, EvidenceOutcome, EvidenceProvenance, EvidenceScope,
    MatchStatus, NotApplicable, Receipt, VerificationLevel, bind_recipe_identity,
    match_receipt,
)
from test_recipe_body import EXTENSIONS, POLICY, encode, fixture


def candidate(data=None):
    return parse_recipe(encode(fixture() if data is None else data), POLICY, EXTENSIONS).value


def identity(recipe=None, scope=EvidenceScope.GENERATION):
    recipe = candidate() if recipe is None else recipe
    args = {}
    if scope == EvidenceScope.RECIPE:
        args.update(plan_not_applicable=NotApplicable.RECIPE_ONLY,
                    generation_not_applicable=NotApplicable.RECIPE_ONLY)
    else:
        args["plan_digest"] = "sha256:" + "c"*64
        if scope == EvidenceScope.PLAN:
            args["generation_not_applicable"] = NotApplicable.PLAN_ONLY
        else:
            args.update(workload_id="workload-1", owner_id="owner-1", generation_id="gen-1")
    return bind_recipe_identity(recipe, "synthetic-hardware", "test-v1", "synthetic-env", **args)


def pair(scope=EvidenceScope.GENERATION, level=VerificationLevel.V4_GENERATION,
         origin=EvidenceProvenance.SYNTHETIC):
    value = identity(scope=scope)
    expected = EvidenceExpectation(scope, value, level, origin)
    return expected, Receipt(scope, value, EvidenceOutcome.PASS, level, origin, "receipt-1")


class EvidenceTests(unittest.TestCase):
    def test_exact_pass_and_fail_preserve_outcome_no_level_promotion(self):
        expected, receipt = pair()
        result = match_receipt(expected, receipt)
        self.assertEqual(result.status, MatchStatus.MATCHED)
        self.assertEqual(result.outcome, EvidenceOutcome.PASS)
        failed = match_receipt(expected, replace(receipt, result=EvidenceOutcome.FAIL))
        self.assertEqual(failed.status, MatchStatus.MATCHED)
        self.assertEqual(failed.outcome, EvidenceOutcome.FAIL)
        self.assertFalse(hasattr(result, "effective_level"))
        self.assertFalse(hasattr(result, "ready"))

    def test_upstream_heuristic_and_cross_provenance_not_local_pass(self):
        for origin in (EvidenceProvenance.UPSTREAM_REPORTED, EvidenceProvenance.HEURISTIC):
            expected, receipt = pair(origin=origin)
            result = match_receipt(expected, receipt)
            self.assertEqual(result.status, MatchStatus.UNKNOWN)
            self.assertIsNone(result.outcome)
        expected, receipt = pair(origin=EvidenceProvenance.LOCAL)
        result = match_receipt(expected, replace(receipt, provenance=EvidenceProvenance.SYNTHETIC))
        self.assertEqual(result.status, MatchStatus.UNKNOWN)
        self.assertIsNone(result.outcome)

    def test_nonexecuted_receipts_never_match_pass(self):
        expected, receipt = pair()
        for state in (EvidenceOutcome.NOT_RUN, EvidenceOutcome.SKIPPED_BY_POLICY,
                      EvidenceOutcome.BLOCKED, EvidenceOutcome.UNKNOWN):
            result = match_receipt(expected, replace(receipt, result=state))
            self.assertEqual(result.status, MatchStatus.UNKNOWN)
            self.assertIsNone(result.outcome)

    def test_every_identity_dimension_mismatch_stale(self):
        expected, receipt = pair()
        for field in ("recipe_digest", "engine_digest", "model_manifest_digest",
                      "hardware_id", "test_version", "environment_id", "plan_digest",
                      "workload_id", "owner_id", "generation_id"):
            with self.subTest(field=field):
                value = "sha256:" + "9"*64 if field.endswith("digest") else "different"
                result = match_receipt(expected, replace(receipt, identity=replace(receipt.identity, **{field: value})))
                self.assertEqual(result.status, MatchStatus.STALE)
                self.assertIsNone(result.outcome)
        self.assertEqual(match_receipt(expected, replace(receipt, level=VerificationLevel.V5_FUNCTIONAL)).status,
                         MatchStatus.STALE)

    def test_explicit_scope_and_no_wildcards(self):
        for scope, level in ((EvidenceScope.RECIPE, VerificationLevel.V1_SCHEMA),
                             (EvidenceScope.PLAN, VerificationLevel.V2_COMPATIBLE),
                             (EvidenceScope.GENERATION, VerificationLevel.V3_BOOT)):
            expected, receipt = pair(scope, level)
            self.assertEqual(match_receipt(expected, receipt).status, MatchStatus.MATCHED)
        expected, receipt = pair(EvidenceScope.RECIPE, VerificationLevel.V1_SCHEMA)
        for field in ("plan_not_applicable", "generation_not_applicable"):
            invalid = replace(receipt, identity=replace(receipt.identity, **{field: None}))
            self.assertEqual(match_receipt(expected, invalid).status, MatchStatus.INVALID)
        invalid = replace(receipt, level=VerificationLevel.V3_BOOT)
        self.assertEqual(match_receipt(expected, invalid).status, MatchStatus.INVALID)
        expected, receipt = pair()
        for field in ("plan_digest", "generation_id", "workload_id", "owner_id", "hardware_id"):
            incomplete = replace(receipt, identity=replace(receipt.identity, **{field: None}))
            self.assertEqual(match_receipt(expected, incomplete).status, MatchStatus.UNKNOWN)
        invalid = replace(receipt, identity=replace(receipt.identity, generation_not_applicable=NotApplicable.PLAN_ONLY))
        self.assertEqual(match_receipt(expected, invalid).status, MatchStatus.INVALID)

    def test_malformed_and_redacted(self):
        expected, receipt = pair()
        for bad in (replace(receipt, level=4), replace(receipt, result="PASS"),
                    replace(receipt, receipt_id="private_marker / secret"),
                    replace(receipt, identity=replace(receipt.identity, engine_digest="private_marker"))):
            result = match_receipt(expected, bad)
            self.assertEqual(result.status, MatchStatus.INVALID)
            self.assertNotIn("private_marker", repr(result))

    def test_recipe_change_stale_receipt_change_does_not_change_digest(self):
        first = candidate()
        expected, receipt = pair()
        changed = fixture()
        changed["body"]["engine"]["adapter_version"] = "2"
        second = candidate(changed)
        self.assertNotEqual(first.digest, second.digest)
        self.assertNotEqual(identity(first).engine_digest, identity(second).engine_digest)
        self.assertEqual(match_receipt(replace(expected, identity=identity(second)), receipt).status,
                         MatchStatus.STALE)
        self.assertEqual(match_receipt(expected, replace(receipt, receipt_id="receipt-2")).status,
                         MatchStatus.MATCHED)
        self.assertEqual(first.digest, candidate().digest)

    def test_no_io_or_runtime(self):
        expected, receipt = pair()
        old = candidate()
        with patch("builtins.open", side_effect=AssertionError("I/O")) as file_spy, \
             patch("socket.socket", side_effect=AssertionError("network")) as net_spy, \
             patch("subprocess.Popen", side_effect=AssertionError("process")) as proc_spy:
            self.assertEqual(match_receipt(expected, receipt).status, MatchStatus.MATCHED)
            self.assertEqual(guard_revision(old, old, POLICY, EXTENSIONS).value, RevisionDecision.IDENTICAL)
            for spy in (file_spy, net_spy, proc_spy):
                spy.assert_not_called()


class RevisionTests(unittest.TestCase):
    def test_unchanged_changed_and_new_revision(self):
        old = candidate()
        self.assertEqual(guard_revision(old, candidate(), POLICY, EXTENSIONS).value, RevisionDecision.IDENTICAL)
        data = fixture()
        data["body"]["settings"]["served_alias"] = "new-alias"
        result = guard_revision(old, candidate(data), POLICY, EXTENSIONS)
        self.assertEqual(result.status, ResultStatus.BLOCKED)
        self.assertEqual(result.issue.code, "ACTIVE_REVISION_IMMUTABLE")
        data["body"]["revision"] = "r2"
        self.assertEqual(guard_revision(old, candidate(data), POLICY, EXTENSIONS).value, RevisionDecision.NEW_REVISION)

    def test_wrong_id_and_forged_identity_rejected(self):
        old = candidate()
        data = fixture()
        data["body"]["recipe_id"] = "different"
        self.assertEqual(guard_revision(old, candidate(data), POLICY, EXTENSIONS).issue.code, "RECIPE_ID_MISMATCH")
        for bad in (replace(old, digest="sha256:"+"0"*64),
                    replace(old, manifest=replace(old.manifest, digest="sha256:"+"0"*64))):
            result = guard_revision(old, bad, POLICY, EXTENSIONS)
            self.assertEqual(result.status, ResultStatus.INVALID)
            self.assertIsNone(result.value)

    def test_current_policy_rechecked_no_fallback(self):
        old = candidate()
        result = guard_revision(old, old, replace(POLICY, platforms=frozenset()), EXTENSIONS)
        self.assertEqual(result.status, ResultStatus.BLOCKED)
        self.assertIsNone(result.value)


if __name__ == "__main__":
    unittest.main()
