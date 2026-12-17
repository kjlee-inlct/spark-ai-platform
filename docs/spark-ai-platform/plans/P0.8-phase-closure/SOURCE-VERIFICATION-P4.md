# P0.8-7 B4 — P4 원본 및 분석 근거 검증

상태 VERIFIED_WITH_LIMITATIONS (계획 근거). 입력 fccce91a684b7ba76fe05a8a27a9ca47f6abbb81, platform-ci 49949932318 SUCCESS. [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [P4 계획 수용](../P4-gateway/P4-PLAN-ACCEPTANCE.md). SOURCE_ONLY. 구현/fixture/실제 시험 NOT_RUN.

## 1. 고정 객체 및 초기 계획 pin

6개 계획과 전용 근거를 읽고 GitHub recursive tree(비절단)에서 repo/ref/path별 blob을 확인했다. A=d4d82c196e378133670f1c8825537845974c0ce5, B=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D=a47d58b0dd645dc72017585537817e51cc4747fd, Studio=6062680394b43e487a175c55c877350929fad2b6. URL 발생 수와 고유 repo/ref/path는 별개로 집계한다.

| 근거 문서 | URL 발생 | 접근/blob 확인 | UNKNOWN | 상대 경로 |
|---|---:|---:|---:|---:|
| [P4](../P4-gateway/SOURCE-REFERENCES.md) | 31 | 27 | 4 | 32 |
| [P4.1](../P4-gateway/P4.1-native-gateway/SOURCE-REFERENCES.md) | 32 | 30 | 2 | 27 |
| [P4.2](../P4-gateway/P4.2-openai-anthropic/SOURCE-REFERENCES.md) | 25 | 24 | 1 | 27 |
| [P4.3](../P4-gateway/P4.3-ollama-adapter/SOURCE-REFERENCES.md) | 13 | 11 | 2 | 27 |
| [P4.4](../P4-gateway/P4.4-litellm-integration/SOURCE-REFERENCES.md) | 20 | 15 | 5 | 27 |
| [P4.5](../P4-gateway/P4.5-gateway-acceptance/SOURCE-REFERENCES.md) | 42 | 39 | 3 | 27 |
| 합계 | 163 | 146 | 17 | 167 |

고유 48 중 43 확인: R-01 14경로 A=B=D(42 repo/ref/path), Studio 1, R-03 5 UNKNOWN. 선언 blob과 tree 불일치 0, 상대 경로 누락 0. SAME_BLOB은 객체 동일성이지 protocol/보안/운영 적합성 판정이 아니다. P4.1 입력 32908dda0dfbaefb97b2b023c172eb9b4e466b2d 5쌍, P4.2 ee29724e6dbc7c3ecb28f616747d14cdf7eda1fe 6쌍, P4.3 53bc1f7e5f7fbbaf994c18daf8b6b18ee2a5b2a4 3쌍, P4.4 5133ac06625db09faaeb6ae108f9655c18dadd03 4쌍을 각각 초기 tree와 대조(18 직접, 중복 포함). P4.5 13732f339749a4caa546c5d58c0ed4b5ae561597의 14 상속 경로도 D와 일치. 모두 비절단.

## 2. 기존 고정 구간 직접 확인

중복 blob/anchor를 제거한 18개 지정 구간을 A 또는 Studio에서 직접 읽어 blob을 대조했다. 동일 blob의 B/D는 반복 본문 조회하지 않았다. 반환 마지막 빈 줄을 제외할 경우 일부 구간의 표시 줄 수가 1 감소하므로 원문 anchor 자체를 변경하지 않는다.

| 직접 고정 줄 | blob | 책임 및 관찰 |
|---|---|---|
| [servers/keepalive-proxy.py:L1496–1567](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L1496-L1567) | bc2de50ed1c94f623475da4e550037740924ba8d | NG/LGW key map, fail-start, client/upstream 구분 |
| [servers/vllm_engine_auth.py:L23–64](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/vllm_engine_auth.py#L23-L64) | 551098e29beb6a9fb8cf9fa9d31941cf84b5ddbe | digest 및 constant-time, middleware≠격리 |
| [systemd/qwen38-keepalive.service.template:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/systemd/qwen38-keepalive.service.template#L1-L65) | ea00d466fe47f611cb97028077b47da82327108a | hold, memory cap, unit 설정/설치 구분 |
| [tests/test_proxy_door.py:L1–60](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_door.py#L1-L60) | 87b84b8c762e451445e00bc6a6a07fd59f92077c | auth matrix harness |
| [tests/test_proxy_body_budget.py:L1–55](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_body_budget.py#L1-L55) | 559970f0b93e0f66db9354e47148ca9c53516ccc | fake engine, body budget harness |
| [tests/test_proxy_keepalive.py:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_keepalive.py#L1-L65) | 07b06d25414fb2786e43de60495058e591bbb046 | silence/cut, SSE harness |
| [tests/test_proxy_abort.py:L1–60](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_abort.py#L1-L60) | def241ffedf1e0b482a138bf0f30ca4fd887f327 | abort/rid harness |
| [tests/test_proxy_rejudge_after_hold.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_rejudge_after_hold.py#L1-L85) | f07ea9150d80613370c0f1edc8c681a18084e68e | hold 중 lane 변경, 재판정 |
| [tests/test_proxy_hold.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_hold.py#L1-L85) | 959383a2360950b281f05c4d2782315ae37859bd | engine down/hold harness |
| [tests/test_proxy_connection_ceiling.py:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_connection_ceiling.py#L1-L65) | eca0bf4ffb42809e78c22b7159d5d547c64fc3b3 | connection ceiling harness |
| [tests/test_proxy_responses_count.py:L1–60](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_responses_count.py#L1-L60) | 5ebd8960a2a5e83109ac7a732eba21f9fb601509 | fake tokenize 및 media |
| [tests/test_proxy_count_tokens.py:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_count_tokens.py#L1-L65) | 0df2ff624cd70078e7ff2ccaff79b1d2ef1091ce | count-only 및 generation pool |
| [tests/test_proxy_tool_targets.py:L1–55](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_tool_targets.py#L1-L55) | 38ddf486826a01ad4be1f3b496f4e60baf589d85 | dialect별 fragmented tool frame |
| [tests/test_proxy_unread_media.py:L1–55](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_unread_media.py#L1-L55) | c32f6c3814eacd5419506ee5f8e49f52035549c0 | legacy media fallback |
| [servers/keepalive-proxy.py:L1862–1945](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L1862-L1945) | bc2de50ed1c94f623475da4e550037740924ba8d | legacy reasoning mapping |
| [servers/keepalive-proxy.py:L8024–8084](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L8024-L8084) | bc2de50ed1c94f623475da4e550037740924ba8d | NDJSON whole-line relay |
| [servers/keepalive-proxy.py:L1496–1565](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L1496-L1565) | bc2de50ed1c94f623475da4e550037740924ba8d | LGW key 경계 |
| [server.py:L2240–2355](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/server.py#L2240-L2355) | 0c79b978202f13e216a42eb00d53d4166e4c2152 | active runner routing, force thinking/relay; REFERENCE/INDEPENDENT |

## 3. 추가 본문 및 기존 시험 assertion

추가 proxy 17 구간을 동일 blob에서 직접 조회하였다. 아래는 정확 줄을 갖는 계획 의미 검토이며 전체 함수/분기 감사가 아니다.

- NG/LGW: [servers/keepalive-proxy.py:L8366–8460](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L8366-L8460), [servers/keepalive-proxy.py:L10715–10782](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L10715-L10782), [servers/keepalive-proxy.py:L1583–1628](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L1583-L1628), [servers/keepalive-proxy.py:L1664–1695](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L1664-L1695) — route/role wall, operator stop 별도, 인증 후 body; legacy open exception 및 prefix는 managed 권한 정책의 자동 승계가 아니다. [servers/keepalive-proxy.py:L10418–10454](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L10418-L10454) aggregate body 및 small-body 예외; [servers/keepalive-proxy.py:L10093–10170](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L10093-L10170) pool/floor 및 pair takeover; [servers/keepalive-proxy.py:L8110–8150](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L8110-L8150) slow client backpressure/abort. P3 exact generation/lease와 positive terminal proof가 별도이다.
- PA: [servers/keepalive-proxy.py:L2296–2338](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L2296-L2338) logprob ceiling/escaped field, [servers/keepalive-proxy.py:L2776–2813](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L2776-L2813) Messages media count, [servers/keepalive-proxy.py:L2863–2886](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L2863-L2886) Responses history/item reference 불확실 분기, [servers/keepalive-proxy.py:L6427–6509](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L6427-L6509) dialect keepalive. 기존 legacy rewrite를 managed raw rewrite로 그대로 이식하지 않는다(P08-C01). capability/typed mapping, 오류 및 실제 공식 API 버전 고정 필요.
- OL: [servers/keepalive-proxy.py:L3420–3423](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L3420-L3423), [servers/keepalive-proxy.py:L4497–4500](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L4497-L4500), [servers/keepalive-proxy.py:L5595–5604](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L5595-L5604) legacy route/hold 분리; [servers/keepalive-proxy.py:L5982–5982](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L5982-L5982) regex 기반 done 후보와 [servers/keepalive-proxy.py:L1425–1443](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L1425-L1443), [servers/keepalive-proxy.py:L9699–9723](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L9699-L9723) internal marker/death/line 경계. 새 OL은 typed top-level done, partial/UNKNOWN 처리, 정확 모델 lease 및 권한 분리. SSE 시험으로 NDJSON 적합성을 증명하지 않는다.

기존 7개 test 파일 전체를 직접 읽고 실제 assertion 줄을 확인했다. 아래는 정적 assertion 근거이며 시험 실행 결과가 아니다.

| 기존 시험 assertion | 확인 내용/후속 제한 |
|---|---|
| [tests/test_proxy_door.py:L195–236](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_door.py#L195-L236) | 무권한 401, engine 미전송, body 이전 거부. managed role/endpoint와 secret redaction 별도 |
| [tests/test_proxy_body_budget.py:L142–163](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_body_budget.py#L142-L163), [tests/test_proxy_body_budget.py:L221–242](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_body_budget.py#L221-L242) | 503 Retry-After/중복 relay 방지/반환, 413 및 stopped body budget 반환. P3 lease 반환과 별개 |
| [tests/test_proxy_keepalive.py:L208–255](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_keepalive.py#L208-L255), [tests/test_proxy_keepalive.py:L266–285](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_keepalive.py#L266-L285) | OpenAI 빈 delta, Anthropic ping, event 경계, Responses 초기 comment, fast answer 미삽입. NDJSON 전용 근거 아님 |
| [tests/test_proxy_responses_count.py:L98–148](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_responses_count.py#L98-L148) | engine count 기반 relay/refusal, tool/media/history; unknown size fallback은 legacy이며 신규 managed count는 별도 |
| [tests/test_proxy_count_tokens.py:L124–149](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_count_tokens.py#L124-L149) | count-only 응답과 generation pool 부족 거부 구분 |
| [tests/test_proxy_tool_targets.py:L163–224](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_tool_targets.py#L163-L224) | fragmented tool target 관측, byte-preserving relay, 인자 journal 미기록. 실제 tool 실행/권한 부여 아님 |
| [tests/test_proxy_unread_media.py:L113–186](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_unread_media.py#L113-L186) | legacy text fallback, cache metadata/byte-preserving 조건. managed unsupported 명시 및 묵시적 변환 금지 |

hold/rejudge/connection/abort 시험의 기존 assertion 근거는 [B3](SOURCE-VERIFICATION-P3.md) §3을 재사용한다. 새 NG/PA/OL/LGW/GA 시험 명세 및 최소 필수·P9 이관은 실제 구현 단계에 수행해야 한다.

## 4. 분석·권리 및 남은 제한

167 상대 경로 전수 존재; 고유 분석/계약/ADR 20개 본문 확인. [SA-06](../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA-02 callers](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-02-RUNTIME-CALLERS.md), [SA-09](../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [R-01](../../research/repositories/ALZEO-ANALYSIS.md), [R-02](../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [C-05](../../research/comparisons/ORCHESTRATION-COMPARISON.md), [C-06](../../research/comparisons/GATEWAY-COMPARISON.md), [F05/F06](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [D-03](../../research/decisions/SOURCE-REUSE-CANDIDATES.md), [delta](../../audits/P0.8-CONSISTENCY-REVIEW-B.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md), [GATEWAY](../../contracts/GATEWAY.md), [RUNTIME](../../contracts/RUNTIME.md), [ORCHESTRATION](../../contracts/ORCHESTRATION.md), [ADR-0004](../../adr/ADR-0004-NATIVE-GATEWAY.md), [ADR-0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [P0.5-1 A](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-1-A.md), [R-03 분석](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md). Native default, optional OFF, 단일 authority, P08-C01 및 R01-DELTA-04/05 회귀·정확 capability 조건 유지. NG16+PA18+OL18+LGW16+GA12=80 및 [10 위험](../P4-gateway/P4-RISK-TRACE.md) REVIEW/NOT_RUN 보존.

R-03 eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd의 LiteLLM/gpu_admission.py, LiteLLM/gpu_priority_hook.py, LiteLLM/complexity_hook.py, LiteLLM/pin_guard.py, README.md 모두 Contents 직접 조회 HTTP 404(17 URL 발생/5 고유). 역사 blob/줄 기록은 기존 근거만 유지. 원문 검증 UNKNOWN, 실제 채택 BLOCKED, G7/R09/B02 및 복원 UNKNOWN 유지. 접근 실패가 삭제·변경 없음·복원 PASS를 뜻하지 않는다. R-02 G1/G2/G6, F05 R02/I02 G1/G6, F06 I02/D01/B01/B08 G1/G2/G6/G8, R-01 고지 유지. LiteLLM/llama-swap 공식 exact ref/배포 artifact/전이 권리 및 OpenAI/Anthropic/Ollama 공식 API/SDK pin은 미확정이며 해당 child 구현 전 확인한다. P4.4 OFF 및 독립 adapter 설계는 R-03 채택을 필수로 하지 않는다.

결론: P4 6/6 계획 근거 VERIFIED_WITH_LIMITATIONS, 누적 22/50. P0.8-7 미체크, 전체 14/16. 다음 B5 P5 5개. 실제 제품/fixture/GB10/외부 채택 NOT_RUN, 운영 NOT_CERTIFIED. C 실행 명령·환경·variant 및 D/E 검증 남음.
