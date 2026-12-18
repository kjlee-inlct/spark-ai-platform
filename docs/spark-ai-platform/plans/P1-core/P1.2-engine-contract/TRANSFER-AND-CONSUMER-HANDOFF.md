# P1.2 — 5D 시험 이관 및 소비 계약

2026-12-19 KST / SOURCE_ONLY / 5D DONE / 원격 exact CI 및 blob 검증 PASS. [상위 계획](implement_plan.md), [확장성](ENGINE-EXTENSIBILITY.md), [원 EA 명세](ORIGINAL-EA-TEST-PLAN.md), [P9 등록부](../../P9-validation/TRANSFER-GROUP-INDEX.md), [검증 근거](../../../evidence/P1.2/2026-12-19-EA-TRANSFER.md). 입력 `57040a0bead6c2b6684682929ff469fe00e170f0` / tree `b3090f1dc7d138364b2a38793adbca6c3f947fd5` / [CI 50249323663](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50249323663) SUCCESS, PR #11 Draft. 5D 수용 후 공식 5/6, 체크 6 최종 수용·Merge 보류.

## 1. 실제 이관 구조 (계획 그룹과 실행 시험 수 분리)

[JSON 인덱스](../../../../../tests/manifest/p9/p1.2-ea-transfer.json), schema_version 1 source handoff: owner `P1.2`, 원 EA-01~12 12/12 groups, **110 semantic variant records** (원 EA 상세 70, 5B/5C 확장 40). 기존 원 그룹 번호와 명세 원문 보존, 확장 variant는 기존 EA owner/group 내 명시 stable ID, 신규 group 0. P9.1 93(P1.2 unit/contract/negative), P9.2 17(cross-phase CPU/Fake/legacy regression), 전부 TEST_DEFERRED / P9 NOT_RUN. 각 기록의 required_fixtures는 별도 양 family assertion 수집과 범위 검증 조건이며 method/실제 세부 case 수와 같지 않다.

| 원 그룹 | variant 수 |
|---|---:|
| EA-01 | 9 |
| EA-02 | 8 |
| EA-03 | 17 |
| EA-04 | 12 |
| EA-05 | 14 |
| EA-06 | 5 |
| EA-07 | 5 |
| EA-08 | 5 |
| EA-09 | 4 |
| EA-10 | 4 |
| EA-11 | 13 |
| EA-12 | 14 |
| 합계 | 110 |

| 구분 | 원 그룹 범위 | variant |
|---|---|---:|
| [p1.2-ea-transfer-01-03.json](../../../../../tests/manifest/p9/p1.2-ea-transfer-01-03.json) | EA-01~EA-03 | 34 |
| [p1.2-ea-transfer-04-05.json](../../../../../tests/manifest/p9/p1.2-ea-transfer-04-05.json) | EA-04~EA-05 | 26 |
| [p1.2-ea-transfer-06-10.json](../../../../../tests/manifest/p9/p1.2-ea-transfer-06-10.json) | EA-06~EA-10 | 23 |
| [p1.2-ea-transfer-11-12.json](../../../../../tests/manifest/p9/p1.2-ea-transfer-11-12.json) | EA-11~EA-12 | 27 |

[역사적 최소 CI receipts](../../../../../tests/manifest/p9/p1.2-ea-minimum-receipts.json): 8개 주요 실제 run, 5A/5B/5C 및 5B-1 실패 2건/정정, 정확 PR head와 실제 checkout SHA/tree/명령/환경/결과/log locator. 58 Recipe + 56 Engine + 14 cross-contract = 128 current methods pass(5C 마감 CI); 독립 test method 이름 정적 대조. 전체 P9 variant 실행 아님. Raw protected log hash/상세 Python 버전/architecture/per-case deadline proof는 미확보, 이를 새 P9 receipt로 보완해야 한다.

[RC 연결](../../../../../tests/manifest/p9/p1.2-rc-crosslinks.json): 기존 P1.1 11 groups/64 variants를 정확 key로 참조(55 related EA/P9 소비 연결, 9 기존 소유 범위), 새로운 RC variant 0. [P1.1 원장](../../../../../tests/manifest/p9/p1.1-rc-transfer.json) 및 [review receipt](../../../../../tests/manifest/p9/p1.1-rc-review-receipt.json) 변경 없음. 원 RC P9.1 54 / P9.2 10, P1 누적 두 child 23 groups/174 variants(147/27), 572 원 그룹/35 child 및 P9 자체 134 유지. 

분할 이유: 구조화 원장이 반복된 source/spec/fixture/selector/조건/권리 및 CI 기록으로 커져 stable index+EA 순번 shard를 사용한다. P9 소비 시 index의 shard list를 결합하고 정확 group/variant key와 카운트를 검증, RC crosslink는 별도 참조만. 기존 단일 P1.1 원장 형식과 original IDs 불변. 현재 산출물은 실제 P9 validator 구현/수집/실행 결과가 아니며 향후 strict schema 변환 시 원 blob과 ID 유지.

## 2. 범위별 실제 소비 계약 (SOURCE_ONLY)

