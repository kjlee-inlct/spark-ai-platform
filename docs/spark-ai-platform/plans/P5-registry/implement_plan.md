# P5 — Registry and Forge

Status: TODO. Dependencies: P4. Scope: SOURCE_ONLY unless separate approval.

## Goal
Registry, secure imports and Recipe Forge.

## Read first
contracts/RECIPE.md; external source audit.

## Implementation checklist
- [ ] P0.7-1 기능 추적 재검토 (F01/F07): [기능별 계약·시험·권리 근거](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [기술 선정·ADR](../../INTEGRATION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 해당 child 착수 전 현재 SHA 기준 대조한다. 재검토 배치(예약 ID, 활성화 아님): P5.1 registry(F01/F07), P5.2 SparkRun import(F01/F07), P5.3 Forge/activation(F07), P5.4 registry 수용(두 기능 전체). Phase 수용 시 결과와 미확인/차단을 기록한다. 기존 권리/승인 조건 유지; P0.8에서 상세 실행 계획 확정.
- [ ] [Recipe/Registry 비교](../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md)와 [재사용 후보](../../research/decisions/SOURCE-REUSE-CANDIDATES.md)를 schema/import/Forge/activation 검증에 연결한다.
- [ ] 소스 분석 체크포인트 (SA-07, SA-10): 각 Registry/Forge child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 불변성, 출처 및 설정.
- [ ] Define immutable registry and revisions.
- [ ] Implement dry-run SparkRun import with strict schema/argv constraints.
- [ ] Add Forge provenance, snapshots and activation transaction.
- [ ] Test malformed/untrusted input, conflicts, failed write and rollback.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
Registry, importer, Forge and fixtures.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; external license gate applies.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
