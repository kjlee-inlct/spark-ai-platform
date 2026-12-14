# P8 — Installation and operational acceptance

Status: TODO. Dependencies: P7. Scope: SOURCE_ONLY unless separate approval.

## Goal
Release with verified installation, migration and recovery.

## Read first
All prior gates, installer audit and license manifest.

## Implementation checklist
- [ ] P0.7-1 기능 추적 재검토 (F01/F11/F12): [기능별 계약·시험·권리 근거](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [기술 선정·ADR](../../INTEGRATION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 해당 child 착수 전 현재 SHA 기준 대조한다. 재검토 배치(예약 ID, 활성화 아님): P8.1 installer(F01/F12), P8.2 backup/recovery(F01/F11/F12), P8.3 별도 승인 실기(F01/F11/F12), P8.4 release readiness(세 기능 전체). Phase 수용 시 결과와 미확인/차단을 기록한다. 기존 권리/승인 조건 유지; P0.8에서 상세 실행 계획 확정.
- [ ] [보안 비교](../../research/comparisons/SECURITY-COMPARISON.md)와 [통합 전략](../../research/decisions/INTEGRATION-STRATEGY.md)을 설치·복구·운영 수용에 연결한다.
- [ ] 소스 분석 체크포인트 (SA-01, SA-02, SA-05, SA-08, SA-10): 각 설치·복구·릴리스 child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 설치, 복구, 공급망 및 검증.
- [ ] Implement profile install/update/uninstall with explicit ownership and dry-run.
- [ ] Verify backup/restore and failure recovery in isolated environment.
- [ ] Obtain approval for actual GB10 install, load, stability and recovery trials.
- [ ] Review licenses, security, release artifacts and versioned docs; certify only passed scope.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## 원본 갱신과 설치 업데이트 경계 (계획)
[UPSTREAM-POLICY](../../UPSTREAM-POLICY.md)의 원본 SHA별 검토·선별 포팅·통합·복구 절차를 P0.8-5.8에서 P8.1/P8.4 계획과 연결한다. GitHub source sync와 실제 장비의 install/update는 별도 승인·검증·rollback 경계이며 unreviewed upstream ref에서 운영 설치하지 않는다. 원본 새 commit 발견이 자동 설치 또는 릴리스 승인으로 이어지지 않는다.

## Deliverables
Release checklist, reproducible install and hardware evidence.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; NOT_CERTIFIED until real acceptance.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
