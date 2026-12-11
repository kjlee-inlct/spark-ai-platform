# P0.7 — P1 scope and acceptance

Status: TODO. Dependencies: P0.6. Scope: SOURCE_ONLY unless separate approval.

## Goal
Close Phase 0 and define minimal P1 slice.

## Read first
Read P0 evidence, roadmap and contract drafts.

## Implementation checklist
- [ ] Review all P0 gates and unresolved blockers; do not waive mandatory gates silently.
- [ ] Specify two distinct engine fixtures, schema and adapter acceptance tests.
- [ ] Split P1 into numbered subtasks with dependencies and scope.
- [ ] Record approved decisions or pending operator review.

## Deliverables
P0 acceptance report; expanded P1 plan and task checklist.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
P0 not closed.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
