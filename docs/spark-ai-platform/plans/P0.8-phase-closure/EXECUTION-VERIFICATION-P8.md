# P0.8-7 C8 — P8 실행 가능성 검증

상태 REVIEWED_WITH_LIMITATIONS (정적 계획 검토 P8 4/4, C 누적 35/41). 입력 c2b99e4dc486ea3dcbf9cb8556e9fc246551736a, PR #9 Draft, platform-ci 49991395516 SUCCESS (exact head). [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [C7](EXECUTION-VERIFICATION-P7.md), [B8 원본](SOURCE-VERIFICATION-P8.md), [P8 수용](../P8-release/P8-PLAN-ACCEPTANCE.md). recursive tree truncated=false, 4 child 계획/2 계약/GB10 절차/기존 회귀 후보/P9 등록부 대조. 제품/fixture/actual install/backup/restore/cleanup/GB10/release NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 경로 및 책임

| Child / 선행 | 신규 예정 경로 / 현재 존재 | 책임 |
|---|---:|---|
| [P8.1](../P8-release/P8.1-installer/implement_plan.md) / P7 통합·READY | 15 / 0 | installer pure plan/ownership/approved transaction, package 1 |
| [P8.2](../P8-release/P8.2-backup-recovery/implement_plan.md) / P8.1 | 14 / 0 | recovery/backup/restore/cleanup, package 1 |
| [P8.3](../P8-release/P8.3-hardware-acceptance/implement_plan.md) / P8.2 | 3 / 0 | preparation manifest/fixture/contract; existing protocol update |
| [P8.4](../P8-release/P8.4-release-readiness/implement_plan.md) / P8.3 | 3 / 0 | candidate report/evidence manifest/contract |

기존 구체 예정 30+package 2+logical 3 경로 고정=35 경로(32 파일/3 fixture 디렉터리), 모두 부재. P8.1 기존 entrypoint는 현재 20개 lane install script 및 get/install/uninstall, dashboard 2개 install script inventory 대상이지 모두 변경해야 하는 목록 아님. P8.2는 P8.1 installer/transaction.py, ownership.py 확장, 독립 중복 writer 금지. P8.3 기존 GB10-TRIAL-PROTOCOL.md 존재(계획 갱신 대상), P8.4 report/manifest는 논리 후보 경로만 확정, 실제 생성 없음. P1~7 실제 port/type/authority 확인 후 착수. 

- P8.1: `installer/__init__.py`, `installer/models.py`, `installer/planner.py`, `installer/preflight.py`, `installer/provenance.py`, `installer/transaction.py`, `installer/migration.py`, `installer/ownership.py`, `installer/legacy.py`, `tests/unit/test_install_plan.py`, `tests/unit/test_install_provenance.py`, `tests/unit/test_install_ownership.py`, `tests/contract/test_install_transaction.py`, `tests/contract/test_install_legacy.py`, `tests/fixtures/p8/installer`
- P8.2: `recovery/__init__.py`, `recovery/manifest.py`, `recovery/backup.py`, `recovery/restore.py`, `recovery/journal.py`, `recovery/doctor.py`, `recovery/cleanup.py`, `recovery/authority.py`, `tests/unit/test_backup_manifest.py`, `tests/unit/test_recovery_plan.py`, `tests/unit/test_cleanup_plan.py`, `tests/contract/test_recovery_transaction.py`, `tests/contract/test_cleanup_authority.py`, `tests/fixtures/p8/recovery`
- P8.3: `docs/spark-ai-platform/plans/P8-release/P8.3-hardware-acceptance/HARDWARE-HANDOFF-MANIFEST.json`, `tests/fixtures/p8/hardware`, `tests/contract/test_hardware_handoff.py`
- P8.4: `docs/spark-ai-platform/plans/P8-release/P8.4-release-readiness/RELEASE-READINESS.md`, `docs/spark-ai-platform/plans/P8-release/P8.4-release-readiness/RELEASE-EVIDENCE-MANIFEST.json`, `tests/contract/test_release_handoff.py`

