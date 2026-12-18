# P4.1 — Native Gateway 범용화

상태 TODO / P0.8-5.4 부분 A 계획. 입력 32908dda0dfbaefb97b2b023c172eb9b4e466b2d, PR #9 Draft, platform-ci 49703269973 SUCCESS. 선행 P3 전체 SOURCE_VERIFIED/통합 CI 및 실제 READY. 예약 branch refactor/p4.1-native-gateway, PR [P4.1] refactor: Native Gateway 범용화, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 입력
[상위 P4](../implement_plan.md), [P3 계획 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P3.1 authority](../../P3-orchestration/P3.1-runtime-journal/JOURNAL-AUTHORITY-CONTRACT.md), [P3.3 admission](../../P3-orchestration/P3.3-admission-queue/ADMISSION-QUEUE-CONTRACT.md), [P3.4 정책](../../P3-orchestration/P3.4-pin-ttl/PIN-PRIORITY-TTL-CONTRACT.md), [GATEWAY](../../../contracts/GATEWAY.md), [ORCHESTRATION](../../../contracts/ORCHESTRATION.md), [RUNTIME](../../../contracts/RUNTIME.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [C-06](../../../research/comparisons/GATEWAY-COMPARISON.md), [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md).
목표: Alzeo native keepalive proxy의 인증·guard·bounded transport·abort 및 기존 고객 호환을 보존하면서 protocol-independent ingress/route/transport/lease orchestration을 분리. 기존 proxy를 당장 제거/교체하지 않고 managed native path를 독립적으로 source 구현 및 테스트. P3 single authority와 exact immutable target/generation lease, P4 transport completion/cancel evidence 연계. OpenAI /v1·Anthropic /v1/messages·Ollama /api의 실제 상세 endpoint/field/stream mapping은 P4.2/3; optional LiteLLM P4.4, 통합 수용 P4.5. P7 UI/management relay, P8 실제 listener/firewall/credential/service migration. 외부 pair/peer routing, direct engine, auto lifecycle, multi-resident 및 optional dependency 비활성, 기존 legacy operational path 유지. Full protocol compatibility나 운영 인증 아님.

## 2. 고정 소스 근거
| 경로 / blob | 직접 확인 줄 및 판단 |
|---|---|
| servers/keepalive-proxy.py / bc2de50ed1c94f623475da4e550037740924ba8d | 1496–1567: optional client key map fail-start, Bearer/x-api-key normalization, upstream credential/pass-through; 8366–8460/10715–10782: canonical route, operator special path, auth before body, framing/encoding/body cap, identity wall/public routes, absent shared key fallback; 10418–10454: aggregate budget small-body exception; 10093–10170: generation/pool estimate/tokenizer/count unknown, pair takeover; 8110–8150: slow client spool/abort/drain. Managed policy strengthens fail-closed and exact generation; legacy behavior not silently changed |
| servers/vllm_engine_auth.py / 551098e29beb6a9fb8cf9fa9d31941cf84b5ddbe | 23–64: digest constant-time, HTTP/WebSocket, OPTIONS/health/metrics exceptions; middleware alone not isolation |
| systemd/qwen38-keepalive.service.template / ea00d466fe47f611cb97028077b47da82327108a | 1–65: loopback upstream/rendered ingress, hold, memory cap, sandbox settings; installed state unverified |
| tests/test_proxy_door.py / 87b84b8c762e451445e00bc6a6a07fd59f92077c | 1–60: auth matrix, before-body refusal, legacy open paths |
| tests/test_proxy_body_budget.py / 559970f0b93e0f66db9354e47148ca9c53516ccc | 1–55: aggregate body budget and synthetic engine, small-body exemption/slow reader behavior |
5 고정 source/test blob 지정 구간 직접 검토. P3.3의 hold/rejudge/abort/connection ceiling 근거 재사용; SA-06/SA-02/F05/F06 기존 리뷰 및 미확인 경계 유지. 전체 proxy 전수 재감사/실제 테스트/설치 상태 조회 아님. 기존 인증/keepalive/guard 동작의 measured scope를 보존하고 새 managed 정책 차이를 명시한다.

## 3. 예정 모듈 및 계약
[NATIVE-GATEWAY-CONTRACT.md](NATIVE-GATEWAY-CONTRACT.md): neutral ingress/identity, route/role policy, bounded budgets, admission+one-use dispatch, streaming/cancel terminal, security/health, migration.
| 신규 또는 확장 후보 | 책임 |
|---|---|
| gateway/__init__.py, gateway/types.py, ports.py, config.py | immutable ingress/route/context/error/receipt, typed config, P3 ports |
| gateway/native/__init__.py, server.py, ingress.py, auth.py | HTTP transport boundary, auth-before-body, framing limits, credential realm/role |
| gateway/native/route.py, limits.py | exact method/path/capability table, body/header/token/cost/connection quotas |
| gateway/native/dispatch.py, upstream.py | P3 admission/request lease/single-use token, exact endpoint/identity, no redirects or direct lifecycle |
| gateway/native/stream.py, cancellation.py | bounded incremental relay, protocol adapter event interface, exact cancellation/terminal evidence |
| gateway/native/observability.py | redacted audit, health/readiness/metrics separation |
| gateway/adapters/__init__.py, ports.py | protocol-neutral adapter contract, P4.2/3 concrete later; no reverse dependency |
| tests/unit/test_gateway_auth.py, test_gateway_limits.py, test_gateway_route.py, test_gateway_dispatch.py, test_gateway_stream.py | synthetic policy/parser/ports/cancel/spool race |
| tests/contract/test_gateway_ports.py, tests/fixtures/p4/native/ | P3 lease/terminal and protocol adapter fake, no actual backend |
| 기존 필요 수정 | tests/test_layout.py — gateway root를 실제 생성 시 ROOT_DIRS에만 추가하고 ROLE/기존 exact layout·경로 검사를 보존한다. tools/platform_ci.py 영향 확인, 불필요한 변경 금지. |
| 기존 보호 | servers/keepalive-proxy.py, servers/vllm_engine_auth.py, systemd template, tests/test_proxy_*.py, actual migration P8 |
실제 path/import/symbol은 P1~P3 구현 및 [ARCHITECTURE](../../../ARCHITECTURE.md) 대조. Standard library first; concrete server/runtime dependency 선택은 실제 착수 시 기존 코드/권리/transport correctness 검토. No arbitrary proxy target or new dependency/service deployment.
- [ ] P3 actual integrated/READY, F05/F06/SA-06/관련 rights 및 source delta 확인.
- [ ] typed ingress/auth/config/route/limits, finite budgets, credential and exposure fail-closed, legacy compatibility.
- [ ] P3 admission/queue/exact lease and dispatch, capability/guard and generation recheck, cancel/reconcile.
- [ ] bounded streaming/backpressure/deadline, neutral protocol port, redaction and health semantics.
- [ ] representative safety/contract/legacy regression, P9 register/SA 마감, PR/CI/통합; P4.2 handoff.

## 4. 시험 명세 (NOT_RUN)
NG-01~16 계획 그룹. P9.1/2 전체 variant, actual P9.3 approved route/engine/protocol/identity, P9.4 pressure/long stream, P9.5 migration/exposure.
| ID | 원 시험 조건 / 합격 | 최소 대표 |
|---|---|---|
| NG-01 | typed config, missing/empty/malformed key, bind/TLS/route defaults, explicit legacy profile | managed invalid config refuses before listener |
| NG-02 | auth-before-body, duplicate/conflicting Bearer/x-api-key, auth role/revocation, constant-time | unauthorized body read/engine spy 0 |
| NG-03 | exact path/method/query/encoding, prefix traversal, duplicate/ambiguous framing/CL/TE, unsupported content coding | malformed denied before body/dispatch |
| NG-04 | public liveness vs protected readiness/metrics/operator, OPTIONS/WS/sidecar/peer bypass | unlisted route denied, client no operator |
| NG-05 | bounded connection/header/read/total/body/per-scope+aggregate bytes/concurrency | concurrent cap, slow/truncated body no leak |
| NG-06 | JSON UTF8/duplicate/depth/size/numeric limits, typed payload schema | invalid/oversize no upstream |
| NG-07 | capability-specific limits/token/media/guard, unknown estimate, no arbitrary raw rewrite | unsupported/unknown required fact blocked |
| NG-08 | alias pinned target/route/generation identity, loopback/allowlist/redirect, credentials | wrong generation/target denied, no user URL |
| NG-09 | P3 ticket/lease/one-use dispatch, gate/drain and revocation race, queue expiry | no dispatch absent lease, one consume |
| NG-10 | bounded hold/prefill keepalive, no unsafe replay after send, revalidation | stale hold cannot dispatch wrong target |
| NG-11 | stream split bytes/event framing/backpressure/slow client, adapter keepalive | no semantic mutation, spool cap |
| NG-12 | disconnect/cancel before header and midstream, engine-specific abort order/unsupported | scoped cancel, unknown held |
| NG-13 | lease close exactly once vs terminal/duplicate/late callback, restart ambiguity | no double release; terminal evidence only |
| NG-14 | typed error mapping pre/post headers, no unsupported success, redaction | no false 200 success or raw secret |
| NG-15 | health/readiness/metrics identity, authorized route, no direct backend/second authority | HTTP status alone not ready, fake forbidden spies 0 |
| NG-16 | legacy proxy auth/hold/guard/cancel and protocol adapter injection, no migration | selected legacy behavior retained, managed path separately evaluated |
예정 isolated Python 3.12 stdlib/tempdir/fake clock/authority/upstream, bounded local fake HTTP only (no external network/real service), PYTHONDONTWRITEBYTECODE=1, 120s/명령. `python3 -m unittest discover -s tests/unit -p 'test_gateway*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_gateway*.py' -v`, relevant P3 runtime/admission/queue/lease contract selectors. Existing affected regression candidates `python3 tests/test_proxy_door.py`, `python3 tests/test_proxy_body_budget.py`, test_proxy_client_keys.py, test_proxy_connection_ceiling.py, test_proxy_chunked_body.py, test_proxy_content_encoding.py, test_proxy_abort.py, test_proxy_hold.py, test_proxy_rejudge_after_hold.py, test_proxy_keepalive.py, test_proxy_unit_sandbox.py (verify exact execution entry/selector; only isolated safe cases). `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. Actual exact selector/path/count/rc/env/SHA/evidence and ID+variant+destination; nonempty PASS, no forbidden effect, known relevant FAIL/missing mandatory check BLOCKED. Actual gateway protocol/operational full test NOT_RUN.

## 5. 위험/권리/수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [위험 등록](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [기능](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). P4 원 10개 위험: SA01-F10, SA06-F01~07, SA09-F05, SA02-F12. NG01/04/08/15→F01/F05/F06; NG02/03/04→F02/F03; NG05/10/11/12/13→F04/F07/SA02-F12; NG07/08/14/16→SA01-F10/SA09-F05 및 P4.2~5의 원 조건 재대조. P08-C01/R01-DELTA-05 raw rewrite 금지; P08-C02/C03 identity/unknown and P3 handoff; R01-DELTA-04 bounded close/cancel test input, actual adoption unapproved. F05 R02/I02 G1/G6; F06 I02/D01/B01/B08 G1/G2/G6/G8. B01/B08 and R09/G7 existing restrictions maintained, R-03 restore UNKNOWN. Native default independent adaptation from existing baseline only after exact G1/G6 review; no external code copied/adopted, no second authority. P7 relay management/Origin/session and P8 real firewall/peer/credential lifecycle remain separate. P4.5 traces all 10 IDs individually.
수용: auth-before-body/strict routes/finite limits/exact dispatch/terminal lease/cancel/stream and legacy compatibility, fail-closed mandatory minimum checks/CI/review/SA/P9 register. Git rollback owned non-force revert, actual service/ports/credential migration/rollback P8 separate. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). 다음 P0.8-5.4 부분 B P4.2 OpenAI/Anthropic, P4 계획 1/5, P0.8 7/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 추적
R01-DELTA-04/05 및 P08-C01: NG-07/11/12/13의 text-only/opaque 보존, capability/generation 및 bounded log wait·actual cancel/close/release assertion을 분리한다. log/transport 종료만으로 release PASS 금지, raw rewrite 금지. [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md). 기존 시험 variant, NOT_RUN.

## 5R-2B2 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P4-GATEWAY.md): 기존 keepalive-proxy의 door/key·body/framing budget·hold/guard·abort 및 단일 dispatch 재사용. P3 exact generation/lease/READY 및 typed terminal 포트만 보강, auth-before-body 및 no parallel ingress/authority. legacy 예외는 관리형 신뢰 증거 아님. NG16 및 기존 proxy 회귀 유지. 실제 TODO, 선행 조건/기존 체크박스/수용 기준 불변.
