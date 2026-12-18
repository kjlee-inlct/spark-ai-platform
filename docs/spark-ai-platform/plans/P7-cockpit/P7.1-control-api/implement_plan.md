# P7.1 — Control API 및 인증 상세 실행 계획

상태 TODO / P0.8-5.7 부분 A 계획. 입력 c9bcd4b1455f2deaddda9bb434f821ef97b09855, PR #9 Draft, platform-ci 49784684748 SUCCESS(policy SUCCESS; unrelated jobs SKIPPED). 선행 P6 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p7.1-control-api, PR [P7.1] feat: Control API 및 인증, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 범위
[상위](../implement_plan.md), [Control 계약](CONTROL-API-CONTRACT.md), [P6 인계](../../P6-lab/P6-PLAN-ACCEPTANCE.md), [P5](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P4](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [P3](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P2](../../P2-resources/P2-PLAN-ACCEPTANCE.md), [GATEWAY](../../../contracts/GATEWAY.md), [RUNTIME](../../../contracts/RUNTIME.md), [ORCHESTRATION](../../../contracts/ORCHESTRATION.md), [C10](../../../research/comparisons/SECURITY-COMPARISON.md), [SA06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md).
기존 Cockpit 인증/로그인 UX/안전한 legacy read routes를 유지하며 versioned typed Control API, principal/role/scope, session-bound CSRF, snapshot/receipt/error/event projection 및 승인된 intent boundary를 설계. UI/CLI는 요청자이며 P3 sole Runtime authority, P2 resource, P5 Registry/CAS, P6 proposal, P8 maintenance separate approval. No direct shell/sudo/systemd/Docker/engine/tool execution, no side effects on reads, no raw secrets, no automatic resume/restore or privilege by UI profile. P4 data-plane credentials not management privileges. Existing unsafe routes fail closed during migration, no dual writer. Actual TLS/deployment/privileged broker and live service separately approved P8/P9.

## 2. 고정 소스 근거 (static only)
5 distinct legacy source/test blobs, selected ranges; previous SA findings reused, no execution or full route audit.
| 경로 / blob | 관측 및 신규 방향 |
|---|---|
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 9088–9151 typed enum and process-local JOB_LOCK/state snapshot before lock; 9155–9232 secret read/create/rotate; 9653–9666 token kind/time (nonce only remembered session); 9820–9846 age check and cookie flags; 10218–10374 body limits/login/auth/CSRF/logout. Retain safety and login UX, session-specific binding/revoke, secure TLS cookie and authority via P3. Additional static observation: age check lacks explicit nonnegative age/future bound and initial secret load/write lacks explicit owner/mode/symlink check; extend existing SA09-F02 trace, no new closure or dynamic reproduction |
| dashboard/agent_relay.py / ffd095efcde3bcf119f4d779bd14b43325c3cf3d | 179–219 strips/rewrites request and response headers; 632–665 upstream read timeout disabled and selective successful secret-path scrub; require exact route/credential, bounded stream, recheck and fail-closed redaction across outcomes |
| dashboard/cockpit-code.py / e54c069a3784b4691a1cbed326b971336c1a2137 | 71–131 caller/config owner checks, O_NOFOLLOW lock, hashed codes/atomic replace; preserve one-use and bounded issuance with durable failure handling, no real code generation here |
| dashboard/tests/test_cockpit_http.py / 87e81f0ddeee2c97a52779889839831c35a61738 | 1–170 real Handler on isolated loopback, fake host and offline hooks, test credentials/temp config. Existing regression pattern; verify actual test setup and prohibit effects |
| dashboard/tests/test_cockpit_signin.py / 8aa376fdb11fd52d4be19c14d7dd2ccf64c167ca | 1–150 remembered session/one-time code/expiry/rate tests, owned temp fixture subprocess. Keep user-facing compatibility and add principal/session separation |
Existing [C08](../../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md)/C10 external review: Studio default unauthenticated dashboard not adopted. No new external provider, UI assets or package; P7.2 separately reviews rights.

## 3. 예정 파일 및 순서
| 예정 경로 (logical) | 책임 |
|---|---|
| control/__init__.py, control/api.py, routes.py, schemas.py | versioned allowlisted request/action/read mapping, bounded framing/parser, structured status |
| control/auth.py, sessions.py, csrf.py | scoped identity, session lifecycle/revocation, rate and origin/trusted transport policy |
| control/policy.py, intents.py | explicit role/capability matrix, approve/submit exact typed intents, P3/P5/P8 ports, no executor |
| control/views.py, events.py, audit.py | redacted versioned snapshot, cursor/replay/gap, scope-filtered receipts/events |
| control/legacy.py | legacy HTTP compatibility projection and deny-by-default effect delegation; no bypass |
| tests/unit/test_control_auth.py, test_control_csrf.py, test_control_policy.py, test_control_views.py | synthetic credentials/roles/clock/snapshots/negative cases |
| tests/contract/test_control_api.py, test_control_authority.py, tests/fixtures/p7/control/ | fake ports, isolated HTTP, no-effect spies, legacy adapters and concurrency |
| 기존 필요 수정/통합 | dashboard/cockpit.py Handler 및 legacy routes, dashboard/agent_relay.py — exact inventory 후 동일 P7 policy/ports에 연결 또는 deny; tests/test_layout.py ROOT_DIRS는 control root 실제 생성 시 추가, 기존 검사 보존. |

- [ ] P6 integrated source/CI/READY; current source delta/SA06/09/F10, P1~6 contracts, legacy route and action inventory including indirect actor.
- [ ] define typed version/route/role/scope and auth/session/CSRF/trusted ingress policies, read-only compatibility and deny unknown.
- [ ] implement typed view/read snapshot and event/receipt/error projection with freshness, redaction and bounded resources.
- [ ] implement approval-bound intent mapping and legacy delegation; P3/P5/P8 ownership, idempotency/cancel/reconcile, no alternate effects.
- [ ] mandatory security/negative/contract/regression tests/CI/SA/P9 ledger, P7.2/3 handoff. Existing unknown routes fail closed, report compatibility gaps before acceptance.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| CT-01 | exact version/method/path canonical route allowlist, public exception inventory | unknown/malformed/duplicate path denied |
| CT-02 | bounded headers/framing/content-length/type/body/depth/duplicate/nonfinite, auth before protected body | malformed/oversize zero action |
| CT-03 | explicit management principal and credential realm, no inference key escalation | cross-realm/invalid auth rejected |
| CT-04 | role/capability/resource scope per route/target/verb, deny unknown role | read-only cannot mutate, cross-scope deny |
| CT-05 | unique session ID incl short/remembered, issuance/rotation/expiry and future timestamp | distinct same-time sessions, invalid age reject |
| CT-06 | per-session logout/revoke all session classes, durable store failure and restart | revoked/unknown cannot authorize action |
| CT-07 | session-bound CSRF and exact intent/method context, rotation/expiry | token from other session rejected |
| CT-08 | Origin/Host/trusted proxy/TLS and cookie Secure/HttpOnly/SameSite policy | cross-origin and untrusted forwarded headers deny |
| CT-09 | login/code one-use, bounded rate/concurrency and anti-enumeration | duplicate consume one winner |
| CT-10 | secret/session/code file owner/mode/atomicity/symlink and failure | unsafe store fail closed for effects |
| CT-11 | credential/log/error/audit redaction across success/error/relay | no secret canary in any response |
| CT-12 | coherent typed model/recipe/runtime/resource/gateway/lab/maintenance read projection | UNKNOWN vs empty and catalog vs serving |
| CT-13 | fresh generation/epoch/snapshot, read-only profile and scoped receipt | stale or mixed snapshot cannot authorize |
| CT-14 | typed action/target/expected revision/approval/idempotency, no raw argv/env | unknown field/verb and unapproved mutation denied |
| CT-15 | P3/P2 single authority, P5 CAS, P8 maintenance delegation | no direct executor/side-lane/host effects |
| CT-16 | separate preview/submit/approval and exact protected resource scope | GET/dry-run zero writes/effects |
| CT-17 | duplicate/concurrent submit and same idempotency key conflicts | one authoritative intent, reconcile unknown |
| CT-18 | cancel/disconnect/revoke, terminal receipt vs request accepted, release proof | no false stopped/READY |
| CT-19 | scoped SSE/WS/events bounded queue/time/backpressure and reauth | revoked stream ends, no cross-scope event |
| CT-20 | cursor/gap/resync and late/out-of-order status, immutable history | stale event not override current |
| CT-21 | agent relay exact origin/route/credential, fail-closed scrub and no automatic tool grants | deny bypass and secrets on errors |
| CT-22 | legacy read/login compatibility, migrated action no second authority, automatic actor disabled/scoped | old paths cannot bypass policy |
| CT-23 | stable typed errors/status, safe audit provenance, partial failure/recovery handoff | no fake success or raw command |
| CT-24 | P7.2/3 shared contract, F10/SA and P7.4/P9 transfer | exact manifest, no UI-only auth or operational PASS |
CT24. P9.1/2 all unit/contract/integration/legacy variants, P9.3 separately approved real auth/TLS/relay/runtime, P9.4 bounded stream/load stability, P9.5 migration/revoke/recovery and P9.6 evidence. Mandatory core auth/role/session CSRF/authority/negative and affected legacy regression checks not deferred.
예정 Python 3.12 stdlib, tempdir, fake clock/ports and isolated loopback only, PYTHONDONTWRITEBYTECODE=1, 120s/command. `python3 -m unittest discover -s tests/unit -p 'test_control*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_control*.py' -v`, `python3 -m unittest discover -s dashboard/tests -p 'test_cockpit_http.py' -v`, `python3 -m unittest discover -s dashboard/tests -p 'test_cockpit_signin.py' -v`, affected agent relay and lifecycle tests after safe selector review, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. CT09/10의 permission/one-use 원 variant는 격리 nonroot 및 독립 connection/process 조건 확인, root skip≠PASS. Legacy signin child 180s와 suite 호출 수를 고려한 finite 외부 bound/사유/selector 기록(C6); 기존 Handler/relay 경로 actual isolated dispatch와 no direct effect 확인. Existing test harness safety must be verified before running; no live box, external requests or actual key/code. Record exact SHA/env/command/rc/count/expected/actual/scope and forbidden-effect spies zero.

## 5. 위험·권리·수용
[위험](../../../audits/RISK-REGISTER.md), [이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [F10](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md).
SA09-F01→CT05/07/08; SA09-F02→CT05~10/23 (age/future and secret initialization static follow-up under same ID); SA06-F03/F04→CT08/11/19/21; SA05-F01/F02/F06/F10→CT10/14~18/23; SA09-F03/F04/F05/F06/F08/F09→CT12~23; SA01-F18/F26 and SA02-F08/F09/F13→CT12~18/20/22/23; SA09-F07 shared P7.3 remote partial status. 20 P7 risks original REVIEW/NOT_RUN, full exact trace P7.4. F10 I02 G1/G6 independent; R04/D03/D05 conditional P7.2, B05/B06/B08 blocked, G1/G2/G4/G5/G6/G8 unchanged. No copied source/dependency or rights waiver. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md), [시험](../../../workflow/TESTING-STANDARD.md), [Git](../../../workflow/GIT-WORKFLOW.md).
Acceptance: exact auth/role/scope/CSRF, typed snapshot/intent, legacy safe parity, no alternate runtime effects, bounded streams and redacted audit, mandatory tests/CI/SA/P9 ledger. Owned non-force Git revert only; operational/session migration rollback via approved P8, no revival of revoked credentials. P7 1/4(CT24), P0.8 10/16, next P7.2 Cockpit, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C04 / R01-DELTA-03: CT-03/04/06/11/21/22: exact agent artifact/version, origin/realm/session/revoke/egress scope와 rights를 결합. 기존 2.4.3 증거를 2.5.1에 재사용 금지, G1/G2/G6/G8/B08 및 실제 실행 별도 승인; unknown/unsupported actor는 차단. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

## 5R-2B3 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P7-COCKPIT.md): 기존 Cockpit action allowlist/session/CSRF/relay 보호 KEEP, typed principal/session/revoke/scope/expiry/intent, P3 single writer 및 P5/P8 승인 포트. nonnegative/future time bound 및 bounded relay/redaction; no local alternate writer, preview/accept≠actual effect. CT24 및 원 회귀 유지. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