기존 project 49/49 경로 (20 lane scripts 포함):
- `get.sh` — blob 024f799800a9d86d655a97a8b6ac6606447253a5
- `install.sh` — blob 392533e641cc49e04a7970b43ee2d03f89946a2a
- `uninstall.sh` — blob 87f22390a8bd451334c28477e94a1115a32b0cac
- `dashboard/install-agent.sh` — blob 4c08e61586cdaec9e1051df9c6b8ee5fe2ca013c
- `dashboard/install-dashboard.sh` — blob c87926af58eef482f89482a012604d51b41bd19e
- `lanes/conformity.py` — blob 73ce683f29a63c0192a5552027a83faf59663ed7
- `dashboard/registry.py` — blob 14c9f22c35d28bbb8ec873b2a8e95482d46ad202
- `dashboard/cockpit.py` — blob 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4
- `lanes/vllm-lane.sh` — blob 52c3ba9a792b9bd2194064e2a727e225669dfe6a
- `lanes/ple-table.py` — blob 0dc953032a773a4019c4c8d39a5d5862a29016b8
- `bench/bench.sh` — blob c897737fc805b531ee91f6d67181971154e35884
- `bench/conc-check.py` — blob e0183c726acb08c638b79134da225fba8bb60b3c
- `tools/check-pins.sh` — blob 1bef47f017adad9e1d08286224f83a481fbf368e
- `tools/platform_ci.py` — blob a74bd42c07d7979cc1b7d9d1ffc0a096ee514002
- `docs/spark-ai-platform/THIRD-PARTY-LICENSES.md` — blob 7eebcd3365324e7774be99f96ffe7338685227df
- `tests/installer_wall.py` — blob cb295d8450abf891b6ef9749d6aba388fa7d733d
- `tests/test_install_plan_list.py` — blob a750fb2dc8b45e16893a88e49c953f625bf19d52
- `tests/test_uninstall_inventory.py` — blob 2ac711d902cdc8ed981cdc5fddd8e176886bf828
- `tests/test_switch_native_restore.py` — blob c3cf0884baa9d0547617de4e330481e227ab3d8d
- `tests/test_ple_table.py` — blob 1dbbae2bf107247537b6fbe05c1847a867c4cb8b
- `tests/test_engine_preflight.py` — blob 48ed04f2f1f38b72fa238d58294a668814686121
- `tests/test_install_smoke.py` — blob e040c8348d102ad021b60fb263e886ce38a7e7d2
- `tests/test_side_lane_restore_lists.py` — blob d00a164c5a78890473bb97976063276169999e3f
- `tests/test_layout.py` — blob bfa3409f34da9f6624ca4d23babb0ca2863c7728
- `tests/test_platform_ci.py` — blob 365c0fbe91c0a57d949a531ea37d475f731a5af8
- `dashboard/tests/test_registry_delete_repo.py` — blob 5aefaad67b3030d2b785a050b35b000801d273f9
- `dashboard/tests/test_cockpit_delete_image.py` — blob 8293c06fefd97c81202cfa1e530bbdc1cf890196
- `dashboard/tests/test_cockpit_delete_tables.py` — blob 31fb8d9366a26a8e7033496c28340f78caa29966
- `lanes/install-clipstral.sh` — blob 561f3c13cc5486bb9e998b8f0cf2c20b6a84a5c5
- `lanes/install-cyber-frost-35b.sh` — blob 1ea5bf531b991a6b544932bcbf0fd8f256664dd4
- `lanes/install-embeddings.sh` — blob b90e91373066a6b18764596017aa3cafad864c2b
- `lanes/install-flash-local.sh` — blob be99cb7a26c2a3953b51efa677df41952a338731
- `lanes/install-flash-unsloth.sh` — blob 679fd52e4d775f73f0c9afb18c3fc5a1b885e236
- `lanes/install-image-h3.sh` — blob 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4
- `lanes/install-image.sh` — blob d1031bd5b9389fd3beb809d38b54abe897eb2a72
- `lanes/install-inkling.sh` — blob 440d5ace725a568670c6a8195d0d388bed6e93b1
- `lanes/install-kolibri.sh` — blob c9b88f9e8459c88b762b4b386a3d0954041c0cd9
- `lanes/install-lfm25.sh` — blob 68062cf847b6d71e3c7598b944a5dc25a43aa6ca
- `lanes/install-lfm3.sh` — blob d8142443b9eb41e8369320ffd72cff5fd8932ab7
- `lanes/install-nemotron-super.sh` — blob 72bda7a208e9f338c30ef0fd0d9add8700478fb5
- `lanes/install-nemotron.sh` — blob e9f40e5c7109a7ac0ac2e70a550dee18896f2667
- `lanes/install-ocr.sh` — blob a43d430eeb737d4f6c5621d5261f6c4d772ebe2f
- `lanes/install-ornith-122b.sh` — blob b4b8d91786ab806ee402d184b3032453bd196185
- `lanes/install-qwen4-35b-fp8.sh` — blob 83768b343d0d7f99e26b1356e551259fdd23baf0
- `lanes/install-qwen4-35b.sh` — blob 6c3be59143b9e2eb4c67b731ba46ec23bde557be
- `lanes/install-speech.sh` — blob cc87122b36745055b31595a2e0c8a0994d334783
- `lanes/install-transcribe.sh` — blob 36f8b7e9c6952558993b0598a4966aae906fb7da
- `lanes/install-video.sh` — blob d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a
- `docs/spark-ai-platform/plans/P8-release/P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md` — blob 462e3f749573b00f2aed7671a69586ab33d2fadb

