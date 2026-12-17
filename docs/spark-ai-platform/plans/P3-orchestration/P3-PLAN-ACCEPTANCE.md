# P3 — P0.8-5.3 계획 수용 및 P9 추적

계획 범위 수용 / P3 및 5 child 실제 TODO, 제품·fixture·실기 NOT_RUN. 입력 0107678ce51a1127d22f74e6b3bfd7aabb2318a1, PR #9 Draft, platform-ci 49701896283 SUCCESS(policy SUCCESS). develop 4c59987b62eb156a2bba320f8767c4088ffc1c35, 입력 ahead 31/behind 0. [상위](implement_plan.md), [공통 규칙](../P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 계획 인계이며 실제 시험 register/result/운영 승인 아님.

## 1. 5/5 child 및 의존
| Child / 선행 | 상세 계획 및 계약 | 실제 |
|---|---|---|
| P3.1 / P2 | [Journal](P3.1-runtime-journal/implement_plan.md), [authority](P3.1-runtime-journal/JOURNAL-AUTHORITY-CONTRACT.md), single durable writer / exact fence / request lease / reconcile | TODO |
| P3.2 / P3.1 | [Lifecycle](P3.2-lifecycle-manager/implement_plan.md), [전환](P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md), preflight/drain/release/fresh admission/verified readiness/rollback | TODO |
| P3.3 / P3.2 | [Queue](P3.3-admission-queue/implement_plan.md), [admission](P3.3-admission-queue/ADMISSION-QUEUE-CONTRACT.md), bounded queue/single-flight/exact dispatch | TODO |
| P3.4 / P3.3 | [Pin/TTL](P3.4-pin-ttl/implement_plan.md), [정책](P3.4-pin-ttl/PIN-PRIORITY-TTL-CONTRACT.md), scoped pin/aging/idle CAS/scheduled intent | TODO |
| P3.5 / P3.4 | [복구·경합](P3.5-runtime-acceptance/implement_plan.md), deterministic fake harness/evidence/transfer/P4 평가 | TODO |
P2 actual source integration + READY→P3.1→P3.2→P3.3→P3.4→P3.5→P4 actual READY. 예약 branch/PR 모두 기존 route 유지, 실제 미생성. P3 umbrella 별도 PR 없음. P0.8-5.3 완료는 문서 수용뿐, 실제 P3/P4 착수 금지.

## 2. 62개 시험 그룹 추적
원 52/52 ID를 child 표에서 추출해 고유성/순서 정적 대조, OA10 횡단 신규 그룹. 각 원 시험 조건/variant와 최소 검사 기준은 소유 계획 표가 기준; 아래는 원 ID/책임/P9 목적지 인덱스이며 상세 시험 전체 또는 actual 결과 아님.
| ID | 책임 | P9 목적지 |
|---|---|---|
| RJ-01 | P3.1 | P9.1/2 |
| RJ-02 | P3.1 | P9.1/2 |
| RJ-03 | P3.1 | P9.1/2 |
| RJ-04 | P3.1 | P9.1/2 |
| RJ-05 | P3.1 | P9.1/2 |
| RJ-06 | P3.1 | P9.1/2 |
| RJ-07 | P3.1 | P9.1/2 |
| RJ-08 | P3.1 | P9.1/2 |
| RJ-09 | P3.1 | P9.1/2 |
| RJ-10 | P3.1 | P9.1/2 |
| RJ-11 | P3.1 | P9.1/2 |
| RJ-12 | P3.1 | P9.1/2 |
| LM-01 | P3.2 | P9.1/2 |
| LM-02 | P3.2 | P9.1/2 |
| LM-03 | P3.2 | P9.1/2 |
| LM-04 | P3.2 | P9.1/2 |
| LM-05 | P3.2 | P9.1/2 |
| LM-06 | P3.2 | P9.1/2 |
| LM-07 | P3.2 | P9.1/2 |
| LM-08 | P3.2 | P9.1/2 |
| LM-09 | P3.2 | P9.1/2 |
| LM-10 | P3.2 | P9.1/2 |
| LM-11 | P3.2 | P9.1/2 |
| LM-12 | P3.2 | P9.1/2 |
| LM-13 | P3.2 | P9.1/2 |
| LM-14 | P3.2 | P9.1/2 |
| AQ-01 | P3.3 | P9.1/2 |
| AQ-02 | P3.3 | P9.1/2 |
| AQ-03 | P3.3 | P9.1/2 |
| AQ-04 | P3.3 | P9.1/2 |
| AQ-05 | P3.3 | P9.1/2 |
| AQ-06 | P3.3 | P9.1/2 |
| AQ-07 | P3.3 | P9.1/2 |
| AQ-08 | P3.3 | P9.1/2 |
| AQ-09 | P3.3 | P9.1/2 |
| AQ-10 | P3.3 | P9.1/2 |
| AQ-11 | P3.3 | P9.1/2 |
| AQ-12 | P3.3 | P9.1/2 |
| AQ-13 | P3.3 | P9.1/2 |
| AQ-14 | P3.3 | P9.1/2 |
| PT-01 | P3.4 | P9.1/2 |
| PT-02 | P3.4 | P9.1/2 |
| PT-03 | P3.4 | P9.1/2 |
| PT-04 | P3.4 | P9.1/2 |
| PT-05 | P3.4 | P9.1/2 |
| PT-06 | P3.4 | P9.1/2 |
| PT-07 | P3.4 | P9.1/2 |
| PT-08 | P3.4 | P9.1/2 |
| PT-09 | P3.4 | P9.1/2 |
| PT-10 | P3.4 | P9.1/2 |
| PT-11 | P3.4 | P9.1/2 |
| PT-12 | P3.4 | P9.1/2 |
| OA-01 | P3.5 | P9.2 |
| OA-02 | P3.5 | P9.2 |
| OA-03 | P3.5 | P9.2 |
| OA-04 | P3.5 | P9.2 |
| OA-05 | P3.5 | P9.2 |
| OA-06 | P3.5 | P9.2 |
| OA-07 | P3.5 | P9.2 |
| OA-08 | P3.5 | P9.2 |
| OA-09 | P3.5 | P9.2 |
| OA-10 | P3.5 | P9.1/2 |
P9.3 separately approved actual GB10/engine/API, exact identity/lease/health/capability/rollback (RJ-05/07/08/11, LM-01~13, AQ-06/07/09/13, PT-04/08/09/10, OA-01~03/05~07); P9.4 pressure/load/residency/fairness/long-run (LM-06/07/09, AQ-03/04/06/10/12, PT-05~10, OA-02/03/06), P9.5 persistence/crash/restore/migration/storage (RJ-02/03/09/10, LM-03/05/06/08/11/12, AQ-11, PT-11, OA-04/07~09). Actual variant mapping finalized in -5.9/-6 and source implementation, P9.6 final evidence/affected rerun. No fake→actual substitution. Full original group/variants preserved, minimum mandatory checks in each child plus OA-01~10 representatives and impacted related tests. Actual manifest ID+variant+destination, exact source/test/env/command/selector/count/rc/expected/actual/scope/approval/rights/reason/remaining, no empty suite PASS. Prior FAIL and NOT_RUN remain, no waiver by deferral.

