# P4.4 — 선택적 LiteLLM 통합

상태 TODO / P0.8-5.4 부분 D 계획. 입력 5133ac06625db09faaeb6ae108f9655c18dadd03, PR #9 Draft, platform-ci 49717598225 SUCCESS. 선행 P4.3 SOURCE_VERIFIED/통합 CI 및 READY. 예약 branch feat/p4.4-litellm-integration, PR [P4.4] feat: 선택적 LiteLLM 통합, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표·비목표 및 선택 기준
[상위 P4](../implement_plan.md), [ADR-0004](../../../adr/ADR-0004-NATIVE-GATEWAY.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [GATEWAY](../../../contracts/GATEWAY.md), [C-06](../../../research/comparisons/GATEWAY-COMPARISON.md), [F05/F06](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [P3 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md).
기본 Native Gateway는 독립 동작하고 LiteLLM은 선택적 outer gateway 후보. 추가 사용자별 키/usage/routing 편의의 실효성과 중복 권한·자원·의존성 비용을 비교한다. 외부 실행/프로세스 관리/모델 관리/자동 provider fallback/외부 데이터 전송/Enterprise/별도 GPU authority 금지. llama-swap은 P1/P3의 통제된 adapter 후보로만 유지, P4.4에서 설치하거나 independent manager로 사용하지 않는다. 외부 SDK/package/image를 도입하지 않아도 P4 전체를 진행 가능한 구조. actual adoption은 G2/G6 등 권리 및 기술 게이트 충족 전 BLOCKED, default OFF.

| 설계 선택 | 조건 |
|---|---|
| NATIVE_ONLY (기본, 미채택 허용) | mandatory native tests/CI 및 미채택 근거, 외부 route/config/secret absent, P4.5로 인계 |
| OUTER_CANDIDATE (SOURCE_ONLY) | 독립 검토 및 fake port/config validator/deny cases, 실제 외부 dependency 없음; 후보 검토용 |
| OUTER_APPROVED (향후 선택) | 정확 버전/공개 허용 범위·SBOM·권리 및 호환, 승인된 identity/route/egress/limits/lease/cancel 계약 및 별도 운영 승인; 실패 시 비활성 |

NATIVE_ONLY 선택은 실제 optional 기능의 PASS를 뜻하지 않는다. 미채택/차단 사유와 재평가 조건을 기록하고 P4.5 핵심 native 수용과 분리한다. 필수 native 안전 결함은 이 경로로 면제 불가.

## 2. 고정 근거 및 조사 경계
| source/test blob | 지정 구간 / 해석 |
|---|---|
| servers/keepalive-proxy.py / bc2de50ed1c94f623475da4e550037740924ba8d | 1496–1565 key map 오류 시 시작 거부, client/upstream key 구분; 1583–1628 legacy client path prefix 및 exact health exceptions, 1664–1695 dialect key error/engine key comparison, 10749–10782 auth-before-body; legacy 규칙 유지, managed exact role/route와 scoped identity 필요 |
| tests/test_proxy_door.py / 87b84b8c762e451445e00bc6a6a07fd59f92077c | 1–45 body 이전 key gate, fake key/legacy matrix |
| tests/test_proxy_abort.py / def241ffedf1e0b482a138bf0f30ca4fd887f327 | 1–54 request ID/abort-before-close 및 fake 환경 격리 |
| tests/test_proxy_keepalive.py / 07b06d25414fb2786e43de60495058e591bbb046 | 1–55 scripted silence/cut 및 환경 복원 |
고정 tree에서 LiteLLM/llama-swap 이름의 제품 구현 경로 없음(파일명 기준; 전체 content 부재 단정 아님). 위 4 source/test blob 및 ADR/C/F/권리 문서 직접 검토, P4.1~3 기존 소스 근거 재사용. 외부 LiteLLM 특정 버전 소스, 배포 artifact/전이 dependency/license/공식 설정 schema 및 CVE는 이번에 조사·고정하지 않았음. 구현 전 exact source ref/릴리스, package/image digest, feature inventory 및 upstream 문서를 재확인; floating version 및 Enterprise 코드/기능 사용 금지. 사용자별 키/usage 편의는 기존 비교의 후보 가치, 현재 버전에서 실제 제공된다는 인증 아님.

## 3. 예정 모듈·작업
[상세 계약](LITELLM-INTEGRATION-CONTRACT.md). 실제 paths는 P4.1~3 구현 결과 대조 후 확정.
| 예정 파일 | 책임 |
|---|---|
| gateway/adapters/litellm.py, outer_policy.py | optional adapter boundary/config validator, profile and explicit route/identity validation |
| gateway/adapters/ports.py, capabilities.py (확장) | ingress principal binding, native endpoint and allowed protocol capability, no backend credentials |
| tests/unit/test_outer_gateway_policy.py, test_outer_gateway_identity.py, test_outer_gateway_stream.py | dependency-free fake outer/native, scoped auth/deny/one-use stream/cancel and unknown state |
| tests/contract/test_optional_litellm_contract.py, tests/fixtures/p4/outer/ | safe synthetic config/negative cases and native-only parity |
선행 실제 수용/통합/READY 및 F05/F06·SA-06 재검토. 
- [ ] exact artifact/권리 조사 및 채택 판단, native-only viable; unresolved B01/B08 block, no unapproved dependency.
- [ ] stdlib-only port/config/policy (default OFF, no auto install/import/network), trusted destination allowlist and no lifecycle path.
- [ ] end-to-end principal/auth/role/quota/alias/lease, stream/terminal/cancel mapping and no automatic replay; optional native-only when unsupported.
- [ ] disabled/unavailable/revoked policy test, P8 controlled migration/rollback plan; no silent security downgrade.
- [ ] minimum checks/CI/review/SA/P9 trace, adoption disposition and P4.5 handoff.

## 4. 원 시험 명세 (NOT_RUN)
LGW-01~16 신규 계획 그룹, NG16/PA18/OL18 유지. P9.1/2 전체 synthetic/contract, P9.3 approved artifact/client/security proof, P9.4 pressure/latency/long stream, P9.5 migration/rollback. 실제 외부 기능 시험은 채택하지 않을 경우 명시적 NOT_APPLICABLE_WITH_REASON(미실행, PASS 아님) 또는 BLOCKED/TEST_DEFERRED; 기본 native 및 금지 효과 시험은 필수.
| ID | 원 조건 및 합격 | 최소 대표 |
|---|---|---|
| LGW-01 | native-only no import/install/start/network and stable client behavior | OFF with package absent, native works |
| LGW-02 | missing/floating artifact, Enterprise, transitive rights/unknown or revocation | blocked enable, no side effect |
| LGW-03 | config schema exact destination/route/role/limits; invalid/unknown/override | deny arbitrary upstream and redirects |
| LGW-04 | user/tenant identity mapping, forged headers, cross-tenant key/model | native rejects untrusted principal |
| LGW-05 | credential scope/rotation/revocation, secret redaction | no backend/operator key to outer or client |
| LGW-06 | auth-before-body, body/time/rate/quota limits on both hops | unauth request never dispatches |
| LGW-07 | model alias/revision/capability exact, unknown and stale route | no fallback or unsupported rewrite |
| LGW-08 | direct backend/management route and control privilege denial | no P3/P5 mutation from outer |
| LGW-09 | one-use P3 request lease, duplicate ID/replay/dispatch | one backend request, authoritative settlement |
| LGW-10 | timeout/429/5xx/ambiguous send and hidden retry/failover | no provider switch or reissue |
| LGW-11 | allowed SSE/NDJSON/nonstream ordering/tool/usage/error framing | no false done or silent dialect transform |
| LGW-12 | long silence/backpressure/disconnect/cancel before close, duplicate terminal | bounded transport, scoped cancel, unknown held |
| LGW-13 | usage accounting and client quota vs P3 resource ledger | no duplicate usage or resource credit |
| LGW-14 | external callback/log/cache/provider discovery/DNS/egress restrictions | no secret/payload egress, deny unknown effect |
| LGW-15 | CPU/UMA/storage overhead, unavailable outer/health vs engine READY | native resource guard remains |
| LGW-16 | enable/disable/drain/rollback, stale policy, client auth continuity | new requests denied on revoke, no silent downgrade, preserve native |
예정 isolated repo root Python 3.12 stdlib/tempdir/fake clock/authority/outer only, bounded localhost fake if needed, PYTHONDONTWRITEBYTECODE=1, 120s/명령. `python3 -m unittest discover -s tests/unit -p 'test_outer_gateway*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_optional_litellm_contract.py' -v`, P4.1~3 및 P3 lease/authority affected checks; `python3 tests/test_proxy_door.py`, `python3 tests/test_proxy_keepalive.py`, `python3 tests/test_proxy_abort.py` (safe selector 확인). `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. exact SHA/command/rc/env/expected/actual/evidence 및 ID+variant+P9 destination; mandatory minimum nonempty PASS, forbidden-effect spies zero. 실제 테스트 경로와 도구 확정 전 모두 NOT_RUN.

## 5. 위험·권리·수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [위험 등록부](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md). F05/R02/I02 G1/G6; F06 I02 G1/G6, D01 G2/G6, B01/B08 G2/G8 그대로. R09 G7/R-03 restore UNKNOWN 별개 유지. SA06-F01/F02/F05→LGW03~08/14/16, F03/F04→LGW04~06/11/12/14, F06 peer 권한 별개 유지→LGW04/08/14, F07/SA02-F12→LGW09/12/15/16; SA01-F10/SA09-F05→LGW03/05/08/14. P08-C01→LGW07/11, R01-DELTA-04→LGW11/12. P4.5 original risk trace 유지.
수용: optional 선택/미채택 및 권리 판정, 독립 native parity, exact auth/route/lease/stream/deny, no hidden retry/egress/lifecycle, mandatory CI/관련 시험·리뷰·SA/P9 ledger; 미확인 채택은 OFF/BLOCKED, P4.5 native 수용 가능. Git owned non-force revert; 실제 P8 migration/recovery and separately approved P9 verification. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). 다음 -5.4 부분 E P4.5 및 P4 전체 계획 수용, P4 계획 4/5(68 그룹), P0.8 7/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B2 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P4-GATEWAY.md): Native default, optional LiteLLM OFF/DEFER. exact version/권리/CVE/차별 가치 검증 전 채택 안 함; R-03 404/G7/B02/R09, no second admission/lease/runner/retry/egress. LGW16 및 native 회귀 필수. 실제 TODO, 선행 조건/기존 체크박스/수용 기준 불변.
