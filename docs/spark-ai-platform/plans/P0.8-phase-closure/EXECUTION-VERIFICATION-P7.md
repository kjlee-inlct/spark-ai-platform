# P0.8-7 C7 — P7 실행 가능성 검증

상태 REVIEWED_WITH_LIMITATIONS (정적 계획 검토 P7 4/4, C 누적 31/41). 입력 236956946b968080e1a08a941aa54396e3d23be5, PR #9 Draft, platform-ci 49980796523 SUCCESS (exact head). [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [C6](EXECUTION-VERIFICATION-P6.md), [B7 원본](SOURCE-VERIFICATION-P7.md), [P7 수용](../P7-cockpit/P7-PLAN-ACCEPTANCE.md). recursive tree truncated=false, 4 child 계획/3 상세 계약/기존 회귀 후보/P9 등록부 대조. 제품/fixture/browser/실제 인증/장비 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 경로 및 책임

| Child / 선행 | 신규 예정 경로 / 현재 존재 | 책임 |
|---|---:|---|
| [P7.1](../P7-cockpit/P7.1-control-api/implement_plan.md) / P6 통합·READY | 20 / 0 | control API/auth/intent/views/legacy, package 1 |
| [P7.2](../P7-cockpit/P7.2-cockpit/implement_plan.md) / P7.1 | 11 / 0 | typed JS state/views/journey and contract |
| [P7.3](../P7-cockpit/P7.3-cli-profiles/implement_plan.md) / P7.2 | 16 / 0 | CLI/profile/config proposals, package 1 |
| [P7.4](../P7-cockpit/P7.4-ui-acceptance/implement_plan.md) / P7.3 | 5 / 0 | test-only runner/integration/manifest |

50+package 2 = 52 경로(48 파일/4 fixture 디렉터리), 모두 부재. 기존 P7.2 수정 6 경로(index.html, cockpit.css, base/lanes/ops/agent.js)는 신규 수에 미포함. P7.1 existing Handler/relay 통합과 layout, P7.3 layout은 실제 생성·migration PR에서 검토·수정; 별도 authority/listener 우회 금지. P1~6 실제 ports 확인 필요, P7.3 control profiles/config_resolution은 P7.1 package 확장. P7.4는 선행 assets 소비.

- P7.1: `control/__init__.py`, `control/api.py`, `control/routes.py`, `control/schemas.py`, `control/auth.py`, `control/sessions.py`, `control/csrf.py`, `control/policy.py`, `control/intents.py`, `control/views.py`, `control/events.py`, `control/audit.py`, `control/legacy.py`, `tests/unit/test_control_auth.py`, `tests/unit/test_control_csrf.py`, `tests/unit/test_control_policy.py`, `tests/unit/test_control_views.py`, `tests/contract/test_control_api.py`, `tests/contract/test_control_authority.py`, `tests/fixtures/p7/control`
- P7.2: `dashboard/static/js/control-client.js`, `dashboard/static/js/control-state.js`, `dashboard/static/js/control-models.js`, `dashboard/static/js/control-runtime.js`, `dashboard/static/js/control-lab.js`, `dashboard/static/js/control-maintenance.js`, `dashboard/tests/test_control_views.py`, `dashboard/tests/test_control_journey.py`, `dashboard/tests/test_control_accessibility.py`, `tests/fixtures/p7/cockpit`, `tests/contract/test_control_cockpit.py`
- P7.3: `cli/__init__.py`, `cli/__main__.py`, `cli/parser.py`, `cli/control_client.py`, `cli/output.py`, `cli/commands.py`, `cli/legacy.py`, `cli/client_config.py`, `control/profiles.py`, `control/config_resolution.py`, `tests/unit/test_cli_parser.py`, `tests/unit/test_cli_profiles.py`, `tests/unit/test_cli_config.py`, `tests/contract/test_cli_control.py`, `tests/contract/test_cli_legacy.py`, `tests/fixtures/p7/cli`
- P7.4: `tests/p7_acceptance.py`, `tests/fixtures/p7/acceptance`, `tests/integration/test_p7_control_acceptance.py`, `tests/integration/test_p7_client_acceptance.py`, `tests/integration/test_p7_handoff.py`

