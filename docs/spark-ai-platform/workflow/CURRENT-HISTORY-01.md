# 재개 위치 기록 1 (이전 P0.4/P0.3/GOV-02)

상태: HISTORICAL_RECORD / 원문 보존. 원본 문서 [CURRENT.md](CURRENT.md), 분할 입력 commit 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob 0c0ec38be1790a1c9469c2875182c2ad3b76a6be, 원래 줄 1–83. 아래 본문은 해당 범위 원문이며 현재 지시/최신 판정은 상위 문서를 따른다.

---

# 현재 작업 재개 위치

- 통합 브랜치: develop
- 활성 Task: P0.5 / IN_PROGRESS (1/8)
- 작업 브랜치: docs/p0.5-source-provenance
- PR: #6 OPEN Draft
- 기준 SHA: 5c5bfa09c519ea8690ab0dab507be0e5300f8426
- 선행 PR #5 MERGED / platform-ci 49001461437 SUCCESS
- 범위: SOURCE_ONLY / 문서 및 정적 감사
- [계획](../plans/P0.5-provenance/implement_plan.md)
- 직전 검증 head: b9677a1ac523ffe594f70d2769519603d4dfb104 / platform-ci 49003978283 SUCCESS
- 다음: P0.5-2 SA-10 출처/이미지/pin/라이선스 분석. 단계 1 DONE (비교 근거 범위).
- 운영 NOT_CERTIFIED, 신규 시험 NOT_RUN. 기존 착수 보류는 사용자 재개 지시로 해제.

## 이전 기록 (현재 지시 아님)
# 현재 작업 재개 위치

