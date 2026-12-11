# P2 — GB10 resource manager

Status: TODO. Dependencies: P1. Scope: SOURCE_ONLY unless separate approval.

## Goal
Implement resource observations and fail-closed GB10 policy.

## Read first
contracts/RESOURCE.md; memory/ATS and storage audits.

## Implementation checklist
- [ ] Define observation freshness and ownership evidence.
- [ ] Implement fixed/adaptive/profiled estimates, ATS/PLE and storage checks.
- [ ] Test fake GB10 stale observations, memory pressure, release timeout and external workload.
- [ ] Document real-device tests requiring approval.

## Deliverables
Resource manager, fake fixtures and hardware test plan.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; no real GPU authorized.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
