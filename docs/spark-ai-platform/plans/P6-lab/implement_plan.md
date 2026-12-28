# P6 — Benchmark and AI Lab

Status: TODO. Dependencies: P5. Scope: SOURCE_ONLY unless separate approval.

## 구현 우선 수용 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 아래 원 시험 명세/합격 조건은 보존하며 개발 중에는 소스 구현/필수 최소 핵심 관련 검사·CI·검토 및 이관 기록으로 SOURCE_VERIFIED를 판정한다. benchmark/eval/proposal-only 도구 및 fixture 구현, 핵심 identity/evidence/redaction/rollback 검사 필수. 전체 harness P9.1/2, 실제 성능·안정성 P9.4. 마지막 child의 전체 시험 실행 요구는 P9로 이관(시험 자산 구현 유지). DONE은 소스 수용 범위, 상세 시험 TEST_DEFERRED/NOT_RUN, 기존 FAIL·권리·승인 보존. P9에서 실제 결과를 확인하며 다음 Phase는 실제 소스 통합/CI 및 READY 이후.

## P0.8-7 C6 사전 실행 검토
[실행 가능성 검증](../P0.8-phase-closure/EXECUTION-VERIFICATION-P6.md) C6-01~04/C1~5 공통 guard 적용. 신규 lab root는 실제 생성 PR에서만 layout 반영. 기존 bench/eval은 script entry와 내부 timeout/호출 수 및 격리·owned process-tree cleanup 확인 후 유한 외부 예산을 명시. 신규 suite 120s 유지. 실제 성능/quality/sandbox/provider는 synthetic proof와 분리, P6 proposal-only 및 별도 승인 유지. 원 시험·권리/승인 보존.

## Goal
Comparable benchmark and constrained AI development lab.

## Read first
Spark Studio audit, Alzeo benchmark docs. [P5 계획 수용 및 P6 인계](../P5-registry/P5-PLAN-ACCEPTANCE.md): pinned immutable recipe/model/engine/artifact/plan identity, evidence scope and read-only catalog, proposal-only Forge for Auto-Fix/Optimizer, P3 sole authorized execution and P2 resource evidence. No automatic activation or evidence promotion; same workload/quality/environment and explicit stale on changed digest. 실제 P6는 P5 SOURCE_VERIFIED/통합 CI/READY 이후. -5.6 P6.1~6.5 계획 5/5 수용, 다음 -5.7 P7.1.

## Implementation checklist
- [ ] P0.7-1 기능 추적 재검토 (F08/F09): [기능별 계약·시험·권리 근거](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [기술 선정·ADR](../../INTEGRATION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 해당 child 착수 전 현재 SHA 기준 대조한다. 재검토 배치(예약 ID, 활성화 아님): P6.1 benchmark(F08), P6.2 tool/agent eval(F08), P6.3 proposal-only Auto-Fix(F09), P6.4 optimizer(F08/F09), P6.5 Lab 수용(두 기능 전체). Phase 수용 시 결과와 미확인/차단을 기록한다. 기존 권리/승인 조건 유지; P0.8에서 상세 실행 계획 확정.
- [ ] [개발 도구 비교](../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md) 및 [벤치마크 비교](../../research/comparisons/BENCHMARK-COMPARISON.md)를 격리된 workload/품질/rollback 시험과 연결한다.
- [ ] 소스 분석 체크포인트 (SA-08): 각 Benchmark/Eval child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 측정 도구 및 격리.
- [ ] Define pinned workload, quality metrics, TTFT/TPS, memory and concurrency evidence.
- [ ] Implement tool eval and agent task fixtures.
- [ ] Implement proposal-only Auto-Fix and optimizer with approval and isolated execution.
- [ ] Test regression rejection, bounded retries, rollback and secret redaction.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
Benchmark harness, evaluation reports, development lab.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; live GPU and external Agent data transmission require approval.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

## 예약 child 상세 계획 (P0.8-5.6 부분 A~E)
- [ ] [P6.1 Benchmark](P6.1-benchmark/implement_plan.md) — 계획 작성, 실제 TODO; [측정 계약](P6.1-benchmark/BENCHMARK-MEASUREMENT-CONTRACT.md), P5 선행.
- [ ] [P6.2 Tool/Agent Eval](P6.2-tool-agent-eval/implement_plan.md) — 계획 작성, 실제 TODO; [평가 계약](P6.2-tool-agent-eval/TOOL-AGENT-EVAL-CONTRACT.md), P6.1 선행.
- [ ] [P6.3 Auto-Fix](P6.3-auto-fix/implement_plan.md) — 계획 작성, 실제 TODO; [제안 계약](P6.3-auto-fix/AUTO-FIX-PROPOSAL-CONTRACT.md), P6.2 선행.
- [ ] [P6.4 Optimizer](P6.4-optimizer/implement_plan.md) — 계획 작성, 실제 TODO; [최적화 계약](P6.4-optimizer/OPTIMIZER-CONTRACT.md), P6.3 선행.
- [ ] [P6.5 Lab acceptance](P6.5-lab-acceptance/implement_plan.md) — 계획 작성, 실제 TODO; P6.4 선행.
실제 수용 체크박스. BM22 pinned identity/workload, metric semantics/coverage and comparability, P3/P2 authority, rights/no live execution, P9 handoff. EV24 strict full JSON/call identity, mock broker and isolated workspace, trusted grader, all-case coverage and immutable evidence, no real agent/code execution. AF22 redacted typed evidence, deterministic rules and strict proposal, provider OFF, no direct effects, bounded attempts and independent regression/approval/rollback handoff. OP22 matched objective/workload/environment, uncertainty, independent quality/resource guardrails, typed bounded recommendation-only, no automatic launch/activate/rollback. LA14 횡단 수용. [P6 전체 계획 수용](P6-PLAN-ACCEPTANCE.md), [위험 추적](P6-RISK-TRACE.md). 5/5(104 그룹), -5.6 DONE(계획), 실제 P6 TODO, 다음 -5.7 P7.1.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 원본 계승 우선 실행 검토 (2026-12-18)
[자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 요구를 child 착수 및 전환 평가에 적용. 검토 범위: 기존 bench/eval 및 Studio Bench/Tool Eval/Agent Lab/Optimizer; workload 호환, proposal-only 및 최소 신규 구현. 실제 고정 원본/참고 소스·caller/시험, 재사용/최소 변경·NEW 이유, 권리/안전/호환·회귀 기록. 현재 재검토 요구 등록이며 개별 child 평가/코드 변경/READY 아님. 기존 ID/의존/체크박스/수용 조건 불변.

5R-2B3 [상세 검토](../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P6-LAB.md): 5/5 child, project 20/20+Studio 16/16 fixed 참조 일치. 기존 benchmark/eval 활용, exact receipts/품질·측정 scope, Auto-Fix/Optimizer proposal-only 및 P3/P5 승인 분리. 원 104 그룹/권리/의존 유지; 실제 TODO/NOT_RUN.

## Phase 융합 수용 직접 연결 (GOV-04)
마지막 수용 P6.5에서 [필수 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
