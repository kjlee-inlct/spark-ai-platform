# P1.4 — Core Acceptance 및 Phase 전환

**GOV-04 원격 관측 기준:** PR #13 MERGED (6/6 소스 범위). [CURRENT](../../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

상태 DONE 6/6 / 체크 1~6 SOURCE_VERIFIED + TEST_DEFERRED (PR #13 최종 통합 gate 별도), 운영 수용 NOT_RUN. [착수 근거](START-READINESS.md). Parent P1; P1.3 수용·통합 및 P0.8 종료/READY 선행. SOURCE_ONLY. 입력 32b30a0daff9f1a521240a16e2666ab4ea91eed2, PR #9 Draft, platform-ci 49660125768 SUCCESS. 예약 branch test/p1.4-core-acceptance, PR 제목 [P1.4] test: Core 수용 시험, base develop, 선행 P1.1~1.3 PR/SHA/CI 착수 시 확인. 실제 branch 생성, PR #13 Draft; 선행 P1.3 MERGED·통합 CI SUCCESS.

2026-12-16 [구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용: 필수 최소 검사 후보 — harness empty/missing/duplicate/failed/skip 및 LG-06 identity mismatch의 핵심 검사, 양 family 최소 계약 smoke 및 no-side-effect, 29 그룹 ID/variant manifest 정적 완전성. 전체 원 명세/명령/합격 조건은 P9.1/2로 이관하며 기존 필수 CI 및 실제 변경 관련 안전 시험 유지. 아래 전체 variant PASS는 P9 판정 기준. 실제 child SOURCE_VERIFIED + 명시 TEST_DEFERRED register, 원 FAIL/권리/승인 보존. P9 상세 계획 -5.9; 실제 실행 NOT_RUN.

## 1. 목적 및 입력
[P1 상위](../implement_plan.md), [P1.1](../P1.1-recipe-schema/implement_plan.md), [P1.2](../P1.2-engine-contract/implement_plan.md), [P1.3](../P1.3-lane-adapters/implement_plan.md), [Legacy interface](../P1.3-lane-adapters/LEGACY-INTERFACES.md), [계획 수용·추적](../P1-PLAN-ACCEPTANCE.md). [P0.7 수용 명세](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md), [9 모듈](../../P0.7-p1-scope/P1-MODULE-BOUNDARIES.md), [위험·권리](../../P0.7-p1-scope/P1-GATES-AND-RISKS.md), [설계 인계](../../P0.7-p1-scope/P1-DESIGN-HANDOFF.md), [P0.7 종료](../../../audits/P0.7-CLOSURE.md), [공통 경계](../../P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md). [RECIPE](../../../contracts/RECIPE.md), [ENGINE](../../../contracts/ENGINE.md), [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [ADR-0001](../../../adr/ADR-0001-ALZEO-BASE.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [F01/F03/F07](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [C-03](../../../research/comparisons/ENGINE-COMPARISON.md), [C-07](../../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md), [SA-03/07/11](../../../audits/source-analysis/README.md), [보존 상태](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [갱신 경계](../../P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md).
목표: 선행 3 child 산출물의 실제 통합 기준 검증, RC11/EA12/LG6 전체 29 그룹의 모든 필수 variant, 두 독립 합성 fixture, 10연산/9모듈/legacy 22/29/8/9, scope-bound evidence/실패 보존 수용, P2 계획 재평가. 비목표: 신규 제품 기능, 실제 engine/GPU/다운로드/probe/서비스·권한 변경, 실제 권리 해제/V3~V8/운영 인증, 전체 CPU 일반 PR 필수화 및 후속 조기 착수.
원본 확인: tools/platform_ci.py blob a74bd42c07d7979cc1b7d9d1ffc0a096ee514002 (validate/paths/syntax/8열 Task), tests/test_layout.py bfa3409f34da9f6624ca4d23babb0ca2863c7728 (ROOT_DIRS/ROLE), .github/workflows/platform-ci.yml 78383a21827adfbb80f7ff2d8d1f5092f2c0a36e (policy 및 선택적 jobs). P1.1~1.3 source anchors 재사용, 착수 직전 실제 변경 및 기존 시험 경로/동작 확인. 신규 실제 파일 미생성.

## 2. 예정 test-only harness 및 인터페이스
Python 3.12 stdlib/unittest, isolated CPU. production은 test harness/fixtures를 import하지 않으며 core.contracts/verification은 concrete engine/legacy runtime을 import하지 않는다. composition에서 strict Recipe parse→canonical identity/manifest→explicit engine validator→pure plan/estimate→scripted observation/health/generation/metrics→receipt, legacy provider resolve→동일 strict validation. actual start/stop/lease/READY/activation 없음.
- CaseKey(group_id, variant_id, fixture_id), CaseSpec(key, requirement_ids, risk_ids, module_id, expected_status, expected_assertions), CaseOutcome(key, status, assertion_count, duration_ns, identity, error_code). 기존 각 child 상세 명세의 모든 필수 variant에서 고유 key 정의. 독립 expected manifest와 실제 발견·실행 목록 대조, 빈 suite/누락/중복/0 assertion 실패. 실제 case count는 구현 시 기록, 29 그룹을 test count로 오인 금지.
- AcceptanceRun(input_sha, tested_tree, base_sha, python_version, platform, commands, exit_codes, test_version, environment_id, cases, spies, scope, time_utc), run_id, schema_version=1. per-case PASS/FAIL/SKIPPED/NOT_RUN/BLOCKED, count/coverage/elapsed 및 이유. 기대 오류를 정확히 검증한 시험만 PASS. 과거 기록 불변, 재시도 별도 run.
- collect_outcomes(manifest, outcomes, run_context) -> AcceptanceRun, evaluate_acceptance(run, required_cases, expected_identity) -> PASS/FAIL/BLOCKED. 누락/중복/예상외 case, 0 tests, 비정상 exit, timeout, spy call 실패는 fail closed. 시험 대상 코드가 expected hash/argv/manifest 생성 금지.
- P1.1 EvidenceIdentity/Receipt 및 P1.2 ExpectedIdentity/LaunchPlan 연계: plan-dependent scope의 plan_digest 필수, generation-dependent scope는 workload/owner/generation도 필수; recipe-only scope는 해당 없음(reason 명시), 누락을 wildcard로 허용하지 않음. recipe/engine/model/environment/hardware/test identity와 binding. receipt는 recipe body/digest 외부. 합성 scope와 actual 분리, V0~V8 계약 유지, upstream-reported/FAIL/NOT_RUN/SKIP을 수정하거나 V3~V8로 승격 금지.
- Side-effect spies: production의 실제 subprocess/docker/systemd/network/download/secret/host write/fetch/install/prepare/cleanup/restore 호출 0. test runner의 격리 실행 및 tempfile 생성만 허용. import graph 정적 검사/isolated import smoke, actual package 설치 없음. raw secret/env/prompt/private path 기록 금지.

## 3. 예정 파일 및 구현 순서
repo-relative 예정 경로. P1.4 신규 production package 없음.
| 구분 | 파일 / 책임 |
|---|---|
| 신규 | tests / integration / test_p1_core_acceptance.py — 두 fixture end-to-end, 29 그룹 추적 |
| 신규 | tests / integration / test_p1_evidence_acceptance.py — LG-06, mismatch 및 harness 부정 |
| 신규 | tests / fixtures / p1 / acceptance_manifest.json — 독립 group/variant/fixture/requirement map |
| 신규 | tests / p1_acceptance.py — test-only runner/coverage/receipt 및 exit |
| 선행 산출물 | tests / unit / test_recipe_schema.py, test_recipe_identity.py, test_recipe_evidence.py; test_engine_contract.py, test_engine_vllm.py, test_engine_llama_cpp.py; test_legacy_catalog.py, test_legacy_profiles.py, test_legacy_observation.py |
| 선행 산출물 | tests / contract / test_engine_fixture_contract.py, test_legacy_provider_contract.py, test_legacy_compatibility.py; tests / fixtures / p1 / recipe, engines, legacy |
| 기존 검증 | tests / test_layout.py, test_platform_ci.py, test_source_inventory.py, test_lane_registry.py, test_boxmem.py, test_patch_yarn.py, test_patch_kv.py; tools / platform_ci.py, source_inventory.py |
| 신규 문서 예정 | docs / spark-ai-platform / audits / P1-CLOSURE.md — 실제 수용/제한/P2 평가 |
| 문서 | SA-03/07/11 상세·인덱스, task/child/parent/상태/CURRENT/log/라우팅/인계 |
- [x] 선행 P1.1~1.3 실제 수용/통합/CI, 기준 SHA 및 변경된 API, SA/F/위험/권리 확인. [실제 근거](CHECK-1-INPUT-REVIEW.md).
- [x] 독립 manifest/ledger/runner 및 누락/빈 suite/중복/불일치/실패 집계 부정 시험 작성. [실제 검증](../../../evidence/P1.4/2026-12-19-ACCEPTANCE-RUNNER.md).
- [x] 두 fixture E2E, read-only legacy provider, LG-06 scope/evidence mismatch, 과거 FAIL/NOT_RUN/SKIP 보존, real side effects 0. [실제 검증](../../../evidence/P1.4/2026-12-19-CORE-E2E.md).
- [x] RC11/EA12/LG6 모든 variant manifest, 10연산 × 2 fixture, 9모듈, 22/29/8/9 정적 대조, 핵심 필수 검사 실행 및 실제 count/명령/exit/identity/환경 기록. 전체 실행 P9.1/2 이관. [실제 검증](../../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md).
- [x] 실패 시 관련 child/계약/권리 영향, 정정·재검증 또는 BLOCKED. SA 마감 및 P1 실제 종료 보고서. [P1 종료 평가](../../../audits/P1-CLOSURE.md).
- [x] P2 계획 평가, P1/P1.4 DONE 근거 및 영구 종료 문서 동일 PR 반영([재평가](../../P2-resources/P1-TO-P2-READINESS.md)). 산출물 DONE, final head CI/검토 후 non-force merge 및 실제 develop SHA/CI/READY는 별도 통합 gate; 이후 eligible P2.1, 사용자 보류 우선.

## 4. 시험 명세 및 실행 (NOT_RUN)
[추적표](../P1-PLAN-ACCEPTANCE.md) RC-01~11/EA-01~12/LG-01~06의 모든 선행 child variant·정상/부정/회귀를 실행.
| 통합 시나리오 | 입력 → 기대 결과 |
|---|---|
| 정상 두 family | independent golden bytes/hash/manifest, 10연산/legacy lookup → exact identity, distinct extension/argv, actual launch 0 (RC-01/02, EA-01~10, LG-04) |
| 교차 identity | same alias/different quant/revision/image/model/plan/owner/generation, missing/invalid artifact, unsupported extension → explicit error, no fallback/mutation (RC-03~10, EA-03/05/06/09/11) |
| 실패 관측 | timeout/cancel/health-only/malformed/stale/unknown, unit/port display fallback, note missing/empty/damaged → typed outcome, no READY/stop/restore (EA-06~10/12, LG-05) |
| LG-06 | recipe/engine/model/hardware/environment/test/plan/generation 중 한 항목 mismatch, recipe-only vs plan scope, prior FAIL/NOT_RUN/SKIP/UPSTREAM_REPORTED → stale/invalid/unknown, no V3~V8 promotion, immutable history (RC-04/11) |
| legacy | exact 22/29/8 및 18/1/3 group, root/builtin 9/9, native/default/1m/64, pin/alias/port/권한, 기존 registry/boxmem/revision/layout → 기본 동작 유지 (LG-01~05) |
| harness 부정 | 누락/중복/0 case/0 assertion, failed/skip required variant, wrong exit/identity, secret log/actual spy → fail closed (EA-12/LG-06) |
repo root isolated CPU checkout, Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, tempfile/fake clock/transport/observation, actual engine/model/DGX 없음. 예정 명령: `python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_legacy*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_legacy*.py' -v`, `python3 -m unittest discover -s tests/integration -p 'test_p1*.py' -v` (각 120s). 예정 harness `python3 tests/p1_acceptance.py --manifest tests/fixtures/p1/acceptance_manifest.json --base <verified-base-sha> --report <isolated-report.json>` (SHA/임시 경로 치환, 전체 600s, 각 suite 120s). 동일 run 기준 coverage, 재실행 별도 run.
기존 회귀: `python3 tests/test_lane_registry.py`, `python3 tests/test_boxmem.py`, `python3 tests/test_patch_yarn.py`, `python3 tests/test_patch_kv.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tests/test_source_inventory.py`, `python3 tools/source_inventory.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>` (각 120s; 실제 소스/격리 조건 확인). 기대 rc=0, 29/29 그룹 및 독립 expected variant 모두 PASS, 10/10×2, spies 0. skip/누락/timeout/실패 차단, 무근거 반복 재시도 금지. 현재 명령 미실행. 전체 CPU SKIPPED_BY_POLICY(별도 Phase/승인 재평가), GB10 NOT_RUN, 운영 NOT_CERTIFIED.
[시험](../../../workflow/TESTING-STANDARD.md), [CI](../../../workflow/CI-POLICY.md), [게이트](../../../workflow/VERIFICATION-GATES.md). P1 소스 수용의 필수 최소 검사와 P9.1/2의 29그룹 전체 실행을 분리; 일반 PR 전체 CPU/L5/L6 요구로 확대하지 않음.

## 5. 위험·권리·실패 및 Phase 전환
SA01-F16→RC-07/LG-03/04, SA01-F25→RC-07/09/EA-03/05/11/12/LG-04, SA04-F10→RC-08/EA-04/05/06/10/LG-06, SA04-F14→RC-08/EA-01/05/06/08/LG-06. SA08-F05 CLOSED/PASS_SOURCE_ONLY 및 이전 실패 보존, 직접 위험 REVIEW/NOT_RUN 유지. [권리 게이트](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md) R01/R05/I01/I02/D02/D05/B01/B03/B08 및 R09/B02 G7·G1~G8 적용 조건. [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md) P08-C01~04 actual adoption/dispatch/prepare 해소 아님. 독립 synthetic code/bytes, 외부 포팅/다운로드 미승인. 실패 시 owned source만 non-force revert, 이전 증거 보존, 기존 실행/권한/데이터 변경 없음. 운영 rollback P8 별도.
실제 P1 소스 수용: 선행 3 child DONE/통합, P1.4 핵심 필수 검증·전체 시험 이관 register와 SA/F/권리 범위, 실제 closure report, final head CI/검토/충돌/승인. [Git](../../../workflow/GIT-WORKFLOW.md), [자율 판단](../../../workflow/AUTONOMOUS-DEVELOPMENT.md). P2 평가: 고정 SHA의 [P2 상위](../../P2-resources/implement_plan.md) 및 P2.1~2.4 최종 계획 대비 실제 P1 estimate 단위/identity/freshness/UNKNOWN, cgroup≠GB10 reserve, PLE/ATS·storage/external ownership, API/fake/검증·라우팅/권리/승인, 변경/외부 delta/재개/복구. 항목별 PASS(계획 준비)/CHANGE_REQUIRED/BLOCKED/NOT_APPLICABLE 및 근거. 차이는 정정·재검증, 차단은 담당/해소 조건 기록. P1 수용과 P2 READY 별도, P1 필수 결함은 P1 수용 차단. 통합 후 실제 develop CI 및 READY 전 P2 구현 금지. 현재 P2 상세 계획은 -5.2 책임, 실제 READY 판정 아님.
## 6. 계획 증거 및 재개
[계획 수용·추적](../P1-PLAN-ACCEPTANCE.md) 29/10/9 및 4 child 계획 대조. 실제 manifest/제품/fixture/시험/closure 미생성, 실제 체크박스 전부 미체크. P1.4 실제 착수는 P1.3 통합 후. P0.8 계획 재개는 -5.1 수용 기록 후 -5.2 P2.1, 이후 -6/-7/-8 재검토 유지.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 계승 기반 재평가 선행 (2026-12-18)
[5R](../P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)와 P1.3 실제 연결을 반영해 22/29/CA01~08 기존 동작 및 서비스/실행 유형 대표 수용·명시 보류를 대조한다. 기존 두 fixture/29 그룹/원 variant는 하한으로 보존, 추가 수용은 실제 차이와 안정 ID/P9 연결. 합성 PASS를 운영 지원으로 승격 금지. P1.3 통합 및 READY 이후 착수.

### 5R-2A 구체 인계 (계획, 기존 TODO 유지)
[계승 연결 및 수용/P9](../P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md) 4절 적용. 원 29그룹/두 fixture/10연산/9모듈/22·29·8·9 하한, 원 manifest·이관 및 기존 회귀를 보존하면서 5C 제3 합성 format/Engine, plugin exact version, CA별 대표 typed projection/receipt mismatch 및 기존 권리·실패를 추가 연결. P1.3 통합 이후만 착수, 실제 검증 NOT_RUN.

2026-12-19 P1.3 DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #12 MERGED, 최종 head fec034cf05ad341af7fe6a6a51fa7b45b8273e34 / [PR CI 50451866306](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451866306) SUCCESS, develop e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5, tree 43a34cc7fd20f1d6b3cd0e0856f92295c6521e04, [push CI 50451962177](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451962177) SUCCESS(주요 234 + 별도 34 unittest methods, SA08-F05 guard PASS). 실제 checkout/부모 exact. P1.4 IN_PROGRESS 0/6, `test/p1.4-core-acceptance`, PR #13 Draft. 착수 준비만 완료, 체크 1 변경 API/SA/F/위험/권리 상세 확인부터. 신규 harness/fixture/시험 NOT_RUN; P9 NOT_RUN, 운영 NOT_CERTIFIED. [착수 입력](START-READINESS.md). 기존 계획 path/pin의 actual delta 및 API/SA/F/위험·권리 검토를 체크 1에서 닫기 전 신규 harness/fixture/시험 착수 금지.


2026-12-19 **최신:** P1.4 IN_PROGRESS 1/6, PR #13 Draft. 체크 1 DONE(정적 입력 검토), 체크 2 독립 manifest/ledger/runner 및 부정 시험 한정 READY(새 문서 head exact CI SUCCESS 이후). 신규 P1.4 harness/fixture/시험 NOT_RUN; P9 NOT_RUN, 운영 NOT_CERTIFIED. 평가 입력 `85151f70104752e0a953164e7d35a4969cc55f3f`, [CI 50452210680](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50452210680) SUCCESS. 13/13 pins, RC11/64+EA12/110+LG5/47=28/221 unique, LG-06 책임 및 위험·권리 보존. [체크 1 근거](CHECK-1-INPUT-REVIEW.md).


2026-12-19 **최신:** 체크 2 부분 A: test-only CaseKey/CaseSpec/CaseOutcome/RunContext/AcceptanceRun, manifest decoder 및 fail-closed collector/evaluator 구현. 독립 합성 manifest seed 2 cases(HARNESS self-test; 원 29 그룹 아님), 관련 부정 unittest 10개 로컬 Windows Python 3.13.15 PASS(exit 0). exact PR CI 및 실제 runner 수집/CLI/timeout/실제 assertions 계측은 미완료; 공식 1/6 유지. P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../../evidence/P1.4/2026-12-19-LEDGER-FOUNDATION.md).


2026-12-19 **최신:** 체크 2 부분 B 구현 제출: 고정 등록 worker 독립 실행·실측 Assertion/identity/시간·timeout/exit/spy·exclusive JSON report, 로컬 21/21 unittest 및 격리 fixture Git checkout CLI 2/2 PASS. exact PR CI 확인 전 1/6 유지; P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](../../../evidence/P1.4/2026-12-19-ACCEPTANCE-RUNNER.md).


2026-12-19 **최신:** 체크 2 DONE(독립 manifest/ledger/runner 및 부정 검증), P1.4 2/6. 실제 CI 50458484123 SUCCESS: 21 methods PASS, 별도 CLI 2/2 case·4 assertions·12 spy·0 attempts, Python 3.12.3. 체크 3 두/제3 합성 family E2E 및 LG-06 scope/legacy 한정 READY(마감 exact CI 이후). P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](../../../evidence/P1.4/2026-12-19-ACCEPTANCE-RUNNER.md).


2026-12-19 **최신:** 체크 3 구현 제출: 기존 3 synthetic family의 10연산 E2E/실제 plan-bound evidence, LG-06 identity·scope·history 및 5 legacy read-only chain 검증 4 methods 추가. exact PR CI 확인 전 공식 2/6 유지. P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../../evidence/P1.4/2026-12-19-CORE-E2E.md).


2026-12-19 **최신:** 체크 3 DONE(3 family synthetic E2E/10연산, LG-06 scope·identity/history, 5 legacy read-only chain), P1.4 3/6. CI 50473270518 SUCCESS: 25 integration methods(신규 4), 기존 234+34 및 별도 HARNESS CLI 2/2 PASS. 체크 4 전체 29그룹 manifest/원장 이관·최소 필수 검증 한정 READY(마감 exact CI 이후), P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../../evidence/P1.4/2026-12-19-CORE-E2E.md).

2026-12-19 **최신:** 체크 4 구현 제출: 29 원 그룹/242 의미 Variant(기존 221 + LG-06 21, P9.1 197/P9.2 45), 기존 원장 12 blob 고정, 신규 정적 대조 및 부정 시험 6 methods. exact PR CI 확인 전 공식 3/6 유지; P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md).

