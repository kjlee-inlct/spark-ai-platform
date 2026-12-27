# P1 — Core 소스 종료 평가 (체크 5)

2026-12-19 KST / SOURCE_ONLY / P1.4 체크 5 평가. **소스 산출물 SOURCE_VERIFIED + TEST_DEFERRED 후보**, 실제 Phase DONE 및 P2 READY는 체크 6의 계획 평가, 최종 head 검토·CI·PR 통합과 develop push CI 이후만 확정. [상위 계획](../plans/P1-core/implement_plan.md), [P1.4](../plans/P1-core/P1.4-core-acceptance/implement_plan.md), [구현 검증 정책](../workflow/IMPLEMENTATION-VALIDATION-POLICY.md).

평가 head `6a70f8fc60e196709b7c468fb45c1ca6e2b18c4a`, tree `0700033d99d205d99321e034df986557111f1874`, develop `e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5`, PR #13 Draft, mergeable true. [CI 50474900028](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50474900028) completed SUCCESS / policy job 155744002669. Git compare 10 ahead/0 behind, merge-base develop exact. Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5`는 ancestor(374 ahead/0 behind, merge-base exact). 강제 push/이력 수정/삭제 없음.

2026-12-20 후속 [P1~P2.2 실제 구현 원본 계승 재평가](P1-P2.2-SOURCE-REUSE-REASSESSMENT.md): 이 종료 평가의 역사적 소스 수용 근거는 유지하며 실제 제품 caller 연결·중복/필요성은 별도 후속 SR 보완으로 관리한다.

## 1. 선행 Child 실제 통합 및 수용
| Child | 산출물/근거 | 최종 PR head / CI | 실제 통합 SHA / push CI |
|---|---|---|---|
| P1.1 | [최종 평가](../plans/P1-core/P1.1-recipe-schema/FINAL-EVALUATION.md), 6/6 DONE | #10 `9e0e8229ce33d7485c835c43ddad4e14a6a36178` / [50096194078](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50096194078) SUCCESS | `7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c` / [50158413670](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50158413670) SUCCESS |
| P1.2 | [최종 평가](../plans/P1-core/P1.2-engine-contract/FINAL-EVALUATION.md), 6/6 DONE | #11 `accc5bd10cc4100ffc3a0593aa4fee57a2cc028a` / [50411422802](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50411422802) SUCCESS | `103a56670a436a339d0247bfe6af5f758fbdd4b0` / [50411576964](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50411576964) SUCCESS |
| P1.3 | [최종 평가](../plans/P1-core/P1.3-lane-adapters/FINAL-EVALUATION.md), 6/6 DONE | #12 `fec034cf05ad341af7fe6a6a51fa7b45b8273e34` / [50451866306](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451866306) SUCCESS | `e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5` / [50451962177](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451962177) SUCCESS |
| P1.4 | [Core E2E](../evidence/P1.4/2026-12-19-CORE-E2E.md), [전체 이관](../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md) | #13 평가 head 상기, 4/6 입력 | 통합 전, 체크 5/6 순차 |

실제 원격 PR 3/3 MERGED, 최종 PR CI 및 develop CI 6/6 SUCCESS 재조회. P1.4는 현재 소스 범위 평가이며 확정 merge 아님.

