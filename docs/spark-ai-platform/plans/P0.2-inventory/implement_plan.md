# P0.2 — Source inventory and history parity

Status: IN_PROGRESS. Dependencies: P0.1, GOV-01. Scope: SOURCE_ONLY unless separate approval.

## Goal
Produce complete tracked-file inventory and separate history verification.

## Read first
Read BASELINE-AUDIT.md, upstream docs/repo-map.md, recursive Git tree at exact SHA.

## Implementation checklist
- [ ] Retrieve tree, confirm truncated=false, distinguish blobs, trees and gitlinks; record SHA and counts.
- [ ] Create machine-readable inventory for every tracked file, with path, blob SHA, category, proposed KEEP/EXTEND/ADAPT/REFACTOR/REPLACE/DEPRECATE/REVIEW and rationale; distinguish inspected source from path-only inference.
- [ ] Map launch/stop/cleanup and key dependency entry points for P0.4; flag unresolved files REVIEW.
- [ ] Compare captured upstream refs/tags, check LFS/submodules and git fsck when local capability exists; record incomplete evidence explicitly.
- [ ] Validate inventory completeness against tree (no duplicate/missing paths), commit audit and update checklist.

## Deliverables
audits/SOURCE-INVENTORY.md, audits/source-inventory.json, audits/REUSE-REFACTOR-MATRIX.md; local history evidence if available.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
No new execution. Previous tree 808 entries, 448 test-path blobs; not complete file audit. Full ref/LFS check may require local git.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

GOV-01 통합 완료: 8d47e5e271bc4320606a4761ff4a74f232974ce3. 예약 브랜치 docs/p0.2-source-inventory. 인벤토리 본 작업은 아직 미실행.
