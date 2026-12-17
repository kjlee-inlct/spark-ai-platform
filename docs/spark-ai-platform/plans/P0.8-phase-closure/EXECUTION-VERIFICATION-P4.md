# P0.8-7 C4 — P4 실행 가능성 검증

상태 REVIEWED_WITH_LIMITATIONS (계획 정적 검토 P4 5/5, C 누적 18/41). 입력 b1311bbefcda41983e655c9b785eb515e7fb6cb6, PR #9 Draft, platform-ci 49978751493 SUCCESS (exact head). [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [C3](EXECUTION-VERIFICATION-P3.md), [B4 원본](SOURCE-VERIFICATION-P4.md), [P4 수용](../P4-gateway/P4-PLAN-ACCEPTANCE.md). recursive tree truncated=false, 5 child 계획/4 상세 계약/기존 회귀 후보 및 P9 등록부 대조. 제품/fixture/실기/실제 protocol 호환 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 경로/선행 책임
| Child / 선행 | 신규 예정 경로 / 현재 존재 | 책임 |
|---|---:|---|
| [P4.1](../P4-gateway/P4.1-native-gateway/implement_plan.md) / P3 통합·READY | 24 / 0 | Native ingress/auth/limits/lease/transport, package 3 |
| [P4.2](../P4-gateway/P4.2-openai-anthropic/implement_plan.md) / P4.1 | 16 / 0 | OpenAI/Anthropic schemas/mapping/SSE |
| [P4.3](../P4-gateway/P4.3-ollama-adapter/implement_plan.md) / P4.2 | 8 / 0 | Ollama/NDJSON/read-only/retention |
| [P4.4](../P4-gateway/P4.4-litellm-integration/implement_plan.md) / P4.3 | 7 / 0 | optional outer policy default OFF |
| [P4.5](../P4-gateway/P4.5-gateway-acceptance/implement_plan.md) / P4.4 | 5 / 0 | test-only runner/integration/manifest |

57+package 3 = 60 경로(54 파일/6 fixture 디렉터리). 모두 부재. P4.2는 P4.1 adapters/ports.py와 native/route.py 확장, P4.3/4는 adapters/ports.py 및 P4.2 capabilities.py 확장. 선행 P1~3 실제 타입/권한 확인 후 구현, 중복 port/authority 금지. P4.5 선행 assets 소비.

- P4.1: `gateway/__init__.py`, `gateway/types.py`, `gateway/ports.py`, `gateway/config.py`, `gateway/native/__init__.py`, `gateway/native/server.py`, `gateway/native/ingress.py`, `gateway/native/auth.py`, `gateway/native/route.py`, `gateway/native/limits.py`, `gateway/native/dispatch.py`, `gateway/native/upstream.py`, `gateway/native/stream.py`, `gateway/native/cancellation.py`, `gateway/native/observability.py`, `gateway/adapters/__init__.py`, `gateway/adapters/ports.py`, `tests/unit/test_gateway_auth.py`, `tests/unit/test_gateway_limits.py`, `tests/unit/test_gateway_route.py`, `tests/unit/test_gateway_dispatch.py`, `tests/unit/test_gateway_stream.py`, `tests/contract/test_gateway_ports.py`, `tests/fixtures/p4/native`
- P4.2: `gateway/adapters/openai.py`, `gateway/adapters/openai_schema.py`, `gateway/adapters/openai_stream.py`, `gateway/adapters/anthropic.py`, `gateway/adapters/anthropic_schema.py`, `gateway/adapters/anthropic_stream.py`, `gateway/adapters/capabilities.py`, `gateway/adapters/mapping.py`, `gateway/adapters/errors.py`, `tests/unit/test_openai_adapter.py`, `tests/unit/test_anthropic_adapter.py`, `tests/unit/test_protocol_capabilities.py`, `tests/unit/test_protocol_stream.py`, `tests/contract/test_openai_anthropic_contract.py`, `tests/fixtures/p4/openai`, `tests/fixtures/p4/anthropic`
- P4.3: `gateway/adapters/ollama.py`, `gateway/adapters/ollama_schema.py`, `gateway/adapters/ollama_stream.py`, `tests/unit/test_ollama_adapter.py`, `tests/unit/test_ollama_stream.py`, `tests/unit/test_ollama_residency.py`, `tests/contract/test_ollama_contract.py`, `tests/fixtures/p4/ollama`
- P4.4: `gateway/adapters/litellm.py`, `gateway/adapters/outer_policy.py`, `tests/unit/test_outer_gateway_policy.py`, `tests/unit/test_outer_gateway_identity.py`, `tests/unit/test_outer_gateway_stream.py`, `tests/contract/test_optional_litellm_contract.py`, `tests/fixtures/p4/outer`
- P4.5: `tests/p4_acceptance.py`, `tests/fixtures/p4/acceptance`, `tests/integration/test_p4_gateway_acceptance.py`, `tests/integration/test_p4_protocol_acceptance.py`, `tests/integration/test_p4_registry_handoff.py`

