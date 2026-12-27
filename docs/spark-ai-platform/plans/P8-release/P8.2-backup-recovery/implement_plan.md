# P8.2 — Backup / Restore / Recovery / Cleanup 상세 실행 계획

상태 TODO / P0.8-5.8 부분 B 계획. 입력 fe224c5cf56bc8cf81d6eb77b08891e3fcfe0f1c, PR #9 Draft, platform-ci 49804140994 SUCCESS(policy SUCCESS; unrelated jobs SKIPPED). P8.1 최초 CI 49802748538 FAILURE(문서 표현) 및 정정 이력 유지, gate 재확인 완료. 선행 actual P8.1 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p8.2-backup-recovery, PR [P8.2] feat: 백업·복구·정리, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 범위
[상위](../implement_plan.md), [복구 계약](BACKUP-RECOVERY-CONTRACT.md), [P8.1](../P8.1-installer/INSTALL-MIGRATION-CONTRACT.md), [P2 storage](../../P2-resources/P2.3-ple-storage/PLE-STORAGE-CONTRACT.md), [P2 lease](../../P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md), [P3](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P5](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P7](../../P7-cockpit/P7-PLAN-ACCEPTANCE.md), [P9](../../P9-validation/implement_plan.md), [소유권 감사](../../../audits/RUNTIME-OWNERSHIP-AUDIT.md), [설치 감사](../../../audits/INSTALLER-AUDIT.md).
Exact backup manifest, isolated restore verification, explicit recovery and owned selective cleanup. Preserve source archives, foreign/shared/unknown/protected resources, credentials and current known-good generation. Separate configuration-only backup, full selected data backup and backup exclusion with explicit policy/approval; no claim of recovery for excluded data. No actual backup, data movement, restore, deletion, engine execution, sudo, remote upload or system mutation in Phase 0.

