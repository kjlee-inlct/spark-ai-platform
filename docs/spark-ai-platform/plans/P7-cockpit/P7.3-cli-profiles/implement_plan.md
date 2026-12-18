# P7.3 — CLI 및 사용자 Profile 상세 실행 계획

상태 TODO / P0.8-5.7 부분 C 계획. 입력 f70a260b087595edde716385bbf24912602a897f, PR #9 Draft, platform-ci 49788905368 SUCCESS(policy SUCCESS; unrelated jobs SKIPPED). 선행 P7.2 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p7.3-cli-profiles, PR [P7.3] feat: CLI 및 Profile, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표와 범위
[상위](../implement_plan.md), [CLI/Profile 계약](CLI-PROFILE-CONTRACT.md), [P7.1 Control](../P7.1-control-api/CONTROL-API-CONTRACT.md), [P7.2 Cockpit](../P7.2-cockpit/COCKPIT-VIEW-CONTRACT.md), [P3](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P5](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P6](../../P6-lab/P6-PLAN-ACCEPTANCE.md), [P8](../../P8-release/implement_plan.md), [D04](../../../research/decisions/INTEGRATION-STRATEGY.md), [C08](../../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C10](../../../research/comparisons/SECURITY-COMPARISON.md), [SA09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md).
Unified management CLI consumes same typed Control API as Cockpit; explicit non-browser management principal/capability and approval, no direct privileged execution. Beginner/Advanced presentation separate from role, installation component profile and operational mode. Preserve user choices and legacy safe read/help/config behavior. Profile selection produces an immutable proposed manifest, not package install/start/download/permission grant. P8 installation/upgrade/migration/recovery and P9 real validation separate. Enterprise historical proposal remains excluded pending existing gates; Full/Custom never bypass restrictions. Manual exclusive default, no automatic scheduler, multi-resident or agent/tool grant.

## 2. 고정 소스 근거 (static only)
7 distinct legacy blobs at input; selected ranges, not exhaustive CLI audit, no subprocess or host execution.
| 경로 / blob | 관측 및 설계 연결 |
|---|---|
| clients/oc-fit-limits.py / 164c4260b2e419849735713fdc5c03bc144ab5d2 | 505–574 multiple artifact/user/shadow config edits, partial rc, optional restart and regeneration. Need exact per-file plan/receipt, no unapproved restart, report partial |
| clients/pair.py / 4a2bb0ea269c7685621f80dc24483e0c26bd2e6f | 646–683 local unpair then remote notification, remote failure reported; distinguish local/remote proof and reconciliation, no implicit SSH |
| clients/oc-permissions.py / cb9f794aa848e736847aa393ca2821db36892b6c | 1–27 server matcher normalization/wildcards; do not equate client pattern with management authority |
| clients/claude-local.py / 447fb36c0a3b55606c69eae1b6940af304bf3e76 | 205–235 default permission-mode and caller override, separate upstream subcommands; explicit upstream bypass flags never accepted as management capability |
| clients/oc-merge-limits.py / d6324ee409e58b094dbb62680c2cd193edda6cfa | 1–95 targeted merge/backup, documented rc 0/1/3 and v1/v2 ordered permission schema; preserve user data, validate actual parser/transaction before adoption |
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 1–110 pinned defaults, env capture, atomic file replacement helper and unsupported knob warnings; explicit provenance/override, do not run installer in CLI planning |
| lanes/conformity.py / 73ce683f29a63c0192a5552027a83faf59663ed7 | 585–716 lock/installed.json choice and recommendation, absent record, conservative keep on error; observation/recommendation/explicit choice/effective state distinct, no false installed status |
Existing D04 profile proposal (8 candidates including Enterprise), C08/C10, P0.4 SA01/02/05/06/09 and F10 retained. No new external code, dependency, UI asset or actual client configuration. Existing upstream tool-specific semantics require version-matched verification later.

