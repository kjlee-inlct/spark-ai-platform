# P9.5 — 승인된 설치·Migration·Backup·Restore·복구 검증

상태 TODO / P0.8-5.9 부분 E 계획. 입력 41f043a3fbf0234e0f53cd26ee8122dc8913e156, PR #9 Draft, platform-ci 49898953807 SUCCESS. 실제 선행 P9.4 해당 범위 VERIFIED/통합 CI/READY. 예약 branch test/p9.5-install-recovery, base develop, PR [P9.5] test: 설치 및 복구 시험. SOURCE_ONLY 계획; 실제 branch/설치/삭제/백업/복구/권한 변경/시험 NOT_RUN.

## 1. 목표 및 책임
[상위](../implement_plan.md), [P9.4](../P9.4-performance-stability/implement_plan.md), [실행 계약](INSTALL-RECOVERY-EXECUTION-CONTRACT.md), [P8.1 설치](../../P8-release/P8.1-installer/INSTALL-MIGRATION-CONTRACT.md), [P8.2 복구](../../P8-release/P8.2-backup-recovery/BACKUP-RECOVERY-CONTRACT.md), [P8.3 준비](../../P8-release/P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md). Actual device install/update/migration/backup/isolated restore/live recovery/selective cleanup on approved exact identity only. P9.3/4 prior accepted scopes and any approved prerequisite setup retained, not substitution for full P9.5. P2/P3/P5 authorities and P7 typed control, separate effect approvals. Source Git archive vs device backup independent. Default preserve data, source refs and foreign/shared/unknown. No actual operational or release approval. Preserve original 572 + VL16/IV22/GV22/PV24.

