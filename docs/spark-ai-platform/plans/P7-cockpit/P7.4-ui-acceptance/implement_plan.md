# P7.4 — UI/CLI 통합 수용 및 P8 인계

상태 TODO / P0.8-5.7 부분 D 계획. 입력 0b477dca6d542faa8de6a8dd29cf722c6010189a, PR #9 Draft, platform-ci 49799595559 SUCCESS(policy SUCCESS; unrelated jobs SKIPPED). 선행 P7.1~7.3 SOURCE_VERIFIED/통합 CI/READY. 예약 branch test/p7.4-ui-acceptance, PR [P7.4] test: UI 수용 시험, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 경계
[상위](../implement_plan.md), [계획 수용](../P7-PLAN-ACCEPTANCE.md), [위험 추적](../P7-RISK-TRACE.md), [Control](../P7.1-control-api/CONTROL-API-CONTRACT.md), [Cockpit](../P7.2-cockpit/COCKPIT-VIEW-CONTRACT.md), [CLI/Profile](../P7.3-cli-profiles/CLI-PROFILE-CONTRACT.md), [P6](../../P6-lab/P6-PLAN-ACCEPTANCE.md), [P8](../../P8-release/implement_plan.md), [P9](../../P9-validation/implement_plan.md).
CT24/UI26/CL26 원 76개 그룹 + CA14 횡단 그룹. 기존 P7.1~3 fixed legacy source evidence reused, 3 child plan blobs and original group IDs checked; no additional source execution or full route audit. Before implementation review exact merged SHA, current delta, SA09/06 and F10 rights, legacy route/action/CLI/media/relay inventory. UI and CLI use same P7.1 control API, single authority remains P3/P2/P5/P8; no raw GPU, host, engine, remote, external provider/tool, actual profile install, cleanup, real credentials, configuration or recovery without separate approval. Source acceptance not full UX/security/operational certification.

## 2. 예정 시험 자산 및 환경
| 예정 경로 | 책임 |
|---|---|
| tests/p7_acceptance.py | 90 group ID/variant/selector/expected/actual/rights/evidence/P9 destination manifest |
| tests/fixtures/p7/acceptance/ | synthetic principal/session/role/CSRF, typed snapshots/events/receipts, config/peer faults, fake control ports |
| tests/integration/test_p7_control_acceptance.py | CA01~08, CA09~10 cross-client policy/state/authority and session |
| tests/integration/test_p7_client_acceptance.py | CA07~13 UI/CLI/legacy/partial/a11y and recovery |
| tests/integration/test_p7_handoff.py | CA14 manifest, rights, P8/P9 |
| 선행 | P7.1~3 unit/contract/representative UI/CLI/legacy and P1~P6 affected port regression |
Actual changed P7 source, isolated temp config/session store, fake time and scoped mock authorities/peer/provider OFF, isolated loopback and existing owned offline fake DOM/browser only if safe/available. No real credentials, actual subprocess/SSH/network/host or installation. Real browser variants separately tracked from fake DOM; no optional download. Missing required minimum check is BLOCKED, not PASS.

## 3. 횡단 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| CA-01 | exact versioned Control route/schema, legacy safe parity, authentication before protected body and bounded parsing | wrong version/unknown route/invalid frame denied |
| CA-02 | principal/role/scope and browser session-bound CSRF, non-browser credential realm, revoke and trusted origin/TLS | cross-session token, cross-role, foreign endpoint denied |
| CA-03 | credential/secret file owner/mode/atomicity, redaction on errors/events/logs/export and audit | unsafe store and secret canary deny/leak zero |
| CA-04 | P1~P6 typed identity/observations/catalog/serving/resource/gateway/report/maintenance and freshness | UNKNOWN not empty/idle/READY |
| CA-05 | exact generation/base/profile provenance, UI/CLI parity and no inferred approval | stale/malformed record/override blocked |
| CA-06 | exact preview/approval/intent and sole P3/P2/P5/P8 authorities; no host, direct engine, auto change | read/preview and unapproved submit zero effects |
| CA-07 | single journey/journal and idempotency across UI/CLI/tabs, disconnect/reload/duplicate/partial | no blind retry or next browser step |
| CA-08 | cancellation/timeout/unknown-held/terminal/release proof and reconciliation | missing process or busy lookup not STOPPED |
| CA-09 | scoped bounded events, sequence/gap/revoke/backpressure, stale errors | old event cannot overwrite, revoked stream ends |
| CA-10 | relay identity/origin/scope, agent/bench no auto-resume/load, P6 proposal-only | missing ID/no approval blocks, no raw token |
| CA-11 | profile/legacy config/remote partial receipt, preservation and rollback intent; no auto restart | exact per-file/local/remote status, no fake global success |
| CA-12 | role vs UI presentation vs installation profile vs runtime mode, typed CLI errors and noninteractive; rights restrictions | Full/Custom/Advanced no elevation, Enterprise excluded |
| CA-13 | legacy navigation/login/media/CLI/help, keyboard/focus/a11y and safe error state | affected legacy representatives and no effect bypass |
| CA-14 | 76 original + CA14 manifest, original 20 risks and F10 rights, P8 readiness and P9 destinations | missing/empty/stale evidence blocks acceptance |
CA14 new; original 76 groups and original conditions preserved. P9.1/2 full unit/contract/negative/CPU/UI/CLI/regression; P9.3 approved actual GB10/auth/TLS/relay/client/runtime; P9.4 stability/stream/concurrency; P9.5 migration/config/peer/install/recovery; P9.6 evidence and reruns. Mandatory child safety/auth/role/CSRF/authority/state/negative and CA14 plus affected CA representatives not deferred.

