# P1 — Recipe and engine adapters

**GOV-04 원격 관측 기준:** PR #13 MERGED (4/4 소스 범위, 융합 CHANGE_REQUIRED). [CURRENT](../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

Status: DONE (4/4 child SOURCE_VERIFIED + TEST_DEFERRED; PR #13 최종 통합 gate 별도). Dependencies: P0.8 MERGED, READY. Scope: SOURCE_ONLY unless separate approval. [착수 근거](P1.1-recipe-schema/START-READINESS.md).

최신 사용자 지시 후속 [P1 누적 패치 재점검](../../audits/P1-PATCH-REASSESSMENT.md): 4/4 점검, 31개 신규 Python 원본 제품 caller 미연결·원본 기존 실행 소스 변경 없음, 404/404 관련 시험 PASS. 합성 계약 제품화 DEFER, 원본 기능 우선; 기존 종료 이력 보존. 다음 P2.1 실제 경계 재점검.

2026-12-20 후속 [P1~P2.2 실제 구현 계승 재평가](../../audits/P1-P2.2-SOURCE-REUSE-REASSESSMENT.md): P1 종료/CI/이전 수용 유지, 실제 source/caller 연결 부족·중복 후보 및 SR-01~03/06 보완 책임 기록. 필요 정정은 Git 정책에 따라 범위를 좁혀 수행. [참고 코드 ADAPT 규약](../../workflow/REFERENCE-REUSE-STANDARD.md) 및 [P1 후보 상세](../../audits/P1-P2.2-SOURCE-REUSE-P1.md) 보강; 기존 DONE 유지.

## 구현 우선 수용 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 아래 원 시험 명세/합격 조건은 보존하며 개발 중에는 소스 구현/필수 최소 핵심 관련 검사·CI·검토 및 이관 기록으로 SOURCE_VERIFIED를 판정한다. RC/EA/LG 핵심 검사, 29그룹 상세 P9.1/2. P1.4 harness/manifest 및 최소 검증·이관, P2 READY 평가 유지. 마지막 child의 전체 시험 실행 요구는 P9로 이관(시험 자산 구현 유지). DONE은 소스 수용 범위, 상세 시험 TEST_DEFERRED/NOT_RUN, 기존 FAIL·권리·승인 보존. P9에서 실제 결과를 확인하며 다음 Phase는 실제 소스 통합/CI 및 READY 이후.

## P0.8-7 C1 사전 실행 검토
[실행 가능성 검증](../P0.8-phase-closure/EXECUTION-VERIFICATION-P1.md)의 C1-01~03을 각 child 실행 전에 적용한다. 최소 관련 case/variant 수집 및 nonzero count, 필수 skip/timeout 확인, exit 0 단독 수용 금지. 제품 부작용 spy와 검토된 격리 테스트 subprocess 구분, 실제 base/inventory Git 객체와 임시 report 경로 확인. 원 시험/합격 조건 및 권리·승인 범위 유지.

## Goal
Introduce versioned recipe schema and engine adapter without breaking lanes.

## Read first
contracts/RECIPE.md, ENGINE.md; P0 lane map.

## Implementation checklist
- [x] P0.7-1 기능 추적 재검토 (F01/F03/F07): [기능별 계약·시험·권리 근거](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [기술 선정·ADR](../../INTEGRATION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 해당 child 착수 전 현재 SHA 기준 대조한다. 재검토 배치(예약 ID, 활성화 아님): P1.1 schema·digest(F01/F07), P1.2 두 엔진 Fixture(F01/F03/F07), P1.3 기존 Lane 호환·제어권(F01/F03), P1.4 Core 수용(세 기능 전체). Phase 수용 시 결과와 미확인/차단을 기록한다. 기존 권리/승인 조건 유지; P0.8에서 상세 실행 계획 확정. [소스 수용 근거](../../audits/P1-CLOSURE.md).
- [x] [엔진 비교](../../research/comparisons/ENGINE-COMPARISON.md) 및 [Recipe 비교](../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md)의 최신 검증 근거를 계약/fixture에 연결한다. [소스 수용 근거](../../audits/P1-CLOSURE.md).
- [x] 소스 분석 체크포인트 (SA-03, SA-07): 각 Recipe/Adapter child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 엔진과 설정 경계. [소스 수용 근거](../../audits/P1-CLOSURE.md).
- [x] Define canonical recipe digest, validation and schema fixtures. [소스 수용 근거](../../audits/P1-CLOSURE.md).
- [x] Implement adapter interface and two distinct engine fixtures. [소스 수용 근거](../../audits/P1-CLOSURE.md).
- [x] Wrap existing lane behavior without second runtime controller. [소스 수용 근거](../../audits/P1-CLOSURE.md).
- [x] Test invalid inputs, unsupported capabilities and inherited regression. [소스 수용 근거](../../audits/P1-CLOSURE.md).

- [x] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다. [소스 수용 근거](../../audits/P1-CLOSURE.md).

## 예약 child 상세 계획 (P0.8-5.1 DONE, 계획 범위)
- [x] [P1.1 Recipe schema/digest](P1.1-recipe-schema/implement_plan.md) — DONE 6/6 산출물 SOURCE_VERIFIED + TEST_DEFERRED, PR #10 MERGED, develop push CI 50158413670 SUCCESS. [최종 평가](P1.1-recipe-schema/FINAL-EVALUATION.md).
- [x] [P1.2 Engine contract/fixtures](P1.2-engine-contract/implement_plan.md) — DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #11 MERGED, develop CI 50411576964 SUCCESS. [최종 평가](P1.2-engine-contract/FINAL-EVALUATION.md).
- [x] [P1.3 Lane compatibility](P1.3-lane-adapters/implement_plan.md) — DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED; [최종 평가](P1.3-lane-adapters/FINAL-EVALUATION.md). PR #12 MERGED, push CI 50451962177 SUCCESS.
- [x] [P1.4 Core acceptance](P1.4-core-acceptance/implement_plan.md) — DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED; [종료 평가](../../audits/P1-CLOSURE.md), [P2 재평가](../P2-resources/P1-TO-P2-READINESS.md). PR #13 최종 통합 gate 별도.
실제 child 수용 체크박스이며 계획 완료로 체크하지 않는다. [P1 계획 수용·추적](P1-PLAN-ACCEPTANCE.md) 4/4 child, 29 그룹/10 연산/9 모듈 계획 대조. 다음 -5.2, 후속 -6/-7/-8 재검토 유지. P1 umbrella DONE은 4 child 실제 수용·통합 및 종료 근거 이후, P2 평가 및 READY는 P1.4 책임.

## Deliverables
Core contracts, adapters, CPU tests and compatibility docs.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## P0.7-2 분석 입력 (계획, NOT_RUN)
[SA-03](../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md), [SA-07](../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md), [SA-11](../../audits/source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md)의 P0.7-2 기록을 상속한다. P1.1 strict schema/immutable identity/digest, P1.2 typed plan과 health/generation/UNKNOWN 분리, P1.3 22 Lane/29 target/CA01~08 호환 선언 및 legacy native/alias/boot/pending 의미, P1.4 negative/회귀/증거 범위 확인. 실제 resource/admission/activation/execution/protocol은 해당 후속 Phase에 유지한다. 두 distinct engine fixture 기술 명세 P0.7-4, 기술 단위·모듈 경계 P0.7-5, child별 상세 실행 계획 확정 P0.8-5.1. P0.7 결과 재사용, P0.8 통합 전 구현 금지.

## P0.7-3 선행조건 입력 (계획, NOT_RUN)
[P1 게이트·위험·선행조건](../P0.7-p1-scope/P1-GATES-AND-RISKS.md)의 직접 위험 4개(SA01-F16/F25, SA04-F10/F14), 직접 권리 후보 9개, 공통 간접 경계 및 해당 검증을 P1.1~P1.4 계획에 반영한다. 원래 위험/권리 상태 유지, 독립 합성 fixture 우선, 실제 외부 artifact 채택 전 적용 G1~G8 필요. P0.8 수용·통합 전 실제 P1 착수 금지. P0.7-4에서 기술 시험 명세, P0.8-5.1에서 상세 실행 계획 확정.

## P0.7-4 기술 수용 명세 (계획, NOT_RUN)
[P1 Fixture 및 수용시험](../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md): vLLM(CA02, FX-VLLM-01) 및 llama.cpp(CA03, FX-LLAMACPP-01) 독립 합성 fixture, Recipe 11/Adapter 12/Lane 회귀 6 그룹(총 29), ENGINE 10개 연산 및 직접 위험 4개 연결. 실제 엔진/모델 지원 인증이 아님. P1.1 RC, P1.2 EA, P1.3 LG 및 관련 RC/EA, P1.4 전체 관련 회귀를 수용 계획에 반영. P0.7-5 기술 경계, P0.8-5.1 child 상세 및 명령/대상 파일 확정. 실제 테스트/권리/운영 상태는 기존 조건 유지.

## P0.7-5 기술 구현 경계 (계획, NOT_RUN)
[P1 모듈 경계](../P0.7-p1-scope/P1-MODULE-BOUNDARIES.md): P1.1~1.4 순차 기술 의존, 논리 모듈 9개, ENGINE 10개 연산 입출력, P2~P8 소비·책임, 29개 시험 그룹 및 제외 범위. P0.8-5.1에서 이를 child별 독립 실행 계획(실제 파일/모듈, 정확한 자료형/API/시험 명령·실패 경계)으로 강화하고 P0.8-4/6/7 전체 계약·의존성 점검 중 후속 Phase 요구의 실제 차이를 P1 계획에 반영한다. P0.7 수용 조건 및 기존 예약 ID 유지. P1 실제 구현/브랜치 생성은 P0.8 통합 후.

## P0.7-6 설계 결정 및 인계 (계획, NOT_RUN)
[P1 설계 인계](../P0.7-p1-scope/P1-DESIGN-HANDOFF.md): 기존 ADR 4개 및 P0.7 기술 결정, 미확정 구현 상세, 후속 검토/승인 구분. P0.8-5.1에서 child별 계획을 확정하고 -4/-5.2~5.8/-6/-7/-8에서 공통 계약 및 후속 요구의 차이를 반영한다. 기존 수용·권리·시험·운영 조건 유지; P1 착수는 P0.8 통합 검증 이후.

## P0.7 종료 입력 (계획, NOT_RUN)
[기술 설계 수용 보고서](../../audits/P0.7-CLOSURE.md)를 P0.8-5.1 및 P1 child 계획의 입력으로 재사용한다. P0.7 DONE은 기술 문서 범위이며 P1 착수/실제 기능 수용 아님. P0.8 통합 전 구현 금지.

## Evidence / blockers
Draft only; P0.7 defines the minimal P1 technical slice; [P0.8-5.1](../P0.8-phase-closure/implement_plan.md) reuses it for the detailed P1 child execution plans, with cross-phase validation and P0.8 integration before P1 starts. Recheck current evidence before each child Task.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 원본 계승 우선 실행 검토 (2026-12-18)
[자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 요구를 child 착수 및 전환 평가에 적용. 검토 범위: 기존 lane_registry/recipes/engine helpers/systemd와 CA01~08 및 신규 계약/등록의 중복·연결; P1.1 통합 이력 보존, P1.2 5R 선행. 실제 고정 원본/참고 소스·caller/시험, 재사용/최소 변경·NEW 이유, 권리/안전/호환·회귀 기록. 현재 재검토 요구 등록이며 개별 child 평가/코드 변경/READY 아님. 기존 ID/의존/체크박스/수용 조건 불변.

5R-2A 실제 P1 계약/계승 연결 검토: [gap/최소 보강](P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [P1.3/1.4 수용](P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md). 기존 P1.1 DONE 및 원 RC, EA, LG 29그룹/22·29·8 하한 보존. 실제 구현 CHANGE_REQUIRED; P1.2 5R-2B/3 및 순차 통합 선행.


2026-12-19 **최신:** 체크 2 부분 A: test-only CaseKey/CaseSpec/CaseOutcome/RunContext/AcceptanceRun, manifest decoder 및 fail-closed collector/evaluator 구현. 독립 합성 manifest seed 2 cases(HARNESS self-test; 원 29 그룹 아님), 관련 부정 unittest 10개 로컬 Windows Python 3.13.15 PASS(exit 0). exact PR CI 및 실제 runner 수집/CLI/timeout/실제 assertions 계측은 미완료; 공식 1/6 유지. P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../evidence/P1.4/2026-12-19-LEDGER-FOUNDATION.md).


2026-12-19 **최신:** 체크 2 부분 B 구현 제출: 고정 등록 worker 독립 실행·실측 Assertion/identity/시간·timeout/exit/spy·exclusive JSON report, 로컬 21/21 unittest 및 격리 fixture Git checkout CLI 2/2 PASS. exact PR CI 확인 전 1/6 유지; P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](../../evidence/P1.4/2026-12-19-ACCEPTANCE-RUNNER.md).


2026-12-19 **최신:** 체크 2 DONE(독립 manifest/ledger/runner 및 부정 검증), P1.4 2/6. 실제 CI 50458484123 SUCCESS: 21 methods PASS, 별도 CLI 2/2 case·4 assertions·12 spy·0 attempts, Python 3.12.3. 체크 3 두/제3 합성 family E2E 및 LG-06 scope/legacy 한정 READY(마감 exact CI 이후). P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](../../evidence/P1.4/2026-12-19-ACCEPTANCE-RUNNER.md).


2026-12-19 **최신:** 체크 3 구현 제출: 기존 3 synthetic family의 10연산 E2E/실제 plan-bound evidence, LG-06 identity·scope·history 및 5 legacy read-only chain 검증 4 methods 추가. exact PR CI 확인 전 공식 2/6 유지. P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../evidence/P1.4/2026-12-19-CORE-E2E.md).


2026-12-19 **최신:** 체크 3 DONE(3 family synthetic E2E/10연산, LG-06 scope·identity/history, 5 legacy read-only chain), P1.4 3/6. CI 50473270518 SUCCESS: 25 integration methods(신규 4), 기존 234+34 및 별도 HARNESS CLI 2/2 PASS. 체크 4 전체 29그룹 manifest/원장 이관·최소 필수 검증 한정 READY(마감 exact CI 이후), P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../evidence/P1.4/2026-12-19-CORE-E2E.md).