## 3. Cross-phase contract and acceptance
| 경계 | 계획 대조 및 후속 |
|---|---|
| P1→P3 | read-only RecipeProvider, immutable digest and capability, structured launch/stop plan and exact identity; P5 later registry no reverse dependency |
| P2→P3.1/2 | pure resource proposal, single UMA and independent storage, conditional not commit; P3.1 sole durable CAS; stable release + FS settlement then fresh actual admission |
| P3.1→P3.2 | durable fenced intent/effect result, exact owner and request gate; P3.2 sole lifecycle coordinator, no P3.3 concrete requirement |
| P3.2→P3.3/4 | minimum AdmissionPort/PinDecisionPort injection, P3.3 queue and P3.4 policy implement provider without reverse concrete import; no second writer |
| P3→P4 | immutable target and exact ready generation, authority request lease and single-use dispatch, gate/cancel/terminal evidence; client completion distinct backend terminal; P4 authenticates and owns protocol/payload/stream/backpressure, no direct lifecycle execution, no silent alias substitution after hold |
| P3→P5/6/7/8 | artifact writer/read refs and registry P5, measurement P6/P9, authorized typed UI/CLI P7, actual exclusive authority migration and broker/rollback P8; old legacy behavior until approval |
Minimum policy: manual/exclusive default, auto/idle unload/scheduled/multi-resident disabled, Pin/priority not safety bypass. Thresholds and production timeouts calibrated only with approved P9 evidence. Unknown owner/coverage/terminal/resource stays blocked/held. Candidate schema and port names require actual predecessor implementation check.
At P3.5 actual end, integrate 5 children with mandatory tests/CI/review/rights/SA-02/05 closure, P4 plan evaluation READY/CHANGE_REQUIRED/BLOCKED, update permanent docs before merge; verify actual develop SHA/CI/delta after merge before P4.1. Source acceptance is not full protocol/engine or operational certification.

## 4. Risk and rights
[위험 50개 상세 추적](P3-RISK-TRACE.md) 50/50 existing P3 IDs matched to register responsibility and concrete planned groups. Other phase responsibility and original REVIEW/NOT_RUN unchanged. [기능 매트릭스](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md).
| 기능 | 계획 검증 | 후보/게이트 및 상태 |
|---|---|---|
| F02 | RJ-06, LM-02/03/06/07, AQ-06, OA-03; P2 resource/PLE/ATS | R03/R09/I02/D02/B02/B03; G1/G2/G3/G6/G7/G8; B02/B03 blocked, R09 G7 |
| F03 | RJ01~12, LM01~14, OA-01/02/04/07 | R02/I01/I02; G1/G6; actual ownership not certified |
| F04 | AQ01~14, PT01~12, OA-05/06 | R09/I01/I02/B02; G1/G6/G7/G8; independent implementation, B02/G7 blocked |
| F06 | RJ-03/07/12, LM-14, AQ-14, PT-12, OA-09; P4.4 optional | I02/D01/B01/B08; G1/G2/G6/G8; optional LiteLLM/llama-swap not adopted, no second authority |
R-03 subsequent restore UNKNOWN; no external source copied/dependency/actual operation. B01 Enterprise excluded; B02/B03/B08 original restrictions retained. Actual adoption only after required exact rights/artifact/verification; independent plan does not authorize reuse. P08-C02/C03 and R01-DELTA-01/02 mapped in risk trace. -6/-7/-8 recheck preserved.

## 5. 계획 수용 판정
공통 완료 조건: 5 child plans with files/ports/commands/test/rollback, reserved routes/dependencies, 52+10 test groups and 50 risk IDs, P4 handoff, no actual execution, status/log/index updates and static consistency. Input CI SUCCESS; new commit CI must be checked before next checkpoint. P0.8-5.3 DONE(계획), P0.8 7/16. Next -5.4 P4.1 Native Gateway, [P4 상위](../P4-gateway/implement_plan.md). P3 implementation remains TODO, actual P1 blocked until P0.8 acceptance/integration, NOT_CERTIFIED.