## 4. 실제 작업 체크리스트 및 명령
- [ ] P7.1~3 exact integrated source/CI/receipts; SA09/06, F10, 20 original risk IDs/rights, existing route/action/CLI/media inventory.
- [ ] implement 90-group manifest and synthetic fixtures; cross-client parity/identity/policy/state/journey/partial/legacy/a11y.
- [ ] run mandatory representative CA and affected CT/UI/CL/P1~P6 safety checks; verify exact nonempty selectors and fault cases; resolve blocking defects.
- [ ] record SHA/command/env/selector/count/rc/expected/actual/scope/approval/rights/reason, ID+variant+P9 destination ledger; source-analysis delta/index and P8 handoff.
- [ ] P7 SOURCE_VERIFIED only after required tests and review; P8 READY/CHANGE_REQUIRED/BLOCKED evaluation, same-PR merge basis, CI/review/conflict, post-merge develop SHA/CI/delta and P8 READY before P8.1.
예정 Python 3.12 stdlib, tempdir/fake ports, PYTHONDONTWRITEBYTECODE=1, 120s per command. `python3 -m unittest discover -s tests/integration -p 'test_p7*acceptance.py' -v`, `python3 -m unittest discover -s tests/integration -p 'test_p7_handoff.py' -v`, affected child selectors, `python3 -m unittest discover -s dashboard/tests -p 'test_cockpit_http.py' -v`, `python3 -m unittest discover -s dashboard/tests -p 'test_cockpit_signin.py' -v`, affected page/relay/legacy tests after harness safety review, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. Integration에서 tests/p7_acceptance.py manifest/receipt/aggregation 자체 호출로 CA14 empty/missing/duplicate/FAIL/skip/stale/rights/scope/actual-vs-fake 부정 검증. test_p7_handoff.py는 별도 필수 selector. 임시 manifest/report, actual entry/count/finite bound 기록; 별도 CLI 강제 아님. All prospective NOT_RUN; validate paths and execution scope, no empty/skip-as-PASS. No actual browser/agent/engine/client config execution here.

## 5. 수용·복구·인계
[정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md), [시험](../../../workflow/TESTING-STANDARD.md), [Git](../../../workflow/GIT-WORKFLOW.md), [자율 전환](../../../workflow/AUTONOMOUS-DEVELOPMENT.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md). 20 existing risks REVIEW/NOT_RUN, F10 original rights retained, B05/B06/B08 blocked. P8 consumes immutable proposed component manifest and exact base/diff/approval refs, per-file/peer receipt and unknown/reconcile, session/credential migration and identity readiness, legacy preservation, protected assets and exact ownership. P8 actual effect requires separate authorized path, no auto install/delete/restart/restore or revival of revoked credentials. Enterprise excluded and Manual exclusive remains default. R-03 G7/restore and P5/P6 limits retained. Owned non-force Git revert only, actual recovery separately approved P8/P9. Plan acceptance -5.7 only; actual P7/P8 TODO.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C02 / R01-DELTA-01: CA-04/05/06/10/14: UI/CLI 동일한 typed unknown, declared vs observed port, two comment formats/empty flag/unknown unit legacy 표시와 managed dispatch 차단을 검증한다. stale/unknown에서는 action/relay 효과 없음; 기존 수용 및 G1/G6 유지. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

## 5R-2B3 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P7-COCKPIT.md): CT24+UI26+CL26+CA14=90 및 모든 variants 유지. 기존 isolated loopback/fake DOM/a11y harness 우선, cross-client same policy/session/revoke/no-bypass/partial/unknown, exact P8 manifest 및 P9 evidence. Fake DOM≠actual browser/operational proof. 실제 TODO, 선행·원 체크박스·수용 조건 불변.

## Phase 융합 수용 직접 연결 (GOV-04)
기존 마지막 종료 평가 체크에 [필수 융합 수용](../../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