## 2. 고정 project source 및 분석
10 distinct project source/test blobs inspected at selected lines, not complete source audit or actual proof.
| 고정 경로 / blob | 관측 및 검증 조건 |
|---|---|
| [install.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/install.sh#L1-L55) / 392533e641cc49e04a7970b43ee2d03f89946a2a | Per-file atomic replacement, digest cache and rerun message; not proof of transaction atomicity or safe retry after unknown effects. |
| [uninstall.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/uninstall.sh#L1-L60) / 87f22390a8bd451334c28477e94a1115a32b0cac | Inventory/list versus service/config removal; data reclaim instructions and clock ownership require separate typed authorization. |
| [tests/test_install_plan_list.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/tests/test_install_plan_list.py#L1-L75) / a750fb2dc8b45e16893a88e49c953f625bf19d52 | Legacy list of recommended, operator and site settings; explicit base/diff and preserve choices. |
| [tests/test_install_records_release.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/tests/test_install_records_release.py#L1-L70) / e3f6a2bbb77fd0daaaf8c25f18cce58189820629 | Installed release receipt differs from clone HEAD; historical missing receipt nonfatal, new readiness requires receipt. |
| [tests/test_install_crash_loop.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/tests/test_install_crash_loop.py#L1-L65) / e7fd4463197bf072e91ede259a47cf26a09f3a05 | Restart count and crash detection with fake service; no indefinite restart or hardware fault induction. |
| [tests/test_uninstall_inventory.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/tests/test_uninstall_inventory.py#L1-L75) / 2ac711d902cdc8ed981cdc5fddd8e176886bf828 | Static residue inventory distinguishes hand-made unit; live ownership/refs must be positively verified. |
| [tests/test_uninstall_reclaim.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/tests/test_uninstall_reclaim.py#L1-L70) / 1e5086d377e17e465183c66255faf2093a62cb28 | Legacy text reclaim command and filesystem permissions not ownership proof or authorization. |
| [tests/test_update_no_boot_lane.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/tests/test_update_no_boot_lane.py#L1-L80) / f5fcb01b371b4dd5cc2e028fa43b053d39a27422 | Preserve no-boot choice and running side lane, no implicit boot/weights. |
| [tests/test_update_waits_for_load.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/tests/test_update_waits_for_load.py#L1-L75) / 09e58d4a1416283a223661bc0a4ec60f97ffe3b5 | Pending units and deferred downloads distinct from actual load and readiness. |
| [tools/upstream_archive.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/41f043a3fbf0234e0f53cd26ee8122dc8913e156/tools/upstream_archive.py#L1-L65) / 1520e837062c3651b99c1bacd6a8852382e148c8 | Private Git archive and source pins; not device backup or recovery proof. |
[SA-01](../../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-07](../../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md), [SA-09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [설치 감사](../../../audits/INSTALLER-AUDIT.md), [원본 연결 요구](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). Exact upstream repo/commit/path/blob/range and semantic trace -6/-7. Legacy behavior observations do not prove new product defect.

## 3. 실제 실행 순서
- [ ] Exact accepted P9.4 source, previous known-good and candidate release, P8.1~4 readiness, original variants, prior actual setup receipts and risk/rights. Lock independent recovery access, protected inventory, typed plan and operation-specific approval.
- [ ] Authorized read-only inventory and plan; exact host/install/generation/base, component pins/rights, owned and retained resources, dependency graph, actual free space and recovery target. Missing evidence blocks effects.
- [ ] Verify scoped backup/payload and isolated restoration before approved device mutation where required. Backup scope, exclusions and actual recovery limits explicit; no source mirror substitution.
- [ ] Exercise separately approved fresh install/update/migration and failure/reconcile/rollback scenarios. Verify intent and each observed effect, preserve operator settings and previous generation, no direct generic legacy rerun. Use safe owned targets, non-destructive simulated faults unless specifically approved actual case.
- [ ] Execute approved recovery and service/config removal or selected data cleanup only if scoped. Verify positive absence, retained resources and terminal/release, actual recovery semantic readiness. No global cleanup, no implicit discard.
- [ ] Exact evidence per step and group variant; retain failures and partial/unknown; affected regression after source correction and approved device reruns, independent trial/recovery results. P9.6 final evidence handoff, actual release separate.
Proposed logical assets: immutable operation/backup/restore/cleanup manifests, actual step ledger, tests/contract/test_install_recovery_trial_manifest.py (synthetic only), reviewed typed P8/P3/P2/P5/P7 command manifests. Actual selectors/paths/limits checked at implementation. No new code here.

## 4. RV26 자체 검증 그룹 (NOT_RUN)
| ID | 조건 | 부정/차단 |
|---|---|---|
| RV-01 | candidate/previous generation/approval | wrong identity or missing verified prior state blocks |
| RV-02 | read-only inventory/plan | any unapproved effect or unknown-as-absent fails |
| RV-03 | fresh install staging | exact artifact, rights, owner and capacity; no implicit fetch |
| RV-04 | update/migration explicit base/diff | stale base, dirty clone, unsupported schema blocks |
| RV-05 | user choices/no-boot/manual mode | no default activation or silent override |
| RV-06 | P3 authority/P2 reservation and transaction fencing | concurrent mutation or stale lease denied |
| RV-07 | journal before effect and per-step receipt | lost response remains unknown; no blind retry |
| RV-08 | atomic file vs multi-step update | partial writes preserve old generation and stop |
| RV-09 | config/units/permissions/secret migration | no revived revoked credentials or widened role |
| RV-10 | installed record and actual READY | clone HEAD, rc or HTTP alone insufficient |
| RV-11 | backup scope and independent target | excluded items not backed up |
| RV-12 | consistency and quiescence | manifest-only or live inconsistent copy not verified |
| RV-13 | payload/manifest/digest verification | tamper, missing payload or incompatible schema rejects |
| RV-14 | isolated restore and metadata/ref verification | path escape, symlink, ownership mismatch blocked |
| RV-15 | separate live restore authorization | isolated PASS not device recovery |
| RV-16 | reconcile partial/unknown transaction | no automatic retry or arbitrary previous generation |
| RV-17 | known-good rollback and semantic smoke | terminal/release/identity and retained state required |
| RV-18 | RPO/RTO evidence | approved targets and measured boundaries, no estimate as actual |
| RV-19 | owned service/config uninstall | preserve unrelated/foreign and default data |
| RV-20 | selective data cleanup plan | shared/unknown/active refs and mount changes deny |
| RV-21 | separate irreversible discard | policy and exact approval; no default waiver |
| RV-22 | per-item positive absence and retained witness | failed/partial/unknown distinct |
| RV-23 | space accounting | logical/allocated/reclaimable separated, no duplicate counts |
| RV-24 | source archive and device backup separation | protected mirror/Bundle never cleanup target |
| RV-25 | affected regression and evidence | old FAIL preserved, rerun exact candidate |
| RV-26 | P9.6 handoff | no release approval or operational certification |
RV26 separate from original groups; [실행 계약](INSTALL-RECOVERY-EXECUTION-CONTRACT.md) binds route, commands, approval, failure and evidence. Actual destructive test must not be inferred from group definition.

## 5. 수용
All applicable original/RV variants accepted on exact candidate/device and authorized scope; no mandatory unresolved failures, no unintended data/effects or false recovery. Required backup/restore evidence and positive retained witness, actual RPO/RTO only if measured in scope. Unauthorized/unknown/unavailable => BLOCKED, not PASS. [위험](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md). 88 risks/24 candidates and P8 45 risk links preserved, R-03 G7/restore UNKNOWN, B01/B03/B08 blocked unchanged. No new adoption/permission. Owned non-force Git correction only; actual restore requires separate scope. P9.6 READY only after actual applicable acceptance and integrated CI; final release/main/tag/deployment separate. Next P9.6 plan; -5.9 unchecked.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md): P8 installer/recovery contracts and existing receipt/no-boot/pending/native restore/archive source. Exact device-owner, installed vs source vs running, hash and prior/protected refs, partial unknown-held, new generation fresh readiness. RV26; actual approve scoped restore/delete/install, never standalone archive evidence. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