- 통합 브랜치: develop
- 완료 Task: P0.4 / DONE (8/8, SOURCE_ONLY 문서 산출물 수용)
- 활성 개발 Task: NONE
- 활성 개발 브랜치: NONE (종료 PR #5의 작업 브랜치 docs/p0.4-safety-audit)
- 종료 PR: [#5](https://github.com/kjlee-inlct/spark-ai-platform/pull/5), 실제 통합 여부 및 Merge SHA는 원격 확인
- 직전 검증 head: d806c0a18ffffb0145dfcfcc479a2def142dc43b / [platform-ci 48999301335](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48999301335) SUCCESS
- 종료 절차: 최종 종료 문서 commit CI 성공 및 검토/충돌 확인 후 사용자 승인 범위에서 Merge; 통합 확인 후 종료. MERGE_HOLD는 해당 조건 충족 시 해제.
- 다음 Task: P0.5 / TODO / 사용자 별도 지시 전 착수 금지. 신규 브랜치 또는 PR 생성 금지.
- [P0.4 종료 계획](../plans/P0.4-safety-audit/implement_plan.md), [위험 등록부](../audits/RISK-REGISTER.md), [분석 인덱스](../audits/source-analysis/README.md)
- 운영 NOT_CERTIFIED, 신규 시험 NOT_RUN; 기존 SA08-F05 한정 PASS 및 FAIL 이력 보존.

## P0.4 종료 직전 기록 (이력; 현재 지시 아님)
# 현재 작업 재개 위치

- 통합 브랜치: develop
- 활성 Task: P0.4 / DONE (8/8; 문서 산출물 수용, 통합 대기)
- 작업 브랜치: docs/p0.4-safety-audit
- PR: #5 OPEN Draft (원격 확인)
- 직전 확인 head: 223f521868ce4485494efaf98821ec96b73dd678 (CI 48998746061 SUCCESS)
- 단계 1 최종 수용: DONE / SOURCE_ONLY, 지정 6개 SA REVIEWED (합의 범위). [근거](../audits/source-analysis/README.md). 미확인 경계 및 실제 운영 NOT_RUN 유지.
- 기준 Merge SHA: 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380
- 범위: SOURCE_ONLY
- 계획: [P0.4](../plans/P0.4-safety-audit/implement_plan.md)
- 단계 1 보완 A: systemd 27/27 경로/blob 대조, 지시문 및 launcher 선별 흐름; 추가 unit 3개. [SA-05](../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md).
- 단계 1 보완 B: 20개 installer parser 및 27 template 생성 호출자, pending 전환; [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md), SA05-F10.
- 단계 1 보완 C1: 7/20 installer 주요 mode 내부 분석, SA01-F11/F12 상세 문서 후보. [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md).
- 단계 1 보완 C2: 20/20 installer 주요 mode 내부 경계 기록, SA01-F13/F14 소스 후보. [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md).
- 단계 1 보완 D1: 공통 Shell helper 주요 함수 및 preflight/secrets, SA02-F06/SA04-F10 후보. [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md).
- 단계 1 보완 D2: fetch/progress helper 3개 본문 및 선별 호출자, SA01-F15/SA04-F11 후보. [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md).
- 단계 1 보완 D3: patch/token map 4개 본문 및 선별 호출자, SA01-F16/F17 후보. [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md).
- 단계 1 보완 D4: PLE/file checker/ATS 5개 본문 및 inventory blob 5/5, SA04-F12/F13/F14 후보. [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md).
- 단계 1 보완 D5-A: 독립 run/prepare 및 추가 helper 8개 주요 분석, SA02-F07/SA04-F15/SA01-F18 후보. [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md).
- 단계 1 보완 D5-B: registry/conformity 잔여 및 20 installer 직접 caller index, inventory gap. [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md).
- 현재 위치: P0.4-7 DONE. 최종 HEAD CI 및 PR #5 통합 검증만 남음.
- 사용자 2026-12-12 명시: P0.4-1은 정적 소스 분석 및 문서 정리만 수행한다. 실제 Engine 실행, 서비스 전환, 신규 Fixture 시험 작성/실행 및 제품 코드 수정은 범위 제외. 기존 시험 소스와 기존 결과는 근거로 조회할 수 있으며 문서 CI 상태 확인은 유지. 신규 시험이나 실기 검증은 이 단계 완료 조건이 아니며 후속 Task의 검증 후보로만 기록한다. 기존 SA08-F05 수정 및 PASS 기록 보존.
- 제약: SA08-F05 SOURCE_ONLY CLOSED/PASS (P0.3 기존 FAIL 보존, develop 미통합), 전체 CPU NOT_RUN, 운영 NOT_CERTIFIED.
- MERGE_HOLD: 사용자 조건부 Merge 승인 확인. 최종 HEAD 필수 CI 및 정합성/검토 조건 확인 전 유지. P0.5 착수 금지.

- P0.4-8 DONE (사용자 지정, 문서 복원 범위): [외부 비교 분석 인덱스](../research/README.md) 및 상세 기록 추가. 기존 단계 1~7 판정/다음 작업/PR #5 MERGE_HOLD 유지. 근거 ae6169018272c3b738dedbe8d210bf114dc86d76 / CI 48931132991 SUCCESS. P0.5~P0.7 및 P1~P8 계획에 후속 검증을 배치했으며 P0.5 착수 아님.

## 이전 기록 (현재 지시 아님)
# 현재 작업 재개 위치

- 통합 브랜치: develop
- 활성 Task: P0.3 / DONE (산출물 7/7, PR 통합 확인 필요)
- 작업 브랜치: test/p0.3-ci-baseline
- PR: #3 종료 산출물 수용 / 최종 CI 및 통합 대상 (실제 상태 원격 확인)
- 기준 Merge SHA: 9465969348eae9dc63ae82651023d92e0bc30430
- 범위: SOURCE_ONLY
- 계획: [P0.3](../plans/P0.3-ci-baseline/implement_plan.md)
- 다음 작업: PR #3 최종 head CI 및 diff 검토, 조건 충족 시 develop 통합. 통합 확인 후 P0.4 시작.
- 제약: 선별 CPU PASS_WITH_LIMITATIONS, 전체 CPU NOT_RUN, 운영 NOT_CERTIFIED, SA08-F05 OPEN/안전 FAIL.
- GOV-02 정정 통합 및 기존 PR #3 동기화. 이전 Task 완료 문서는 변경하지 않는다.

## 이전 정정 및 재개 기록 (현재 지시 아님)
# 현재 작업 재개 위치

- 통합 브랜치: develop
- 완료 Task: P0.2 / DONE, PR #2 MERGED 768efaa32344a63d76ee5231b99f5cb569407b6f
- 정정 Task: GOV-02 / 종료 상태 정합성 정정, 이 PR 통합 전에는 P0.3 실제 작업 금지
- 정정 브랜치: docs/gov-02-task-closure; PR 번호/통합 여부는 원격 확인
- 다음 Task: P0.3 / TODO, 기존 Draft PR #3, test/p0.3-ci-baseline; 정정 통합 후 비강제 merge로 동기화
- 다음 첫 미완료: [P0.3](../plans/P0.3-ci-baseline/implement_plan.md) SA-08 분석
- 범위: SOURCE_ONLY; 전체 CPU 및 운영 인증 NOT_RUN, 이력 PASS_WITH_LIMITATIONS
- 기준선 main 및 upstream/alzeo-baseline 보존
