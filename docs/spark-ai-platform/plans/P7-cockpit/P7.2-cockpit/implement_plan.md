# P7.2 — Cockpit 통합 화면 상세 실행 계획

상태 TODO / P0.8-5.7 부분 B 계획. 입력 479e39c20ed51cfcd9a527e69d4d0402764185e1, PR #9 Draft, platform-ci 49787596541 SUCCESS(policy SUCCESS; unrelated jobs SKIPPED). 선행 P7.1 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p7.2-cockpit, PR [P7.2] feat: Cockpit 화면, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 범위
[상위](../implement_plan.md), [화면 계약](COCKPIT-VIEW-CONTRACT.md), [P7.1 Control](../P7.1-control-api/CONTROL-API-CONTRACT.md), [P6 수용](../../P6-lab/P6-PLAN-ACCEPTANCE.md), [P5 수용](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P4 수용](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [P3 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P2 수용](../../P2-resources/P2-PLAN-ACCEPTANCE.md), [C08](../../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C10](../../../research/comparisons/SECURITY-COMPARISON.md), [SA09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [SA06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md).
Alzeo 기존 Cockpit을 유지·점진 확장. P7.1 read model/typed intent만 소비하고 모델/Recipe/Runtime/Resource/Gateway/Benchmark/AI Lab/Maintenance 화면을 통합한다. 기능 숨김은 보안 경계 아님; server-side role/scope/CSRF 및 exact approval 검증 유지. No direct GPU, shell, Docker, systemd, Registry write, agent/provider credentials, automatic run/resume/activation/rollback, downloads or actual delete. Profile은 표시 방식, 설치 profile 및 권한 변경은 P7.3/P8 별도. 현재 화면 제작, screenshot, 외부 자산 사용, 실제 브라우저 시험 없음.

## 2. 고정 소스 근거 (static only)
7 distinct legacy source/test blobs, selected ranges, no full UI audit. 기존 기능 및 실패 경계 보존.
| 경로 / blob | 관측 및 계획 |
|---|---|
| dashboard/static/index.html / 753d375551fac698dec76ba7556dd80c58f1ca2d | 1–120 local theme/CSS, skip link, navigation, header/status/notices/main; preserve accessible layout and old view routes |
| dashboard/static/js/base.js / 9cbcfa809d7451f02ce48501f583d14989449cb4 | 1325–1390 browser constructs multi-step prepare/apply/stop based on state; 1634–1698 sequential runAction/waitJob, retry from failed index and done/booting message. Move journey execution/terminal/reconcile to P3 server journal; UI never interprets missing engine as proof of stop |
| dashboard/static/js/lanes.js / 84ff2e4a4e09159ad5e864cc53f382addbe33249 | 1–90 lane cards and state-sensitive action/boot/stop warnings; preserve clear impact but get authoritative target/plan/approval |
| dashboard/static/js/ops.js / 1113cbd96a9bc39c8f20c206a6292009560d8f29 | 1–95 traffic counters, lifecycle post-apply and missing metrics/engine labels; distinguish unavailable/idle/loading and generation-bound observations |
| dashboard/static/js/agent.js / 57dda285dd245419272376aa82fd0ed7a86be671 | 1–80 relay identity probes before credentialed request, iframe kept across views; legacy missing relay ID fallback mounts. Require exact authorized relay identity, no credentialed unknown/foreign endpoint or fallback; bounded reconnect and revocation |
| dashboard/tests/test_page_wiring.py / 8fad0fbd00389eb96aeb71ee5e31700102880e37 | 1–95 existing pagejs/fake DOM action sheet wiring and CSS regressions; retain behavior with typed intents, no live actions |
| dashboard/tests/test_a11y_page.py / 1ccb7ef0702dcd3ee9af82a6821c996c6cf010d8 | 1–95 keyboard file input labels, focus/title navigation, screen-reader badge; preserve actual accessibility assertions, extend for new panels |
[Studio 기존 분석](../../../research/repositories/SPARK-STUDIO-ANALYSIS.md): fixed 6062680394b43e487a175c55c877350929fad2b6, local UI/vendor, Model Library/Forge/Lab/Cluster usability reference only. 기존 SA/C08/C10 근거이며 이번 Studio source 재조회 아님. 기본 unauthenticated bind, direct engine/terminal and autonomous recovery not adopted. R04/G1/G4/G5/G6 conditional, D03/D05 dependency/notice review; B05 UI assets/fonts/vendor, B06 dependency and B08 artifacts BLOCKED. No new copied UI/code/font/icon/assets or packages. Alzeo inherited assets kept unchanged; do not assume upstream MIT covers third-party assets.

## 3. 예정 파일 및 순서
| 예정 경로 (logical) | 책임 |
|---|---|
| dashboard/static/index.html, static/css/cockpit.css | retain navigation/deep links, accessible responsive panels, local assets |
| dashboard/static/js/control-client.js, control-state.js | typed versioned P7.1 client/read cache, cursor/reconcile, CSRF/session; no authority |
| dashboard/static/js/control-models.js, control-runtime.js | Registry/resource/runtime/Gateway projections and approved intent sheets |
| dashboard/static/js/control-lab.js, control-maintenance.js | scoped benchmark/eval/proposal/receipt and maintenance preview/status |
| dashboard/static/js/base.js, lanes.js, ops.js, agent.js | narrow compatibility adapters, replace migrated browser orchestration, safe relay |
| dashboard/tests/test_control_views.py, test_control_journey.py, test_control_accessibility.py | fake DOM/owned local browser harness, mock Control API, legacy regression |
| tests/fixtures/p7/cockpit/, tests/contract/test_control_cockpit.py | deterministic snapshots/roles/events/errors, route/intent/scope contract |
- [ ] P7.1 integrated/CI/READY; current source delta, old view/route/action inventory incl media/accessibility, SA09/06/F10 and rights.
- [ ] implement shared control-client/state/event projection, scope invalidation and explicit stale/partial/unknown.
- [ ] preserve existing view routes and add typed panels; exact state/evidence semantics, no hidden network or asset fetch.
- [ ] integrate preview/approval/submit and receipt/journey/cancel/reconcile UX; safe relay identity and no autonomous execution.
- [ ] mandatory representative UI/state/authority/negative/legacy checks, record P9 ledger/SA, P7.3 shared view/profile/intent handoff. P7.4 full integration.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| UI-01 | preserved existing navigation/deep links and legacy model/media/agent views | old route not lost; safe compatibility |
| UI-02 | Control API version/schema/role/scope, no alternate endpoints | invalid response fails closed |
| UI-03 | authenticated state/CSRF/logout/revoke and cache/session partition | no prior principal data or action |
| UI-04 | model/recipe/artifact/alias revision and provenance/read-only view | installed vs selected vs serving distinct |
| UI-05 | Runtime generation/lease/job/readiness/health and partial data | accepted/booting not READY |
| UI-06 | resource UMA/PLE/ATS/storage/headroom units/freshness | unknown not zero; no double count |
| UI-07 | Gateway route/protocol/health and scoped metrics | unavailable not idle or ready |
| UI-08 | BM/EV quality/metrics/workload/scope/denominator | skipped/partial/incomparable not PASS |
| UI-09 | AF/OP proposal-only typed evidence and candidate lineage | no auto activate or unverified gain |
| UI-10 | maintenance preview, protected assets, ownership/approval/receipt | no direct delete/install/restore |
| UI-11 | coherent snapshot, explicit per-source stale/unknown/partial | registry unavailable not empty |
| UI-12 | cursor/gap/out-of-order/new generation and resync | old event cannot overwrite new state |
| UI-13 | request timeout/reconnect/backpressure and bounded polling | no auto mutation/replay |
| UI-14 | preview versus approval, exact target/revision/impact | changed generation or scope requires fresh intent |
| UI-15 | single authoritative server journey/operation receipt | browser closing cannot run next step or re-submit |
| UI-16 | duplicate click/tab and ambiguous receipt, reconcile | no second intent or blind retry |
| UI-17 | cancel/timeout/error/partial and actual terminal proof | request accepted not stopped or released |
| UI-18 | separate UI profile/role, capability visible/disabled reason | profile does not grant privilege |
| UI-19 | text escaping, redaction, scoped logs/export/error/secret | untrusted text inert, canary absent |
| UI-20 | relay exact identity/origin/session and sandboxed boundary | missing/mismatch relay cannot mount/credential |
| UI-21 | explicit agent/tool/bench approval, no automatic resume or load | forbidden-effect spies zero |
| UI-22 | keyboard/focus/modal/navigation/labels/live status | accessible focus and readable error |
| UI-23 | desktop/mobile/responsive/theme and local asset rights | no unapproved CDN/font/vendor |
| UI-24 | legacy view/action/media/login/route regression and safe failure | maintain functions; no legacy effect bypass |
| UI-25 | audit/correlation/receipt and user-facing failure message | no false success or secret trace |
| UI-26 | P7.3 profile/CLI consistency, P7.4 manifest/P9 variants, F10/rights | exact groups and all outcomes |
UI26. P9.1/2 full unit/contract/UI/legacy variants, P9.3 approved real ingress/relay/runtime, P9.4 browser stream/load stability, P9.5 recovery/migration, P9.6 evidence. Mandatory role/session/stale/intent/no-effect/legacy/accessibility representative checks retained.
예정 Python 3.12 + existing pagejs/Node/local browser only if available and approved dependency rights, no package installation by default. tempdir, deterministic fake Control port, no real credentials/host/network. PYTHONDONTWRITEBYTECODE=1, 120s/command (bounded browser timeout). `python3 -m unittest discover -s tests/contract -p 'test_control_cockpit.py' -v`, `python3 -m unittest discover -s dashboard/tests -p 'test_control*.py' -v`, `python3 -m unittest discover -s dashboard/tests -p 'test_page_wiring.py' -v`, `python3 -m unittest discover -s dashboard/tests -p 'test_page_behaviour.py' -v`, `python3 -m unittest discover -s dashboard/tests -p 'test_a11y_page.py' -v`, affected login/relay/legacy media and lifecycle selectors after safety review; `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. pagejs.py의 index.html script order 및 SCRIPTS, pinned Node/fixture identity, no egress 확인; default 60s/child 반복 호출은 finite 외부 예산 기록. Fake DOM layout=0, local Node skip≠PASS; required missing BLOCKED, actual browser/a11y/TLS evidence 별도 P9 승인. Commands prospective NOT_RUN; inspect actual runner and test count, missing browser/dependency is BLOCKED/TEST_DEFERRED per policy not PASS; required safety representatives cannot be waived. No actual user/browser session or network requests.

## 5. 위험·권리·수용
[위험](../../../audits/RISK-REGISTER.md), [이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [F10](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md).
SA09-F01/F02→UI02~03/14; SA09-F03/F04/F06 and SA02-F08/F09/F13→UI05/11~17/21/24; SA09-F05/F08 and SA06-F03/F04→UI13/19~21; SA09-F09→UI04/11; SA05-F01/F02/F06/F10→UI10/14/19/25; SA01-F18/F26→UI05/10/11/17/25; SA09-F07 shared P7.3. 20 original risks REVIEW/NOT_RUN, full trace P7.4. R04 G1/G4/G5/G6, I02 G1/G6, D03 G2/G6, D05 G1/G2/G5/G6 conditional; B05 G5/G8, B06/B08 G2/G8 BLOCKED. Existing P5 G7/R-03 and P6 dataset/provider boundaries unchanged. No unauthorized assets or dependency. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md), [시험](../../../workflow/TESTING-STANDARD.md), [Git](../../../workflow/GIT-WORKFLOW.md).
Acceptance: exact P7.1 contract/roles, legacy parity, safe state projection and server-owned journey, zero unauthorized effects, representative UX/accessibility/error checks, CI/SA/ledger. Owned non-force Git revert only; no operational restore or session revival. P7.3 consumes same typed state/intent/profile rules. P7 2/4(CT24+UI26=50), P0.8 10/16, next P7.3, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C02/C04 / R01-DELTA-01/03: UI-05/07/11/20/21: unknown unit/flag/port의 legacy 표시 fallback은 실제 ready·relay identity 아님; stale/missing/mismatch는 표시하되 dispatch/relay credential/auto-resume 금지. OpenCode 2.5.1은 기존 2.4.3 증거로 인증하지 않으며 exact artifact/rights/egress/session 검증 및 별도 승인 필요. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

## 5R-2B3 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P7-COCKPIT.md): 기존 Dashboard layout/navigation/lane/agent/traffic/action sheet/a11y KEEP. browser journey는 P3 typed operation/journal/receipt로 이관, stale/missing≠stop/READY, exact relay ID 전 credentials/frame 금지. P5 catalog와 P6 redacted evidence/proposals read-only. UI26 유지, 외부 UI assets 채택 없음. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