## 3. 예정 파일 및 순서
| 예정 경로 (logical) | 책임 |
|---|---|
| cli/__init__.py, cli/__main__.py, cli/parser.py, cli/control_client.py | typed argv, help/version, explicit endpoint and management identity, no shell |
| cli/output.py, cli/commands.py | stable JSON/text/exit, scoped read and preview/submit/status/cancel/reconcile |
| control/profiles.py, control/config_resolution.py | versioned profile manifest, provenance and validation, no effect |
| cli/legacy.py, cli/client_config.py | old command inventory/delegation, exact per-file preview/receipt, no direct remote mutation |
| tests/unit/test_cli_parser.py, test_cli_profiles.py, test_cli_config.py | parser/schema/precedence/role/negative |
| tests/contract/test_cli_control.py, test_cli_legacy.py, tests/fixtures/p7/cli/ | fake Control API/clock/file/peer; no live credentials or host |
| 기존 필요 수정 | tests/test_layout.py — cli root 실제 생성 시 ROOT_DIRS에 추가, 기존 검사 보존. |

- [ ] P7.2 integrated source/CI/READY, review current CLI/help/actions/version, C08/D04/SA/F10 and P7.1/2 contracts.
- [ ] implement typed command/read/output/management auth boundary, no arbitrary argv/env or inference credential reuse.
- [ ] implement presentation/profile/config resolution and exact proposed manifest with provenance, blocked capability and stale/error handling.
- [ ] safe legacy delegation, client config plan/approval/receipt and remote partial reconcile, P8 separate effects.
- [ ] mandatory representative tests/CI/SA/rights/P9 ledger and P7.4/P8 handoff.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| CL-01 | versioned typed command/argv/help, strict unknown option/target/schema | invalid command no request/effect |
| CL-02 | endpoint identity/local or approved ingress/transport | unknown/foreign endpoint no credential |
| CL-03 | scoped non-browser management credential, expiry/revoke and no inference key escalation | cross-realm/expired deny |
| CL-04 | role/capability/target/scope, same P7.1 policy as UI | viewer cannot submit |
| CL-05 | help/version/read/preview offline safe, no hidden external traffic | no mutations on read/help |
| CL-06 | structured text/JSON/exit/error/correlation, stable schema | unknown/partial not success |
| CL-07 | read models/recipes/runtime/resource/gateway/lab/maintenance | same typed snapshot semantics as UI |
| CL-08 | stale/partial/UNKNOWN/empty and generation version | stale cannot authorize |
| CL-09 | exact intent/approval/target/revision/payload digest, preview vs submit | changed plan denied |
| CL-10 | idempotency/duplicate/timeout/ambiguous response | reconcile not retry |
| CL-11 | cancel/disconnect/terminal/release proof | accepted not stopped |
| CL-12 | no direct shell/sudo/systemd/Docker/Registry/backend or raw argv | forbidden effects zero |
| CL-13 | Beginner/Advanced presentation, role unchanged | advanced cannot elevate |
| CL-14 | all 8 historical profile labels, 7 candidate sets + Enterprise excluded | blocked component not enabled by Full/Custom |
| CL-15 | explicit component dependency/capability/version/rights manifest | missing gate yields BLOCKED |
| CL-16 | operational mode distinct, Manual exclusive default | Multi-Model does not enable auto/multi-resident |
| CL-17 | typed configuration source precedence/provenance, explicit unset/false/zero | deterministic conflict and invalid override |
| CL-18 | observation/recommendation/persisted choice/effective state distinct | malformed installed record stays UNKNOWN |
| CL-19 | immutable profile plan/base/diff/approval, P8 handoff | selection no install/start/download |
| CL-20 | legacy commands/help/version, safe mapping and blocked effects | old path no alternate authority |
| CL-21 | client config exact path/ownership/version/digest, preserve foreign data | stale/symlink/malformed no write |
| CL-22 | multi-file merge/partial receipt/rollback scoped new approval | partial not success, no auto restart |
| CL-23 | local/remote pair identity and separate receipts | remote failure not globally unpaired |
| CL-24 | credential/log/redaction and agent flags/permission matcher version | no secret output or permission bypass |
| CL-25 | automation/noninteractive profile and agent/bench proposals | no implicit yes/auto resume or load |
| CL-26 | F10/SA/P7.4/P8/P9 handoff and compatibility evidence | exact manifest and scope, no operational PASS |
CL26. P9.1/2 full unit/contract/CLI/UI parity/legacy/security variants; P9.3 approved real clients/remote/ingress; P9.4 stability; P9.5 migration/config recovery/rollback; P9.6 evidence. Mandatory role/auth/intent/precedence/negative/affected legacy representatives remain.
예정 Python 3.12 stdlib and current safe test harness, tempdir, fake port/clock/peer, no SSH/network/sudo/provider. PYTHONDONTWRITEBYTECODE=1, 120s/command. `python3 -m unittest discover -s tests/unit -p 'test_cli*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_cli*.py' -v`, `python3 tests/test_oc_merge_limits.py`, `python3 tests/test_oc_fit_limits.py`, `python3 -m unittest discover -s tests -p 'test_pair_tool.py' -v`, `python3 -m unittest discover -s tests -p 'test_conformity_classify.py' -v`, affected install/permission tests only after harness safety review; `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. 두 legacy direct script는 main/rc/assertion coverage 확인, empty discovery 금지. fake SSH도 sh -c child 실행하므로 selected command/owned temp roots/HOME/env/no egress/child cleanup 및 finite bound 확인, 실제 remote/sudo/config 금지. Prospective paths/commands, verify runner and count before use; no real client modifications. Record SHA/command/env/rc/count/expected/actual/scope and zero forbidden effects.

## 5. 위험·권리·수용
[위험](../../../audits/RISK-REGISTER.md), [이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [F10](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md).
SA09-F07→CL21~23 (local and remote transaction/partial recovery); SA09-F01/F02 and SA06-F03/F04→CL02~04/10/24; SA09-F03/F04/F06 and SA02-F08/F09/F13→CL08~12/16/19~23/25; SA09-F05/F08→CL03/12/24~25; SA09-F09→CL07~08; SA05-F01/F02/F06/F10→CL09/12/19/21~22/24; SA01-F18/F26→CL17~19/21~22/26. 20 original risk IDs REVIEW/NOT_RUN; full trace P7.4. F10 R04/I02/D03/D05 conditional, B05/B06/B08 BLOCKED; G1/G2/G4/G5/G6/G8 remain, P5 G7/R-03 and P6 data/provider gates unchanged. Enterprise/LiteLLM Enterprise not adopted, no rights waiver. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md), [시험](../../../workflow/TESTING-STANDARD.md), [Git](../../../workflow/GIT-WORKFLOW.md).
Acceptance: shared management authority, deterministic typed profile/precedence, no hidden effect, exact legacy and partial-state handling, mandatory representative tests/CI/SA/P9 ledger. Owned non-force Git revert only; actual config/remote/installation rollback is separately approved P8/P9, no implicit revival of old credentials or capabilities. P7 3/4(CT24+UI26+CL26=76), P0.8 10/16, next P7.4, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C02/C04 / R01-DELTA-01/03: CL-02/08/15/18/19/20: 빈 flag·unknown unit의 선언/관측 fallback 구분, stale/missing identity에서 action deny. 2.4.3 pin과 2.5.1 후보/arch digest·rights 분리, profile 선택으로 새 artifact 설치·credential/agent 실행 우회 금지; G1/G2/G6/G8/B08 유지. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

## 5R-2B3 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P7-COCKPIT.md): 기존 CLI/profile/merge/config/pair helper와 exit/flags KEEP; same P7.1 control API, declared/observed/recommended/approved 분리, exact version/owner/digest 및 per-file receipt/unknown remote. No raw command/profile auto-install/restart/unapproved SSH/credential/tool grants. CL26 유지. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
