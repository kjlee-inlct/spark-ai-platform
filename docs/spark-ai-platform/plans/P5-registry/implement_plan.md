# P5 — Registry and Forge

Status: TODO. Dependencies: P4. Scope: SOURCE_ONLY unless separate approval.

## Goal
Registry, secure imports and Recipe Forge.

## Read first
contracts/RECIPE.md; external source audit.

## Implementation checklist
- [ ] Define immutable registry and revisions.
- [ ] Implement dry-run SparkRun import with strict schema/argv constraints.
- [ ] Add Forge provenance, snapshots and activation transaction.
- [ ] Test malformed/untrusted input, conflicts, failed write and rollback.

## Deliverables
Registry, importer, Forge and fixtures.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; external license gate applies.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
