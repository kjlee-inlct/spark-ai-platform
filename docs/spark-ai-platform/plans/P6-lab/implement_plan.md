# P6 — Benchmark and AI Lab

Status: TODO. Dependencies: P5. Scope: SOURCE_ONLY unless separate approval.

## Goal
Comparable benchmark and constrained AI development lab.

## Read first
Spark Studio audit, Alzeo benchmark docs.

## Implementation checklist
- [ ] Define pinned workload, quality metrics, TTFT/TPS, memory and concurrency evidence.
- [ ] Implement tool eval and agent task fixtures.
- [ ] Implement proposal-only Auto-Fix and optimizer with approval and isolated execution.
- [ ] Test regression rejection, bounded retries, rollback and secret redaction.

## Deliverables
Benchmark harness, evaluation reports, development lab.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; live GPU and external Agent data transmission require approval.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