기존 소스/시험/도구 24/24:
- `servers/keepalive-proxy.py` — blob bc2de50ed1c94f623475da4e550037740924ba8d
- `servers/vllm_engine_auth.py` — blob 551098e29beb6a9fb8cf9fa9d31941cf84b5ddbe
- `systemd/qwen38-keepalive.service.template` — blob ea00d466fe47f611cb97028077b47da82327108a
- `tests/localports.py` — blob de0592a3fca4a9e51f09e2c39dcff6ad52041768
- `tests/test_layout.py` — blob bfa3409f34da9f6624ca4d23babb0ca2863c7728
- `tests/test_platform_ci.py` — blob 365c0fbe91c0a57d949a531ea37d475f731a5af8
- `tools/platform_ci.py` — blob a74bd42c07d7979cc1b7d9d1ffc0a096ee514002
- `tests/test_proxy_door.py` — blob 87b84b8c762e451445e00bc6a6a07fd59f92077c
- `tests/test_proxy_body_budget.py` — blob 559970f0b93e0f66db9354e47148ca9c53516ccc
- `tests/test_proxy_client_keys.py` — blob d4962529a481243b323687da280f15527d08bed6
- `tests/test_proxy_connection_ceiling.py` — blob eca0bf4ffb42809e78c22b7159d5d547c64fc3b3
- `tests/test_proxy_chunked_body.py` — blob 31713c4a41ed0c24bd8cff51d366db24dd01cebf
- `tests/test_proxy_content_encoding.py` — blob 3de77f25aac2d3bd6c83ada84e6e282093a56499
- `tests/test_proxy_abort.py` — blob def241ffedf1e0b482a138bf0f30ca4fd887f327
- `tests/test_proxy_hold.py` — blob 959383a2360950b281f05c4d2782315ae37859bd
- `tests/test_proxy_rejudge_after_hold.py` — blob f07ea9150d80613370c0f1edc8c681a18084e68e
- `tests/test_proxy_keepalive.py` — blob 07b06d25414fb2786e43de60495058e591bbb046
- `tests/test_proxy_unit_sandbox.py` — blob 70dc466d4676f73af7a87d0f0c88dacddbe1c153
- `tests/test_proxy_responses_count.py` — blob 5ebd8960a2a5e83109ac7a732eba21f9fb601509
- `tests/test_proxy_count_tokens.py` — blob 0df2ff624cd70078e7ff2ccaff79b1d2ef1091ce
- `tests/test_proxy_tool_targets.py` — blob 38ddf486826a01ad4be1f3b496f4e60baf589d85
- `tests/test_proxy_unread_media.py` — blob c32f6c3814eacd5419506ee5f8e49f52035549c0
- `tests/test_proxy_guard.py` — blob 645f9d6c9eaed7b609c4f22ceb4ffe2435bcb0d7
- `tests/test_proxy_llamacpp_guard.py` — blob cc441a0bf2db9ef8dc9193a8f2ff8fcc337f7f75

## 2. 명령·환경·fixture·기대
공통 repo root 격리 Git checkout Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, tempdir/fake clock/authority/upstream/adapter, 각 명령 120s 외부 bound. C1~3 guard 적용, 실제 필수 selector/count/rc/expected/actual/SHA/environment/evidence, Git base 객체 확인. 기존 테스트는 영향을 받는 경우 안전한 격리 localhost fake만 선택. 실제 외부 network/engine/SDK/GPU/service/credential/config 변경 금지.

