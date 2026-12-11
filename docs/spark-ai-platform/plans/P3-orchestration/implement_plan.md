# P3 — Runtime and orchestration

Status: TODO. Dependencies: P2. Scope: SOURCE_ONLY unless separate approval.

## Goal
Single runtime authority and request orchestration.

## Read first
contracts/RUNTIME.md, ORCHESTRATION.md; P2 resource gates.

## Implementation checklist
- [ ] Define durable state/journal, leases and reconciliation.
- [ ] Implement start/stop/switch with preflight, drain and verified release.
- [ ] Implement admission, queue, pin, priority, TTL and cancellation.
- [ ] Test races, duplicate requests, crash, stale lease and rollback failure.

## Deliverables
Runtime/orchestration modules, negative tests, ownership proof.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; manual/exclusive remains default.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
