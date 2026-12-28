# P3 — Runtime and orchestration

**GOV-04 원격 관측 기준:** 원격 #18 Draft P3.1 1/5, P3.2~3.5 TODO; 미통합/actual authority BLOCKED. [CURRENT](../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

Status: IN_PROGRESS (P3.1 1/5 source review 및 D-P31-01 보완, full authority BLOCKED; P3.2~3.5 TODO). Dependencies: P2 SOURCE_VERIFIED + TEST_DEFERRED, PR #17 MERGED/CI SUCCESS. Scope: SOURCE_ONLY unless separate approval.

## 구현 우선 수용 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 아래 원 시험 명세/합격 조건은 보존하며 개발 중에는 소스 구현/필수 최소 핵심 관련 검사·CI·검토 및 이관 기록으로 SOURCE_VERIFIED를 판정한다. 핵심 ownership/lease/authority/rollback 실패 경계의 좁은 검사 필수, 전체 복구·경합 P9.1/2 및 actual P9.3. 마지막 child의 전체 시험 실행 요구는 P9로 이관(시험 자산 구현 유지). DONE은 소스 수용 범위, 상세 시험 TEST_DEFERRED/NOT_RUN, 기존 FAIL·권리·승인 보존. P9에서 실제 결과를 확인하며 다음 Phase는 실제 소스 통합/CI 및 READY 이후.

## P0.8-7 C3 사전 실행 검토
[실행 가능성 검증](../P0.8-phase-closure/EXECUTION-VERIFICATION-P3.md) C3-01~03 및 [C1](../P0.8-phase-closure/EXECUTION-VERIFICATION-P1.md)/[C2](../P0.8-phase-closure/EXECUTION-VERIFICATION-P2.md) 공통 guard 적용. 독립 writer/SQLite 및 crash/reopen 원 case는 격리 temp DB·별도 connection/process·bounded barrier로 검증, 실제 backend/DB 사용 금지. 관련 기존 proxy 회귀는 localhost fake/ephemeral port/no egress/격리 환경 및 owned teardown 확인 후 선택 실행, 운영 서비스 사용 금지. 최소 필수 시험 및 P9 원 조건·권리 유지.

## Goal
Single runtime authority and request orchestration.

## Read first
contracts/RUNTIME.md, ORCHESTRATION.md; P2 resource gates.