| Child | 예정 선택 명령 | 최소 검사 및 원 조건 |
|---|---|---|
| P4.1 | unittest discover unit/contract test_gateway*.py, P3 lease/admission; legacy door/body/client keys/connection/chunk/encoding/abort/hold/rejudge/keepalive/sandbox | NG01~16 대표, auth-before-body, ambiguous framing, finite budget, exact route/lease, no replay, stream/cancel, health≠READY |
| P4.2 | unit test_openai*, test_anthropic*, test_protocol*; contract test_openai_anthropic_contract.py; NG/P3 및 관련 legacy count/keepalive/tool/media/guard | PA01~18 대표, bounded typed schemas/capability, exact count/usage, opaque tool args, SSE dialect/order/terminal/error |
| P4.3 | unit test_ollama*, contract test_ollama_contract.py, 관련 P3/P4.1 및 keepalive/abort | OL01~18 대표, metadata vs observed readiness, NDJSON top-level typed terminal, keep_alive finite, no implicit load/unload or mutation |
| P4.4 | unit test_outer_gateway*, contract test_optional_litellm_contract.py, related native/lease and door/keepalive/abort | LGW01~16 synthetic 대표, package absent/OFF, exact authority/roles/egress, retry/cancel, no second authority; actual optional only if adopted |
| P4.5 | integration test_p4*acceptance.py **and** test_p4_registry_handoff.py (별도 glob), 선행 unit/contract/관련 legacy | GA01~12 대표, all 80 group manifest, GA10/12 registry/evidence selector 포함, no missing/false PASS |

모든 child의 layout/platform-ci/syntax --base 기존 명령 및 원 합격/회귀 조건 유지. [Native](../P4-gateway/P4.1-native-gateway/NATIVE-GATEWAY-CONTRACT.md) auth before body/100 Continue, all-body aggregate cap/strict JSON, exact endpoint/no redirect, P3 one-use lease/terminal authority. [OpenAI/Anthropic](../P4-gateway/P4.2-openai-anthropic/OPENAI-ANTHROPIC-CONTRACT.md) typed field/route matrix, bounded SSE state/order, no raw rewrite/tool execution; rolling external spec not immutable. [Ollama](../P4-gateway/P4.3-ollama-adapter/OLLAMA-ADAPTER-CONTRACT.md) typed NDJSON top-level done, partial/EOF≠success, metadata not load, pin/TTL only P3 intent. [Optional](../P4-gateway/P4.4-litellm-integration/LITELLM-INTEGRATION-CONTRACT.md) OFF stdlib/no import/no install/no egress; artifact/rights/compatibility/activation separate.

기존 test_layout.py의 exact ROOT_DIRS와 ROLE derived 확인: gateway root 추가 시 해당 목록만 좁게 수정하고 기존 root/file/link 검사 유지. tests/test_proxy_unit_sandbox.py는 AST 및 unit template 정적 검사, 실제 installed sandbox 인증 아님. tests/localports.py는 127.0.0.1 ephemeral bind helper; 모든 테스트가 자동 격리된다는 보장 아님. C3의 proxy fake source 검토 재사용; 이번에는 전체 legacy test body/actual service sandbox를 전수 검증하거나 실행하지 않았다.

## 3. 발견 및 보강
- C4-01: gateway는 신규 root이고 package 초기화 책임 및 exact layout 변경 경로 미명시. P4.1에 gateway/__init__.py, native/__init__.py, adapters/__init__.py 및 tests/test_layout.py ROOT_DIRS/ROLE 영향 검토 명시. 실제 root 생성과 같은 구현 PR에서만 허용 목록 추가; 기존 검사 유지. P0.8에서는 제품 파일/CI 변경 없음.
- C4-02: HTTP synthetic/legacy 테스트는 localhost로 제한하더라도 proxy env, 실제 credential/config/service 조회, redirect/DNS/child process, 남은 listener 위험 확인 필요. C3 guard에 fake endpoint/ephemeral port, isolated env/temp config, forbidden-effect spies, bounded join/teardown, no egress/real service 추가. auth-before-body/ambiguous framing 및 split UTF-8/SSE/NDJSON, cancel/EOF/duplicate-terminal 관련 필수 검증은 실제 isolated byte-stream/HTTP fixture로 확인하며 parser-only 성공을 transport proof로 승격 금지. 환경 미지원 BLOCKED. 기존 legacy suite 전체 PASS 아님.
- C4-03: P4.5 harness 자체 검증 및 registry handoff 별도 selector 보존 명시. GA12 receipt/manifest missing/duplicate/empty/FAIL/skip/stale evidence를 runner 경로로 assert; GA10/12의 registry handoff 파일은 acceptance glob에 포함되지 않으므로 실제 선택 명령에서 제외 금지. 별도 CLI 강제 아님. 임시 report/manifest 및 실제 nonzero case count.
- C4-04: 공식 API/client 버전과 optional 외부 artifact pin이 미확정. P4.2/P4.3 착수 전 exact spec/client/revision 및 capability evidence를 고정, 미확인 field/route는 explicit unsupported/blocked. P4.4 package/source/SBOM/license/security/Enterprise exclusion/rights gate 미충족은 default OFF/native-only; optional actual tests는 사유 명시 NOT_APPLICABLE_WITH_REASON 또는 BLOCKED/TEST_DEFERRED, PASS 아님. 기존 B01/B08/R09 G7 보존, native mandatory disabled-path tests 면제 금지. 이번 외부 재조회/다운로드/설치 없음.

