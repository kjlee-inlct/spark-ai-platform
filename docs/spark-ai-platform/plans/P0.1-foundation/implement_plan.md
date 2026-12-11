# P0.1 — Foundation and Git baseline

Status: DONE. Dependencies: —. Scope: SOURCE_ONLY unless separate approval.

## Goal
Establish independent foundation without changing inherited code.

## Read first
Read repository metadata, baseline commit and prior project docs.

## Implementation checklist
- [x] Confirm independent repository and baseline branch SHA match.
- [x] Add foundation docs and verify remote commit.
- [x] Establish roadmap, rules, initial contracts.

## Deliverables
Foundation docs, existing BASELINE-AUDIT.md.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Observed commit 5f58a90ccc880105b688684f36e5a2f6f69885a2; 18 added files, compare ahead 1/behind 0. CI NOT_RUN. Full ref parity delegated to P0.2.

## Resume
Proceed to P0.2. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
