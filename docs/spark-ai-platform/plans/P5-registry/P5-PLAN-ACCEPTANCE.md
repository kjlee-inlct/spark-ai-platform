# P5 — P0.8-5.5 계획 수용 및 P9 추적

계획 범위 수용 / P5 및 4 child 실제 TODO. 입력 cfaf676ad2dfe5acb41436617862b6a13a2e71e9, PR #9 Draft, platform-ci 49730763046 SUCCESS. [상위](implement_plan.md), [공통 규칙](../P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 제품/fixture/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 4/4 child 및 의존
| Child / 선행 | 상세 계획 및 계약 | 실제 |
|---|---|---|
| P5.1 / P4 | [Registry](P5.1-registry/implement_plan.md), [계약](P5.1-registry/IMMUTABLE-REGISTRY-CONTRACT.md); immutable store/read port/CAS | TODO |
| P5.2 / P5.1 | [SparkRun](P5.2-sparkrun-import/implement_plan.md), [계약](P5.2-sparkrun-import/SPARKRUN-IMPORT-CONTRACT.md); strict import/dry-run/approval | TODO |
| P5.3 / P5.2 | [Forge](P5.3-recipe-forge/implement_plan.md), [계약](P5.3-recipe-forge/FORGE-ACTIVATION-CONTRACT.md); proposal/stage/activation/snapshot/rollback | TODO |
| P5.4 / P5.3 | [통합 수용](P5.4-registry-acceptance/implement_plan.md); harness/manifest/P6 handoff | TODO |
P4 actual SOURCE_VERIFIED + integration CI + READY→P5.1→5.2→5.3→5.4→P6 actual READY. 예약 branch/PR 유지, 실제 미생성, P5 umbrella 별도 PR 없음.

## 2. 원 60 + RA14 = 74개 시험 그룹
고정 input child plan blobs ca4ff0ea8748f39a80b3900002e6af0253ee680b / 4f13cc78b002492bf659d17314821594f727ce4b / 1bd7b1934dc1a7fd3d37c252c945855c46382229에서 IR18/SI20/FA22 원 ID/순서/고유성 정적 확인. 원 합격 조건과 최소 검사 각 소유 계획 기준. ID/책임/P9 목적지 인덱스, 실제 결과 아님.
| ID | 책임 | P9 목적지 |
|---|---|---|
| IR-01 | P5.1 | P9.1/2 |
| IR-02 | P5.1 | P9.1/2 |
| IR-03 | P5.1 | P9.1/2 |
| IR-04 | P5.1 | P9.1/2 |
| IR-05 | P5.1 | P9.1/2 |
| IR-06 | P5.1 | P9.1/2 |
| IR-07 | P5.1 | P9.1/2 |
| IR-08 | P5.1 | P9.1/2 |
| IR-09 | P5.1 | P9.1/2 |
| IR-10 | P5.1 | P9.1/2 |
| IR-11 | P5.1 | P9.1/2 |
| IR-12 | P5.1 | P9.1/2 |
| IR-13 | P5.1 | P9.1/2 |
| IR-14 | P5.1 | P9.1/2 |
| IR-15 | P5.1 | P9.1/2 |
| IR-16 | P5.1 | P9.1/2 |
| IR-17 | P5.1 | P9.1/2 |
| IR-18 | P5.1 | P9.1/2 |
| SI-01 | P5.2 | P9.1/2 |
| SI-02 | P5.2 | P9.1/2 |
| SI-03 | P5.2 | P9.1/2 |
| SI-04 | P5.2 | P9.1/2 |
| SI-05 | P5.2 | P9.1/2 |
| SI-06 | P5.2 | P9.1/2 |
| SI-07 | P5.2 | P9.1/2 |
| SI-08 | P5.2 | P9.1/2 |
| SI-09 | P5.2 | P9.1/2 |
| SI-10 | P5.2 | P9.1/2 |
| SI-11 | P5.2 | P9.1/2 |
| SI-12 | P5.2 | P9.1/2 |
| SI-13 | P5.2 | P9.1/2 |
| SI-14 | P5.2 | P9.1/2 |
| SI-15 | P5.2 | P9.1/2 |
| SI-16 | P5.2 | P9.1/2 |
| SI-17 | P5.2 | P9.1/2 |
| SI-18 | P5.2 | P9.1/2 |
| SI-19 | P5.2 | P9.1/2 |
| SI-20 | P5.2 | P9.1/2 |
| FA-01 | P5.3 | P9.1/2 |
| FA-02 | P5.3 | P9.1/2 |
| FA-03 | P5.3 | P9.1/2 |
| FA-04 | P5.3 | P9.1/2 |
| FA-05 | P5.3 | P9.1/2 |
| FA-06 | P5.3 | P9.1/2 |
| FA-07 | P5.3 | P9.1/2 |
| FA-08 | P5.3 | P9.1/2 |
| FA-09 | P5.3 | P9.1/2 |
| FA-10 | P5.3 | P9.1/2 |
| FA-11 | P5.3 | P9.1/2 |
| FA-12 | P5.3 | P9.1/2 |
| FA-13 | P5.3 | P9.1/2 |
| FA-14 | P5.3 | P9.1/2 |
| FA-15 | P5.3 | P9.1/2 |
| FA-16 | P5.3 | P9.1/2 |
| FA-17 | P5.3 | P9.1/2 |
| FA-18 | P5.3 | P9.1/2 |
| FA-19 | P5.3 | P9.1/2 |
| FA-20 | P5.3 | P9.1/2 |
| FA-21 | P5.3 | P9.1/2 |
| FA-22 | P5.3 | P9.1/2 |
| RA-01 | P5.4 | P9.2 |
| RA-02 | P5.4 | P9.2 |
| RA-03 | P5.4 | P9.2 |
| RA-04 | P5.4 | P9.2 |
| RA-05 | P5.4 | P9.2 |
| RA-06 | P5.4 | P9.2 |
| RA-07 | P5.4 | P9.2 |
| RA-08 | P5.4 | P9.2 |
| RA-09 | P5.4 | P9.2 |
| RA-10 | P5.4 | P9.2 |
| RA-11 | P5.4 | P9.2 |
| RA-12 | P5.4 | P9.2 |
| RA-13 | P5.4 | P9.2 |
| RA-14 | P5.4 | P9.2 |
P9.3 separately approved actual recipe/parser/artifact/engine/lifecycle and rights (IR-03/10~14, SI-04~13/18, FA-01~03/07~13/16~19, RA-01/03/06/08/10); P9.4 parser/DB/concurrency/resource/pressure (IR-06~08/15, SI-02/03/09/13/14, FA-03/11~15, RA-03/06/07/11/12); P9.5 migration/restore/rollback (IR-04~07/11/17/18, SI-16~19, FA-12~20, RA-06~07/10~13); P9.6 final evidence and affected reruns. Exact variants/selector/environment and approval in -5.9/-6 and implementation. All planned NOT_RUN. Mandatory child representatives + RA14 + affected safety/negative/contract/regression tests; no replacement by static check or fake upstream claim. YAML parser/format approval not yet verified; if blocked preserve SI/RA IDs and report scope and required decision, JSON-only does not satisfy full import. No unapproved model/source/dependency. Actual manifest ID+variant+destination+command/env/SHA/selector/count/rc/expected/actual/scope/approval/rights/reason.

