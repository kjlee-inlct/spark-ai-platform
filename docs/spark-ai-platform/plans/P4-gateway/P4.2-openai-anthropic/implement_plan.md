# P4.2 — OpenAI / Anthropic Protocol

상태 TODO / P0.8-5.4 부분 B 계획. 입력 ee29724e6dbc7c3ecb28f616747d14cdf7eda1fe, PR #9 Draft, platform-ci 49705167481 SUCCESS. 선행 P4.1 SOURCE_VERIFIED/통합 CI 및 READY. 예약 branch feat/p4.2-openai-anthropic, PR [P4.2] feat: OpenAI 및 Anthropic 계약, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표·범위
[상위 P4](../implement_plan.md), [P4.1 Native Gateway](../P4.1-native-gateway/NATIVE-GATEWAY-CONTRACT.md), [P3 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [GATEWAY](../../../contracts/GATEWAY.md), [ENGINE](../../../contracts/ENGINE.md), [RECIPE](../../../contracts/RECIPE.md), [C-06](../../../research/comparisons/GATEWAY-COMPARISON.md), [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md).
목표: stable gateway에서 OpenAI chat/completions, responses, embeddings/model-list 및 Anthropic messages/count_tokens의 명시된 subset, protocol별 streaming/error/tool/media/reasoning/usage semantics와 engine/model/revision별 capability table. 기본 chat/messages 경로 우선, 기타 경로는 검증된 capability에 한해 opt-in. P4.1 auth/limits/route/transport/lease 유지; P3 authority가 exact target/dispatch/terminal을 소유. Native pass-through 우선, 변환은 명시된 lossless 또는 검증된 bounded mapping만. full OpenAI/Anthropic API 호환, cloud provider 호출, 파일/배치/저장 대화/서버 tool 실행, 외부 SDK/서비스 신규 도입 아님. Ollama P4.3, optional LiteLLM P4.4, 전체 P4.5, 실제 서비스 P8, 실제 호환성 P9. 이번 계획은 현재 고정 repo 소스와 기존 계약 기준이며 공식 API 최신 명세/SDK 전수 재검증은 실제 구현 전 exact revision/reference로 별도 고정한다. 모든 지원 상태 계획 후보/NOT_RUN.

## 2. 고정 소스 근거
| 경로 / blob | 직접 확인 줄 및 해석 |
|---|---|
| servers/keepalive-proxy.py / bc2de50ed1c94f623475da4e550037740924ba8d | 1862–1945: reasoning_effort 이동/중복 우선, thinking.display 제거 등 legacy mapping; 2296–2338: logprob ceiling/escaped key; 2776–2813: Messages count/tool_result media; 2863–2886: Responses input/history/media count, tool 중복 포함 근거(정확 count 재검증); 6427–6509: dialect별 keepalive, synthetic chat chunk, Responses before/after created 및 Codex 예외. managed는 verified capability/mapping 없으면 거부, legacy parity 유지 |
| tests/test_proxy_responses_count.py / 5ebd8960a2a5e83109ac7a732eba21f9fb601509 | 1–60: fake tokenize and responses count, synthetic media |
| tests/test_proxy_count_tokens.py / 0df2ff624cd70078e7ff2ccaff79b1d2ef1091ce | 1–65: count-only path vs generation pool, fake engine |
| tests/test_proxy_keepalive.py / 07b06d25414fb2786e43de60495058e591bbb046 | 1–65: prefill silence/gap/cut/nonstream fake, SSE corruption regression |
| tests/test_proxy_tool_targets.py / 38ddf486826a01ad4be1f3b496f4e60baf589d85 | 1–55: split tool args, SSE dialects, content passthrough and journal redaction; no actual tool execution |
| tests/test_proxy_unread_media.py / c32f6c3814eacd5419506ee5f8e49f52035549c0 | 1–55: unsupported document/image nested in tool_result, legacy text fallback; managed explicit rejection absent approved conversion |
6 고정 source/test blob 지정 구간 직접 검토. P4.1 auth/body/guard/stream/abort 및 P3 hold/rejudge source evidence 재사용. 전체 함수 분기·현행 외부 API/실기 호환 검증 아님. 소스 주석의 historical measurement는 주장 범위 보존, 이번 실측 아님. P08-C01 raw rewrite 및 unsupported silent rewrite 금지. 

## 3. 예정 모듈 및 계약
[OPENAI-ANTHROPIC-CONTRACT.md](OPENAI-ANTHROPIC-CONTRACT.md): route/field/capability, native vs translation, tool/media/reasoning/count/error/SSE/terminal.
| 예정 파일 | 책임 |
|---|---|
| gateway/adapters/openai.py, openai_schema.py, openai_stream.py | exact route/typed request, chat/completions/responses/embeddings/model list, SSE validation |
| gateway/adapters/anthropic.py, anthropic_schema.py, anthropic_stream.py | messages/count_tokens, version/beta header, content block/SSE |
| gateway/adapters/capabilities.py, mapping.py, errors.py | immutable per recipe/engine/protocol revision feature table, explicit translation and typed errors |
| gateway/adapters/ports.py, gateway/native/route.py (확장) | P4.1 port binding, exact auth/role/route dispatch; no bypass |
| tests/unit/test_openai_adapter.py, test_anthropic_adapter.py, test_protocol_capabilities.py, test_protocol_stream.py | schema/mapping/SSE/negative and fake receipts |
| tests/contract/test_openai_anthropic_contract.py, tests/fixtures/p4/openai/, tests/fixtures/p4/anthropic/ | synthetic request/response/event examples, capability matrix and client parser compatibility |
기존 proxy/test 보호; actual paths/types from P4.1 at implementation. Standard library first, SDK matrix only isolated pinned versions and rights approval, no real cloud/network requests or API keys. 
- [ ] P4.1 integrated/READY, F05/SA-06/rights, fixed official API version/ref and client compatibility evidence, current engine capability identity check.
- [ ] typed OpenAI/Anthropic route/field/media/tool/usage schemas and immutable capability matrix; unsupported explicit.
- [ ] native mapping or documented bounded conversion; count/guard exact target with separate backend authorization and lease; P08-C01 protection.
- [ ] incremental SSE parser/adapter state, keepalive/error/terminal evidence, scoped cancel, no silent replay; P4.1 common port.
- [ ] minimum tests/legacy affected regression/CI/review/P9 register, P4.3 Ollama handoff and later P4.5 trace.

## 4. 시험 명세 (NOT_RUN)
PA-01~18 신규 계획 그룹, NG16 유지. P9.1/2 전체 variant, P9.3 separately approved real API/engine/client capability, P9.4 long stream/pressure/latency, P9.5 migration.
| ID | 원 시험 조건 / 합격 | 최소 대표 |
|---|---|---|
| PA-01 | exact OpenAI routes/method/auth/model list and unsupported API | unlisted path denied before dispatch |
| PA-02 | Anthropic messages/count version/beta/auth and role | unsupported beta/version denied, no credential leak |
| PA-03 | typed chat/completions roles/content/sampling/stop/limits/unknown field | invalid type/unknown semantic field denied |
| PA-04 | Responses input/instructions/items and stateful references/background/storage unsupported | no history invention or hidden request |
| PA-05 | Messages system/content blocks/tool_result/thinking/version | preserve order and IDs, unsupported block denied |
| PA-06 | exact capability per recipe/revision/engine/protocol; stale/unknown, same alias changed | unsupported field/route blocked |
| PA-07 | native vs structured mapping, nested opaque data/escaped key/duplicate JSON, P08-C01 | text-only conversion scope, tool arguments/metadata unchanged |
| PA-08 | tools/tool_choice/parallel calls/IDs/partial JSON/delta and result correlation | no tool execution, distinct IDs preserved |
| PA-09 | reasoning/thinking semantics/budget/effort/display/logprobs | no silent deletion/clamp/unsupported output |
| PA-10 | media text/image/audio/video/document, nested content, URI/base64 bounds | no external fetch, unsupported modality explicit |
| PA-11 | count/usage/tokenizer/template/overhead/cache/unknown, count-only over generation ceiling | exact count or unsupported; no fake exact count |
| PA-12 | embeddings/batch/dimensions/index/output usage, capability | verified subset only, no text generation fallback |
| PA-13 | OpenAI chat/completions SSE partial UTF8/order/finish/[DONE]/usage | legal stream events, no false terminal |
| PA-14 | Responses SSE created/delta/completed/failed/incomplete and pre-created heartbeat | state machine/sequence valid, no synthetic created |
| PA-15 | Anthropic SSE start/block start/delta/stop/message_delta/stop/ping/error | valid block ordering, incremental tool args |
| PA-16 | nonstream/SSE error pre/post headers, HTTP status, retry hints, no raw backend secrets | dialect envelope, incomplete not success |
| PA-17 | disconnect/abort/hold/restart/lease terminal evidence, stale generation | no double close/replay; unknown held |
| PA-18 | client parser/legacy proxy parity, cross-protocol isolation, unsupported mappings | fake SDK-like client sees intended bytes/events; no actual cloud |
예정 isolated repo root Python 3.12 stdlib/tempdir/fake clock/upstream/authority, bounded localhost fake only, PYTHONDONTWRITEBYTECODE=1, 120s/명령. `python3 -m unittest discover -s tests/unit -p 'test_openai*.py' -v`, 동일 형식 test_anthropic*, test_protocol*, `python3 -m unittest discover -s tests/contract -p 'test_openai_anthropic_contract.py' -v`, relevant P4.1/P3 port/lease/NG checks; affected legacy candidates `python3 tests/test_proxy_responses_count.py`, test_proxy_count_tokens.py, test_proxy_keepalive.py, test_proxy_tool_targets.py, test_proxy_unread_media.py, test_proxy_guard.py, test_proxy_llamacpp_guard.py, test_proxy_rejudge_after_hold.py, test_proxy_abort.py (actual safe selector and path review), `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. Minimum PA representatives + changed relevant safety/contract/regression, exact selector/count/rc/env/SHA/expected/actual/evidence, ID+variant+destination. nonempty PASS and forbidden-effect spies 0; relevant FAIL/missing mandatory check BLOCKED. Actual protocol/client/engine proof remains NOT_RUN.

## 5. 위험·권리·수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [등록부](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [기능](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). F05 R02/I02 G1/G6; F06 optional integration outside P4.2, I02/D01/B01/B08 and G1/G2/G6/G8 retained. SA06-F02/F05→PA01/02/06/16, F03/F04→PA10/13~18 with P7 relay ownership retained; F07/SA02-F12→PA06/16/17; SA01-F10/SA09-F05→PA01/02/08/10/18, no external endpoint/token or tool effect. P08-C01/R01-DELTA-05→PA07/09/10/18 structured mapping, original raw rewrite blocked; R01-DELTA-04→PA13~17 bounded stream close/terminal. P4.5 traces all 10 original P4 risk IDs. B01/B08, R09 G7/R-03 restore UNKNOWN remain. No external code/SDK/dependency adoption or service changes. 
수용: supported subset matrix, request validation/typed error, exact target+lease/terminal, SSE/usage/tool/media/reasoning semantics, no hidden rewrite or replay, P4.1 safety and affected legacy checks, mandatory tests/CI/review/SA/P9 register. Git owned non-force revert; actual listener/credential/service migration P8. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). 다음 P0.8-5.4 부분 C P4.3 Ollama Adapter, P4 계획 2/5(34 그룹), P0.8 7/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B2 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P4-GATEWAY.md): 기존 lane별 reasoning/tool/media/count/SSE mapping 및 keepalive 재사용. P1G-04/06 capability별 typed allowlist, opaque/non-target parity와 unsupported explicit refusal, 실제 tool 실행/hidden replay/false terminal 금지. PA18 및 기존 회귀 유지. 실제 TODO, 선행 조건/기존 체크박스/수용 기준 불변.
