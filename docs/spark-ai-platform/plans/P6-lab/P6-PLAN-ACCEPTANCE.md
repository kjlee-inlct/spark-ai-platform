# P6 — P0.8-5.6 계획 수용 및 P9 추적

계획 범위 수용 / P6 및 5 child 실제 TODO. 입력 272f60236089c0f61110aa616bdf7772015a27ad, PR #9 Draft, platform-ci 49774125618 SUCCESS. [상위](implement_plan.md), [공통 규칙](../P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 제품/fixture/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 5/5 child 및 의존
| Child / 선행 | 상세 계획 / 계약 | 실제 |
|---|---|---|
| P6.1 / P5 | [Benchmark](P6.1-benchmark/implement_plan.md), [계약](P6.1-benchmark/BENCHMARK-MEASUREMENT-CONTRACT.md) | TODO |
| P6.2 / P6.1 | [Tool/Agent Eval](P6.2-tool-agent-eval/implement_plan.md), [계약](P6.2-tool-agent-eval/TOOL-AGENT-EVAL-CONTRACT.md) | TODO |
| P6.3 / P6.2 | [Auto-Fix](P6.3-auto-fix/implement_plan.md), [계약](P6.3-auto-fix/AUTO-FIX-PROPOSAL-CONTRACT.md) | TODO |
| P6.4 / P6.3 | [Optimizer](P6.4-optimizer/implement_plan.md), [계약](P6.4-optimizer/OPTIMIZER-CONTRACT.md) | TODO |
| P6.5 / P6.4 | [통합 수용](P6.5-lab-acceptance/implement_plan.md) | TODO |
P5 actual SOURCE_VERIFIED/통합 CI/READY → P6.1→6.2→6.3→6.4→6.5→P7 READY. 기존 예약 branch/PR 유지, 실제 미생성. P6 umbrella 별도 PR 없음.

## 2. 원 90 + LA14 = 104 시험 그룹
고정 input child plan blobs BM 23e45995183100de09a734fca12261dfa8e22327 / EV e9871e2783ddc36794ea34d519955b9acf2e6f16 / AF 27b1b3021fecfc968db09ac6dc3dfefa22db1346 / OP 3cf85b44433046bda453474187e53124e1a3f06a. 원 ID/순서/고유성 90/90 정적 대조, 원 합격 조건 및 최소 검사 해당 계획 기준. 아래 ID/책임/P9 목적지 인덱스, 실제 결과 아님.
| ID | 책임 | P9 목적지 |
|---|---|---|
| BM-01 | P6.1 | P9.1/2 |
| BM-02 | P6.1 | P9.1/2 |
| BM-03 | P6.1 | P9.1/2 |
| BM-04 | P6.1 | P9.1/2 |
| BM-05 | P6.1 | P9.1/2 |
| BM-06 | P6.1 | P9.1/2 |
| BM-07 | P6.1 | P9.1/2 |
| BM-08 | P6.1 | P9.1/2 |
| BM-09 | P6.1 | P9.1/2 |
| BM-10 | P6.1 | P9.1/2 |
| BM-11 | P6.1 | P9.1/2 |
| BM-12 | P6.1 | P9.1/2 |
| BM-13 | P6.1 | P9.1/2 |
| BM-14 | P6.1 | P9.1/2 |
| BM-15 | P6.1 | P9.1/2 |
| BM-16 | P6.1 | P9.1/2 |
| BM-17 | P6.1 | P9.1/2 |
| BM-18 | P6.1 | P9.1/2 |
| BM-19 | P6.1 | P9.1/2 |
| BM-20 | P6.1 | P9.1/2 |
| BM-21 | P6.1 | P9.1/2 |
| BM-22 | P6.1 | P9.1/2 |
| EV-01 | P6.2 | P9.1/2 |
| EV-02 | P6.2 | P9.1/2 |
| EV-03 | P6.2 | P9.1/2 |
| EV-04 | P6.2 | P9.1/2 |
| EV-05 | P6.2 | P9.1/2 |
| EV-06 | P6.2 | P9.1/2 |
| EV-07 | P6.2 | P9.1/2 |
| EV-08 | P6.2 | P9.1/2 |
| EV-09 | P6.2 | P9.1/2 |
| EV-10 | P6.2 | P9.1/2 |
| EV-11 | P6.2 | P9.1/2 |
| EV-12 | P6.2 | P9.1/2 |
| EV-13 | P6.2 | P9.1/2 |
| EV-14 | P6.2 | P9.1/2 |
| EV-15 | P6.2 | P9.1/2 |
| EV-16 | P6.2 | P9.1/2 |
| EV-17 | P6.2 | P9.1/2 |
| EV-18 | P6.2 | P9.1/2 |
| EV-19 | P6.2 | P9.1/2 |
| EV-20 | P6.2 | P9.1/2 |
| EV-21 | P6.2 | P9.1/2 |
| EV-22 | P6.2 | P9.1/2 |
| EV-23 | P6.2 | P9.1/2 |
| EV-24 | P6.2 | P9.1/2 |
| AF-01 | P6.3 | P9.1/2 |
| AF-02 | P6.3 | P9.1/2 |
| AF-03 | P6.3 | P9.1/2 |
| AF-04 | P6.3 | P9.1/2 |
| AF-05 | P6.3 | P9.1/2 |
| AF-06 | P6.3 | P9.1/2 |
| AF-07 | P6.3 | P9.1/2 |
| AF-08 | P6.3 | P9.1/2 |
| AF-09 | P6.3 | P9.1/2 |
| AF-10 | P6.3 | P9.1/2 |
| AF-11 | P6.3 | P9.1/2 |
| AF-12 | P6.3 | P9.1/2 |
| AF-13 | P6.3 | P9.1/2 |
| AF-14 | P6.3 | P9.1/2 |
| AF-15 | P6.3 | P9.1/2 |
| AF-16 | P6.3 | P9.1/2 |
| AF-17 | P6.3 | P9.1/2 |
| AF-18 | P6.3 | P9.1/2 |
| AF-19 | P6.3 | P9.1/2 |
| AF-20 | P6.3 | P9.1/2 |
| AF-21 | P6.3 | P9.1/2 |
| AF-22 | P6.3 | P9.1/2 |
| OP-01 | P6.4 | P9.1/2 |
| OP-02 | P6.4 | P9.1/2 |
| OP-03 | P6.4 | P9.1/2 |
| OP-04 | P6.4 | P9.1/2 |
| OP-05 | P6.4 | P9.1/2 |
| OP-06 | P6.4 | P9.1/2 |
| OP-07 | P6.4 | P9.1/2 |
| OP-08 | P6.4 | P9.1/2 |
| OP-09 | P6.4 | P9.1/2 |
| OP-10 | P6.4 | P9.1/2 |
| OP-11 | P6.4 | P9.1/2 |
| OP-12 | P6.4 | P9.1/2 |
| OP-13 | P6.4 | P9.1/2 |
| OP-14 | P6.4 | P9.1/2 |
| OP-15 | P6.4 | P9.1/2 |
| OP-16 | P6.4 | P9.1/2 |
| OP-17 | P6.4 | P9.1/2 |
| OP-18 | P6.4 | P9.1/2 |
| OP-19 | P6.4 | P9.1/2 |
| OP-20 | P6.4 | P9.1/2 |
| OP-21 | P6.4 | P9.1/2 |
| OP-22 | P6.4 | P9.1/2 |
| LA-01 | P6.5 | P9.2 |
| LA-02 | P6.5 | P9.2 |
| LA-03 | P6.5 | P9.2 |
| LA-04 | P6.5 | P9.2 |
| LA-05 | P6.5 | P9.2 |
| LA-06 | P6.5 | P9.2 |
| LA-07 | P6.5 | P9.2 |
| LA-08 | P6.5 | P9.2 |
| LA-09 | P6.5 | P9.2 |
| LA-10 | P6.5 | P9.2 |
| LA-11 | P6.5 | P9.2 |
| LA-12 | P6.5 | P9.2 |
| LA-13 | P6.5 | P9.2 |
| LA-14 | P6.5 | P9.2 |
P9.3 별도 승인 실제 runtime/provider/agent isolation/GB10: BM-02/04/11~14/17/20, EV-03/11~14/18~19/23, AF-08/10~11/14~16/19, OP-05~08/11/16~20, LA-07~12. P9.4 matched actual performance/quality/stability: BM-03/05~12/15~16/19~22, EV-01~02/15~17/20~21/23~24, AF-17~18, OP-01~04/08~10/12~15/21~22, LA-01~06/10/13. P9.5 recovery: BM-14/17/20, EV-19/22, AF-14/16/18~20, OP-18~20, LA-11~12; P9.6 final evidence and affected reruns. All groups remain NOT_RUN, variants/commands/approval exact at -5.9/-6 and actual implementation. Mandatory child representatives and LA14 plus changed safety/negative/contract/regression checks not deferred. Manifest records ID+variant+destination+exact SHA/command/env/selector/count/rc/expected/actual/scope/approval/rights/reason. No actual benchmark claim from static/upstream/fake evidence.

