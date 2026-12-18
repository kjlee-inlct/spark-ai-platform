# 5R-2B2 — P4 Gateway 원본 계승 및 Child 계획

상태: 계획 재평가 완료 / 구현 TODO / SOURCE_ONLY. 2026-12-18 KST. 입력 `cbf7963e49427ea9fbd936b1b8d3afda6729a366`, tree `1f2cd1cc58246c3c799fefed405c45dffb5c8610`, PR #11 Draft. [5R](SOURCE-FIRST-REASSESSMENT.md), [P1 gap](SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [P3 Runtime](SOURCE-FIRST-5R2B1-P3-RUNTIME.md), [caller](SOURCE-FIRST-5R1B3-CALLER-BOUNDARIES.md), [참고 비교](SOURCE-FIRST-5R1C-REFERENCE-ADOPTION.md), [P4 상위](../../P4-gateway/implement_plan.md), [수용](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [P5](SOURCE-FIRST-5R2B2-P5-REGISTRY.md). 기존 시험·ID·순서·권리 조건 대체 아님.

## 1. 실제 원본 확인 및 변경 경계

P4.1~4.5 계획 5/5 재조회. P4.1~4의 기존 source/test blob 5/6/3/4건(중복 포함), 18/18 SAME_BLOB(11 unique paths); P4.5는 이전 근거 재사용. 아래 대표 본문 직접 재조회, 나머지는 원 계획의 고정 줄/SA-06 기존 증거 이용. 실제 구현·전체 분기 감사/시험/외부 client 검증 아님.