기존 project 35/35(회귀 후보 및 helper 포함):
- `clients/claude-local.py` — blob 447fb36c0a3b55606c69eae1b6940af304bf3e76
- `clients/oc-fit-limits.py` — blob 164c4260b2e419849735713fdc5c03bc144ab5d2
- `clients/oc-merge-limits.py` — blob d6324ee409e58b094dbb62680c2cd193edda6cfa
- `clients/oc-permissions.py` — blob cb9f794aa848e736847aa393ca2821db36892b6c
- `clients/pair.py` — blob 4a2bb0ea269c7685621f80dc24483e0c26bd2e6f
- `dashboard/agent_relay.py` — blob ffd095efcde3bcf119f4d779bd14b43325c3cf3d
- `dashboard/cockpit-code.py` — blob e54c069a3784b4691a1cbed326b971336c1a2137
- `dashboard/cockpit.py` — blob 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4
- `dashboard/lifecycle.py` — blob 39671d1ecb574593fca4513692d44f77fc282439
- `dashboard/static/css/cockpit.css` — blob 4123a752a1263178c8a7b14eb5a7468de57e0b14
- `dashboard/static/index.html` — blob 753d375551fac698dec76ba7556dd80c58f1ca2d
- `dashboard/static/js/agent.js` — blob 57dda285dd245419272376aa82fd0ed7a86be671
- `dashboard/static/js/base.js` — blob 9cbcfa809d7451f02ce48501f583d14989449cb4
- `dashboard/static/js/lanes.js` — blob 84ff2e4a4e09159ad5e864cc53f382addbe33249
- `dashboard/static/js/ops.js` — blob 1113cbd96a9bc39c8f20c206a6292009560d8f29
- `dashboard/tests/pagejs.py` — blob eaf6f21d9fe808c3a69ceadf59ac851676ad4268
- `dashboard/tests/fakedom.js` — blob 939fd48e9fbafe4a9767f0eb4efae4b6e0bb3549
- `dashboard/tests/test_a11y_page.py` — blob 1ccb7ef0702dcd3ee9af82a6821c996c6cf010d8
- `dashboard/tests/test_agent_relay.py` — blob 791696920b877ec5fc9881cd31de545d49a5c9cb
- `dashboard/tests/test_agent_relay_session.py` — blob b79608fc413e0d9e656924f954d02e0896dabd63
- `dashboard/tests/test_cockpit_http.py` — blob 87e81f0ddeee2c97a52779889839831c35a61738
- `dashboard/tests/test_cockpit_signin.py` — blob 8aa376fdb11fd52d4be19c14d7dd2ccf64c167ca
- `dashboard/tests/test_lifecycle.py` — blob 7e4e2aac846c6e3f840e41a4d4afa75cc58703e7
- `dashboard/tests/test_ocr_relay.py` — blob 2fbdd3d895d57aba672261acf7e7310aad8ec5b4
- `dashboard/tests/test_page_behaviour.py` — blob e3b51cce10f833f5e74a312eb2ebd37ae35d5a73
- `dashboard/tests/test_page_wiring.py` — blob 8fad0fbd00389eb96aeb71ee5e31700102880e37
- `install.sh` — blob 392533e641cc49e04a7970b43ee2d03f89946a2a
- `lanes/conformity.py` — blob 73ce683f29a63c0192a5552027a83faf59663ed7
- `tests/test_conformity_classify.py` — blob 1c05b3db101d3e80aa93af463745879831e23482
- `tests/test_layout.py` — blob bfa3409f34da9f6624ca4d23babb0ca2863c7728
- `tests/test_oc_fit_limits.py` — blob 5d0ccb8c0e4f94b924dca4f45163e9cb5cef7476
- `tests/test_oc_merge_limits.py` — blob 834aac42011efaea6fd81579b6b01c8466a854e4
- `tests/test_pair_tool.py` — blob 4a422fb03a72670e7758ea1a17901fc82a3e7597
- `tests/test_platform_ci.py` — blob 365c0fbe91c0a57d949a531ea37d475f731a5af8
- `tools/platform_ci.py` — blob a74bd42c07d7979cc1b7d9d1ffc0a096ee514002

외부 원본은 B7 및 기존 SA/권리 근거 재사용, 이번 신규 외부 조회·복사·실행 없음.

## 2. 명령·환경·fixture·기대

공통 격리 repo root Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, temp config/session/clock/fake authority/peer, isolated loopback and no egress. C1~6 공통 guard, exact base/SHA/selector/count/rc/expected/actual/env/scope/rights/evidence. 신규 suite 120s/command, existing suite의 호출 수/내부 timeout에 맞춘 유한 외부 bound(C6). 실제 서비스/credential/host config/SSH/sudo/engine/agent/browser session 금지. Node/fake DOM과 실제 browser proof 분리.

