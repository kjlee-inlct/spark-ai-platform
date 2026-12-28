# P7 — Cockpit and CLI

Status: TODO. Dependencies: P6. Scope: SOURCE_ONLY unless separate approval.

## 구현 우선 수용 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 아래 원 시험 명세/합격 조건은 보존하며 개발 중에는 소스 구현/필수 최소 핵심 관련 검사·CI·검토 및 이관 기록으로 SOURCE_VERIFIED를 판정한다. 핵심 API/role/CSRF/권한 및 state error 검사 필수, 전체 UI/CLI/호환/보안 P9.1/2. 마지막 child의 전체 시험 실행 요구는 P9로 이관(시험 자산 구현 유지). DONE은 소스 수용 범위, 상세 시험 TEST_DEFERRED/NOT_RUN, 기존 FAIL·권리·승인 보존. P9에서 실제 결과를 확인하며 다음 Phase는 실제 소스 통합/CI 및 READY 이후.

## P0.8-7 C7 사전 실행 검토
[실행 가능성 검증](../P0.8-phase-closure/EXECUTION-VERIFICATION-P7.md) C7-01~04/C1~6 공통 guard 적용. control/cli root는 실제 생성 PR에서만 layout 반영, 기존 Handler/relay 통합 및 typed intent/no alternate authority 확인. Legacy 직접 script selector 및 finite 외부 시간 예산, no egress/owned process cleanup, Node fake DOM vs actual browser 증거 분리. 필수 auth/role/CSRF/authority/negative 및 원 시험·권리·승인 유지.

## Goal
Unified Cockpit and CLI with safe control API.

## Read first
Existing dashboard, approved runtime/gateway contracts. [P6 계획 수용 및 P7 인계](../P6-lab/P6-PLAN-ACCEPTANCE.md): scoped redacted immutable report/receipt/status/error/attempt and proposal recommendation, no raw logs or direct engine/tool/Registry writer, explicit role/CSRF and separate P5/P3 authorized intents, no auto resume/activate/rollback, SA09-F08 shared. 실제 P7는 P6 SOURCE_VERIFIED/통합 CI/READY 이후. -5.7 DONE(계획), [P7 계획 수용](P7-PLAN-ACCEPTANCE.md), [위험](P7-RISK-TRACE.md), 다음 -5.8 P8.1.

## Implementation checklist
- [ ] P0.7-1 기능 추적 재검토 (F10): [기능별 계약·시험·권리 근거](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [기술 선정·ADR](../../INTEGRATION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 해당 child 착수 전 현재 SHA 기준 대조한다. 재검토 배치(예약 ID, 활성화 아님): P7.1 control API, P7.2 cockpit, P7.3 CLI/profile, P7.4 UI 수용(모두 F10). Phase 수용 시 결과와 미확인/차단을 기록한다. 기존 권리/승인 조건 유지; P0.8에서 상세 실행 계획 확정.
- [ ] [개발 도구 비교](../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md) 및 [보안 비교](../../research/comparisons/SECURITY-COMPARISON.md)를 역할/인증/CLI/UI 계약에 연결한다.
- [ ] 소스 분석 체크포인트 (SA-09, SA-06): 각 Cockpit/CLI child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: API, 권한 및 사용자 흐름.
- [ ] Preserve authentication and add role/CSRF checks.
- [ ] Expose model/recipe/runtime/gateway/bench/maintenance views through control API.
- [ ] Add CLI and beginner/advanced profiles.
- [ ] Test authorization, state consistency, browser UX and failure messages.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
Cockpit, CLI, UI and management API tests.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; no direct GPU control from UI.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

## 예약 child 상세 계획 (P0.8-5.7 부분 A~D)
- [ ] [P7.1 Control API](P7.1-control-api/implement_plan.md) — 계획 작성, 실제 TODO; [권한 계약](P7.1-control-api/CONTROL-API-CONTRACT.md), P6 선행.
- [ ] [P7.2 Cockpit](P7.2-cockpit/implement_plan.md) — 계획 작성, 실제 TODO; [화면 계약](P7.2-cockpit/COCKPIT-VIEW-CONTRACT.md), P7.1 선행.
- [ ] [P7.3 CLI/Profile](P7.3-cli-profiles/implement_plan.md) — 계획 작성, 실제 TODO; [계약](P7.3-cli-profiles/CLI-PROFILE-CONTRACT.md), P7.2 선행.
- [ ] [P7.4 UI acceptance](P7.4-ui-acceptance/implement_plan.md) — 계획 작성, 실제 TODO; P7.3 선행.
실제 수용 체크박스. CT24 management principal/role/scope, session-specific CSRF/revoke/trusted ingress, coherent typed views/receipts and bounded events, no direct execution or authority bypass. UI26 typed scoped views, server-owned journey, no replay/auto resume, legacy relay/UX/a11y and rights. CL26 shared typed CLI and profile/role/mode separation, config provenance and partial receipts. CA14 cross-client authority/legacy/partial/recovery/manifest. 4/4(90 그룹), 20 위험, -5.7 DONE(계획), actual P7 TODO. P8 actual SOURCE_VERIFIED predecessor P7 and integration/READY; next -5.8 P8.1.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 원본 계승 우선 실행 검토 (2026-12-18)
[자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 요구를 child 착수 및 전환 평가에 적용. 검토 범위: 기존 Cockpit/CLI/Handler/auth 및 Studio UI; 기존 UX/API/단일 제어권·관련 회귀. 실제 고정 원본/참고 소스·caller/시험, 재사용/최소 변경·NEW 이유, 권리/안전/호환·회귀 기록. 현재 재검토 요구 등록이며 개별 child 평가/코드 변경/READY 아님. 기존 ID/의존/체크박스/수용 조건 불변.

5R-2B3 [상세 검토](../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P7-COCKPIT.md): 4/4 child, project 19/19 참조 일치. 기존 Cockpit/auth/relay/CLI/UX 재사용, typed same control API/권한·P3 authoritative journey, P6 read-only receipts와 P8 manifest. 원 90 그룹/권리/의존 유지; 실제 TODO/NOT_RUN.

## Phase 융합 수용 직접 연결 (GOV-04)
마지막 수용 P7.4에서 [필수 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