## 3. Cross-phase contracts
| 경계 | 대조 |
|---|---|
| P1/P5→P6 | immutable recipe/model/engine/artifact/plan canonical identities, scoped read-only provider, proposal-only Forge; changed revision invalidates affected evidence |
| P2/P3/P4→P6 | P2 resource observations/UMA/headroom and reservation, P3 single authority/lease/cancel/terminal, P4 scoped dispatch; no direct runtime or load |
| P6.1→6.2 | exact workload/environment/metric receipt and independent quality rubric, complete denominator, no data transfer without rights |
| P6.2→6.3→6.4 | EV independent quality, AF redacted evidence and typed proposal, OP matched objective/guardrails/uncertainty; no auto adoption or direct mutation |
| P6→P7 | typed redacted report/receipt/proposal and status/reason/attempt scope; UI read projection and separate authorized P5/P3 intents, role/CSRF, no raw logs/secret, no UI direct tool/engine or autonomous resume; SA09-F08 shared |
| P6→P8/P9 | exact prior refs/reconcile/restore recommendation, actual recovery separate approval; synthetic vs actual, all outcomes and P9 ledger |
P7.1~4 detailed planning -5.7; actual P7 READY only after P6 source acceptance and integration. No new API/signature or execution approved here.

## 4. 위험/권리 및 계획 수용
[2 위험 추적](P6-RISK-TRACE.md), [F08/F09](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [보존](../../workflow/UPSTREAM-ARCHIVE-STATUS.md). F08 R04/R06/R07/I02/D03/D04/D05/B04/B06/B07/B08, F09 R07/I02/D03/B06, original G1/G2/G4/G5/G6/G8 retained. B04/B06/B07/B08 BLOCKED, conditional adoption not approved; dataset/vendor/runner/provider/artifact rights remain separate. R-03 G7/restore UNKNOWN and P5 YAML dependency restrictions unchanged. No risk closure.
5/5 independent plans, 90+14 groups, 2/2 risks and rights, P7 read/authority handoff. P0.8-5.6 DONE(계획), P0.8 10/16; next -5.7 P7.1 Control API [P7 상위](../P7-cockpit/implement_plan.md). Input CI SUCCESS; new head CI verify before next checkpoint. -5.9/-6/-7/-8 recheck retained. Actual P1 blocked until P0.8 accepted/integrated.