| Child | 예정 선택 명령 | 최소 검증 및 원 조건 |
|---|---|---|
| P7.1 | unit/contract test_control*.py, dashboard/tests test_cockpit_http/signin 및 relevant relay/lifecycle | CT01~24 대표 auth-before-body, scope/realm, session issue/revoke/future-age, CSRF, one-use, exact intent/journal, bounded events/relay redaction, no alternate effects |
| P7.2 | contract test_control_cockpit.py, dashboard/tests test_control*, test_page_wiring/behaviour/a11y_page; affected legacy media/relay | UI01~26 대표 typed state, stale/partial/unknown, no replay on reload/tab, safe escaping/relay identity, keyboard/focus and legacy |
| P7.3 | unit/contract test_cli*.py; **python3 tests/test_oc_merge_limits.py**, **python3 tests/test_oc_fit_limits.py**; unittest discover tests test_pair_tool.py/test_conformity_classify.py | CL01~26 대표 typed argv/read/intent, role vs presentation/install/runtime, provenance, per-file/local/remote partial, no implicit restart |
| P7.4 | integration test_p7*acceptance.py **and** test_p7_handoff.py, affected CT/UI/CL/P1~6 and dashboard regressions | CA01~14 representatives, 90-group manifest, CA14 separate handoff, UI/CLI parity and no effects |

공통 layout/platform-ci/syntax --base 원 명령. [Control](../P7-cockpit/P7.1-control-api/CONTROL-API-CONTRACT.md): distinct principal/realm, durable revocation, exact Origin/Host/TLS/CSRF, typed intent and sole authority, bounded events. [Cockpit](../P7-cockpit/P7.2-cockpit/COCKPIT-VIEW-CONTRACT.md): read/preview/approval separation, no browser journey writer, explicit stale/unknown, verified relay identity, local assets. [CLI](../P7-cockpit/P7.3-cli-profiles/CLI-PROFILE-CONTRACT.md): distinct non-browser credential, typed precedence with hard safety gates, 8 profile labels and Enterprise excluded, exact per-file/remote receipt and no implied approval.

정적 직접 확인: tests/test_oc_merge_limits.py 및 tests/test_oc_fit_limits.py는 main()/__main__ 직접 assertion script이며 unittest TestCase/selector가 없음. 전자는 subprocess 및 temp files, 후자는 fake sudo/systemctl 및 subprocess injection, HOME override 사용. tests/test_pair_tool.py의 fake SSH도 L67에서 실제 sh -c를 실행하므로 fake transport alone이 no-effect 보증 아님; owned root/command inventory/isolated process 확인. dashboard/tests/test_cockpit_http.py L67–138 FakeBox/DRY_RUN/offline/redirected UNIT_PATHS/temp config 및 실제 loopback Handler; 주석의 과거 real host/network access 이력 유지. test_cockpit_signin.py L303–310 child timeout=180, L331/406 root skip, 실제 비root permission boundary 필요. pagejs.py L1–8/72–100 Node fake DOM, layout=0, missing Node CI fail/local skip, default 60s per subprocess, script order from index.html. 해당 code sections 직접 확인; 전체 legacy suite safety/route inventory 전수 확인 및 실행 아님.

## 3. 발견 및 조치

- C7-01: control/cli root 및 init 책임 미명시. P7.1 control/__init__.py, P7.3 cli/__init__.py 추가 계획, 해당 root 실제 생성 PR에서만 tests/test_layout.py ROOT_DIRS 좁게 수정. P7.1 기존 dashboard/cockpit.py Handler/legacy routes와 agent_relay.py 연결/denial 책임 명시, P7.2 index.html script order 및 pagejs SCRIPTS 확인, actual managed route에서 독립 fake 아닌 실제 통합 경로를 격리 시험. 기존 전수 route inventory는 착수 전 필수, 미확인 effect는 BLOCKED. No second listener/authority bypass.
- C7-02: P7.3 예정 unittest discover 명령 2개가 실제 direct script(main)와 불일치. test_oc_merge_limits.py/test_oc_fit_limits.py를 python3 직접 실행으로 정정; actual main/rc/assertion coverage 기록, 빈 discovery 성공 금지. fake SSH/command shim도 실제 child process를 실행하므로 전체 선택 경로/owned temp file/HOME/config/env/no egress/child cleanup 확인. 기존 설정/실제 remote/host service 사용 금지. CT09/10 permission/one-use case는 격리 비root 및 독립 connection/process 필요한 원 variant 확인, root skip을 PASS로 취급 금지. Legacy signin 180s child와 pagejs 60s repeated calls는 C6 finite external budget 규칙 적용, 사유/selector/timeout 기록. 
- C7-03: Node/pagejs fake DOM은 렌더링·브라우저 접근성·CSP/실제 TLS attestation 아님. 고정 Node/runner 및 script order/fixture identity, synthetic request/response and no egress 확인; missing required Node/selector BLOCKED, local skip≠PASS. 실제 browser/TLS/relay/permission/remote 검증은 별도 승인 및 P9 variant로 보존. UI/CLI authority/preview/receipt parity와 stale/revoke/error/escaping 대표 필수.
- C7-04: P7.4 harness 자체 호출 및 CA14 handoff separate selector 보존. tests/p7_acceptance.py aggregation/manifest/receipt에서 empty/missing/duplicate/FAIL/skip/stale/rights/scope/actual-vs-fake 부정을 검증; test_p7_handoff.py는 acceptance glob 미포함, 별도 명령 필수. owner+ID, variant/destination, actual entry/count/temporary report/finite bound 명시, 별도 CLI 강제 아님.