## 2. 명령·환경·fixture·기대

공통 격리 repo root Python 3.12 stdlib/PYTHONDONTWRITEBYTECODE=1, owned temp root, fake daemon/git/FS/clock/network/authority. 신규 suite 120s/command, legacy 반복 child 호출은 C6 finite external bound와 selector/사유 기록. C1~7 guards: exact base/SHA/actual selector/count/rc/expected/actual/env/approval/rights/evidence. No real host/daemon/network/install/cleanup/credential/GPU. 

| Child | 예정 선택 명령 | 최소 검증 및 원 조건 |
|---|---|---|
| P8.1 | unit/contract test_install*.py, tests discovery test_install_plan_list.py/test_uninstall_inventory.py, relevant walled legacy | IN01~28 대표, immutable release/origin, no-effect plan, ownership/approval/step receipts, migration/partial/rollback |
| P8.2 | unit exact test_recovery_plan.py/test_cleanup_plan.py/test_backup_manifest.py, contract test_recovery_transaction.py/test_cleanup_authority.py, existing tests/test_switch_native_restore.py/test_ple_table.py and dashboard/tests delete cases | BR01~28 대표, backup coverage/hash/isolated restore, protected refs, positive absence/unknown, no unsafe deletion |
| P8.3 | contract test_hardware_handoff.py, layout/platform-ci | HW01~20 preparation manifest required fields, original group/variant, missing approval/limits/recovery rejects, actual unknown stays NOT_RUN |
| P8.4 | contract test_release_handoff.py, layout/platform-ci | RA01~18 source candidate/evidence manifest, stale/wrong SHA, missing rights/backup/approval and false PASS rejection, no external write |

공통 syntax --base exact verified Git object for changed executable sources, actual P8.3/4 source-only docs/test prep CI and mandatory representative cases. [Installer](../P8-release/P8.1-installer/INSTALL-MIGRATION-CONTRACT.md) source sync vs immutable release vs device distinct, typed pure plan, staged transaction and per-step receipts. [Recovery](../P8-release/P8.2-backup-recovery/BACKUP-RECOVERY-CONTRACT.md) backup scope and independent storage, actual restore evidence separate, exact approval and no automatic/global cleanup. [GB10](../P8-release/P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md) unknown numerical limits explicitly BLOCKED pending actual exact platform/workload/operator approval, no guessed memory class or threshold. P8.4 source readiness distinct from P9.6 actual final certification/release/main/tag/publish approval. No real external pin query.