## 3. Cross-phase boundaries
| 경계 | 대조 |
|---|---|
| P1→P5 | sole canonical identity/strict schema/typed Adapter, immutable body, receipt outside digest, read-only RecipeProvider compatible |
| P2/P3→P5 | P2 resource/owned path and actual reservation, P3 sole fenced prepare/launch/stop/release, separate Registry DB and Runtime journal, conservative refs/UNKNOWN_HELD |
| P4↔P5 | scoped read port and coherent alias snapshot, pin immutable identity per request, no direct writer/activation, catalog ≠ serving |
| P5.1→5.2→5.3 | dry-run no writes; authorized immutable registration; separate stage/activate/rollback intents; atomic catalog CAS/history/receipt, no cross-store atomic claim |
| P5→P6 | provide pinned immutable recipe/model/engine/artifact/plan digests, capability and provenance, rights/evidence scope and read-only catalog; separate workload/test/environment/hardware/generation identity, synthetic vs actual; P6 proposes typed changes through Forge, no mutation/activation or automatic promotion. P3 owns isolated execution/admission and P2 resource measurements. P6 quality/performance comparison only on matched workload/settings, new digest means affected evidence stale; retain FAIL and prior revision. |
| P5→P7/P8 | scoped approval/receipt/typed state and catalog vs runtime distinction, no UI direct DB/exec; migration/restore/cleanup separate rights/owner/approval, no auto GC |
P6.1~5 actual planning to refine workload/quality/TTFT/TPS/memory/concurrency, tool/agent isolation, bounded proposal/rollback; P6 actual READY only after P5 source acceptance and integration. P6 may produce candidate trial via same P5/P3 approvals, no automatic execution.

## 4. 위험/권리 및 계획 수용
[18 위험 추적](P5-RISK-TRACE.md), [F01/F07](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [보존](../../workflow/UPSTREAM-ARCHIVE-STATUS.md). F01 union R01/R03/I01/I02/D02/D05/B01/B03/B08 G1/G2/G3/G5/G6/G8; F07 R03/R05/R09/I01/I02/D01/D03/B02/B03/B06/B08 G1/G2/G3/G6/G7/G8. Original ownership and all B/G gates retained, not all candidates actual P5 adoption. R05 conditional, R09/G7/B02 blocked, R-03 restore UNKNOWN and P5.2 converter re-fetch 404 reason unknown. Official SparkRun pinned source and Studio root MIT audit not actual dependency/model rights. YAML parser G2/G6 no actual adoption, required scope not waived. No actual risk closure.
4 child independent plans with source/paths/contracts/commands/rollback; 60+14 IDs, 18/18 risk and rights, P6 proposal-only/evidence handoff. P0.8-5.5 DONE(계획), P0.8 9/16; next -5.6 P6.1 benchmark [P6 상위](../P6-lab/implement_plan.md). Input CI SUCCESS; new head CI checked before next checkpoint. -5.9/-6/-7/-8 recheck retained, actual P1 blocked until P0.8 accepted/integrated.