2026-12-19 **최신:** 체크 4 구현 제출: 29 원 그룹/242 의미 Variant(기존 221 + LG-06 21, P9.1 197/P9.2 45), 기존 원장 12 blob 고정, 신규 정적 대조 및 부정 시험 6 methods. exact PR CI 확인 전 공식 3/6 유지; P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md).

2026-12-19 **최신:** 체크 4 DONE(정적 29그룹/242 의미 Variant 이관, 197 P9.1/45 P9.2, 10연산/3 합성 family/9모듈/legacy 22/29/8/9), P1.4 4/6. [CI 50474776421](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50474776421) SUCCESS, 31 integration methods(신규 6), 기존 234+34 및 독립 HARNESS CLI 2/2 PASS. 체크 5 실패·SA·권리·P1 종료 보고서 검토 한정 READY(마감 exact CI 이후), P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md).

2026-12-19 체크 5 DONE(Phase 1 소스 종료 평가, SA-03/07/11, 원본/실패·위험·권리·29/242 이관 대조), P1.4 5/6. 입력 CI 50474900028 SUCCESS(31 integration methods 및 기존 필수 검사); 평가 문서 exact CI 후 체크 6 P2 계획 평가/최종 통합. P9 NOT_RUN, 운영 NOT_CERTIFIED. [종료 평가](../../audits/P1-CLOSURE.md).

## 세 프로젝트 융합 수용 (2026-12-28, GOV-03)
[필수 Phase 종료 융합 수용 기준](../../workflow/PHASE-FUSION-ACCEPTANCE.md) 적용. 최초 비교 9축의 강점 외곽선 확장을 목표로 당초 Phase 요구 대비 실제 원본/참조 코드 활용·제품 연결·보존/증분·검증 및 미달을 별도 판정한다. 정성 비교 점수·계획·기존 소스 수용을 실제 융합 PASS로 간주하지 않는다. P1/P2 기존 종료·시험 이력 유지.