## 2. 기능·원본 계승 및 계약 검토
[원 P0.7 수용](../plans/P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md), [9 모듈](../plans/P0.7-p1-scope/P1-MODULE-BOUNDARIES.md), [원본 계승 검토](../plans/P1-core/P1.4-core-acceptance/CHECK-1-INPUT-REVIEW.md). 고정 source 19/19 blob exact(위 체크 1 표 전부, 동일 함수/줄 범위), 원본 Lane/프로필/installer/registry/switch 기존 pin 보존. 실제 함수·caller·계약의 연결은 SA 상세 및 아래 증거로 검토.
| 요구/모듈 | 실제 구현 및 수용 | 제한/후속 |
|---|---|---|
| Recipe parser, identity, artifact trust (RC-01~10/F07) | strict JSON/schema, immutable canonical body/manifest/revision, scoped reader/hash, exact extension/format, [RECIPE](../contracts/RECIPE.md); P1.1 RV01/02 정정 후 관련 CI | 실제 filesystem/TOCTOU/storage/asset 확인 P2/P5 |
| Evidence binding (RC-11/LG-06/F07/F03) | [evidence.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/6a70f8fc60e196709b7c468fb45c1ca6e2b18c4a/core/verification/evidence.py#L104), explicit RECIPE/PLAN/GENERATION, missing=UNKNOWN, mismatch=STALE, invalid=INVALID, exact FAIL 유지; prior receipt immutable | V3~V8/READY actual 증거·인증 아님, P3/P6/P9 |
| Adapter dispatch, typed engine plans, observation/probe/estimate (EA-01~12/F01/F03) | [ENGINE](../contracts/ENGINE.md), EngineAdapter 10 ops, explicit PluginCatalog/version/format, vLLM/llama.cpp 별도 fixture 및 제3 SGLang 합성(5C), plan/estimate/health/generation/stop/metrics는 pure/injected | 실제 engine package/model/SDK/실행 없음, non-text unsupported 계약, 실제 P2/P3/P4 |
| Legacy facade (LG-01~05/F01/F03) | load_catalog→profile rules→provider→read_snapshot, read-only AST projection; 22 Lane/29 target/CA01~08/9 builtin 및 18+1+3, 5 합성 recipe lookup 및 exact digest. 실제 legacy source 유지 | CA04~08/비텍스트 typed UNKNOWN/UNSUPPORTED, display port ≠ observed, P08-C02/03 actual unresolved |
| Acceptance harness (LG-06 및 전체) | test-only independent manifest, CaseKey/CaseSpec/Outcome, fail-closed evaluate, fixed runner 2 HARNESS case, 3-family E2E, static transfer validator 29/242 | full variant selector/fixture expansion, per-case actual P9 supervisor, final exact run P9.1/2 |

C-03 [엔진 비교](../research/comparisons/ENGINE-COMPARISON.md) blob b7c8c2ed0d3e69c9004f953cbb2630da089c154d와 C-07 [Recipe 비교](../research/comparisons/RECIPE-REGISTRY-COMPARISON.md) blob a8b4cae041af6aae290a71877c0797c82e1aecd6, [F01/F03/F07](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [통합 매트릭스](../INTEGRATION-MATRIX.md) 및 [5R](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md)의 최신 저장소 기록 대조. C-03 독립 엔진/format/pin과 C-07 immutable/schema/provenance 경계만 구현, Forge/remote import/activation P5, 실제 ownership/rollback P3/P8 책임. 기존 R-01/02/03 외부 실기 주장과 실제 플랫폼 수용 구분. [최신 보존된 관측](../workflow/UPSTREAM-SYNC-REGISTER.md)의 R01 37081f5b4265170dd3fa0aa1a47d9a1c8ec49090, R02 6062680394b43e487a175c55c877350929fad2b6, R03 UNKNOWN/G7/B02 및 ds4/nano/vendor DEFER 유지. 이번 단계 외부 remote 최신 재조회/재감사 NOT_RUN, 신규 채택 없음.

Phase 전체 P0.8 통합 `c2dec65c7f8aafb47badaa0d9eb4407be21effdd` → 평가 head compare 74 ahead/0 behind, 274 paths(175 Markdown/99 비문서), 173 신규/101 수정/삭제 0; 기존 비문서 수정은 platform-ci 및 tests/test_layout.py 두 경로뿐. P1.4 diff 31 paths(21 Markdown/10 비문서), 16 신규/15 수정, 기존 production 변경/삭제 0; 테스트 전용 9 신규, workflow 좁은 2 step 추가, 원 검사/trigger/permissions 유지. 원본 유지/추가 계약의 분리이며 실제 legacy 실행권 교체 없음. [ADR-0001](../adr/ADR-0001-ALZEO-BASE.md), [ADR-0002](../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../adr/ADR-0003-UNIVERSAL-RECIPE.md), [ADR-0005](../adr/ADR-0005-ENGINE-EXTENSIBILITY.md) 수용 경계 유지.

## 3. 실제 시험 및 결함 검토
CI checkout `c577b1ac9a9629fdcc8e6b2b5979ac3d8f819ab0`, head/base merge, tested tree exact `0700033d99d205d99321e034df986557111f1874`, Python 3.12.3 Ubuntu Linux, policy steps 전부 SUCCESS. Recipe 58, Engine 56, cross-family 14, Legacy unit 44/contract 12, Lane Registry 35/boxmem 15 = 234 methods; 정책/layout/inventory/revision 별도 34, P1 integration 31 (0.666s/OK), 별도 CLI 2/2 run fa32c9bd391f480da010512883e1a9cd 4 assertions/12 spy/0 attempts. 실제 workflow의 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/{unit,contract,integration} -p '<해당 test_recipe*, test_engine*, test_legacy*, test_p1*>' -v` 각각의 지정 suite 및 고정 CLI/registry/boxmem 명령에서 rc=0. 명령 정확한 하위 패턴·환경은 [.github/workflows/platform-ci.yml](https://github.com/kjlee-inlct/spark-ai-platform/blob/6a70f8fc60e196709b7c468fb45c1ca6e2b18c4a/.github/workflows/platform-ci.yml)과 [체크 3](../evidence/P1.4/2026-12-19-CORE-E2E.md)/[체크 4](../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md) 근거 참조. 선택적 jobs 조건부 skipped, 로컬 pinned checkout 미실행, 전체 CPU SKIPPED_BY_POLICY. 실제 운영 NOT_CERTIFIED. CI 방법은 historical narrow minimum이지 P9 expanded variant 실행이 아니다.

| 기존 결함/실패 | 정정 및 현재 범위 | 상태 |
|---|---|---|
| P1.1-RV01/RV02 (artifact reader cleanup) | [기존 정정·회귀](../evidence/P1.1/2026-12-18-SOURCE-REVIEW.md), 현재 identity.py exact reviewed pin 및 Recipe 58 OK. 실제 provider lifecycle/TOCTOU 후속 | 관련 합성 소스 정정, 역사 보존 |
| P1.2 5B-1 CI 50178988604 및 50234254558 FAIL | 같은 test mock preparation 실패로 본문 미실행, [이관 기록](../evidence/P1.2/2026-12-19-EA-TRANSFER.md) 두 run 보존, 수정 patch.object 50235248135 SUCCESS 46/46, 최신 Engine 56/56 및 cross 14/14; 검사 제거/skip 없음 | 수정 후 관련 회귀 PASS, 이전 FAIL 불변 |
| SA08-F05 explicit revision | 기존 원인 및 P0.4 FAIL 보존, patch-yarn.py blob 5cf69ab73be203f749b240ba771693628beb6dd4; 이번 CI 15 refusal + valid ref/omitted revision OK | CLOSED/PASS_SOURCE_ONLY 제한 그대로 |
| P1.4 관련 필수 시험 | 31 methods 및 CLI 2/2, no forbidden synthetic effects; 원장 pin/route/누락/중복/승격 부정 검증 | 추가 차단 결함 관측 없음(Agent review, 독립 승인 아님) |

GitHub review submissions/threads 0/0, 요청 reviewer 없음, mergeable true. 서버 요구상 별도 승인·검사 발견 시 우회 금지. 본 단계는 소스/문서/CI 증거 리뷰, 모든 실제 환경 또는 전수 안전 감사가 아니다.

## 4. 위험/권리 및 P9 이관
[RISK-REGISTER](RISK-REGISTER.md) blob c6801aafac7f6f50e51af44cfe02f954b7152afb 88/88 unique, 87 REVIEW/NOT_RUN 및 SA08-F05 제한 CLOSED/PASS_SOURCE_ONLY 1. 직접 위험 4 및 [원 게이트](../plans/P0.7-p1-scope/P1-GATES-AND-RISKS.md) 원 소유 불변.
| 위험 | P1 최소 기술 대응 | 남은 실제 해소 책임 |
|---|---|---|
| SA01-F16 | strict revision, no fallback, RC-07/LG-03/04 | 실제 template/P5; REVIEW/NOT_RUN |
| SA01-F25 | typed extension/argv, unknown/invalid 거부, explicit catalog, RC-07/09 EA-03/05/11/12 LG-04 | 실제 CLI/exec P3/P8; REVIEW/NOT_RUN |
| SA04-F10 | artifact digest/manifest and recipe binding, RC-08 EA-04/05/06/10 LG-06 | 실제 artifact/TOCTOU P2/P5; REVIEW/NOT_RUN |
| SA04-F14 | absence/UNKNOWN/invalid, observed≠ready RC-08 EA-01/05/06/08 LG-06 | 실제 file checker/prepare P2/P5; REVIEW/NOT_RUN |

[권리 게이트](EXTERNAL-SOURCE-AUDIT-P0.5-7.md) blob 4828840dc8061bdfcac66e3b885538c1dc22efdd 24 후보/8 게이트; 직접 9: R01 기존 KEEP/G1+G6, R05 비교·DEFER(G1/G2/G6), I01/I02 자체 구현/합성(G1/G6), D02/D05 actual dependency/artifact DEFER, B01/B03/B08 BLOCKED. R09/B02 G7/R03 UNKNOWN 및 G1~G8/라이선스/실제 승인 유지. 위험 등록부와 후보 원문 수정 없음. [P08-C01~04](P0.8-BLOCKER-DISPOSITION.md) 실제 해소 없음: C01 media P4, C02 dispatch P3/P7, C03 prepare/recovery P3/P8, C04 external artifact P6/P7/P8; 해당 채택·기능 게이트는 유지. P1 자체 독립 synthetic 범위의 소스 평가를 막는 신규 원격 관련 실패는 관측하지 않음.

P9 [전체 추적](../../../tests/fixtures/p1/transfer_trace.json), [원 그룹 인덱스](../plans/P9-validation/TRANSFER-GROUP-INDEX.md): 기존 12 blob 12/12 exact 재조회, RC11/64 + EA12/110 + LG5/47 + LG-06 1/21 = 29/242 (P9.1 197, P9.2 45), 전체 572/35 child/P9 자체 134 불변. 기존 221 variants 및 이전 실패 증거 불변. 실제 full expanded fixture/selector/command/count/deadline/isolated stage supervisor 및 final integrated evidence 검증은 P9.1/2 책임. 모든 P9 결과 NOT_RUN, TEST_DEFERRED. 단순 242 method PASS로 해석 금지.

## 5. 소스 분석/문서 및 다음 단계
[SA-03](source-analysis/SA-03-ENGINE-ADAPTERS.md), [SA-07](source-analysis/SA-07-REGISTRY-RECIPES.md), [SA-11](source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md) 및 [인덱스](source-analysis/README.md) P1 실제 수용 범위 업데이트. 기존 SA 범위와 원본/FAIL/권리 근거 지속 보존. P1 상위 8개 구현/분석 체크 항목은 소스 범위 증거에 연결하며 P1.4 child 및 P1 umbrella DONE은 아직 처리하지 않는다. 문서-실제 불일치(프로젝트 README의 오래된 P1.2 진행 표시, 추적표의 P1.3/4 역사적 상태)를 최신 포인터/명시된 역사로 구분.

**체크 5 평가 산출물 완료**, P1.4 5/6. 이 문서 포함 exact head CI 별도 확인. 체크 6에서 P2/P2.1~2.4 계획을 실제 estimate/identity/freshness/UNKNOWN/legacy 및 위험·권리와 항목별 재평가하고 차이 보강; 최종 수용·Merge 조건을 동일 PR에 반영한다. 실제 P1 통합 전 P2 구현 금지. 현재 P2 READY 미판정, P9 NOT_RUN, 운영 NOT_CERTIFIED.

## 체크 6 최종 소스 수용
2026-12-19 체크 6: P2 계획 재평가 PASS(필요 보완 반영); P1/P1.4 산출물 DONE(4/4 child, 6/6, SOURCE_VERIFIED + TEST_DEFERRED). 평가 head `5fd77a54f5d93a8d65b44bc0d3ea7bd9bb224436`, CI [50477061027](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50477061027) SUCCESS, 31 integration + 기존 234+34 methods, HARNESS CLI 2/2; P1.4 최종 문서 head CI/검토·PR #13 merge 및 실제 develop push CI는 별도 gate. P2.1 조건부 READY, P9 NOT_RUN, CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.
[7 기준 및 P2 실제 계획 보완](../plans/P2-resources/P1-TO-P2-READINESS.md). 최종 리뷰에서는 평가 입력 이후 본 문서 변경만 허용하고 기존 제품/시험/원장·Alzeo 계승·권리/이전 FAIL 유지 여부를 점검한다. 통합 전 본 기록은 source 판정이며 실제 MERGED/CI SUCCESS를 예측하지 않는다.

## 세 프로젝트 융합 수용 (2026-12-28, GOV-03)
[필수 Phase 종료 융합 수용 기준](../workflow/PHASE-FUSION-ACCEPTANCE.md) 적용. 최초 비교 9축의 강점 외곽선 확장을 목표로 당초 Phase 요구 대비 실제 원본/참조 코드 활용·제품 연결·보존/증분·검증 및 미달을 별도 판정한다. 정성 비교 점수·계획·기존 소스 수용을 실제 융합 PASS로 간주하지 않는다. P1/P2 기존 종료·시험 이력 유지.

[P1/P2 융합 수용 초기 재점검](P1-P2-FUSION-ACCEPTANCE-REVIEW.md) — 당시 소스 수용 범위 유지, 신규 융합 수용은 CHANGE_REQUIRED.