기존 코드 정적 확인: tests/installer_wall.py L1~19 과거 실제 host/fetch/reset 위험 및 wall 목적, L57~75 FENCED 명령과 exactly-one anchor, units=REAL_UNITS 예외; L134~175 PATH shim/minimal HOME/meminfo/fstab. wall/fence alone은 absolute executable/새 명령/경로/real units 차단의 독립 증명 아님. test_install_plan_list.py L124/161/174 child timeout 120s; test_uninstall_inventory.py 정적 inventory, runtime owner proof 아님. test_switch_native_restore.py temp shell child 30s, test_ple_table.py owned cache and actual temp unlink/child 60s. dashboard/tests/test_cockpit_delete_image.py L43~62, test_cockpit_delete_tables.py L37~60 COCKPIT_DRY_RUN=0으로 actual deletion path exercise, fake daemon/temp roots 및 import 시점 격리 중요. test_registry_delete_repo.py L72~73 temp cleanup, L193/205 root skip. 전체 legacy body/authority path 전수 안전 인증 또는 실행은 아님.

## 3. 발견 및 조치

- C8-01: installer/recovery root 및 package 책임 미명시. 각 init과 tests/test_layout.py ROOT_DIRS의 실제 root 생성 PR에 한정된 수정 추가. 기존 entrypoint는 실제 변경 대상/indirect callers/legacy flag inventory 및 delegation/deny 결정 후 수정, 원본 보호. IN26의 역사적 20-lane 표현은 20개 installer script 수와 동일 의미로 추정하지 않는다. P1의 현행 22 Lane/29 target/9 installer choices 원 조건도 유지하고 착수 시 exact inventory delta 확인, 범위 축소 금지.
- C8-02: installer wall의 REAL_UNITS 예외 및 PATH-only fence, destructive legacy fixture의 DRY_RUN=0, root permission skip, 반복 timeout을 확인. SOURCE_ONLY mandatory는 격리된 synthetic wall/temp roots 및 fake ports만 허용. 실제 host unit/cache/daemon/Git checkout/credential 접근 금지, exact wall anchor·all command/absolute path·import-time effect·no egress/owned process cleanup 확인; REAL_UNITS 예외는 별도 승인된 실제 variant로 남김. P8.2 exact recovery/cleanup unit selector와 dashboard/tests 위치 명시; nonroot for permission cases, same-FS owned temp actual corruption/partial/restore/hash/race negatives, fake daemon only; no production data mutation. 환경 불충족 BLOCKED, no skip/empty PASS. 실제 legacy test execution not performed.
- C8-03: P8.3/4 logical artifact path 미확정. hardware handoff JSON, release readiness Markdown 및 evidence manifest JSON의 후보 경로를 각 plan 디렉터리로 지정, actual Task에서 schema/retention 재확인. Git manifest가 자신을 포함하는 commit/tree hash를 자기 본문에 요구하는 순환 금지: exact evaluated input SHA/tree/base를 고정하고 별도 evidence commit/ref와 final integrated SHA/affected rerun 기록 분리. Secret/private locator/raw output 비공개; repo tracked manifest는 redacted metadata/approved opaque refs only, raw evidence temporary or approved protected storage. HW/RA mandatory negative test는 실제 manifest validation path를 호출, missing/duplicate/stale/rights/approval/limit/restore/false PASS 검증. Separate P9 actual execution approval, no arbitrary threshold.
- C8-04: HW preparation과 actual hardware variant, RA source readiness와 actual release certificate 구분. 모든 actual P9.3/4/5 scenario에는 exact approval/limits/abort/prior ref/recovery access; prerequisite setup도 별도 승인, no trial PASS from synthetic schema check. P8.4 RA ID는 P2/P5 RA와 owner+ID로 구별, evidence ledger/destination 유지. Actual artifact/build/rights/publish unknown remains BLOCKED/NOT_RUN, no hidden scope waiver.

## 4. SA·권리·이관 및 복구

