# P9.3 — 승인된 실제 GB10 / Engine / API 기능 검증

상태 TODO / P0.8-5.9 부분 C 계획. 입력 f38d099171a41188ab4f8aa0b8910860018c9c21, PR #9 Draft, platform-ci 49830078029 SUCCESS. 실제 선행 P9.2 해당 범위 VERIFIED/통합 CI/READY. 예약 branch test/p9.3-gb10-engine, base develop, PR [P9.3] test: 승인된 GB10 및 Engine 시험. SOURCE_ONLY planning; 실제 branch, 장비 접근, 명령, 설치, 엔진, API 호출, 시험 모두 NOT_RUN.

## 1. 범위 및 책임
[P1.5 실행 인계](../../P1-core/P1.5-native-fusion/EXECUTION-TRANSFER-P8-P9.md)의 실제 모델/cache byte·선택 구성요소·Engine/Lane/alias 기능 판정은 P8.3의 exact 후보·승인/복구 준비 후 이 Task에서 범위별 별도 승인으로 수행한다. source-only CI나 P8.3 준비를 실기 PASS로 승격하지 않으며 현재 NOT_RUN이다.

[상위](../implement_plan.md), [P9.2](../P9.2-cpu-integration/implement_plan.md), [등록부 계약](../P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md), [실기 실행 계약](GB10-EXECUTION-CONTRACT.md), [P8.3 준비](../../P8-release/P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [게이트](../../../workflow/VERIFICATION-GATES.md). Single GB10 planning target, verify actual device/capacity/compatibility; no assumed model support. P9.3 functional only, P9.4 performance/stability, P9.5 full install/recovery, P9.6 final acceptance. P9.1/2 source/synthetic evidence not actual device PASS. Existing P1~P8 572 original groups, VL16 and IV22 remain intact. Actual variant/approval/limits to be resolved at execution, not automatically authorized by this plan.

## 2. 고정 project source 및 분석
8 distinct project blobs inspected at selected lines; inherited comments/measurements historical, upstream equivalence not yet verified.
| 고정 경로 / blob | 검토 결과 |
|---|---|
| [lanes/engine-preflight.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/f38d099171a41188ab4f8aa0b8910860018c9c21/lanes/engine-preflight.sh#L1-L65) / e0087ccea2029c0754867fb1420b5a9ae82f1f67 | Inherited bounded preflight, driver-held memory and beside mode; P3 authority and release proof must govern, no automatic restart bypass. |
| [lanes/flash-ats-check.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/f38d099171a41188ab4f8aa0b8910860018c9c21/lanes/flash-ats-check.sh#L1-L32) / d9f5e43919383884d2c241ee1a70908f204ae828 | Legacy unknown addressing mode exits 0 and delegates to engine; new ATS-required admission must fail closed. |
| [lanes/ple-table.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/f38d099171a41188ab4f8aa0b8910860018c9c21/lanes/ple-table.py#L1-L55) / 0dc953032a773a4019c4c8d39a5d5862a29016b8 | Plan/copy/mount operations differ; copy can remove owned old copies, prohibit implicit copy or cleanup. |
| [lanes/boxmem.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/f38d099171a41188ab4f8aa0b8910860018c9c21/lanes/boxmem.py#L1-L55) / 510af274be3da0048c212d9b0c6d81d41d958f26 | Memory class from MemTotal, not DMI label; historical thresholds not actual admission budgets. |
| [switch-model.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/f38d099171a41188ab4f8aa0b8910860018c9c21/switch-model.sh#L1-L65) / 2bc44c0102b505e117d60dc056b3b7416575848f | Live switch includes download/config/service effects; not a read-only or generic test command. |
| [tests/test_engine_health_no_generation.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/f38d099171a41188ab4f8aa0b8910860018c9c21/tests/test_engine_health_no_generation.py#L1-L40) / 36d185de832c1a444cc2693a27faf42fb4f94951 | Health must not trigger generation; separate semantic smoke and auth. |
| [tests/test_proxy_abort.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/f38d099171a41188ab4f8aa0b8910860018c9c21/tests/test_proxy_abort.py#L1-L65) / def241ffedf1e0b482a138bf0f30ca4fd887f327 | Abort identity and order, fake test is not hardware evidence. |
| [tests/test_engine_config_read_only.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/f38d099171a41188ab4f8aa0b8910860018c9c21/tests/test_engine_config_read_only.py#L1-L45) / f06044e4b994fcba44b4c13b64414bd87e9e3e26 | Read-only mount does not prove secret isolation; actual minimal mount scope needed. |
[SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-03](../../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md), [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA-07](../../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md), [SA-09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [원본 연결 요구](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). -6/-7 original repo/commit/path/blob/range and semantic trace pending. No third-party adoption.

## 3. 실행 순서 및 산출물
- [ ] Reconcile exact P9.2 integrated source, applicable original variants, P8.3 prepared manifest and P8.4 readiness, all blockers and approvals. Actual execution only after approved host, candidate, scope, limits, rollback and operator access.
- [ ] Observe approved local identity and baseline using read-only commands; do not turn missing observations into zero. Pre-existing verified candidate or separately approved prerequisite setup; no bypass of P9.5 full acceptance.
- [ ] For each supported approved variant, bind immutable engine/recipe/model/tokenizer and actual capabilities; use P3 authority to admit/load/readiness, verify semantic smoke, API/protocol/security and bounded cancel/stop/release. No unsupported substitution or unauthorized external request.
- [ ] Verify actual terminal and release, protected resource state, effect scope, abort/recovery receipts and exact evidence. Actual faults only separately scoped; synthetic failures from P9.2 not replayed destructively.
- [ ] Record ledger with actual counts, missing evidence, prior failure and impact/rerun. Fix owned source through non-force Git workflow, rerun approved affected trials only. P9.4 readiness and P9.5 unresolved setup/recovery handoff. No actual release or certification.
Planned logical assets: versioned trial manifest and redacted ledger, tests/contract/test_gb10_trial_manifest.py (synthetic only), reviewed actual scenario command manifest bound to final product P3/P4/P7 interface. No new executable created in P0.8. Exact future CLI/API routes and budgets verified against integrated contracts at actual start.

## 4. GV22 실기 검증 그룹 (NOT_RUN)
| ID | 검증 | 부정/차단 |
|---|---|---|
| GV-01 | candidate and approval identity | missing or expired approval / changed SHA blocks |
| GV-02 | actual device and OS/driver/CUDA/container inventory | unknown capability remains UNKNOWN |
| GV-03 | protected resource/owner/lease baseline | foreign/unknown state prevents mutation |
| GV-04 | verified installed candidate or separately approved setup | missing candidate blocks, no automatic installer |
| GV-05 | engine/model/tokenizer/recipe digest and rights | wrong revision, blocked rights or silent fallback denied |
| GV-06 | UMA accounting and admission | unknown/stale/headroom deficit blocks |
| GV-07 | ATS-required capability | HMM/None/N/A/timeout/ambiguous mode denies admission |
| GV-08 | PLE artifact and mount identity | wrong replacement/hash/mapping or unapproved copy denied |
| GV-09 | native/engine capability matrix | unsupported variant explicit, no substitute |
| GV-10 | single runtime authority and lifecycle | second owner or unexpected restart blocks |
| GV-11 | load/start/readiness and target identity | wrong target or timeout fails |
| GV-12 | health non-generation and auth | unauthorized generation or leaked credential fails |
| GV-13 | semantic smoke and bounded token generation | empty/corrupt/wrong output fails |
| GV-14 | protocol streaming and error mapping | unexpected event/order/cross-request leakage fails |
| GV-15 | request cancellation and terminal state | abort/close ordering, stale request or residual work fails |
| GV-16 | gateway/control/CLI/UI parity and bypass | direct unauthorized effect or wrong scope fails |
| GV-17 | configuration and minimal mount protection | write capability or foreign secret exposure fails |
| GV-18 | stop/drain/release proof | driver-held/unknown memory blocks next start |
| GV-19 | bounded transition and previous generation | no unapproved fault or automatic fallback |
| GV-20 | abort and recovery escalation | loss of access/ownership/telemetry => stop and operator |
| GV-21 | actual evidence and historical failure separation | missing/mixed/stale receipt cannot pass |
| GV-22 | P9.4/P9.5 handoff | performance and full recovery not certified here |
GV22 are new validation groups separate from original groups. [실기 계약](GB10-EXECUTION-CONTRACT.md) defines commands, route and effects. Hardware actual PASS requires observed evidence, not planned test IDs.

## 5. 수용 및 차단
All applicable original P9.3 and GV variants accepted on exact candidate/device scope, required measurements and no unauthorized effects or mandatory unresolved failures. Unsupported variant only NOT_APPLICABLE with reviewed contract evidence; required unsupported capability BLOCKED. Approval or environment missing => BLOCKED, current actual NOT_RUN. Original 88 risks and 24 candidates, F01/F11/F12 and G1~G8 preserved; R-03 G7/restore UNKNOWN, B01/B03/B08 restrictions unchanged. No generalization to untested lane/device, no release/main/tag/operational certification. P9.4 READY only on exact integrated CI and accepted functional scope plus independent performance approval. Next P9.4 plan, -5.9 unchecked.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md): P8 approved trial manifest와 기존 engine-preflight/flash-ats/boxmem/switch/health-no-generation boundaries; unknown ATS-required fail closed, no health-only readiness, P3 exact lease/generation/owned terminal; P1 composite/nontext separate proof. GV22, actual separately approved; no real GPU now. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
