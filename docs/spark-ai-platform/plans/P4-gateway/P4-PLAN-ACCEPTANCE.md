# P4 — P0.8-5.4 계획 수용 및 P9 추적

계획 범위 수용 / P4 및 5 child 실제 TODO. 입력 13732f339749a4caa546c5d58c0ed4b5ae561597, PR #9 Draft, platform-ci 49722329578 SUCCESS. [상위](implement_plan.md), [공통 규칙](../P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 제품/fixture/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 5/5 child 및 의존
| Child / 선행 | 상세 계획 및 계약 | 실제 |
|---|---|---|
| P4.1 / P3 | [Native](P4.1-native-gateway/implement_plan.md), [계약](P4.1-native-gateway/NATIVE-GATEWAY-CONTRACT.md); auth/route/transport/lease | TODO |
| P4.2 / P4.1 | [OpenAI/Anthropic](P4.2-openai-anthropic/implement_plan.md), [계약](P4.2-openai-anthropic/OPENAI-ANTHROPIC-CONTRACT.md); capability/SSE/structured semantics | TODO |
| P4.3 / P4.2 | [Ollama](P4.3-ollama-adapter/implement_plan.md), [계약](P4.3-ollama-adapter/OLLAMA-ADAPTER-CONTRACT.md); metadata/NDJSON/keep_alive | TODO |
| P4.4 / P4.3 | [LiteLLM](P4.4-litellm-integration/implement_plan.md), [계약](P4.4-litellm-integration/LITELLM-INTEGRATION-CONTRACT.md); optional OFF/rights/native-only | TODO |
| P4.5 / P4.4 | [통합 수용](P4.5-gateway-acceptance/implement_plan.md); harness/manifest/P5 handoff | TODO |
P3 actual SOURCE_VERIFIED + integration CI + READY→P4.1→4.2→4.3→4.4→4.5→P5 actual READY. 기존 예약 branch/PR 유지, 실제 미생성. P4 umbrella 별도 PR 없음.

## 2. 원 68 + GA12 = 80개 시험 그룹
고정 입력 child 표 원 68/68 ID/순서/고유성을 정적 대조. 원 조건과 최소 검사 기준은 각 소유 계획 표가 기준. 아래는 ID/책임/P9 목적지 인덱스, 실제 결과 아님.
| ID | 책임 | P9 목적지 |
|---|---|---|
| NG-01 | P4.1 | P9.1/2 |
| NG-02 | P4.1 | P9.1/2 |
| NG-03 | P4.1 | P9.1/2 |
| NG-04 | P4.1 | P9.1/2 |
| NG-05 | P4.1 | P9.1/2 |
| NG-06 | P4.1 | P9.1/2 |
| NG-07 | P4.1 | P9.1/2 |
| NG-08 | P4.1 | P9.1/2 |
| NG-09 | P4.1 | P9.1/2 |
| NG-10 | P4.1 | P9.1/2 |
| NG-11 | P4.1 | P9.1/2 |
| NG-12 | P4.1 | P9.1/2 |
| NG-13 | P4.1 | P9.1/2 |
| NG-14 | P4.1 | P9.1/2 |
| NG-15 | P4.1 | P9.1/2 |
| NG-16 | P4.1 | P9.1/2 |
| PA-01 | P4.2 | P9.1/2 |
| PA-02 | P4.2 | P9.1/2 |
| PA-03 | P4.2 | P9.1/2 |
| PA-04 | P4.2 | P9.1/2 |
| PA-05 | P4.2 | P9.1/2 |
| PA-06 | P4.2 | P9.1/2 |
| PA-07 | P4.2 | P9.1/2 |
| PA-08 | P4.2 | P9.1/2 |
| PA-09 | P4.2 | P9.1/2 |
| PA-10 | P4.2 | P9.1/2 |
| PA-11 | P4.2 | P9.1/2 |
| PA-12 | P4.2 | P9.1/2 |
| PA-13 | P4.2 | P9.1/2 |
| PA-14 | P4.2 | P9.1/2 |
| PA-15 | P4.2 | P9.1/2 |
| PA-16 | P4.2 | P9.1/2 |
| PA-17 | P4.2 | P9.1/2 |
| PA-18 | P4.2 | P9.1/2 |
| OL-01 | P4.3 | P9.1/2 |
| OL-02 | P4.3 | P9.1/2 |
| OL-03 | P4.3 | P9.1/2 |
| OL-04 | P4.3 | P9.1/2 |
| OL-05 | P4.3 | P9.1/2 |
| OL-06 | P4.3 | P9.1/2 |
| OL-07 | P4.3 | P9.1/2 |
| OL-08 | P4.3 | P9.1/2 |
| OL-09 | P4.3 | P9.1/2 |
| OL-10 | P4.3 | P9.1/2 |
| OL-11 | P4.3 | P9.1/2 |
| OL-12 | P4.3 | P9.1/2 |
| OL-13 | P4.3 | P9.1/2 |
| OL-14 | P4.3 | P9.1/2 |
| OL-15 | P4.3 | P9.1/2 |
| OL-16 | P4.3 | P9.1/2 |
| OL-17 | P4.3 | P9.1/2 |
| OL-18 | P4.3 | P9.1/2 |
| LGW-01 | P4.4 | P9.1/2 |
| LGW-02 | P4.4 | P9.1/2 |
| LGW-03 | P4.4 | P9.1/2 |
| LGW-04 | P4.4 | P9.1/2 |
| LGW-05 | P4.4 | P9.1/2 |
| LGW-06 | P4.4 | P9.1/2 |
| LGW-07 | P4.4 | P9.1/2 |
| LGW-08 | P4.4 | P9.1/2 |
| LGW-09 | P4.4 | P9.1/2 |
| LGW-10 | P4.4 | P9.1/2 |
| LGW-11 | P4.4 | P9.1/2 |
| LGW-12 | P4.4 | P9.1/2 |
| LGW-13 | P4.4 | P9.1/2 |
| LGW-14 | P4.4 | P9.1/2 |
| LGW-15 | P4.4 | P9.1/2 |
| LGW-16 | P4.4 | P9.1/2 |
| GA-01 | P4.5 | P9.2 |
| GA-02 | P4.5 | P9.2 |
| GA-03 | P4.5 | P9.2 |
| GA-04 | P4.5 | P9.2 |
| GA-05 | P4.5 | P9.2 |
| GA-06 | P4.5 | P9.2 |
| GA-07 | P4.5 | P9.2 |
| GA-08 | P4.5 | P9.2 |
| GA-09 | P4.5 | P9.2 |
| GA-10 | P4.5 | P9.2 |
| GA-11 | P4.5 | P9.2 |
| GA-12 | P4.5 | P9.1/2 |
P9.3 separately approved actual protocol/engine/client/identity and optional selected artifact (NG-01~04/07~10/12~16, PA-01~18, OL-01~18, LGW-02~12/14~16 if adopted, GA-01~10); P9.4 pressure/latency/stream/overhead (NG-05/10~13, PA-13~17, OL-09~13/15, LGW-06/11~15, GA-06~09); P9.5 migration/restore/rollback (NG-01/04/08/15/16, OL-14~18, LGW-01/05/15/16, GA-01/03/09~11). P9.6 final evidence/affected rerun. Exact actual variant mapping in -5.9/-6 and implementation. Optional non-adoption retains original IDs and documented NOT_APPLICABLE_WITH_REASON (not PASS), blocked rights not waived. Mandatory native and disabled-path tests retained. All groups planned/NOT_RUN. Minimum checks: child representatives + GA12 + affected safety/contract/regression. Actual manifest ID+variant+destination/command/env/SHA/selector/count/rc/expected/actual/scope/approval/rights/reason. No fake or upstream claim substitutes for actual result.