## 4. SA·권리·이관 및 복구

[SA 인덱스](../../audits/source-analysis/README.md), [위험 추적](../P7-cockpit/P7-RISK-TRACE.md), [원 이관](../P9-validation/TRANSFER-GROUPS-P5-P8.md), [수용](../P7-cockpit/P7-PLAN-ACCEPTANCE.md). SA09/06 사전·마감, F10, 원 20 위험 REVIEW/NOT_RUN(공유 SA09-F08/P6, F07/P8 포함). R04/I02/D03/D05/B05/B06/B08, G1/G2/G4/G5/G6/G8 유지, B05/B06/B08 blocked. R-03 G7/restore UNKNOWN, P5 YAML 및 P6 dataset/provider 제한 유지. No external asset/dependency adoption, no Enterprise certification.

| 원 owner | 원 그룹 | 주요 목적지 | 수 |
|---|---|---|---:|
| P7.1 | CT-01, CT-02, CT-03, CT-04, CT-05, CT-06, CT-07, CT-08, CT-09, CT-10, CT-11, CT-12, CT-13, CT-14, CT-15, CT-16, CT-17, CT-18, CT-19, CT-20, CT-21, CT-22, CT-23, CT-24 | P9.1/2 | 24 |
| P7.2 | UI-01, UI-02, UI-03, UI-04, UI-05, UI-06, UI-07, UI-08, UI-09, UI-10, UI-11, UI-12, UI-13, UI-14, UI-15, UI-16, UI-17, UI-18, UI-19, UI-20, UI-21, UI-22, UI-23, UI-24, UI-25, UI-26 | P9.1/2 | 26 |
| P7.3 | CL-01, CL-02, CL-03, CL-04, CL-05, CL-06, CL-07, CL-08, CL-09, CL-10, CL-11, CL-12, CL-13, CL-14, CL-15, CL-16, CL-17, CL-18, CL-19, CL-20, CL-21, CL-22, CL-23, CL-24, CL-25, CL-26 | P9.1/2 | 26 |
| P7.4 | CA-01, CA-02, CA-03, CA-04, CA-05, CA-06, CA-07, CA-08, CA-09, CA-10, CA-11, CA-12, CA-13, CA-14 | P9.2 | 14 |

원 수용표와 이관표 owner+ID+주요 route 순서 90/90 EXACT, 4 owner, 76+CA14. CA01~14 P9.2. 보충 원 route P9.3 actual ingress/auth/relay/client/runtime (CT03~10/15/18~22, UI03/05~07/14~21/24, CL02~04/09~12/20~25, CA02~03/06~10/13); P9.4 stream/concurrency/stability (CT09/17~20, UI12~17/20/22~23, CL10~11/22~23, CA07~10/13); P9.5 config/session/peer/migration/recovery (CT06/10/18/22~23, UI15~17/20/24~25, CL17~23/26, CA03/07~08/11~14); P9.6 evidence/affected reruns. Actual variants/receipts 미생성. Preserve prior refs/FAIL, no replay/restart or revive revoked credential, per-target partial reconcile and separate approved rollback, Git owned non-force revert. P8 actual migration/restore/installation approval separate and P7 actual integration/CI/READY required.

C7 제한 명시 정적 검토 완료, 누적 31/41. 다음 C8 P8.1~8.4(94 그룹). -7 미체크, C8~C9/D/E 미완료.