## Implementation checklist
- [ ] P0.7-1 기능 추적 재검토 (F02/F03/F04/F06): [기능별 계약·시험·권리 근거](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [기술 선정·ADR](../../INTEGRATION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 해당 child 착수 전 현재 SHA 기준 대조한다. 재검토 배치(예약 ID, 활성화 아님): P3.1 journal/ownership(F03/F04/F06), P3.2 lifecycle(F02/F03/F04/F06), P3.3 admission/queue(F02/F04), P3.4 pin/TTL(F04), P3.5 복구·경합 수용(네 기능 전체). Phase 수용 시 결과와 미확인/차단을 기록한다. 기존 권리/승인 조건 유지; P0.8에서 상세 실행 계획 확정.
- [ ] [오케스트레이션 비교](../../research/comparisons/ORCHESTRATION-COMPARISON.md)를 단일 authority/lease/queue/rollback 계약에 연결한다.
- [ ] 소스 분석 체크포인트 (SA-02, SA-05): 각 Lifecycle/Journal child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 단일 관리자, 경합 및 복구.
- [ ] Define durable state/journal, leases and reconciliation.
- [ ] Implement start/stop/switch with preflight, drain and verified release.
- [ ] Implement admission, queue, pin, priority, TTL and cancellation.
- [ ] Test races, duplicate requests, crash, stale lease and rollback failure.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## 예약 child 상세 계획 (P0.8-5.3 DONE, 계획 5/5)
- [ ] [P3.1 Runtime Journal 및 소유권](P3.1-runtime-journal/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P3.1-runtime-journal/JOURNAL-AUTHORITY-CONTRACT.md). P2 소스 수용·통합/READY 선행.
- [ ] [P3.2 Lifecycle Manager 및 모델 전환](P3.2-lifecycle-manager/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md). P3.1 선행.
- [ ] [P3.3 Admission 및 Queue](P3.3-admission-queue/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P3.3-admission-queue/ADMISSION-QUEUE-CONTRACT.md). P3.2 선행.
- [ ] [P3.4 Pin·Priority·TTL](P3.4-pin-ttl/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P3.4-pin-ttl/PIN-PRIORITY-TTL-CONTRACT.md). P3.3 선행.
- [ ] [P3.5 복구·경합 수용](P3.5-runtime-acceptance/implement_plan.md) — 계획 작성, 실제 TODO; P3.4 선행.
실제 수용 체크박스. P3.1 atomic journal/intent/reservation CAS 및 fenced authority, RJ12; P3.2 P2/authority 최소 port로 독립 lifecycle 구현, P3.3 concrete 의존 없음. P4 request lease, P5 persistent artifact, P8 승인 migration. P9 상세 시험 이관 및 최소 필수 검증 유지. LM14 및 bounded rollback; AQ14, bounded queue/coalescing/dispatch; PT12, pin/priority/TTL; OA10 횡단 수용. [P3 계획 수용](P3-PLAN-ACCEPTANCE.md), [위험 50개](P3-RISK-TRACE.md), 5/5·62 그룹, -5.3 DONE(계획). 실제 P3 TODO, 다음 P0.8-5.4 P4.1; actual P4 READY는 P3.5 소스 수용/통합 이후.

## Deliverables
Runtime/orchestration modules, negative tests, ownership proof.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; manual/exclusive remains default.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 원본 계승 우선 실행 검토 (2026-12-18)
[자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 요구를 child 착수 및 전환 평가에 적용. 검토 범위: 기존 lifecycle/switch/systemd/owner/restore와 참고 admission/priority/pin/TTL/queue; 단일 authority의 최소 보강. 실제 고정 원본/참고 소스·caller/시험, 재사용/최소 변경·NEW 이유, 권리/안전/호환·회귀 기록. 현재 재검토 요구 등록이며 개별 child 평가/코드 변경/READY 아님. 기존 ID/의존/체크박스/수용 조건 불변.

### 5R-2B1 계획 재평가 (2026-12-18)
[P3 Runtime 권한·Lifecycle·Admission 계승 및 Child 검토](../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P3-RUNTIME.md): 5/5 child 계획 검토, 22/22 원 근거 blob 동일. P2 실제 READY 선행, 기존 실행 경계 및 single writer, 원 52+10 그룹/권리 유지. 실제 구현 TODO.

2026-12-27 [P2 실제 입력 기반 P3 계획 평가·보강](../P2-resources/P2.4-resource-acceptance/P3-READINESS-REVIEW.md): P3.1 7 source pins 중 5 CHANGED/2 SAME, 실제 P2 admission_ports/reservation/release 및 composed authority 미존재, D1~D5 HOLD. 예정 파일/추상 구조를 선행 구현 또는 신규 의무로 해석 금지. RL/RA actual 책임 유지; 해당 child 처음 실제 caller 및 R01~03 근거·최소 변경/권리/검증을 독립 판정하고 then READY, 기존 제품 운영 경로 보존. P2.4 실제 통합/develop CI 전 P3.1 착수 금지. 상세 구현 READY 아님.

2026-12-27 P3.1 IN_PROGRESS 0/5 / 첫 source review READY 조건 충족, 실제 구현 READY 아님. branch `feat/p3.1-runtime-journal`, PR #18 Draft, 착수 exact CI 52055101871 SUCCESS(36/36). 체크 1 actual caller·R01~03·F/SA/CD·HOLD·최소 port 및 변경/권리 근거 대조. [착수](P3.1-runtime-journal/START-CHECKPOINT.md).

2026-12-27 [P3.1 체크 1](P3.1-runtime-journal/CHECK-1-INPUT-REVIEW.md): SOURCE_REVIEWED_WITH_LIMITATIONS, 1/5. 입력 CI 52099867400 SUCCESS, 기존 local gate 결함만 독립 수정; durable authority 및 R-03/P2 HOLD 해소 전 전체 구현 금지.

2026-12-27 [P3.1 2-A](P3.1-runtime-journal/CHECK-2-A-LEGACY-JOURNAL.md): 체크 1 exact CI SUCCESS(36/36), 기존 journal 진단 reader 보완, 체크 2 미완료 1/5 유지. D-P31-03 audit 소비자 재현 예정.

2026-12-27 [P3.1 2-B](P3.1-runtime-journal/CHECK-2-B-AUDIT-CONSUMER.md): 2-A exact CI SUCCESS, 기존 installer audit reader 보완 및 pin 처분, 체크 2 미완료 1/5.

2026-12-27 [P3.1 2-C](P3.1-runtime-journal/CHECK-2-C-JOURNAL-TAIL.md): 기존 journal writer torn tail 오류 보완, 2-B exact clean P1 runner PASS, 체크 2 미체크 1/5.

2026-12-27 [P3.1 2-D](P3.1-runtime-journal/CHECK-2-D-REFERENCE-READINESS.md): 2-C exact CI SUCCESS, R03 private 보존 원문 5/5 확인, G7/복원/공개 upstream 차단 및 P2 HOLD 유지. 다음 2-E actual action/identity/P2 contract.

2026-12-28 [P3.1 체크 2-E D-P31-05](P3.1-runtime-journal/CHECK-2-E-ACTION-IDENTITY.md): 2-D exact CI 52114796433 SUCCESS 36/36; 기존 부팅 target 귀속/activation timestamp 재현 2 FAIL, 국소 수정 및 중간 InvocationID 회귀 정정 후 191+28+8 local PASS. 실제 P1/P2 caller 결합 부재, D1~D5 HOLD, durable authority BLOCKED, RJ05/11 진단 부분만. 다음 2-F marker/PID-start/preflight actual input. 제출 CI 대기, P3.1 1/5, PR #18 Draft.

2026-12-28 [P3.1 체크 2-F D-P31-06](P3.1-runtime-journal/CHECK-2-F-MARKER-IDENTITY.md): 2-E exact CI 52182556826 SUCCESS 36/36; 기존 marker filename/body PID 불일치 및 손상 started/type 오류 재현(6 FAIL+2 ERROR), Cockpit reader 국소 수정, 9+4+10 local PASS. 기존 shell 충돌 검사 유지, 실제 authority/ownership/P2 HOLD 및 G7 불변. 제출 CI 대기, 1/5, 다음 2-G preflight actual query/UNKNOWN.

## Phase 융합 수용 직접 연결 (GOV-04)
마지막 수용 P3.5에서 [필수 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
