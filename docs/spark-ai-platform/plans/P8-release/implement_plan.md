# P8 — Installation and operational acceptance

Status: TODO. Dependencies: P7. Scope: SOURCE_ONLY unless separate approval.

## Goal
Release with verified installation, migration and recovery.

## Read first
All prior gates, installer audit and license manifest.

## Implementation checklist
- [ ] Implement profile install/update/uninstall with explicit ownership and dry-run.
- [ ] Verify backup/restore and failure recovery in isolated environment.
- [ ] Obtain approval for actual GB10 install, load, stability and recovery trials.
- [ ] Review licenses, security, release artifacts and versioned docs; certify only passed scope.

## Deliverables
Release checklist, reproducible install and hardware evidence.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; NOT_CERTIFIED until real acceptance.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
