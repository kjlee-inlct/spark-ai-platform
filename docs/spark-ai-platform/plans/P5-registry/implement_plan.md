# P5 — Registry and Forge

Status: TODO. Dependencies: P4. Scope: SOURCE_ONLY unless separate approval.

## 구현 우선 수용 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 아래 원 시험 명세/합격 조건은 보존하며 개발 중에는 소스 구현/필수 최소 핵심 관련 검사·CI·검토 및 이관 기록으로 SOURCE_VERIFIED를 판정한다. 핵심 immutable identity/import/권리/atomicity 실패 경계 필수, 전체 Registry/Forge/rollback P9.1/2 및 승인된 actual P9.3. 마지막 child의 전체 시험 실행 요구는 P9로 이관(시험 자산 구현 유지). DONE은 소스 수용 범위, 상세 시험 TEST_DEFERRED/NOT_RUN, 기존 FAIL·권리·승인 보존. P9에서 실제 결과를 확인하며 다음 Phase는 실제 소스 통합/CI 및 READY 이후.

## P0.8-7 C5 사전 실행 검토
[실행 가능성 검증](../P0.8-phase-closure/EXECUTION-VERIFICATION-P5.md) C5-01~04/C1~4 공통 guard 적용. 신규 registry/integrations root는 실제 생성 PR에서만 layout 반영. legacy dashboard registry와 동명 import는 별도 process/명시 import identity 확인. isolated local SQLite writer/crash/reopen 및 owned temp file publication 검증, cross-store atomic 주장 금지. YAML 미승인 범위 BLOCKED 및 명시적 gate review, JSON-only를 full import PASS로 승격 금지. 원 시험·권리/승인 유지.

## Goal
Registry, secure imports and Recipe Forge.

## Read first
contracts/RECIPE.md; external source audit. [P4 계획 수용 및 P5 인계](../P4-gateway/P4-PLAN-ACCEPTANCE.md)의 P1 RecipeProvider read-only port, immutable recipe/revision/digest/capability/principal visibility; P5 durable reader/writer 분리, alias activation의 active lease identity 보존을 P5.1~4에서 구체화. /tags/show/model list read-only, /ps P3 projection, Gateway inference-side mutation 금지. 실제 P5는 P4 SOURCE_VERIFIED/통합 CI/READY 이후. -5.5 DONE(계획), [P5 전체 계획 수용](P5-PLAN-ACCEPTANCE.md), [위험 추적](P5-RISK-TRACE.md), 실제 TODO. 다음 -5.6 P6.1.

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

## 예약 child 상세 계획 (P0.8-5.5 부분 A~D)
- [ ] [P5.1 불변 Registry](P5.1-registry/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P5.1-registry/IMMUTABLE-REGISTRY-CONTRACT.md), P4 선행.
- [ ] [P5.2 안전한 SparkRun import](P5.2-sparkrun-import/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P5.2-sparkrun-import/SPARKRUN-IMPORT-CONTRACT.md), P5.1 선행.
- [ ] [P5.3 Forge/activation](P5.3-recipe-forge/implement_plan.md) — 계획 작성, 실제 TODO; [상세 계약](P5.3-recipe-forge/FORGE-ACTIVATION-CONTRACT.md), P5.2 선행.
- [ ] [P5.4 Registry acceptance](P5.4-registry-acceptance/implement_plan.md) — 계획 작성, 실제 TODO; P5.3 선행.
실제 수용 체크박스. P5.1 IR18, P1 canonical identity, durable immutable SQLite candidate, scoped reader/internal writer/CAS, separate P3 journal and conservative references, actual activation P5.3. P5.2 SI20, strict versioned subset, parser rights, no-effect dry-run and separately authorized immutable registration, no activation. P5.3 FA22, proposal-only Forge, scoped stage/P3 prepare/P2 reservation, immutable manifest and atomic catalog CAS, snapshot/rollback/reconcile, runtime separate. P5.4 RA14, 74-group manifest/18 risks/rights/P9, P6 proposal-only/evidence handoff. 4/4(74 그룹), -5.5 DONE(계획), 실제 모든 체크박스 유지. 다음 -5.6 P6.1.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 원본 계승 우선 실행 검토 (2026-12-18)
[자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 요구를 child 착수 및 전환 평가에 적용. 검토 범위: 기존 Lane/recipes/pin/model 파일 관리와 Studio Forge/Registry/Recipe/import; 권위 데이터/ID 보존, 중복 registry 회피. 실제 고정 원본/참고 소스·caller/시험, 재사용/최소 변경·NEW 이유, 권리/안전/호환·회귀 기록. 현재 재검토 요구 등록이며 개별 child 평가/코드 변경/READY 아님. 기존 ID/의존/체크박스/수용 조건 불변.

5R-2B2 [상세 검토](../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P5-REGISTRY.md): 4/4 child 계획, 프로젝트 6/6·외부 12/12 참조 일치. 기존 lane/recipe/cache reader 및 P1 canonical provider 재사용, 불변 revision/alias CAS·typed proposal만 최소 보강. P3 실제 READY/권한 분리. 원 74 그룹/의존/권리 유지, 실제 TODO/NOT_RUN.

## Phase 융합 수용 직접 연결 (GOV-04)
마지막 수용 P5.4에서 [필수 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
