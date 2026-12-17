"""Exact evidence binding; matching a receipt is not certification.

Trusted producers and storage/approval are separate responsibilities.
Nothing here grants a level or interprets upstream claims as local evidence.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from enum import IntEnum, StrEnum

from core.contracts.identity import ValidatedRecipe, canonical_json_bytes


class VerificationLevel(IntEnum):
    V0_IMPORTED = 0
    V1_SCHEMA = 1
    V2_COMPATIBLE = 2
    V3_BOOT = 3
    V4_GENERATION = 4
    V5_FUNCTIONAL = 5
    V6_BENCHMARK = 6
    V7_STABILITY = 7
    V8_CERTIFIED = 8


class EvidenceScope(StrEnum):
    RECIPE = "RECIPE"
    PLAN = "PLAN"
    GENERATION = "GENERATION"


class EvidenceProvenance(StrEnum):
    SYNTHETIC = "SYNTHETIC"
    LOCAL = "LOCAL"
    UPSTREAM_REPORTED = "UPSTREAM_REPORTED"
    HEURISTIC = "HEURISTIC"


class EvidenceOutcome(StrEnum):
    PASS = "PASS"
    FAIL = "FAIL"
    NOT_RUN = "NOT_RUN"
    SKIPPED_BY_POLICY = "SKIPPED_BY_POLICY"
    BLOCKED = "BLOCKED"
    UNKNOWN = "UNKNOWN"


class NotApplicable(StrEnum):
    RECIPE_ONLY = "RECIPE_ONLY"
    PLAN_ONLY = "PLAN_ONLY"


class MatchStatus(StrEnum):
    MATCHED = "MATCHED"
    STALE = "STALE"
    INVALID = "INVALID"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class EvidenceIdentity:
    recipe_digest: str
    engine_digest: str
    model_manifest_digest: str
    hardware_id: str
    test_version: str
    environment_id: str
    plan_digest: str | None = None
    workload_id: str | None = None
    owner_id: str | None = None
    generation_id: str | None = None
    plan_not_applicable: NotApplicable | None = None
    generation_not_applicable: NotApplicable | None = None


@dataclass(frozen=True, slots=True)
class EvidenceExpectation:
    scope: EvidenceScope
    identity: EvidenceIdentity
    level: VerificationLevel
    provenance: EvidenceProvenance


@dataclass(frozen=True, slots=True)
class Receipt:
    scope: EvidenceScope
    identity: EvidenceIdentity
    result: EvidenceOutcome
    level: VerificationLevel
    provenance: EvidenceProvenance
    receipt_id: str


@dataclass(frozen=True, slots=True)
class ReceiptMatch:
    status: MatchStatus
    code: str
    outcome: EvidenceOutcome | None = None
    # No effective level or certified/ready boolean is derived here.


def bind_recipe_identity(recipe: ValidatedRecipe, hardware_id: str,
                         test_version: str, environment_id: str, *,
                         plan_digest: str | None = None,
                         workload_id: str | None = None,
                         owner_id: str | None = None,
                         generation_id: str | None = None,
                         plan_not_applicable: NotApplicable | None = None,
                         generation_not_applicable: NotApplicable | None = None
                         ) -> EvidenceIdentity:
    """Build expected identity from a validated declaration, not a receipt.

    engine_digest hashes the entire engine descriptor, not just image bytes.
    Hardware/environment/plan/generation identities are supplied by their
    trusted consumers; the function cannot observe or attest them.
    """
    engine = canonical_json_bytes(recipe.body.fields["engine"])
    return EvidenceIdentity(
        recipe.digest, "sha256:" + hashlib.sha256(engine).hexdigest(),
        recipe.manifest.digest, hardware_id, test_version, environment_id,
        plan_digest, workload_id, owner_id, generation_id,
        plan_not_applicable, generation_not_applicable,
    )


def _digest(value):
    return type(value) is str and re.fullmatch(r"sha256:[0-9a-f]{64}", value) is not None


def _id(value):
    return type(value) is str and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}", value) is not None


def _shape(scope, identity, level, provenance):
    """Return INVALID for malformed, UNKNOWN for incomplete required identity."""
    if (type(scope) is not EvidenceScope or type(identity) is not EvidenceIdentity
            or type(level) is not VerificationLevel or type(provenance) is not EvidenceProvenance):
        return MatchStatus.INVALID
    # V2 may be a plan compatibility test; V3+ is generation-bound.
    # V8 aggregate approval is a different consumer, never conferred here.
    if (level >= VerificationLevel.V3_BOOT and scope != EvidenceScope.GENERATION
            or level == VerificationLevel.V2_COMPATIBLE and scope == EvidenceScope.RECIPE):
        return MatchStatus.INVALID

    unknown = False
    for value, predicate in (
        (identity.recipe_digest, _digest), (identity.engine_digest, _digest),
        (identity.model_manifest_digest, _digest), (identity.hardware_id, _id),
        (identity.test_version, _id), (identity.environment_id, _id),
    ):
        if value is None:
            unknown = True
        elif not predicate(value):
            return MatchStatus.INVALID

    if scope == EvidenceScope.RECIPE:
        if (identity.plan_digest is not None
                or identity.plan_not_applicable is not NotApplicable.RECIPE_ONLY):
            return MatchStatus.INVALID
    else:
        if identity.plan_not_applicable is not None:
            return MatchStatus.INVALID
        if identity.plan_digest is None:
            unknown = True
        elif not _digest(identity.plan_digest):
            return MatchStatus.INVALID

    generation = (identity.workload_id, identity.owner_id, identity.generation_id)
    if scope == EvidenceScope.GENERATION:
        if identity.generation_not_applicable is not None:
            return MatchStatus.INVALID
        for value in generation:
            if value is None:
                unknown = True
            elif not _id(value):
                return MatchStatus.INVALID
    else:
        reason = NotApplicable.RECIPE_ONLY if scope == EvidenceScope.RECIPE else NotApplicable.PLAN_ONLY
        if any(value is not None for value in generation) or identity.generation_not_applicable is not reason:
            return MatchStatus.INVALID
    return MatchStatus.UNKNOWN if unknown else MatchStatus.MATCHED


def match_receipt(expected: EvidenceExpectation, receipt: Receipt) -> ReceiptMatch:
    """Compare exact typed evidence scope, level, provenance and identity.

    MATCHED only means an applicable reported PASS or FAIL. Even a matching
    LOCAL PASS is not an approval, a cumulative V-level or operational READY.
    Source authentication and execution proof belong to later consumers.
    """
    if (type(expected) is not EvidenceExpectation or type(receipt) is not Receipt
            or type(receipt.result) is not EvidenceOutcome or not _id(receipt.receipt_id)):
        return ReceiptMatch(MatchStatus.INVALID, "INVALID_RECEIPT")
    left = _shape(expected.scope, expected.identity, expected.level, expected.provenance)
    right = _shape(receipt.scope, receipt.identity, receipt.level, receipt.provenance)
    if MatchStatus.INVALID in (left, right):
        return ReceiptMatch(MatchStatus.INVALID, "INVALID_EVIDENCE_SHAPE")
    if MatchStatus.UNKNOWN in (left, right):
        return ReceiptMatch(MatchStatus.UNKNOWN, "INCOMPLETE_IDENTITY")
    if (expected.scope != receipt.scope or expected.level != receipt.level
            or expected.identity != receipt.identity):
        return ReceiptMatch(MatchStatus.STALE, "EVIDENCE_IDENTITY_MISMATCH")
    if (expected.provenance != receipt.provenance
            or receipt.provenance not in (EvidenceProvenance.LOCAL, EvidenceProvenance.SYNTHETIC)):
        return ReceiptMatch(MatchStatus.UNKNOWN, "PROVENANCE_NOT_APPLICABLE")
    if receipt.result not in (EvidenceOutcome.PASS, EvidenceOutcome.FAIL):
        return ReceiptMatch(MatchStatus.UNKNOWN, "EVIDENCE_NOT_EXECUTED")
    return ReceiptMatch(MatchStatus.MATCHED, "EXACT_RECEIPT_MATCH", receipt.result)
