# P4 — Gateway and protocols

Status: TODO. Dependencies: P3. Scope: SOURCE_ONLY unless separate approval.

## 구현 우선 수용 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 아래 원 시험 명세/합격 조건은 보존하며 개발 중에는 소스 구현/필수 최소 핵심 관련 검사·CI·검토 및 이관 기록으로 SOURCE_VERIFIED를 판정한다. 핵심 auth/route/stream cancel/lease fail-closed 좁은 검사 필수, 전체 프로토콜/회귀 P9.1/2 및 actual P9.3. 마지막 child의 전체 시험 실행 요구는 P9로 이관(시험 자산 구현 유지). DONE은 소스 수용 범위, 상세 시험 TEST_DEFERRED/NOT_RUN, 기존 FAIL·권리·승인 보존. P9에서 실제 결과를 확인하며 다음 Phase는 실제 소스 통합/CI 및 READY 이후.

## P0.8-7 C4 사전 실행 검토
[실행 가능성 검증](../P0.8-phase-closure/EXECUTION-VERIFICATION-P4.md) C4-01~04 및 C1~3 공통 guard 적용. 신규 gateway root/layout은 P4.1 실제 생성 PR에서만 변경. 격리 HTTP/byte-stream, no egress/fake credentials/ephemeral ports/owned teardown 및 필수 transport negative를 확인한다. 공식 API/client pin 및 capability 확인 전 미확인 기능은 거부; optional artifact/rights 미충족은 OFF/native-only, actual 미실행은 PASS 아님. 원 시험·권리·승인 유지.

## Goal
Stable gateway with explicit protocol capabilities.

## Read first
contracts/GATEWAY.md; servers/keepalive-proxy.py. [P3 계획 수용](../P3-orchestration/P3-PLAN-ACCEPTANCE.md)의 exact ready generation, immutable target, request lease/one-use dispatch/cancel/backend terminal evidence를 P4.1~5에서 소비. P4는 protocol/auth/payload/transport를 담당하며 lifecycle 직접 실행 금지. P0.8-5.4 계획 순서 다음, 실제 P4는 P3 소스 통합/READY 이후.

## Implementation checklist
- [ ] P0.7-1 기능 추적 재검토 (F05/F06): [기능별 계약·시험·권리 근거](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [기술 선정·ADR](../../INTEGRATION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 해당 child 착수 전 현재 SHA 기준 대조한다. 재검토 배치(예약 ID, 활성화 아님): P4.1 native gateway(F05/F06), P4.2 OpenAI/Anthropic(F05), P4.3 Ollama(F05), P4.4 선택적 LiteLLM(F05/F06), P4.5 protocol 수용(두 기능 전체). Phase 수용 시 결과와 미확인/차단을 기록한다. 기존 권리/승인 조건 유지; P0.8에서 상세 실행 계획 확정.
- [ ] [Gateway 비교](../../research/comparisons/GATEWAY-COMPARISON.md)를 인증/프로토콜/SSE/cancel/lease 시험에 연결한다.
- [ ] 소스 분석 체크포인트 (SA-06): 각 프로토콜 child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: Proxy, API 및 오류 경로.
- [ ] Preserve native keepalive and auth semantics.
- [ ] Define OpenAI, Anthropic and Ollama endpoint coverage.
- [ ] Bind request lease and cancel/release exactly once; test streams and errors.
- [ ] Evaluate optional LiteLLM without bypassing lifecycle authority.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
Protocol adapters, conformance tests and capability matrix.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; no full API compatibility claim.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

## 예약 child 상세 계획 (P0.8-5.4 부분 A/B/C/D/E)
- [ ] [P4.1 Native Gateway](P4.1-native-gateway/implement_plan.md) — 계획 작성, 실제 TODO; [공통 계약](P4.1-native-gateway/NATIVE-GATEWAY-CONTRACT.md). P3 actual integrated/READY 선행.
- [ ] [P4.2 OpenAI/Anthropic](P4.2-openai-anthropic/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P4.2-openai-anthropic/OPENAI-ANTHROPIC-CONTRACT.md). P4.1 선행.
- [ ] [P4.3 Ollama](P4.3-ollama-adapter/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P4.3-ollama-adapter/OLLAMA-ADAPTER-CONTRACT.md). P4.2 선행.
- [ ] [P4.4 선택적 LiteLLM](P4.4-litellm-integration/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P4.4-litellm-integration/LITELLM-INTEGRATION-CONTRACT.md). P4.3 선행, optional OFF/권리 미확인.
- [ ] [P4.5 protocol acceptance](P4.5-gateway-acceptance/implement_plan.md) — 계획 작성, 실제 TODO; P4.4 선행.
실제 수용 체크박스. P4.1 NG16, neutral adapter ports, auth-before-body/exact lease and terminal/cancel, legacy retained, actual migration P8; P4.2/3 protocol mapping, P4.4 optional rights gates. P4.2 PA18, exact capability/subset/SSE/structured mapping, P4.3 OL18, NDJSON/keep_alive/metadata/control separation. P4.4 LGW16, native-only/default OFF 및 optional 권리·identity·no bypass/rollback. P4.5 GA12. [전체 계획 수용](P4-PLAN-ACCEPTANCE.md) 및 [위험 10개 추적](P4-RISK-TRACE.md) 완료(계획 5/5, 80 그룹); -5.4 DONE(계획), 다음 -5.5 P5.1. 실제 P4 TODO.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 원본 계승 우선 실행 검토 (2026-12-18)
[자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 요구를 child 착수 및 전환 평가에 적용. 검토 범위: 기존 keepalive-proxy auth/SSE/route/client와 추가 protocol 차이; 중복 Gateway 및 제2 관리자 방지. 실제 고정 원본/참고 소스·caller/시험, 재사용/최소 변경·NEW 이유, 권리/안전/호환·회귀 기록. 현재 재검토 요구 등록이며 개별 child 평가/코드 변경/READY 아님. 기존 ID/의존/체크박스/수용 조건 불변.

5R-2B2 [상세 검토](../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P4-GATEWAY.md): 5/5 child 계획, 18/18 source/test SAME_BLOB. 기존 native proxy·auth/route/SSE/NDJSON/guard/abort 중심 최소 보강, P3 단일 admission/lease 및 P5 immutable read port. 원 80 그룹/의존/권리 유지, 실제 TODO/NOT_RUN.

## Phase 융합 수용 직접 연결 (GOV-04)
마지막 수용 P4.5에서 [필수 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