| 현재 고정 source/test (경로 및 줄) | 확인된 기능과 최소 변경 |
|---|---|
| [keepalive-proxy.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/cbf7963e49427ea9fbd936b1b8d3afda6729a366/servers/keepalive-proxy.py#L1496-L1695) bc2de50ed1c94f623475da4e550037740924ba8d L1496–1695,10715–10782 | client key 및 upstream key/인증 구분, client route allowlist(legacy prefix), health/engine/shared key 예외. 기존 auth/transport 유지; managed용 exact role/route/immutable target, auth-before-body fail-closed 강화 필요. legacy exceptions는 그대로 운영 인증으로 승격 금지. |
| 같은 blob L1862–1945,4490–4510 | reasoning_effort, thinking.display의 기존 lane별 mapping 및 generation route 집합. 기존 기능을 새 translator/proxy로 전면 대체하지 않음; 대상 capability/engine/version/supported fields 명시, unsupported typed deny, opaque byte parity. |
| 같은 blob L5595–5604,8024–8084 | Ollama chat/generate NDJSON 및 SSE hold 제외, whole-line propagation, cut handling; regex done은 managed terminal 증거로 불충분. client allowlist는 /api/tags,/api/show도 명시하나 version/ps/embed 실제 backend 동작 및 facade coverage는 이번 확인 아님. |
| 같은 blob 원 P4.1/2의 L8366–8460,10418–10454,8110–8150 및 L6427–6509 | 기존 body/framing/aggregate budget, slow client spool, hold/keepalive/abort, SSE 구분을 근거로 재사용; 본 회차는 이 구간 이전 분석 대조만. |
| tests/test_proxy_door.py 87b84b8c762e451445e00bc6a6a07fd59f92077c L1–60; tests/test_proxy_tool_targets.py 38ddf486826a01ad4be1f3b496f4e60baf589d85 L1–55; tests/test_proxy_abort.py def241ffedf1e0b482a138bf0f30ca4fd887f327 L1–54 | 기존 door matrix, SSE tool test helper, abort 환경 격리 선언 직접 재조회. 실행하지 않음. 다른 legacy proxy/auth/service template 테스트 근거는 원 child 참조 유지. |

P1G-01/04/06 exact adapter/typed capability/비텍스트 role을 소비하고 P1.2 현재 합성 text 증거를 실제 지원으로 치환 금지. P3.3 ticket/lease/fair admission·P3.2 READY와 P4 transport는 별도 책임. 기존 22 lanes/29 targets, 신규 ds4 미채택, legacy listener/CLI/UX 및 회귀 유지. 기존 source를 중심으로 필요한 순수 경계만 분리; 별도 native proxy/manager daemon 또는 새로운 독립 GPU authority는 NEW 금지.

## 2. Child 구체 인계

| Child / 판단 | 구현 범위·선행·보존 및 원 그룹 |
|---|---|
| [P4.1](../../P4-gateway/P4.1-native-gateway/implement_plan.md) KEEP/EXTEND | 기존 proxy/auth/body budget/guard/hold/abort/connection ceiling 및 upstream dispatch 재사용. exact ingress/role/peer identity, typed admission ticket/lease transport/terminal evidence만 필요 분리. direct/legacy path와 managed admission 병렬화 금지, P3 authoritative generation 검증 후 한 번 dispatch. body read 이전 denied, queue cancellation vs abort/close 분리; NG-01~16, door/body_budget/client_keys/connection/hold/rejudge/abort/keepalive regressions. |
| [P4.2](../../P4-gateway/P4.2-openai-anthropic/implement_plan.md) KEEP/EXTEND | 기존 chat/messages/responses/count/stream/tool/media/reasoning mapping·guard 재사용. 명시 허용된 capability별 typed normalization, lossless opaque/non-target lane, unsupported media/field는 명시 거부. synthetic keepalive/done/usage/log는 실제 token/terminal 증거 아님; no tool 실행/hidden replay, exact lease/cancel. PA-01~18, responses_count/count_tokens/tool_targets/unread_media/keepalive/guard/rejudge/abort. |
| [P4.3](../../P4-gateway/P4.3-ollama-adapter/implement_plan.md) EXTEND | 기존 chat/generate NDJSON 전달과 tags/show route evidence 유지, 정확 version/tags/show/ps/chat/generate/embed schema/client pin 검증 후 부족한 read facade 및 typed mapping만 보강. top-level bounded NDJSON done/error parsing, EOF 불명확은 held/typed cut. /api/version 또는 metadata 응답만으로 READY 아님. keep_alive는 P3.4 정책/권한의 opt-in proposal, auto unload 금지. no ollama daemon/pull/create/delete/run. OL-01~18, 기존 keepalive/abort 및 새 protocol negatives. |
| [P4.4](../../P4-gateway/P4.4-litellm-integration/implement_plan.md) DEFER / OFF | Native 단독 수용 가능. 실제 차별 가치·exact version/artifact/권리/CVE/호환과 G2/G6 채택 게이트 후에만 optional outer auth/usage translation 후보. scoped identity 전달, no hidden fallback/retry/egress/secret log, P3 lease/authority 우회 금지. R-03 고정 본문 404/G7/B02/R09 유지, historic 비교만. llama-swap independent manager 금지. LGW-01~16, 미채택 이유/NOT_APPLICABLE_WITH_REASON는 PASS 아님. |
| [P4.5](../../P4-gateway/P4.5-gateway-acceptance/implement_plan.md) KEEP/EXTEND | NG16+PA18+OL18+LGW16=68 원 그룹 및 GA12=80 총 유지. 기존 proxy regression/격리 harness/manifest 우선. no-bypass, exact target/role/lease and terminal evidence, raw rewrite 금지, partial cut and abort/closed/unknown, immutable alias snapshot/active lease, denied optional effects. GA-01~12 및 원 variants; P9.1/2 전체 synthetic, P9.3/4/5 별도 승인 실제 client/engine/pressure/rollback, P9.6 evidence. |

## 3. 포트·권리·이관

- P3 → P4: immutable recipe/engine/plan/member/generation READY, scoped lease/dispatch token 및 deadline. P4는 authenticated request validation/payload transport/stream/abort 결과 전달만. EOF/HTTP200/log/health는 단독 release 증거 아님; ambiguous terminal은 P3 held/reconcile. P4는 DB/queue/admission/writer 자체 실행하지 않음. 이전 기존 proxy 동작의 measured scope 보존, migration P8 승인 후.
- P5 → P4: P1 RecipeProvider read-only resolve/get_by_digest, immutable snapshot의 alias→digest, ambiguous/stale/no proof typed deny. 새 alias revision은 다음 승인 요청에만, active lease 변경·fallback 금지. P5 catalog revision은 P3 READY가 아님. P4→P5 수용 인계는 read port/evidence 차원; Registry writer/의존 역순 도입 금지. P6 실제 호환/기능 proof, P7 제어 포트는 별도.
- 기존 SA-06/SA-02, F05/F06, P08-C01, R01-DELTA-04/05와 회귀/권리·P9 variant 조건 유지. R-02 external endpoint는 observe-only; R-03/LiteLLM 도입·복사·실행 없음. 기존 source의 실제 기능을 우선 사용, 무조건 새로운 package/endpoint 가정하지 않음.

## 4. 확인 결과/다음

입력 SHA의 CI [50202031233](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50202031233) FAILURE, policy job 154825451945: step 3~9 SUCCESS, Recipe 48/48, Engine 45/46(기존 test_catalog_does_not_import_or_execute_plugin_by_name mock setup AssertionError: dynamic import), 11/12 skipped. 이번 문서 변경에서 시험 재실행/제품 변경 없음. 5B-1 정정·exact CI, 5R-3 및 실제 착수 선행조건 유지. P4 5/5 계획 검토, P4 실제 TODO; P5 별도 상세. P1.2 4/6, NOT_CERTIFIED.
