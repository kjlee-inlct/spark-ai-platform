# P8 — Installation and release preparation

Status: TODO. Dependencies: P7. Scope: SOURCE_ONLY unless separate approval.

## P0.8-7 C8 사전 실행 검토
[실행 가능성 검증](../P0.8-phase-closure/EXECUTION-VERIFICATION-P8.md) C8-01~04/C1~7 guard 적용. installer/recovery root는 실제 생성 PR에서만 layout 반영. Walled legacy와 DRY_RUN=0 synthetic destructive fixture는 독립 격리·권한·경로·timeout 확인 후 실행. HW/RA manifest 후보 경로와 evaluated input SHA/evidence commit 분리. Actual install/restore/cleanup/GB10/release 별도 승인, 원 시험·권리·미실행 상태 보존.

## Goal
Implement installation, migration and recovery; prepare a release candidate and transfer actual acceptance to P9.

## Read first
All prior gates, installer audit and license manifest. [P7 계획 수용 및 P8 인계](../P7-cockpit/P7-PLAN-ACCEPTANCE.md): immutable proposed component manifest/base/diff/rights/approval, config provenance/per-file and peer receipts, session revocation/credential migration, identity readiness and protected ownership/dry-run. No implicit install/restart/delete/restore; Enterprise excluded, Manual exclusive default. Actual P8 after P7 SOURCE_VERIFIED/integrated CI/READY. -5.8 DONE(계획 4/4); [P8 수용](P8-PLAN-ACCEPTANCE.md), [위험](P8-RISK-TRACE.md), 다음 -5.9.

## Implementation checklist
- [ ] P0.7-1 기능 추적 재검토 (F01/F11/F12): [기능별 계약·시험·권리 근거](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [기술 선정·ADR](../../INTEGRATION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 해당 child 착수 전 현재 SHA 기준 대조한다. 재검토 배치(예약 ID, 활성화 아님): P8.1 installer(F01/F12), P8.2 backup/recovery(F01/F11/F12), P8.3 실제 장비 시험 준비 및 인계(F01/F11/F12), P8.4 release candidate readiness(세 기능 전체). Phase 수용 시 결과와 미확인/차단을 기록한다. 기존 권리/승인 조건 유지; P0.8에서 상세 실행 계획 확정.
- [ ] [보안 비교](../../research/comparisons/SECURITY-COMPARISON.md)와 [통합 전략](../../research/decisions/INTEGRATION-STRATEGY.md)을 설치·복구·운영 수용에 연결한다.
- [ ] 소스 분석 체크포인트 (SA-01, SA-02, SA-05, SA-08, SA-10): 각 설치·복구·릴리스 child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 설치, 복구, 공급망 및 검증.
- [ ] Implement profile install/update/uninstall with explicit ownership and dry-run.
- [ ] Implement backup/restore and failure recovery, related minimum safe checks; transfer full isolated recovery tests to P9.2/5.
- [ ] Prepare actual GB10 install/load/stability/recovery trial procedures, approval requirements and recovery boundaries (P8.3); obtain actual approval and execute in P9.3/4/5.
- [ ] Review licenses, security, release candidate artifacts and versioned docs; prepare evidence manifest and hand off final certification to P9.6.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## 원본 갱신과 설치 업데이트 경계 (계획)
[UPSTREAM-POLICY](../../UPSTREAM-POLICY.md)의 원본 SHA별 검토·선별 포팅·통합·복구 절차를 P0.8-5.8에서 P8.1/P8.4 계획과 연결한다. GitHub source sync와 실제 장비의 install/update는 별도 승인·검증·rollback 경계이며 unreviewed upstream ref에서 운영 설치하지 않는다. 원본 새 commit 발견이 자동 설치 또는 릴리스 승인으로 이어지지 않는다.

## Deliverables
Release candidate checklist, reproducible install source, hardware test procedures and transfer manifest (actual hardware evidence in P9).

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; NOT_CERTIFIED until real acceptance.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

## 2026-12-16 시험 시점 및 수용 변경
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 기존 P8.1/2 구현, P8.3/4 ID·branch 및 기존 안전/승인 조건 보존. 실제 P8 소스 수용 SOURCE_VERIFIED 및 이관 기록, 전체 isolated 복구/실기/장시간/설치·복구/릴리스 시험은 P9.2~6. 기존 원 시험 조건은 삭제하지 않고 준비 문서와 P9 상세 계획에 연결한다. 운영 승인 없이 실제 설치·배포·삭제 금지. P8 최종 child P9 계획 평가 및 통합 후 READY, 운영 NOT_CERTIFIED. 원문 [고정 기준](https://github.com/kjlee-inlct/spark-ai-platform/blob/3068a8f68bc25110bcb4f280049dd7bbd362e4c0/docs/spark-ai-platform/plans/P8-release/implement_plan.md).

## 예약 child 상세 계획 (P0.8-5.8 DONE(계획))
- [ ] [P8.1 Installer](P8.1-installer/implement_plan.md) — 계획 작성, 실제 TODO; [설치 계약](P8.1-installer/INSTALL-MIGRATION-CONTRACT.md), P7 선행.
- [ ] [P8.2 Backup/Recovery](P8.2-backup-recovery/implement_plan.md) — 계획 작성, 실제 TODO; [복구 계약](P8.2-backup-recovery/BACKUP-RECOVERY-CONTRACT.md), P8.1 선행.
- [ ] [P8.3 Hardware preparation](P8.3-hardware-acceptance/implement_plan.md) — 계획 작성, 실제 TODO; [GB10 절차](P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md), P8.2 선행.
- [ ] [P8.4 Release readiness](P8.4-release-readiness/implement_plan.md) — 계획 작성, 실제 TODO; P8.3 선행.
실제 수용 체크박스. IN28 source sync/release/device independent, pure plan, ownership and approved staged transaction, legacy preservation, protected data removal delegated P8.2. BR28 manifest/verified isolated restore/ownership/partial receipt and selective cleanup. HW20 trial preparation/P9 execution handoff. 4/4(94 그룹), 45 P8 original risks retained, -5.8 DONE(계획), next -5.9. 실제 체크박스 미체크 유지.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 원본 계승 우선 실행 검토 (2026-12-18)
[자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 요구를 child 착수 및 전환 평가에 적용. 검토 범위: 기존 Installer/update/uninstall/Doctor/recovery/backup 및 참고 진단·복구; migration/rollback/권리/운영 승인. 실제 고정 원본/참고 소스·caller/시험, 재사용/최소 변경·NEW 이유, 권리/안전/호환·회귀 기록. 현재 재검토 요구 등록이며 개별 child 평가/코드 변경/READY 아님. 기존 ID/의존/체크박스/수용 조건 불변.

5R-2B4 [상세 검토](../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P8-RELEASE.md): 4/4 child, 25 고정 참조 중 23 일치/2 현재 delta. 기존 installer/restore/protected cleanup 재사용, single authority/approval/receipts 및 P9 준비. 원 94 그룹·권리/의존 유지, 실제 TODO/NOT_RUN.

## Phase 융합 수용 직접 연결 (GOV-04)
마지막 수용 P8.4에서 [필수 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
