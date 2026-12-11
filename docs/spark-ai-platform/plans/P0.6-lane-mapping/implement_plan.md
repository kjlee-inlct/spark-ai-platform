# P0.6 — Lane mapping and ADRs

Status: TODO. Dependencies: P0.3,P0.4,P0.5. Scope: SOURCE_ONLY unless separate approval.

## Goal
Map inherited lanes and decisions into proposed contracts.

## Read first
Read audits, lanes/ scripts, systemd templates, dashboard/lifecycle.py, contracts/.

## Implementation checklist
- [ ] Map all lanes and unique execution/resource capabilities.
- [ ] Identify compatibility adapters and duplicate control paths.
- [ ] Write ADRs for Alzeo base, single authority, universal recipe and gateway.
- [ ] Define migration order preserving inherited behavior; review risk and rollback.

## Deliverables
audits/LANE-CONTRACT-MAP.md; adr/ADR-0001 through ADR-0004.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Pending prerequisite audits.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
