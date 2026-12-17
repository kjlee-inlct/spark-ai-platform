"""Read-only recipe port and pure immutable revision guard."""
from __future__ import annotations

from enum import StrEnum
from typing import Protocol

from .identity import ValidatedRecipe, canonical_bytes, parse_recipe
from .recipe import ExtensionValidators, Result, ResultStatus, ValidationIssue, ValidationPolicy


class RecipeProvider(Protocol):
    """No persistence, activation, lease or runtime operation in this port.

    Resolve is an explicit lookup, not a fallback. Missing/unavailable or
    ambiguous alias returns no value and a typed issue (e.g. ALIAS_AMBIGUOUS).
    get_by_digest must return exactly the requested digest or no value.
    P1.3 owns legacy projection and P5 owns durable implementation.
    """

    def resolve(self, alias: str) -> Result[ValidatedRecipe]: ...

    def get_by_digest(self, digest: str) -> Result[ValidatedRecipe]: ...


class RevisionDecision(StrEnum):
    IDENTICAL = "IDENTICAL"
    NEW_REVISION = "NEW_REVISION"


def _reject(code: str, status: ResultStatus = ResultStatus.INVALID) -> Result[RevisionDecision]:
    return Result(status, issue=ValidationIssue(code, "$.body.revision", "Recipe revision rejected"))


def guard_revision(active: ValidatedRecipe, candidate: ValidatedRecipe,
                   policy: ValidationPolicy, extensions: ExtensionValidators
                   ) -> Result[RevisionDecision]:
    """Compare the current active identity against a proposed candidate.

    Reparse both declarations under trusted policy to avoid accepting a forged
    dataclass as a validated declaration. No persistence or activation. P5
    must atomically recheck against its actual current active revision.
    """
    checked = []
    for item in (active, candidate):
        if type(item) is not ValidatedRecipe:
            return _reject("INVALID_RECIPE_CANDIDATE")
        try:
            raw = b'{"body":' + canonical_bytes(item.body) + b'}'
        except (ValueError, TypeError, AttributeError, RecursionError, UnicodeError):
            return _reject("INVALID_RECIPE_CANDIDATE")
        result = parse_recipe(raw, policy, extensions)
        if result.status != ResultStatus.OK:
            return Result(result.status, issue=result.issue)
        if result.value != item:
            return _reject("RECIPE_IDENTITY_MISMATCH")
        checked.append(result.value)
    old, new = checked
    if old.body.fields["recipe_id"] != new.body.fields["recipe_id"]:
        return _reject("RECIPE_ID_MISMATCH")
    if old.body.fields["revision"] == new.body.fields["revision"]:
        if old.digest != new.digest:
            return _reject("ACTIVE_REVISION_IMMUTABLE", ResultStatus.BLOCKED)
        return Result(ResultStatus.OK, RevisionDecision.IDENTICAL)
    return Result(ResultStatus.OK, RevisionDecision.NEW_REVISION)