## 4. SA·위험·이관/복구
[SA 인덱스](../../audits/source-analysis/README.md), [위험 추적](../P4-gateway/P4-RISK-TRACE.md), [원 이관](../P9-validation/TRANSFER-GROUPS-P1-P4.md), [수용](../P4-gateway/P4-PLAN-ACCEPTANCE.md). SA-06 사전/마감, F05/F06, 원 10 위험(SA01-F10, SA06-F01~07, SA09-F05, SA02-F12), P08-C01~03 및 R01-DELTA-04/05 원 범위 유지. R02/I02/D01/B01/B08 관련 G1/G2/G6/G8, R09/G7 및 R-03 복원 UNKNOWN 유지. actual port/key/TLS/peer/route/rollback P8 승인, no external adoption.

| 원 owner | 원 그룹 | 주요 목적지 | 수 |
|---|---|---|---:|
| P4.1 | NG-01, NG-02, NG-03, NG-04, NG-05, NG-06, NG-07, NG-08, NG-09, NG-10, NG-11, NG-12, NG-13, NG-14, NG-15, NG-16 | P9.1/2 | 16 |
| P4.2 | PA-01, PA-02, PA-03, PA-04, PA-05, PA-06, PA-07, PA-08, PA-09, PA-10, PA-11, PA-12, PA-13, PA-14, PA-15, PA-16, PA-17, PA-18 | P9.1/2 | 18 |
| P4.3 | OL-01, OL-02, OL-03, OL-04, OL-05, OL-06, OL-07, OL-08, OL-09, OL-10, OL-11, OL-12, OL-13, OL-14, OL-15, OL-16, OL-17, OL-18 | P9.1/2 | 18 |
| P4.4 | LGW-01, LGW-02, LGW-03, LGW-04, LGW-05, LGW-06, LGW-07, LGW-08, LGW-09, LGW-10, LGW-11, LGW-12, LGW-13, LGW-14, LGW-15, LGW-16 | P9.1/2 | 16 |
| P4.5 | GA-01, GA-02, GA-03, GA-04, GA-05, GA-06, GA-07, GA-08, GA-09, GA-10, GA-11 | P9.2 | 11 |
| P4.5 | GA-12 | P9.1/2 | 1 |

원 수용표와 이관표 owner+ID+주요 route 순서 80/80 EXACT, 5 owner, 68 원+GA12. GA01~11 P9.2, GA12 P9.1/2. 보충 원 route: P9.3 actual protocol/engine/client/identity (NG01~04/07~10/12~16, PA01~18, OL01~18, LGW02~12/14~16 if adopted, GA01~10); P9.4 pressure/latency/stream/overhead (NG05/10~13, PA13~17, OL09~13/15, LGW06/11~15, GA06~09); P9.5 migration/restore/rollback (NG01/04/08/15/16, OL14~18, LGW01/05/15/16, GA01/03/09~11); P9.6 final/affected rerun. 원 variant/승인/권리 보존, 실제 asset/result 미생성. no unsafe replay/second authority or false terminal; ambiguous backend UNKNOWN_HELD, exact terminal evidence only. Git owned non-force revert, actual service/credential/TLS/route restore P8 승인 별도, no silent downgrade. P5는 read-only provider handoff 후 P4 실제 통합/CI/READY 조건.

C4 제한 명시 정적 검토 완료, 누적 18/41. 다음 C5 P5.1~5.4(74 그룹) 실행 가능성·이관 검증. -7 미체크, C5~C9/D/E 미완료.
