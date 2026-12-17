"""Narrow cross-contract smoke: declaration, bytes, evidence, revision guard.

No real adapter or runtime. This tests only composition of the P1.1 ports.
"""
import unittest
from dataclasses import replace
from unittest.mock import patch

from core.contracts.identity import parse_recipe, verify_artifacts
from core.contracts.recipe import ResultStatus
from core.contracts.recipe_provider import RevisionDecision, guard_revision
from core.verification.evidence import (
    EvidenceExpectation, EvidenceOutcome, EvidenceProvenance, EvidenceScope,
    MatchStatus, NotApplicable, Receipt, VerificationLevel, bind_recipe_identity,
    match_receipt,
)
from test_recipe_body import EXTENSIONS, POLICY, encode, fixture
from test_recipe_identity import FakeReader, payloads


class ContractChainTests(unittest.TestCase):
    def test_verified_bytes_bound_to_candidate_and_revision(self):
        for family in ("vllm", "llamacpp"):
            with self.subTest(family=family):
                original = fixture(family)
                raw = payloads(family)
                parsed = parse_recipe(encode(original), POLICY, EXTENSIONS)
                self.assertEqual(parsed.status, ResultStatus.OK, parsed.issue)
                old = parsed.value
                checked = verify_artifacts(old.manifest, FakeReader(raw), POLICY)
                self.assertEqual(checked.status, ResultStatus.OK, checked.issue)
                self.assertEqual(checked.value.manifest_digest, old.manifest.digest)

                def expected(candidate):
                    identity = bind_recipe_identity(
                        candidate, "synthetic-hardware", "test-v1", "synthetic-env",
                        plan_not_applicable=NotApplicable.RECIPE_ONLY,
                        generation_not_applicable=NotApplicable.RECIPE_ONLY,
                    )
                    return EvidenceExpectation(
                        EvidenceScope.RECIPE, identity,
                        VerificationLevel.V1_SCHEMA, EvidenceProvenance.SYNTHETIC,
                    )

                expectation = expected(old)
                receipt = Receipt(expectation.scope, expectation.identity,
                                  EvidenceOutcome.PASS, expectation.level,
                                  expectation.provenance, "synthetic-schema-1")
                self.assertEqual(match_receipt(expectation, receipt).outcome, EvidenceOutcome.PASS)
                self.assertEqual(match_receipt(replace(expectation, provenance=EvidenceProvenance.LOCAL),
                                               receipt).status, MatchStatus.UNKNOWN)
                original["body"]["model"]["artifacts"][-1]["sha256"] = "0"*64
                altered = parse_recipe(encode(original), POLICY, EXTENSIONS).value
                self.assertNotEqual(altered.manifest.digest, checked.value.manifest_digest)
                self.assertEqual(verify_artifacts(altered.manifest, FakeReader(raw), POLICY).status,
                                 ResultStatus.INVALID)
                self.assertEqual(match_receipt(expected(altered), receipt).status, MatchStatus.STALE)
                self.assertEqual(guard_revision(old, altered, POLICY, EXTENSIONS).status,
                                 ResultStatus.BLOCKED)
                original["body"]["revision"] = "r2"
                new = parse_recipe(encode(original), POLICY, EXTENSIONS).value
                self.assertEqual(guard_revision(old, new, POLICY, EXTENSIONS).value,
                                 RevisionDecision.NEW_REVISION)
                # A new revision is only a candidate; old bytes/evidence cannot
                # authorize it, and the guard does not repair corrupt bytes.
                self.assertEqual(verify_artifacts(new.manifest, FakeReader(raw), POLICY).status,
                                 ResultStatus.INVALID)
                self.assertEqual(match_receipt(expected(new), receipt).status, MatchStatus.STALE)

    def test_invalid_envelope_never_enters_reader_or_receipt_stage(self):
        data = fixture()
        data["declared_digest"] = "sha256:" + "0"*64
        raw = encode(data)
        with patch("builtins.open", side_effect=AssertionError("I/O")) as file_spy, \
             patch("socket.socket", side_effect=AssertionError("network")) as net_spy, \
             patch("subprocess.Popen", side_effect=AssertionError("process")) as proc_spy:
            result = parse_recipe(raw, POLICY, EXTENSIONS)
            self.assertEqual(result.status, ResultStatus.INVALID)
            self.assertIsNone(result.value)
            for spy in (file_spy, net_spy, proc_spy):
                spy.assert_not_called()


if __name__ == "__main__":
    unittest.main()