[SA 인덱스](../../audits/source-analysis/README.md), [위험 추적](../P8-release/P8-RISK-TRACE.md), [원 이관](../P9-validation/TRANSFER-GROUPS-P5-P8.md), [수용](../P8-release/P8-PLAN-ACCEPTANCE.md). SA01/02/04/05/06/09 및 SA08 공유 원 범위, F01/F11/F12 원 45 위험 REVIEW/NOT_RUN. R01/R03/R04/R08/I01/I02/D02/D05/B01/B03/B08 and G1/G2/G3/G4/G5/G6/G8 retained; B01/B03/B08 blocked, R-03 G7/restore UNKNOWN, no actual rights or release approval. Existing historical P8.1 CI failure/repair retained.

| 원 owner | 원 그룹 | 주요 목적지 | 수 |
|---|---|---|---:|
| P8.1 | IN-01, IN-02, IN-03, IN-04, IN-05, IN-06, IN-07, IN-08, IN-09, IN-10, IN-11, IN-12, IN-13, IN-14, IN-15, IN-16, IN-17, IN-18, IN-19, IN-20, IN-21, IN-22, IN-23, IN-24, IN-25, IN-26, IN-27, IN-28 | P9.1/2/5 | 28 |
| P8.2 | BR-01, BR-02, BR-03, BR-04, BR-05, BR-06, BR-07, BR-08, BR-09, BR-10, BR-11, BR-12, BR-13, BR-14, BR-15, BR-16, BR-17, BR-18, BR-19, BR-20, BR-21, BR-22, BR-23, BR-24, BR-25, BR-26, BR-27, BR-28 | P9.1/2/5 | 28 |
| P8.3 | HW-01 | P9.3/6 | 1 |
| P8.3 | HW-02, HW-06, HW-09, HW-12 | P9.3 | 4 |
| P8.3 | HW-03, HW-17 | P9.3/5 | 2 |
| P8.3 | HW-04 | P9.3/4/5 | 1 |
| P8.3 | HW-05, HW-10, HW-11 | P9.3/4 | 3 |
| P8.3 | HW-07, HW-08, HW-18 | P9.5 | 3 |
| P8.3 | HW-13, HW-14, HW-15, HW-16 | P9.4 | 4 |
| P8.3 | HW-19, HW-20 | P9.6 | 2 |
| P8.4 | RA-01, RA-03, RA-13, RA-17, RA-18 | P9.6 | 5 |
| P8.4 | RA-02, RA-06 | P9.2/6 | 2 |
| P8.4 | RA-04, RA-14 | P9.5/6 | 2 |
| P8.4 | RA-05 | P9.1/2/6 | 1 |
| P8.4 | RA-07, RA-08 | P9.5 | 2 |
| P8.4 | RA-09 | P9.3/5 | 1 |
| P8.4 | RA-10 | P9.3/4/5 | 1 |
| P8.4 | RA-11, RA-12 | P9.1~6 | 2 |
| P8.4 | RA-15 | P9.2/5 | 1 |
| P8.4 | RA-16 | P9.1/6 | 1 |

원 수용표와 이관표 owner+ID+주요 route 94/94 EXACT (destination별 묶음이라 순서 비교 대신 sorted tuple 비교), 4 owner, IN28+BR28+HW20+RA18. IN/BR P9.1/2 synthetic + applicable P9.5 actual, P9.3 approved runtime/identity, P9.4 stability/pressure as original child conditions; HW preparation schema/negative P9.1/2 separate from original actual route; P9.6 all evidence and affected rerun. P2/P5/P8 RA owner distinct. Actual variants/results/rights/approval not materialized. Git owned non-force revert only; operational restore/new generation/cleanup separate approval and exact backup/ownership/terminal/READY proof; no auto destructive recovery or release.

C8 제한 명시 정적 검토 완료, 누적 35/41. 다음 C9 P9.1~9.6 (P9 own 134 groups 및 572 원 이관 검증). -7 미체크, C9/D/E 미완료.
