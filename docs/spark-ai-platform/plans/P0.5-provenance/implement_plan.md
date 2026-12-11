# P0.5 — External source and license audit

Status: TODO. Dependencies: P0.2. Scope: SOURCE_ONLY unless separate approval.

## Goal
Verify exact external source provenance and permissible reuse.

## Read first
Read SOURCE-PROVENANCE.md, THIRD-PARTY-LICENSES.md, external repositories' license and source.

## Implementation checklist
- [ ] 소스 분석 체크포인트 (SA-10): 출처 및 라이선스 판정 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 출처, immutable revision 및 라이선스.
- [ ] Pin external revisions and collect actual license notices.
- [ ] Audit candidates file-by-file including dependencies/assets/models.
- [ ] Classify reuse, independent implementation, dependency or blocked; no unlicensed copying.
- [ ] Review diverged branches for provenance without merging.
- [ ] Record license gates and integration matrix updates.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
audits/EXTERNAL-SOURCE-AUDIT.md; provenance/license manifests.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
MIT metadata for base/Studio; Orchestration license unresolved.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
