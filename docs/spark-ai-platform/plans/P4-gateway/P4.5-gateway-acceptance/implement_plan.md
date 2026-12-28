# P4.5 — Gateway 통합 수용 및 P5 인계

상태 TODO / P0.8-5.4 부분 E 계획. 입력 13732f339749a4caa546c5d58c0ed4b5ae561597, PR #9 Draft, platform-ci 49722329578 SUCCESS. 선행 P4.4 및 P4.1~3 SOURCE_VERIFIED/통합 CI/READY. 예약 branch test/p4.5-gateway-acceptance, PR [P4.5] test: 프로토콜 수용 시험, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 경계
[상위 P4](../implement_plan.md), [전체 계획 수용](../P4-PLAN-ACCEPTANCE.md), [위험 추적](../P4-RISK-TRACE.md), [Native](../P4.1-native-gateway/NATIVE-GATEWAY-CONTRACT.md), [OpenAI/Anthropic](../P4.2-openai-anthropic/OPENAI-ANTHROPIC-CONTRACT.md), [Ollama](../P4.3-ollama-adapter/OLLAMA-ADAPTER-CONTRACT.md), [LiteLLM](../P4.4-litellm-integration/LITELLM-INTEGRATION-CONTRACT.md), [P3 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [GATEWAY](../../../contracts/GATEWAY.md), [RECIPE](../../../contracts/RECIPE.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0004](../../../adr/ADR-0004-NATIVE-GATEWAY.md).
통합 수용 시험 자산과 trace manifest를 구현하고 NG16+PA18+OL18+LGW16 원 명세 및 GA12 횡단 그룹을 연결한다. 부분 A~D 고정 source/test blob 5/6/3/4(중복 포함), SA-06, F05/F06, ADR 및 기존 권리 자료 재사용; 이번 신규 제품 소스 실행/전수 감사 아님. 실제 착수 전 변경 source/legacy test delta/SA 재검토. 비목표: 실제 엔진/GPU, SDK/OpenWebUI/LiteLLM 설치, 운영 port/key/TLS/route 수정, 외부 전송, P5 durable writer/P7 control 구현, 운영 인증. P4.4 native-only 미채택 허용; optional 권리/호환 별도 판정, 필수 native 보안 면제 불가.

## 2. 예정 파일 및 격리 harness
| 예정 경로 | 책임 |
|---|---|
| tests/p4_acceptance.py | ID/variant/selector/expected/scope/evidence manifest, exact result and coverage |
| tests/fixtures/p4/acceptance/ | synthetic role/alias/capability/lease/generation/event/error |
| tests/integration/test_p4_gateway_acceptance.py | GA-01~04/09/11 auth/route/no-bypass/native parity |
| tests/integration/test_p4_protocol_acceptance.py | GA-05~08 stream/client/cancel |
| tests/integration/test_p4_registry_handoff.py | GA-10/12 read-only provider/evidence/transfer |
| 기존/선행 | P4.1~4 unit/contract, P3 authority/lease, P1 RecipeProvider, affected legacy tests/test_proxy_*, layout/CI |
P4 실제 source module을 격리 실행하고 P3 fake authority/clock/executor/provider 사용, 가능하면 임시 journal로 실제 P3 interface 좁은 통합. No actual host/GPU/credentials/Docker/systemd/model files/external network/production journal. Bounded localhost fake HTTP only, deterministic barriers/clock/read/write faults. Forbidden-effect spies zero. Fake P5 reader/writer spy is not Registry proof. 외부 pinned client/service 별도 승인. 실제 경로/명령은 선행 구현과 대조.

## 3. 횡단 시험 명세 (NOT_RUN)
| ID | 원 조건 / 합격 | 개발 중 최소 대표 |
|---|---|---|
| GA-01 | default Native independent of optional dependencies, explicit profile and legacy parity | package absent, native path unchanged |
| GA-02 | auth-before-body across dialects, tenant/role/revoke, client/operator/peer separation | denied request no engine lease/key leak |
| GA-03 | exact route/method/limits, direct backend/sidecar/peer/outer/management bypass and egress | forbidden route/effect spies zero |
| GA-04 | alias→immutable revision/plan/capability/READY generation, stale binding and hold/rejudge | wrong generation denied, one-use lease |
| GA-05 | OpenAI/Anthropic structured tool/media/reasoning/count/embedding and Ollama fields, explicit unsupported | opaque payload intact, no hidden rewrite/tool execution |
| GA-06 | SSE/NDJSON/nonstream isolation, fragmented UTF8, prefill, bounded backpressure, terminal/error | correct dialect, no false success/heartbeat |
| GA-07 | disconnect/cancel/terminal race, abort order, client delivery vs backend completion | exactly-once settlement only with proof |
| GA-08 | queue/drain/timeout/restart/ambiguous send, late callback, resource accounting | UNKNOWN_HELD, no replay/free credit |
| GA-09 | optional OFF/rights/tenant identity/egress/retry guard, config revoke | no optional import/activation/bypass |
| GA-10 | tags/show/ps/model-list and P1/P5 read-only projection, revision switch vs active request, pin/TTL | new request verified revision, existing lease unchanged, no Registry mutation |
| GA-11 | approved client route transition/disable/rollback plan and legacy regression | synthetic prior config restored, no silent downgrade |
| GA-12 | manifest source/test IDs/variants/nonempty selector, FAIL/NOT_RUN/approval/rights/P9/P5 transfer | reject missing/duplicate/stale evidence, no false certification |
원 68 그룹을 대체하지 않으며 GA12 추가. P9.1/2 전체 variants, P9.3 separately approved actual pinned engine/API/client/optional if adopted, P9.4 stream/latency/pressure, P9.5 migration/rollback, P9.6 final evidence. Optional actual non-adoption with reason is not PASS. 각 child 최소 검사 및 GA 대표+변경 관련 안전/부정/계약/회귀 필수.

## 4. Actual checklist and commands
- [ ] P4.1~4 exact source integration/CI/evidence/SA-06, F05/F06, 10 existing risks, rights/optional disposition.
- [ ] implement 80-group manifest and assets, cross-dialect/identity/lease/read port/fail-closed evidence.
- [ ] run GA-01~12 representative and affected mandatory tests; stale/missing/failed evidence rerun, no unapproved artifact.
- [ ] exact commands/results/scope, P9 ID+variant+destination ledger and SA-06 source analysis/closure, P5 handoff.
- [ ] P4 SOURCE_VERIFIED, evaluate P5 READY/CHANGE_REQUIRED/BLOCKED, same-PR merge basis/required CI/review/no conflicts; verify develop SHA/CI/delta and P5 READY before actual P5.1.
예정 Python 3.12 stdlib, tempdir, fake clock/barriers/localhost, PYTHONDONTWRITEBYTECODE=1, 120s/command. `python3 -m unittest discover -s tests/integration -p 'test_p4*acceptance.py' -v`, `python3 -m unittest discover -s tests/integration -p 'test_p4_registry_handoff.py' -v`, child selectors test_gateway*, test_openai*, test_anthropic*, test_protocol*, test_ollama*, test_outer_gateway* 및 child contract selectors, affected P3/P1 unit/contract, legacy tests/test_proxy_door.py, test_proxy_keepalive.py, test_proxy_abort.py, test_proxy_guard.py, test_proxy_responses_count.py, test_proxy_count_tokens.py, test_proxy_tool_targets.py, test_proxy_unread_media.py (actual relevant path/selector 확인). `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. Integration에서 tests/p4_acceptance.py의 manifest/receipt/집계 경로 자체를 호출하여 GA-12 empty/missing/duplicate/FAIL/skip/stale identity 부정을 검증한다. GA-10/12의 test_p4_registry_handoff.py는 acceptance glob에 포함되지 않으므로 별도 명령/필수 selector 유지. 실제 entry 및 임시 manifest/report/120s bound 명시; 별도 CLI 강제 아님. Actual command/env/SHA/rc/count/expected/actual/evidence, nonempty PASS and forbidden effects zero. All prospective NOT_RUN.

## 5. Acceptance / rollback / handoff
[정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md), [자율 전환](../../../workflow/AUTONOMOUS-DEVELOPMENT.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md).
P5 supplies immutable RecipeProvider/read snapshot, authorized revision/digest/capability/provenance, principal visibility; no mutable path/secret leakage or inference-side mutation/activation, pinned lease identity unchanged by alias update. P3 sole lifecycle and durable settlement. P5.1~4 actual writer/activation remains, P8 migration. Non-force owned Git revert; live rollback requires approved P8 plan. Mandatory related checks not waived. P0.8-5.4 DONE only plan scope, actual P4 TODO, next -5.5 P5.1 Registry; P0.8 8/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 추적
R01-DELTA-04/05 및 P08-C01: GA-05/06/07/08에서 supported chat/messages/responses media, nested opaque/tool metadata, escaped JSON/duplicate/invalid/size/depth, non-target lane/text-only byte parity와 bounded log wait/actual terminal proof 부정·회귀를 검증한다. G1/G2/G6, 기존 CI·lease 정책 유지. [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md). 기존 시험 variant, NOT_RUN.

## 5R-2B2 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P4-GATEWAY.md): NG16+PA18+OL18+LGW16+GA12=80 및 모든 variant 유지. legacy proxy harness 우선, role/route/body/lease/terminal/no-bypass, partial cut/abort 및 P5 read-only immutable snapshot/active lease를 횡단 확인. P9 이관, 외부 미채택/미실행은 PASS 아님. 실제 TODO, 선행 조건/기존 체크박스/수용 기준 불변.

## Phase 융합 수용 직접 연결 (GOV-04)
기존 마지막 종료 평가 체크에 [필수 융합 수용](../../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