## 3. Cross-phase boundary
| 경계 | 계획 대조 |
|---|---|
| P1→P4 | RecipeProvider immutable digest and engine/route capability, typed unknown/unsupported and structured guard |
| P2/P3→P4 | single UMA/reservation and sole P3 authority; exact admission/one-use dispatch, scoped terminal; no direct lifecycle or settlement |
| P4.1→P4.2/3 | auth-before-body and bounded transport/error/identity; protocol-specific SSE vs NDJSON/nonstream; no raw rewrite/generic fallback |
| P4.4→P4.5 | native-only independent; OUTER_APPROVED only exact rights/identity/security, no second authority; optional non-adoption not native blocker |
| P4→P5 | P1 RecipeProvider read contract consumed; P5 durable registry implements compatible read port with immutable revision/digest/capability, principal visibility/provenance. Alias resolved once and pinned per request; existing lease/READY generation unchanged by Registry writes. /tags, /show and model list read-only; /ps P3/P2 fresh projection, no installed=resident; no pull/create/delete/activate through inference. No reverse concrete P5 dependency. Missing data typed unavailable, not synthetic empty. P5.1~4 actual writer/atomic activation/ownership/read refs retained |
| P4→P6/7/8 | redacted identity-bound evidence/usage for Lab; approved control/metadata for P7; actual bind/TLS/credential/network/migration/rollback P8/P9 approval |
P3 manual/exclusive and scoped pin/TTL preserved. No lease completion from transport close/HTTP alone. Actual external version/client capability fixed before implementation; unsupported explicit. At P4.5 actual end evaluate P5 plan, record merge basis before merge, verify develop SHA/CI/delta and P5 READY.

## 4. Risk / rights
[10 existing risk trace](P4-RISK-TRACE.md), [기능](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md), [ADR-0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0004](../../adr/ADR-0004-NATIVE-GATEWAY.md).
| 기능 | 검증 | 후보/게이트 및 상태 |
|---|---|---|
| F05 | NG16, PA18, OL18, GA-01~08/10~12 | R02/I02; G1/G6; actual protocol/deployment unverified |
| F06 | LGW16, GA-01/03/07~09/11/12 | I02/D01/B01/B08; G1/G2/G6/G8; default OFF, artifact/rights unknown, actual adoption blocked, Enterprise excluded |
R09/G7 and R-03 restore UNKNOWN retained. No external source/dependency adopted. P08-C01/R01-DELTA-05 structured mapping NG-07/PA-07/09/10/OL-05/06/LGW-07/11/GA-05; R01-DELTA-04 bounded stream NG-11~13/PA-13~17/OL-09~12/LGW-11/12/GA-06~08. Original raw rewrite blocked; no copied external test/workflow. Risk/rights register unchanged.

## 5. 계획 수용
5 child independent plans with source/paths/contracts/commands/rollback, 68+12 IDs, risk 10/10 and F05/F06 rights, P5 read port, static checks/status/index/log. Input CI SUCCESS; new head CI checked before next checkpoint. P0.8-5.4 DONE(계획), P0.8 8/16; next -5.5 P5.1 Registry, [P5 상위](../P5-registry/implement_plan.md). -5.9/-6/-7/-8 recheck retained, actual P1 blocked until P0.8 accepted/integrated.
