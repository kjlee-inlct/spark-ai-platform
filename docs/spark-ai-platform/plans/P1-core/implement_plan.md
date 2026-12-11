# P1 — Recipe and engine adapters

Status: TODO. Dependencies: P0.7. Scope: SOURCE_ONLY unless separate approval.

## Goal
Introduce versioned recipe schema and engine adapter without breaking lanes.

## Read first
contracts/RECIPE.md, ENGINE.md; P0 lane map.

## Implementation checklist
- [ ] Define canonical recipe digest, validation and schema fixtures.
- [ ] Implement adapter interface and two distinct engine fixtures.
- [ ] Wrap existing lane behavior without second runtime controller.
- [ ] Test invalid inputs, unsupported capabilities and inherited regression.

## Deliverables
Core contracts, adapters, CPU tests and compatibility docs.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft only; expand before coding.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
