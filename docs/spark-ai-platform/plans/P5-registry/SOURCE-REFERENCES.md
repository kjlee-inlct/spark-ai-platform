# P5 — 원본 코드 및 원본 분석 근거

P0.8-6 부분 E / 입력 d14168a0105dd2defd3e1c83ec77e50506c67e35, CI 49923860797 SUCCESS. SOURCE_ONLY, 실제 구현·시험 NOT_RUN. [개별 계획](implement_plan.md), [전수 기준](../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). 책임 F01/F07, IR18+SI20+FA22+RA14=74. immutable catalog, strict import, Forge/activation, evidence. 상세 원본은 child 문서.

## R-01 계승 및 비교 원본
A = Alzeo 계승 d4d82c196e378133670f1c8825537845974c0ce5, B = 비교 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D = project 입력 d14168a0105dd2defd3e1c83ec77e50506c67e35. 비절단 tree 3개 대조. 지정 줄 및 의미는 -5.5/P1/SA 기존 본문 검토 재사용(이번 전체 본문 감사 아님). SAME_BLOB은 동일성만 의미, 운영/권리/시험 PASS 아님.
| A 원본 / blob | D 계승 / B 비교 | 요구·시험 |
|---|---|---|
| [dashboard/recipes.py](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/recipes.py#L156-L350) / `8b76892e26c1f36a56c33ddb992df54b184cc5cb` | [dashboard/recipes.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/d14168a0105dd2defd3e1c83ec77e50506c67e35/dashboard/recipes.py#L156-L350) / [dashboard/recipes.py](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/dashboard/recipes.py#L156-L350) / SAME_BLOB | IR-01/02/12/16, SI-09/10, FA-04/06, RA-01/02: legacy shell/template projection, L358~445 validate, L446~537 drift/custom. strict typed identity and immutable revision separate. |
| [dashboard/registry.py](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/registry.py#L113-L364) / `14c9f22c35d28bbb8ec873b2a8e95482d46ad202` | [dashboard/registry.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/d14168a0105dd2defd3e1c83ec77e50506c67e35/dashboard/registry.py#L113-L364) / [dashboard/registry.py](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/dashboard/registry.py#L113-L364) / SAME_BLOB | IR-03/08/11~14/17, FA-10/12/20, RA-06/09/10: pin/image/completeness/cache, L368~625 delete, L637~716 upstream verdict; presence/hash/owner/rights separate. |
| [lanes/lane_registry.py](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/lane_registry.py#L1-L214) / `2359d5456e19f589bab3fd5ccf46c2060ee0772a` | [lanes/lane_registry.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/d14168a0105dd2defd3e1c83ec77e50506c67e35/lanes/lane_registry.py#L1-L214) / [lanes/lane_registry.py](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/lanes/lane_registry.py#L1-L214) / SAME_BLOB | IR-16, SI-18, RA-02: 22 Lane/29 target, 별도 9 installer choices의 기존 P1 검증 유지. |

Child 추가 근거: [P5.1](P5.1-registry/SOURCE-REFERENCES.md), [P5.2](P5.2-sparkrun-import/SOURCE-REFERENCES.md), [P5.3](P5.3-recipe-forge/SOURCE-REFERENCES.md), [P5.4](P5.4-registry-acceptance/SOURCE-REFERENCES.md).

## R-02 Studio 고정 원본 — REFERENCE / INDEPENDENT
고정 6062680394b43e487a175c55c877350929fad2b6, 비절단 tree blob 일치. 기존 -5.5 부분 C의 직접 본문 조회 범위 재사용(이번 본문 재조회 아님), 프로젝트 동일 구현 없음/대응 미확정.
| 원본 / blob | 책임·차이 |
|---|---|
| [forge.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/forge.py#L370-L428) / `ef4442817c5f14d0ded166f18f68f28bec253fd9` | FA-01~05/08, RA-05: L37~192 candidates, exact/registry/similar/heuristic 순서 및 swallowed exception; no silent fallback. |
| [registry.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/registry.py#L297-L369) / `d6e0dc1bca4713b75500d49dd56be5209b88527a` | IR-03/08/11, FA-01/05/17, RA-09: reindex/sync clone/pull, in-memory status; no implicit network/mutable publication. |
| [recommend.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recommend.py#L184-L279) / `fbc83c7cb3d13a387151535fa3a5b7673390cd5e` | FA-03/08/21, RA-12: L47~100 size/quant/benchmark, score ≠ measured evidence/admission. |
[R-02 root/license](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md), [dependency audit](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md). R05 G1/G2/G6 조건부 및 I01/I02 G1/G6, 외부 코드/모델/asset 실제 권리·채택 미승인.

## Official SparkRun — 별도 원본 (R-03 converter와 구분)
공식 593e3920ca2f74b8aa1cd59446ccbc4eeb307307, 비절단 tree blob 일치, -5.5 부분 B의 직접 본문 조회 범위 재사용.
| 원본 / blob | 책임·차이 |
|---|---|
| [src/sparkrun/core/recipe.py](https://github.com/spark-arena/sparkrun/blob/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/src/sparkrun/core/recipe.py#L1274-L1445) / `f65999690b65e570f563f7e9dc533011303d4cd6` | SI-01/05~13, RA-03: version defaults, unknown swept into runtime_config, capability outside fingerprint, hooks/mods/builder/executor. strict version/fields/identity. |
| [src/sparkrun/core/recipe_formats.py](https://github.com/spark-arena/sparkrun/blob/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/src/sparkrun/core/recipe_formats.py#L48-L139) / `9d35dca14620376ae41ec1f8818e065f1b56ae87` | SI-01/03/12: registry-specific formats/plugins; no dynamic loader. |
| [pyproject.toml](https://github.com/spark-arena/sparkrun/blob/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/pyproject.toml#L29-L55) / `25cd98082b5c33a5a8b1530d6cecf54529fd5511` | SI-03/18, RA-03/08: L12 Python>=3.12, PyYAML 6.0.3 declaration; not approval. |
공식 source metadata Apache-2.0이라는 이전 조사 범위만, 실제 dependency/recipe/model/image 권리·릴리스/실기 PASS 아님. D01/D03 G2/G6 조건부. PyYAML/ruamel.yaml 미승인, YAML subset 필수 범위는 BLOCKED/NOT_RUN 유지 시 전체 수용 주장 금지. JSON-only interim은 별도 기록·gate 판단, silent waiver 금지.

## R-03 converter — 역사적 근거 / 현재 접근 UNKNOWN
- [scripts/recipe_tool.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/scripts/recipe_tool.py#L159-L315) / `814b1bf46c471aed36862f85a9b45036e7b7587c`, L159 build_block_from_sparkrun/L284 apply_stack/L315 cmd_import_sparkrun. 기존 dry-run 및 두 config update/catchable rollback, crash-atomic 아님. SI-06/09/14~19, FA-14/15/18, RA-04/07/11 독립 구현.
- [tests/test_recipe_tool.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/tests/test_recipe_tool.py) / `9ec9e2fe57256311837cc42b827b74ea6d380ade`, 130줄 기존 test audit, unittest/mock/tempfile, 실제 시험 실행 아님.
- 이번 recipe_tool contents HTTP 404 및 이전 -5.5 재조회 제한 유지. [C2a](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C2a.md), [C2b](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md), [R-03 분석](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md) 기존 고정 기록만. G7/R09/B02 BLOCKED, R-03 복원 UNKNOWN, 원본/권리 범위/복원은 -7 및 실제 채택 전 담당 재확인. 공개 404 원인 추정 금지; source 복사/포팅 금지.

## 분석·계약·시험·권리
- [SA-07](../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md) GAP01~05: legacy identity/type/presence/immutable registry/V0~V8 차이. [SA-10](../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md) 권리·출처·고지, [SA-04](../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md) F04/F07/F08/F10~14, [SA-02 registry closure](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-04-REGISTRY-CLOSURE.md), [SA-01](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md): artifact/owner/cleanup/rollback 위험. 
- [R-01](../../research/repositories/ALZEO-ANALYSIS.md), [R-02](../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [C-07](../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md), [D-02](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [D-03](../../research/decisions/SOURCE-REUSE-CANDIDATES.md). F01/F07 후보의 원 조건 유지.
- [RECIPE](../../contracts/RECIPE.md), [RESOURCE](../../contracts/RESOURCE.md), [RUNTIME](../../contracts/RUNTIME.md), [ADR-0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [ADR-0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [P1](../P1-core/P1-PLAN-ACCEPTANCE.md), [P3](../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P5 74 그룹](P5-PLAN-ACCEPTANCE.md), [18 위험](P5-RISK-TRACE.md). 원 owner-qualified ID/variant/합격 조건 및 P9.1/2, 승인된 P9.3~6 유지.
- [권리 G1~8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [위험 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md), [보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [고지](../../THIRD-PARTY-LICENSES.md). R03/R05/D01/D03 조건부, R09/G7/B02, B03/B06/B08 차단 및 기존 18 위험/타 Phase 책임 유지. R01 고지 유지; 신규 independent schema consumer/registry/import/Forge/harness는 INDEPENDENT/N/A 동일 원본 구현. P3만 실행 권한, P6 proposal-only, P8 실제 recovery/migration 별도 승인.

## 상태
LINKED_WITH_LIMITATIONS. 실제 source implementation, parser dependency, DB write, staging/activation, fixture/engine/운영 NOT_RUN. -7 전수 의미·줄/variant/권리 검증 및 실제 착수 전 최신 delta 확인. 실제 SOURCE_VERIFIED/READY 미판정.