2026-12-19 **최신:** 체크 4 DONE(정적 29그룹/242 의미 Variant 이관, 197 P9.1/45 P9.2, 10연산/3 합성 family/9모듈/legacy 22/29/8/9), P1.4 4/6. [CI 50474776421](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50474776421) SUCCESS, 31 integration methods(신규 6), 기존 234+34 및 독립 HARNESS CLI 2/2 PASS. 체크 5 실패·SA·권리·P1 종료 보고서 검토 한정 READY(마감 exact CI 이후), P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md).

2026-12-19 체크 5 DONE(Phase 1 소스 종료 평가, SA-03/07/11, 원본/실패·위험·권리·29/242 이관 대조), P1.4 5/6. 입력 CI 50474900028 SUCCESS(31 integration methods 및 기존 필수 검사); 평가 문서 exact CI 후 체크 6 P2 계획 평가/최종 통합. P9 NOT_RUN, 운영 NOT_CERTIFIED. [종료 평가](../../../audits/P1-CLOSURE.md).

2026-12-19 체크 6: P2 계획 재평가 PASS(필요 보완 반영); P1/P1.4 산출물 DONE(4/4 child, 6/6, SOURCE_VERIFIED + TEST_DEFERRED). 평가 head `5fd77a54f5d93a8d65b44bc0d3ea7bd9bb224436`, CI [50477061027](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50477061027) SUCCESS, 31 integration + 기존 234+34 methods, HARNESS CLI 2/2; P1.4 최종 문서 head CI/검토·PR #13 merge 및 실제 develop push CI는 별도 gate. P2.1 조건부 READY, P9 NOT_RUN, CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [종료 평가](../../../audits/P1-CLOSURE.md), [P2 재평가](../../P2-resources/P1-TO-P2-READINESS.md).
