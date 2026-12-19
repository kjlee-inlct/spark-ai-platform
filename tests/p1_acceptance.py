"""P1 test-only acceptance ledger. No runtime or external command execution.

Expected CaseSpec and identities are independent input, not derived from
collected outcomes. Semantic P9 variants, concrete cases and receipts differ.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from collections import Counter
from collections.abc import Mapping
from datetime import datetime
import re


class Status(StrEnum):
    PASS = "PASS"
    FAIL = "FAIL"
    SKIPPED = "SKIPPED"
    NOT_RUN = "NOT_RUN"
    BLOCKED = "BLOCKED"


def _token(value):
    return type(value) is str and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}", value) is not None


def _sha(value):
    return type(value) is str and re.fullmatch(r"[0-9a-f]{40}", value) is not None


def _digest(value):
    return type(value) is str and re.fullmatch(r"sha256:[0-9a-f]{64}", value) is not None


def _uint(value):
    return type(value) is int and 0 <= value < 2**63


@dataclass(frozen=True, slots=True, order=True)
class CaseKey:
    group_id: str
    variant_id: str
    fixture_id: str

    def valid(self):
        return all(_token(x) for x in (self.group_id, self.variant_id, self.fixture_id))


@dataclass(frozen=True, slots=True)
class CaseSpec:
    key: CaseKey
    requirement_ids: tuple[str, ...]
    risk_ids: tuple[str, ...]
    module_id: str
    expected_status: Status
    expected_assertions: int

    def valid(self):
        return (type(self.key) is CaseKey and self.key.valid()
                and type(self.requirement_ids) is tuple and bool(self.requirement_ids)
                and type(self.risk_ids) is tuple
                and all(_token(x) for x in self.requirement_ids + self.risk_ids)
                and len(set(self.requirement_ids)) == len(self.requirement_ids)
                and len(set(self.risk_ids)) == len(self.risk_ids)
                and _token(self.module_id)
                and self.expected_status is Status.PASS
                and _uint(self.expected_assertions) and self.expected_assertions > 0)


@dataclass(frozen=True, slots=True)
class CaseOutcome:
    key: CaseKey
    status: Status
    assertion_count: int
    duration_ns: int
    identity: str | None
    error_code: str | None = None

    def valid(self):
        return (type(self.key) is CaseKey and self.key.valid()
                and type(self.status) is Status and _uint(self.assertion_count)
                and _uint(self.duration_ns)
                and (_digest(self.identity) or (self.identity is None and self.status is not Status.PASS))
                and (self.error_code is None or _token(self.error_code))
                and (self.status is not Status.PASS or self.error_code is None))


SPY_NAMES = ("subprocess", "docker", "systemd", "network", "download", "secret",
             "host_write", "fetch", "install", "prepare", "cleanup", "restore")


@dataclass(frozen=True, slots=True)
class RunContext:
    run_id: str
    input_sha: str
    tested_tree: str
    base_sha: str
    python_version: str
    platform: str
    commands: tuple[tuple[str, ...], ...]
    exit_codes: tuple[int, ...]
    test_version: str
    environment_id: str
    time_utc: str
    scope: str = "SOURCE_ONLY"

    def valid(self):
        try:
            timestamp = datetime.fromisoformat(self.time_utc)
            utc = timestamp.utcoffset()
        except (ValueError, TypeError, OverflowError):
            return False
        return (self.scope == "SOURCE_ONLY" and _token(self.run_id)
                and all(_sha(x) for x in (self.input_sha, self.tested_tree, self.base_sha))
                and all(_token(x) for x in (self.python_version, self.platform,
                                            self.test_version, self.environment_id))
                and utc is not None and utc.total_seconds() == 0
                and type(self.commands) is tuple and bool(self.commands)
                and all(type(argv) is tuple and bool(argv)
                        and all(type(arg) is str and bool(arg) and len(arg) <= 512
                                and not any(ord(ch) < 32 for ch in arg) for arg in argv)
                        for argv in self.commands)
                and type(self.exit_codes) is tuple
                and len(self.commands) == len(self.exit_codes)
                and all(type(code) is int and -255 <= code <= 255 for code in self.exit_codes))


@dataclass(frozen=True, slots=True)
class AcceptanceRun:
    context: RunContext
    cases: tuple[CaseOutcome, ...]
    spies: tuple[tuple[str, int], ...]
    schema_version: int = 1


@dataclass(frozen=True, slots=True)
class Assessment:
    status: Status
    reasons: tuple[str, ...]
    required_count: int
    actual_count: int


def load_manifest(data: object) -> tuple[CaseSpec, ...]:
    """Strict, data-only manifest decoder. No dynamic imports or selection."""
    if type(data) is not dict or set(data) != {"schema_version", "scope", "cases"}:
        raise ValueError("MANIFEST_SHAPE")
    if type(data["schema_version"]) is not int or data["schema_version"] != 1 or data["scope"] != "SOURCE_ONLY":
        raise ValueError("MANIFEST_VERSION_SCOPE")
    rows = data["cases"]
    if type(rows) is not list or not rows:
        raise ValueError("MANIFEST_EMPTY")
    specs = []
    fields = {"group_id", "variant_id", "fixture_id", "requirement_ids",
              "risk_ids", "module_id", "expected_status", "expected_assertions"}
    for row in rows:
        if type(row) is not dict or set(row) != fields:
            raise ValueError("CASE_SHAPE")
        if (type(row["requirement_ids"]) is not list or type(row["risk_ids"]) is not list
                or row["expected_status"] != "PASS"):
            raise ValueError("CASE_FIELDS")
        spec = CaseSpec(CaseKey(row["group_id"], row["variant_id"], row["fixture_id"]),
                        tuple(row["requirement_ids"]), tuple(row["risk_ids"]),
                        row["module_id"], Status.PASS, row["expected_assertions"])
        if not spec.valid():
            raise ValueError("CASE_INVALID")
        specs.append(spec)
    if len({spec.key for spec in specs}) != len(specs):
        raise ValueError("CASE_DUPLICATE")
    return tuple(specs)


def collect_outcomes(run_context: RunContext, outcomes: tuple[CaseOutcome, ...],
                     spies: Mapping[str, int]) -> AcceptanceRun:
    """Freeze evidence without discarding duplicates, failures or skipped cases."""
    if type(run_context) is not RunContext or type(outcomes) is not tuple:
        raise ValueError("RUN_SHAPE")
    if not all(type(outcome) is CaseOutcome for outcome in outcomes):
        raise ValueError("OUTCOME_SHAPE")
    if not isinstance(spies, Mapping):
        raise ValueError("SPY_SHAPE")
    return AcceptanceRun(run_context, outcomes, tuple(spies.items()))


def evaluate_acceptance(run: AcceptanceRun, required_cases: tuple[CaseSpec, ...],
                        expected_identity: Mapping[CaseKey, str],
                        expected_context: RunContext) -> Assessment:
    """Fail closed on malformed/missing evidence; no product readiness claim."""
    if (type(run) is not AcceptanceRun or type(required_cases) is not tuple
            or not isinstance(expected_identity, Mapping)):
        return Assessment(Status.BLOCKED, ("INVALID_INPUT",), 0, 0)
    if not required_cases or not all(type(x) is CaseSpec and x.valid() for x in required_cases):
        return Assessment(Status.BLOCKED, ("INVALID_OR_EMPTY_MANIFEST",), len(required_cases), 0)
    expected = {spec.key: spec for spec in required_cases}
    if len(expected) != len(required_cases):
        return Assessment(Status.BLOCKED, ("DUPLICATE_MANIFEST",), len(required_cases), 0)
    if (set(expected_identity) != set(expected)
            or not all(_digest(value) for value in expected_identity.values())):
        return Assessment(Status.BLOCKED, ("INVALID_EXPECTED_IDENTITY",), len(expected), 0)
    if (type(run.schema_version) is not int or run.schema_version != 1
            or type(run.context) is not RunContext or not run.context.valid()
            or type(expected_context) is not RunContext or not expected_context.valid()
            or run.context != expected_context or type(run.cases) is not tuple):
        return Assessment(Status.BLOCKED, ("INVALID_OR_STALE_RUN",), len(expected), 0)
    reasons = set()
    if any(code != 0 for code in run.context.exit_codes):
        reasons.add("NONZERO_EXIT")
    if (type(run.spies) is not tuple or
            not all(type(item) is tuple and len(item) == 2
                    and type(item[0]) is str and _uint(item[1]) for item in run.spies)):
        reasons.add("INVALID_SPIES")
    else:
        actual_spies = dict(run.spies)
        if len(run.spies) != len(actual_spies) or set(actual_spies) != set(SPY_NAMES):
            reasons.add("INCOMPLETE_SPIES")
        if any(actual_spies.values()):
            reasons.add("FORBIDDEN_EFFECT")
    observed = Counter()
    for case in run.cases:
        if type(case) is not CaseOutcome or not case.valid():
            reasons.add("INVALID_OUTCOME")
            continue
        observed[case.key] += 1
        spec = expected.get(case.key)
        if spec is None:
            reasons.add("UNEXPECTED_CASE")
            continue
        if case.status is not spec.expected_status:
            reasons.add("REQUIRED_CASE_NOT_PASS")
        if case.assertion_count != spec.expected_assertions:
            reasons.add("ASSERTION_COUNT_MISMATCH")
        if case.identity != expected_identity[case.key]:
            reasons.add("IDENTITY_MISMATCH")
    if not run.cases:
        reasons.add("EMPTY_RUN")
    if set(expected) - set(observed):
        reasons.add("MISSING_CASE")
    if any(count != 1 for count in observed.values()):
        reasons.add("DUPLICATE_CASE")
    return Assessment(Status.FAIL if reasons else Status.PASS,
                      tuple(sorted(reasons)), len(expected), len(run.cases))


if __name__ == "__main__":
    from p1_acceptance_runner import main
    raise SystemExit(main())