## 2. 고정 소스 근거 (static only)
6 distinct legacy source/test blobs, selected ranges at input, no full implementation audit.
| 경로 / blob | 관측 및 계획 |
|---|---|
| dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | 482–558 incomplete/kept/shared refs/device-inode count; 587–623 whole realpath tree removal, shared blob and refs writes; preserve guards, require canonical ownership, closed reference graph, transaction and no active readers/writers |
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 8534–8585 image replan/use guard and non-force rmi; timeout vs other inspect errors, alias drift; 8924–8958 runtime plan/recheck and per-path deletion, disk delta; absence requires positive proof, no partial scan as empty |
| lanes/vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a | 362–455 prove and EXIT restore boundary, previous unit observation/start/restart; separate test result and verified prior-generation recovery |
| lanes/ple-table.py / 0dc953032a773a4019c4c8d39a5d5862a29016b8 | 245–335 exact revision/table replacement, in-place or copy/mount and missing copy guard; PLE source/replacement identities, hash and active mapping protection |
| uninstall.sh / 87f22390a8bd451334c28477e94a1115a32b0cac | 277–309 named units/container removal after ignored stop errors, GPU cap marker; positive terminal proof/owned exact IDs, preserve prior host setting and failed recovery evidence |
| tests/test_switch_native_restore.py / c3cf0884baa9d0547617de4e330481e227ab3d8d | 1–72 synthetic patch restoration with recorded stub calls/temp paths; keep regression, verify safe harness and actual restoration separately |
[SA02 삭제 상세](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-03-UI-DELETE-CLEANUP.md), [SA05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA01](../../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [SA04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md). Existing SA02-F10/F11 and SA04-F07/F08 related P2/P3/P5 risks remain cross-phase, not added to P8 45-count. Studio and historical feat/platform-doctor conditional reference only (F11); no external source re-fetch or adoption.

## 3. 예정 파일 및 순서
| 예정 경로 (logical) | 책임 |
|---|---|
| recovery/__init__.py, recovery/manifest.py, recovery/backup.py | typed inventory, consistent snapshot, integrity/coverage and protected storage |
| recovery/restore.py, recovery/journal.py | isolated verify, exact target/base diff, staged restore and receipt |
| recovery/doctor.py, recovery/cleanup.py | read-only diagnostics, dependency/ownership/ref graph, exact selective cleanup plan |
| recovery/authority.py | P3/P2/P5/P8 lease/approval/broker ports, no parallel authority |
| installer/transaction.py, installer/ownership.py | P8.1 shared plan/receipt/ownership; legacy adapter only |
| tests/unit/test_backup_manifest.py, test_recovery_plan.py, test_cleanup_plan.py | pure schema, ownership/ref graph and negative cases |
| tests/contract/test_recovery_transaction.py, test_cleanup_authority.py, tests/fixtures/p8/recovery/ | isolated fake FS/daemon/ref/lease, corrupt manifest and fault sequence |
| 기존 필요 수정 | tests/test_layout.py — recovery root 실제 생성 시 ROOT_DIRS에 추가, 기존 검사 보존. |

- [ ] P8.1 integrated/READY, exact delta and SA01/02/04/05/06/09, F01/F11/F12 rights, legacy cleanup/restore/doctor callers.
- [ ] implement pure inventory/doctor and immutable scoped manifest, independent backup and verified isolation boundaries.
- [ ] implement staged restore/recovery and exact positive terminal/READY proof; preserve receipts and unknown-held.
- [ ] implement selected owned cleanup with reference/lease/approval recheck, no forced/global prune, no hidden effects, explicit nonrecoverability where policy permits.
- [ ] mandatory representative tests, evidence/CI/SA index/P9 ledger and P8.3 approved procedure input; P8.4 full trace.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| BR-01 | read-only inventory/doctor/list/plan no file/network/service changes | effect spies zero |
| BR-02 | immutable backup schema/scope/identity/revision/source/target coverage | incomplete/unknown scope blocked |
| BR-03 | explicit config-only/selected full/exclusion scope, protection and rights | excluded data not recoverable |
| BR-04 | consistent snapshot/lease/quiescence and generation | writer/unknown state blocks |
| BR-05 | canonical paths, device/mount/owner, links/hardlinks/sparse metadata | external traversal denied |
| BR-06 | content digest/bytes/manifest and interrupted copy | truncated/corrupt copy not VERIFIED |
| BR-07 | independent storage/capacity/permissions/retention and secret protection | same-device copy not disaster backup |
| BR-08 | destination staging/atomic finalize and failed prior backup preservation | failed backup no overwrite |
| BR-09 | verify isolated restore exact manifest/data/config identity and completeness | manifest alone not restore proof |
| BR-10 | restore compatibility/schema/version and exact target/base diff | stale/foreign/unsupported denied |
| BR-11 | restore authorization/lease and protected credential migration | revoked access not revived |
| BR-12 | per-file/step transaction, fault injection and concurrent drift | partial/unknown-held receipt |
| BR-13 | preserve current and prior generation until verified commit | failure retains rollback reference |
| BR-14 | exact recovery plan/approval and separate prove/restore outcomes | successful trial not recovered |
| BR-15 | drain/stop/terminal/release/admission and actual target readiness | no start/delete on uncertain stop |
| BR-16 | cleanup positive ownership and complete ref graph | name/prefix/port alone insufficient |
| BR-17 | shared blobs/revisions/hardlinks/readers/download writers and protected refs | missing refs/active reader no removal |
| BR-18 | PLE mmap/source/replacement/table digest and mount identity | in-use or corrupt mapping protected |
| BR-19 | container/image immutable ID, tag aliases and daemon observation | timeout/nonzero unknown not absent |
| BR-20 | exact path/root/device/mount/symlink and race recheck | retargeted symlink/mount blocked |
| BR-21 | independent selected cleanup categories and plan/base/approval | no scope widening/global prune |
| BR-22 | backup prerequisites or explicitly approved irreversible discard where allowed | no silent bypass; no restore claim |
| BR-23 | per-target removal receipt and verified absence, partial failure reconcile | no blind retry/force |
| BR-24 | logical vs allocated vs measured reclaimed bytes, shared extent uncertainty | estimate not actual freed bytes |
| BR-25 | diagnostics and host setting/privilege/peer recovery boundary | no unapproved clock/group/network change |
| BR-26 | user data, external assets and source archive protection, redacted audit | no foreign deletion/secret leak |
| BR-27 | legacy delete/restore/doctor compatibility and P8.1 integration | no alternate effect authority |
| BR-28 | P8.3/4 and P9 manifest, rights/45 risks/remaining recovery coverage | missing evidence blocks acceptance |
BR28. P9.1/2 full unit/contract/CPU/fake filesystem/daemon/race/failure variants, P9.3 approved real runtime/identity, P9.4 stability/pressure, P9.5 separately approved actual backup/restore/migration/cleanup and recovery, P9.6 evidence. Mandatory ownership, pure plan, approval, corruption/partial failure/no-effect and affected legacy representatives not deferred.
예정 Python 3.12 stdlib, owned temporary roots and deterministic fake adapters/clock, no live network, daemon, user cache or sudo. PYTHONDONTWRITEBYTECODE=1, 120s per command. `python3 -m unittest discover -s tests/unit -p 'test_recovery_plan.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_cleanup_plan.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_backup_manifest.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_recovery_transaction.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_cleanup_authority.py' -v`, affected `tests/test_switch_native_restore.py`, `dashboard/tests/test_registry_delete_repo.py`, `dashboard/tests/test_cockpit_delete_image.py`, `dashboard/tests/test_cockpit_delete_tables.py`, `tests/test_ple_table.py` only after harness review (exact discover directory/selector), `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. C8: DRY_RUN=0 legacy deletion fixture는 actual temp roots/fake daemon/import-time isolation/owned path and process 확인 필수. BR corruption/partial/restore/hash/race 대표는 owned temp actual FS와 fake effects, nonroot permission variant; no production DB/cache/daemon. Root skip≠PASS. Prospective NOT_RUN; verify real paths and nonempty test counts, record exact scope and rc; no live destructive scripts.

## 5. 위험·권리·수용
[위험](../../../audits/RISK-REGISTER.md), [이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [F01/F11/F12](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md).
SA01-F02/F03/F06/F12/F17→BR04~15/23; F04/F05/F11/F23/F24→BR15~24; F13/F19/F20/F22→BR01/04/27; F18/F26/F27→BR10~15/25; F01/F07~F10/F21/F25/F28→BR02~03/06/10~11/26~28; SA02-F05→BR14~15; SA04-F05→BR06/17~18; SA05-F02/F05~F10→BR11~15/25; SA06-F01/F06/F07→BR10~11/14~15/25; SA09-F02/F04/F06/F07→BR11~15/23/25; SA08-F01/F03/F04/F06 shared P8.4 CI/release, BR28. 45 original P8 risks REVIEW/NOT_RUN; full trace P8.4. F01 R01/R03/I01/I02/D02/D05/B01/B03/B08, F11 R04/R08/I02, F12 R01/R04/I02/B08; union G1/G2/G3/G4/G5/G6/G8, B01/B03/B08 blocked; R01/R04/R08 conditional per owner Task, I02 independent, other F01 candidates inherited prior Phase only. R-03 G7/restore UNKNOWN and source archive independent; no new external source/dependency/artifact or upload, no selftest/cleanup authorization. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md), [시험](../../../workflow/TESTING-STANDARD.md), [Git](../../../workflow/GIT-WORKFLOW.md).
Acceptance: exact manifest and recoverability scope, isolated integrity check, explicit owned transaction and protection/partial recovery, mandatory representative tests/CI/SA/P9 ledger. Owned non-force Git revert only; real operational recovery/cleanup separate approval. P8 2/4(IN28+BR28=56), P0.8 11/16, next P8.3, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C03 / R01-DELTA-02: BR-02/10/12/14/15: missing/empty/corrupt source note, 다른 generation·runtime mismatch에서 이전 manifest/serving을 보존. note 복구와 actual runtime readiness는 별도 증거, 실패/부분 restore는 unknown-held, 승인 없는 retry/cleanup 금지. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P8-RELEASE.md): 기존 registry/cockpit protected deletion plan/guards, PLE and prior lane restore KEEP. exact owner+closed refs/hash/active/terminal, scoped backup manifest and actual restore proof separate, source archive≠device backup. Foreign/unknown/shared active 보호, new P3 generation; no delete/retry/restore without approval. BR28 유지. 실제 TODO, 선행·원 체크박스·수용 조건 불변.

2026-12-27 [P2.3 소스 범위 처분/48 BLOCKED 원장](../../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): PS-04/06/07/RL-04 협력. actual artifact rollback/reader/authorized reclaim 및 재관측. 원본·참고 실제 caller 우선, 실제 기능/fixture/시험 아직 BLOCKED 또는 NOT_RUN, 권한/안전/기존 선행 착수 조건 불변.