| 소유 | 실제 P1.2 제공 경로 및 경계 |
|---|---|
| P1.3 / P1.4 | `core.contracts.engine_ports.EngineAdapter` 10 연산과 실제 `engines.registry.PluginCatalog`, 기존 AdapterRegistry 병존. trusted explicit family+adapter_version+schema/contract version/eligible state, only exact factory; historical validators는 read-only, disabled/retired는 신규 선택 차단. 기존 CA01~08/22 lane/29 target 및 LG-01~06 유지. P1.4 전체 원 29 그룹 및 두 original fixture와 추가 합성 경계를 대조하되 P1.1 RC 및 EA owner/variant 중복 집계 금지. |
| P2 | `ResourceEstimate`, `CapabilityMatrix`, `EngineExtensionKey`, `ExtensionResourceProfile` 및 `validate_extension_resources`: common 9 capability/14 units 유지, exact descriptor/kind/schema/identity typed optional. static fraction ≠ GMU, CPU/DFLASH/PLE/ATS unknown 유지; actual measurement·allocation/release/reservation은 P2/P3 책임. |
| P3 | `EngineValidatedRecipe`, `LaunchPlan`, `StopPlan`, `ExpectedIdentity` exact recipe/engine/model/plan/workload/owner/generation. PlanScope.SYNTHETIC은 실행권한 아님. Runtime 단일 authority에서 실제 provider/lease/owner/freshness/approval 재검증, catalog eligibility 변경 시 explicit snapshot recheck. |
| P4 | `discover/observe/health/generation_probe/collect_metrics` injected ports; health != generation != READY. typed service kind/capability status와 actual protocol/identity/cancel/timeout 별도, non-text generation 강제하지 않음. |
| P5 | `core.contracts.artifact_formats.ArtifactFormatRegistry` 및 ValidationPolicy.format_registry, `parse_recipe/verify_artifacts/guard_revision`와 adapter revalidate 여정의 동일 trusted registry snapshot. pin/path/hash/size/cleanup common; format handler bounded pure metadata. transient registry ref는 durable registry/receipt/TOCTOU proof 아님. provider no-follow/ownership, registry atomic CAS/revision/history 및 artifact 권리 별도. |
| P6 / P7 / P8 | `core.verification.evidence.bind_recipe_identity/match_receipt`의 exact scope/provenance/outcome; stale/heuristic/unknown/NOT_RUN 및 historical FAIL 보존, synthetic-to-local promotion 금지. typed observed metrics/receipts/상태를 표시·평가하되 actual performance/release 권한 별도. |
| P9.1 | 93 variants 및 기존 RC 원장, exact final integrated source/fixture/test/config/runner, independent expected/collected/executed variants 및 per-case 120 s 강제, source-only no-effect. 현재 대표 selectors로 전체 variant PASS 선언 금지. |
| P9.2 | 17 variants 중 downstream 실제 CPU/Fake consumer/legacy 회귀, 실제 selector 자산·격리/owned cleanup/witness/outer timeout 완성 필요. 기존 direct/grouped/one-process/script semantics와 nested 14 파일 명시 수집, 승인된 isolated fixture loopback 외 실제 network 금지. |

[5R P1 계약 대조](SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [P1.3/1.4 수용](SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md), [5R P9 검토](SOURCE-FIRST-5R2B4-P9-VALIDATION.md). 실제 consumer 구현/수용 전 최신 계약과 원본 소스·권리·시험을 재확인. 자체 SG family/format은 합성 예제이며 실제 SGLang 지원/실행 권한이 아니다.

## 3. 수용 및 잔여

정적 원장/원격 교차 검증 PASS. 이관 head 991f509600a89f4b90c1338590b88267a350a981, tree 78e319618c4d595ec247602f1d8dd0e434446ab6, [CI 50409344839](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50409344839) SUCCESS, policy job 155531548290 step 3~12 SUCCESS; Recipe 58/58, Engine 56/56, 교차 계약 14/14, 문법 PASS. 실제 checkout 143d661ee1f23346d871c9f70bd6803d0ac056b4 tree 동일, exact 128 method ID 일치. 조건부 history-evidence/p03-runner-probe skipped. 신규 원장 7/7 blob/size와 기존 374/374 source/test/fixture/workflow 일치. 5D 및 공식 체크 5 DONE(5/6). 체크 6 독립 최종 평가·SA/실제 결과/권리·통합 조건 필요. 원장 생성 시점 pending state는 역사 기록으로 변경하지 않고 이 문서가 별도 수용 판정. 5D 시점 P1.2 source acceptance PENDING. P9 full NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, actual GB10/actual Engine NOT_RUN, 운영 NOT_CERTIFIED. R-03 G7/B02 UNKNOWN 및 승인/원본 보존, ds4 DEFER, 기존 권리/위험/FAIL 유지.

2026-12-19 체크 6 후속 판정: [최종 평가](FINAL-EVALUATION.md) SOURCE_VERIFIED + TEST_DEFERRED, 원장 당시 PENDING 문구/검증 역사 불변. 실제 최종 문서 CI 및 통합 전 P1.3 금지.
