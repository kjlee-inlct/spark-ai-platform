# P0.5 — External source and license audit

Status: TODO. Dependencies: P0.2. Scope: SOURCE_ONLY unless separate approval.

## Goal
Verify exact external source provenance and permissible reuse.

## Read first
Read SOURCE-PROVENANCE.md, THIRD-PARTY-LICENSES.md, external repositories' license and source.

## Implementation checklist
- [ ] Pin external revisions and collect actual license notices.
- [ ] Audit candidates file-by-file including dependencies/assets/models.
- [ ] Classify reuse, independent implementation, dependency or blocked; no unlicensed copying.
- [ ] Review diverged branches for provenance without merging.
- [ ] Record license gates and integration matrix updates.

## Deliverables
audits/EXTERNAL-SOURCE-AUDIT.md; provenance/license manifests.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
MIT metadata for base/Studio; Orchestration license unresolved.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
