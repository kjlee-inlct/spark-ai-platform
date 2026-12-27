# P8.1 — Installer / Update / Uninstall 및 Migration 상세 실행 계획

상태 TODO / P0.8-5.8 부분 A 계획. 입력 57dd477b72191a30dd64da33a49ad5758ad2ac06, PR #9 Draft, platform-ci 49801667528 SUCCESS(policy SUCCESS; unrelated jobs SKIPPED). 선행 P7 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p8.1-installer, PR [P8.1] feat: 설치 및 Migration, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 범위
[상위](../implement_plan.md), [설치 계약](INSTALL-MIGRATION-CONTRACT.md), [P7 수용](../../P7-cockpit/P7-PLAN-ACCEPTANCE.md), [Profile](../../P7-cockpit/P7.3-cli-profiles/CLI-PROFILE-CONTRACT.md), [P3](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P5](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P9](../../P9-validation/implement_plan.md), [설치 감사](../../../audits/INSTALLER-AUDIT.md), [SA01](../../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [SA02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md).
Existing Alzeo bootstrap/install/lane/uninstall compatibility with typed profile/plan, verified artifact and exact release identity, explicit owner and approved transaction. Preserve existing clone/worktree/config/model/cache/foreign resources. Source sync is not device update; no automatic porting, remote write or installation. P8.1 plans install/update/migration and owned service/config removal; P8.2 backup/restore/recovery and protected data cleanup, P8.3/4 procedures/release handoff, P9 actual approved execution. No actual host/network/download/build/sudo/Docker/service/cleanup or source sync here.

## 2. 고정 소스 근거 (static only)
8 distinct legacy source/test blobs, selected ranges at input, not entire install path or runtime proof.
| 경로 / blob | 관측 및 계획 |
|---|---|
| get.sh / 024f799800a9d86d655a97a8b6ac6606447253a5 | 345–409 candidate/backup branch, checkout, dirty/side-file handling and forced update; isolate product origin/release identity, read-only plan must not move refs/worktree, never force-reset original clone |
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 1–55 pinned/override, generic rerun claim, install→rename helper and digest-only local image check; require actual journal/idempotency and validated staging, not automatic rerun |
| uninstall.sh / 87f22390a8bd451334c28477e94a1115a32b0cac | 1–100 inventory/list vs removal prompts, named units and mounts/config/cache; no ownership inferred from names/path, preserve data by default; P8.2 protected cleanup |
| dashboard/install-dashboard.sh / c87926af58eef482f89482a012604d51b41bd19e | 89–131 unit write before sudoers validation, reload/enable/restart and curl transport-only probe; stage full privilege transaction before commit, verify exact HTTP and process/target identity |
| dashboard/install-agent.sh / 4c08e61586cdaec9e1051df9c6b8ee5fe2ca013c | 138–166 secret generation/chmod and version-specific credential username rewrite with truncation; protected atomic replacement, revoke/migrate separately |
| lanes/conformity.py / 73ce683f29a63c0192a5552027a83faf59663ed7 | 585–637 locked installed.json record/choice and recommended value erases choice; explicit approval/provenance and observed vs committed state separate |
| tests/test_install_plan_list.py / a750fb2dc8b45e16893a88e49c953f625bf19d52 | 1–85 prior recommendation/choice list, installer_wall import and synthetic memory class; preserve intent, audit harness before run |
| tests/test_uninstall_inventory.py / 2ac711d902cdc8ed981cdc5fddd8e176886bf828 | 1–85 static inventory/owned vs operator unit and literal pins; names/static coverage are not runtime ownership proof |
Existing installer audit has 20/20 lane entrypoint inventory, not exhaustive internals. prepare and no-service may mutate, marker/plan/bootstrap can modify Git or config (SA01-F13/F19/F20/F22). Preserve source evidence and re-review exact changed path/callers and all affected modes before implementation. Existing historical branches review-only/conditional; no full merge. F01/F12 candidate union and gates below.

## 3. 예정 파일 및 순서
| 예정 경로 (logical) | 책임 |
|---|---|
| installer/__init__.py, installer/models.py, installer/planner.py | typed profile/install manifest, observation, dependency/impact diff, pure plan |
| installer/preflight.py, installer/provenance.py | exact origin/release/source/artifact/rights/platform and storage, reject unknown |
| installer/transaction.py, installer/migration.py | staged generation, owner/lease/journal, step receipt, explicit approval, prior refs |
| installer/ownership.py, installer/legacy.py | inventory/owned resource proof, safe legacy mode adapter, protected remove plan |
| install.sh, get.sh, uninstall.sh, lanes/install-*.sh, dashboard/install-*.sh | affected entrypoints route to same authority incrementally; legacy flags retained or explicit blocked mapping; no parallel writer |
| tests/unit/test_install_plan.py, test_install_provenance.py, test_install_ownership.py | pure typed and negative contracts |
| tests/contract/test_install_transaction.py, test_install_legacy.py, tests/fixtures/p8/installer/ | isolated fake FS/authority/daemon/git/credential/release and fault steps |
| 기존 필요 수정 | tests/test_layout.py — installer root 실제 생성 시 ROOT_DIRS에 추가, 기존 검사 보존. |

- [ ] P7 integrated/READY, current source delta, SA01/02/05/06 and F01/F12 source/rights, all affected legacy modes and origin inventory.
- [ ] implement pure plan, exact immutable identity and component/profile/provenance/ownership verification, no mutation in observation.
- [ ] implement staged generation and approved typed transaction through P3/P2/P5/P8 authority; exact per-step receipts and recovery contract with P8.2.
- [ ] preserve legacy compatibility and explicit migration/privilege/session/health/removal boundaries, no data deletion by default.
- [ ] mandatory representative safe/negative/legacy checks, exact evidence and P9 ledger, P8.2 handoff; record unresolved rights/actual tests.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| IN-01 | exact product origin/release channel/commit/tag and artifact manifest | foreign/same-name tag/unapproved ref deny |
| IN-02 | upstream source sync separate from approved release and device update | discovered ref no install/reset |
| IN-03 | dirty/untracked/ignored/local commits and clone identity preservation | conflict/copy failure leaves original intact |
| IN-04 | plan/list/help/preflight read-only including Git/config/marker/cache | effect spies zero |
| IN-05 | explicit Profile manifest, component/dependency/version/rights and mode | blocked component/Enterprise no bypass |
| IN-06 | typed allowlisted input and legacy argv/env, no shell evaluation | invalid pin/option/assignment deny |
| IN-07 | platform/architecture/driver/UMA/PLE/ATS and engine compatibility | unsupported/unknown blocks |
| IN-08 | disk/storage/path/mount/port and ownership/capacity preflight | unknown/shared/external protected |
| IN-09 | immutable source/image/model/tokenizer/runtime digest and rights | mutable/unverified artifact deny |
| IN-10 | endpoint/redirect/credential scope and offline cache verification | foreign endpoint no token/send |
| IN-11 | separate observation/prepare/units-only/no-service/apply modes and exact effects | no hidden marker/config/fetch |
| IN-12 | exact plan/base/generation/digest/scope/expiry/approval | drift requires new plan |
| IN-13 | global operation/lease and independent caller concurrency | unknown/busy/competing writer deny |
| IN-14 | staged validated artifact/config/unit/privilege transaction | staging mismatch/no owner deny |
| IN-15 | least privilege broker/argv, Docker group/sudoers/extras separately approved | no unauthorized privilege |
| IN-16 | stage generation without destroying previous runtime/model | disk full/failed stage preserves prior |
| IN-17 | journal before effects, idempotency and per-step receipts | partial not success; no blind retry |
| IN-18 | config schema/user choice/provenance and migration | malformed record unknown; preserve unrelated keys |
| IN-19 | credential/secret owner/mode/symlink/atomic and session revoke | no raw secret or revived access |
| IN-20 | network bind/TLS/peer/relay identity and migration | external bind/foreign peer denied |
| IN-21 | stop/drain/terminal/release, approved activation separated | no delete/start after uncertain stop |
| IN-22 | HTTP status plus exact serving process/generation/target readiness | wrong owner/HTTP error not READY |
| IN-23 | failure injection/restore recommendation and exact prior refs | no false recovered/automatic restore |
| IN-24 | owned service/config removal plan and protected data/shared refs | prefix/port/name never ownership |
| IN-25 | uninstall partial stop/remove, foreign path/symlink/daemon unknown | no delete on unknown; exact receipt |
| IN-26 | legacy 20-lane/installer/CLI compatible affected modes and no bypass (historical wording; preserve current P1 22 Lane/29 target and 9 installer choices, exact inventory delta before implementation) | affected representative preserved |
| IN-27 | provenance/rights/no external upload or host extras | forbidden-effect spies zero |
| IN-28 | P8.2 backup/recovery/cleanup and P8.3/4/P9 evidence handoff | incomplete manifest blocks acceptance |
IN28. P9.1/2 full unit/contract/negative/legacy/CPU/fake failure variants, P9.3 approved hardware/engine/API, P9.4 stability, P9.5 approved actual install/update/migration/uninstall/recovery, P9.6 evidence. Mandatory source safety, owner/approval/no-effect/failure/legacy representatives not deferred.
예정 Python 3.12 stdlib, tempdir and fake git/systemd/docker/network/clock, no live endpoints or real installer effects; PYTHONDONTWRITEBYTECODE=1, 120s per command. `python3 -m unittest discover -s tests/unit -p 'test_install*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_install*.py' -v`, `python3 -m unittest discover -s tests -p 'test_install_plan_list.py' -v`, `python3 -m unittest discover -s tests -p 'test_uninstall_inventory.py' -v`, affected install/preflight/conformity/lane/dashboard tests after explicit harness safety review; `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. C8: installer_wall exact anchor, REAL_UNITS 제외, absolute command/path/host reads/no egress/owned temp Git/HOME와 child cleanup 확인. Legacy repeated child timeout=120s에 맞춘 finite outer budget 기록(C6). Synthetic wall/fence alone은 실제 권한/격리 증명 아님; 환경 불충족 BLOCKED. Prospective NOT_RUN; verify actual paths/selector/count and isolation; never invoke operational install/uninstall/get scripts outside synthetic wall or separately approved P9. No empty test PASS.

## 5. 위험·권리·수용
[위험](../../../audits/RISK-REGISTER.md), [이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [F01/F12](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [원본 정책](../../../UPSTREAM-POLICY.md), [공통 경계](../../P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md).
SA01-F01/F02/F21/F22→IN01~04/09; F03/F07/F08/F13/F19/F20/F25→IN04~06/11~17/26; F04/F05/F06/F23/F24→IN08/21/24~25 with P8.2; F09/F10/F28→IN09~10/27; F11/F12/F17→IN13~17/23~25; F18/F26/F27→IN15/18~22/27; SA02-F05/SA04-F05→IN16/21~23; SA05-F02/F05~F10→IN12~19/23/27; SA06-F01/F06/F07→IN20/22; SA09-F02/F04/F06/F07→IN12~23; SA08-F01/F03/F04/F06 shared P8.4 CI/release, IN27/28 transfer. All 45 original P8 risks REVIEW/NOT_RUN; full exact trace at P8.4. F01 R01/R03/I01/I02/D02/D05/B01/B03/B08, F12 R01/R04/I02/B08; G1/G2/G3/G4/G5/G6/G8 union unchanged. R01/R04 conditional P8, I02 independent, other F01 candidates inherited P1/P2/P5 scope, B01/B03/B08 blocked. No new dependency/source copy/artifact or external write; R-03 G7 restore unknown, P5/P6/P7 restrictions retained. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md), [시험](../../../workflow/TESTING-STANDARD.md), [Git](../../../workflow/GIT-WORKFLOW.md).
Acceptance: exact source/manifest, pure plan, explicit ownership/approval/transaction, protected legacy parity and mandatory representative tests/CI/SA/P9 ledger. Owned non-force Git revert only; operational rollback separately approved, P8.2 exact restore scope. P8 1/4(IN28), P0.8 11/16, next P8.2, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C03/C04 / R01-DELTA-02/03: IN-05/09/12/14/18: missing/empty/corrupt note와 source/runtime mismatch를 구분하고 기존 serving/설치 상태를 보호, 임의 prepare/retry 금지. OpenCode 2.4.3 유지, 2.5.1 별도 source/binary/arch digest/SBOM·권리·permission/egress/session/rollback 검증 전 설치/배포 금지. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P8-RELEASE.md): 기존 get/install/prepare/switch/renderer/dashboard/agent helper KEEP. P7 typed manifest/approval, read-only plan vs actual staged refs/config/installation, exact owner/digest/per-file receipt/partial reconcile; no forced clone reset/blind rerun/parallel P3 writer. 기존 no-boot/pending/choices 및 IN28 유지. 실제 TODO, 선행·원 체크박스·수용 조건 불변.

2026-12-27 [P2.3 소스 범위 처분/48 BLOCKED 원장](../../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): PS-05/06 및 PS/RL 협력. actual storage scope/quota/inodes, stage/rewrite/rollback peak 및 정확 owner, 실제 운영 승인 별도. 원본·참고 실제 caller 우선, 실제 기능/fixture/시험 아직 BLOCKED 또는 NOT_RUN, 권한/안전/기존 선행 착수 조건 불변.
