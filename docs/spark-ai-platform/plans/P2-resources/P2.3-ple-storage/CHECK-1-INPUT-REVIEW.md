# P2.3 체크 1 — 원본·선행·참고 구현 수용 입력

2026-12-21 KST / SOURCE_ONLY / 체크 1 원문 비교 완료. 입력 PR #16 head `a37e04be592a88fb2d67d356ddbc133e41f3ed9f`, tree `0150d295c75549e89da175bf7a67e2554e48e04f`, [준비 CI 50688764203](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50688764203) SUCCESS (policy 156410961068, 30/30, 선택 2 SKIPPED; checkout 5717ba9cdd60d6a4ee5a1589bb3b957bfbcade0d 동등 tree). develop be3d51d89127201d07f12b0dfba8b05544e43aac, [선행 통합 CI](START-READINESS.md) SUCCESS, 2 ahead/0 behind. 원본 baseline d4d82c196e378133670f1c8825537845974c0ce5 ancestor. 이 기록은 실제 제품 시험/장비 검증 결과가 아니다.

## 1. R-01 원본과 현재 delta

[9개 고정 소스 기준](SOURCE-REFERENCES.md)에 대해 원본 및 현재 blob, 실제 caller를 비교했다. 다음 경로와 줄은 위 현재 head 기준이다. 7 SAME_BLOB, 2 P2.2 누적 패치(모두 보호).

| 경로 | 현재 blob / 관련 줄 | 기존 능력 및 판단 |
|---|---|---|
| lanes/flash-ats-check.sh | d9f5e43919383884d2c241ee1a70908f204ae828 / 13–32 | 첫 GPU ATS/HMM/None 확인, HMM/None만 rc1, UNKNOWN/timeout rc0; KEEP (수동 기존 fallback), 자동 승인은 금지 |
| lanes/ple-table.py | 0dc953032a773a4019c4c8d39a5d5862a29016b8 / 61–98, 129–136, 165–215, 245–335 | index/table 선택, in-place/copy, replacement mount, size-only plan/mount, copy SHA/fsync/rename 및 소유 manifest; EXTEND 경로·pin 검증, 독립 writer 금지 |
| lanes/lanes.sh | d75c47ba8ab76d76bab06bbda481a70a25d92814 / 789–876, 984–1049 | flash gate, ref/exists checkpoint, df -BG, st_dev별 합산, apparent cache credit; REUSE 기존 사용자 경로, 새 exact proof와 동일시 금지 |
| dashboard/registry.py | 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 / 185–208, 307–406, 464–584 | snapshot/ref/keep 및 공유 store, physical blocks/dev+ino; EXTEND 필요한 read-only 회계 누락만 |
| dashboard/cockpit.py | 04c76d476ebc0584598a1c479736f2af5698c6d5 / 8359, 8570, 8896–8951, 9603 | P2.2 단일 pool/unknown 보강 누적; 기존 Docker/image/cache view 유지 |
| lanes/engine-preflight.sh | 0c094bf43729ae76a727399c3b5fa450aec2233d | P2.2 pressure/ownership/대기 패치 누적; 기존 안내와 bounded 관측 재사용, 자동 반환 증명 아님 |
| systemd/qwen38-flash-launch.sh.template | 38440b0eabdeab14eb31db0ea190176063650d1f / 27–64 | sparse boot rewrite 및 96 GiB floor 이후 launch; KEEP 실제 준비·운영 책임 |
| docs/flash-lane.md | 4b02193cf8f4fedd6dba42f1c41a6066a4d38b41 / 65–86 | sparse/rewrite 사례 UPSTREAM_REPORTED |
| docs/flash-local-lane.md | 2d1b52b305b78904766e06ac8fa22a68991b6430 / 69–96, 172–179 | local copies, PLE io_uring/UMA 사례 UPSTREAM_REPORTED |

추가 caller: `lanes/install-flash-local.sh` be99cb7a26c2a3953b51efa677df41952a338731 L214–216, 344–397, 469: 기존 ATS check 및 lane_table, replacement pin은 **미다운로드 units-only named/render** 분기에서만 전달(실제 fetch에서 검증하는 기존 동작). 따라서 명시 pin이 있는 경우 기존 blob과 비교하는 보강이 필요하나, 모든 legacy 실행에서 pin이 이미 전달된다고 주장하지 않는다. `lanes/ckpt-fetch.py` afb117c839171bc4c57dd5426521ee2191b73fbf L76 complete는 구조 확인; registry snapshot_complete와 tests/test_ckpt_whole.py의 동등 구조 확인을 보존. 기존 systemd read-only mount 유지.

## 2. 선행 구현 및 계약 경계

- P1 `core/contracts/identity.py` d735bad8f21288e170cb837460150648b2d8d7d1 L81 ArtifactFormatRegistry, L254 parse_recipe, L392 verify_artifacts: 실제 source/digest 검증 계약 재사용, synthetic identity/size를 실측 FSㆍresidencyㆍownership으로 승격하지 않는다.
- P2.1 `core/resources/host_parsers.py` L136/155/175 filesystem/PLE/cache, host_observation.py L113/133/161 typed observation, gpu_parsers.py L82 exact device addressing mode. collection.py L292 select_current_sources 및 L313 classify_snapshot_ownership, ownership.py L235 classify_ownership은 independent required request, revision/scope/clock 및 exact process evidence. Observation completeness가 quota/manifest/reader 및 물리 해제 증거를 대체하지 않는다.
- P2.2 [최종 평가](../P2.2-memory-policy/FINAL-EVALUATION.md) 및 [MP 이관](../P2.2-memory-policy/CHECK-5-MP-TRANSFER.md): 실제 preflight/cockpit patch 재사용, estimate와 measured accounting 구분. D1~D5 HOLD, 33 MP BLOCKED, 30 TEST_DEFERRED; 독립 memory_policy/admission_ports/ledger가 구현 또는 호출 가능하다고 가정하지 않는다. 새 threshold/clock sampler/authority 발급 금지.
- [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md) F03/F04/F12/F05/F13/F07/F08/F10/F14/F15/F11/F02/F09, [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md) F04, [SA-01](../../../audits/source-analysis/SA-01-INSTALL-UPDATE.md) F13/F23/F24, [SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md) F06/F07/F10. 기존 writer/delete/lock·rollback 권한은 이동하지 않는다. [F01/F02/F11](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md) 원 시험/권리 및 다음 책임 P3/P5/P8 유지.

## 3. 실제 참고 코드 대조 (복사 없음)

R-02 Spark-Studio 고정 commit `6062680394b43e487a175c55c877350929fad2b6`, 다음 원문 직접 조회. 경로/범위 내 동등 PLE/ATS/FS identity 구현은 확인하지 못했으며 저장소 전체 부재 증명은 아니다.

| 원문/blob/줄 | 결정 |
|---|---|
| runners.py 23585a37785ffaaf291061fd02d0def14c40d9b0 L511–585, 937–988 | preflight/teardown 재관측 개념만 DESIGN_REFERENCE; stop all/drop_caches/name 및 empty/timeout 성공 기준 도입 금지 |
| recovery.py 1cef4272cabe854cbb494272448a587ec3d10f4c L72–124 / tests/test_recovery.py d252768cb97da538e76ca41259e8b007426cdd82 L1–120 | active job 보호/모호 상태 참고; name rm/reset과 mock 실패 테스트, 실제 cleanup 이식 금지 |
| hostinfo.py 25597ffc87aa8ea5b8a352f4e248d8efd6577c2a L42–162 / vitals.py c45328b8bfada16e54db0249f006029f3b9485ff L21–66 | index/name/memory/driver 및 wall clock, exact ATS/FS evidence 아님 |
| registry.py d6e0dc1bca4713b75500d49dd56be5209b88527a L45–173 | recipe clone/index, Alzeo HF storage registry 대체 부적합 |

R-03 `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd` 고정 보존 사본 원문 read-only 조회(공개 원격 404 이력/복원 UNKNOWN과 별도). 보존 위치 비공개; 권리 G7/R09/B02/B03 BLOCKED 그대로.

| 원문/blob/줄 | 결정 |
|---|---|
| llama-swap/scripts/lib-wait-mem-stable.sh b3e44071bfb213f6de0a57686b25654d89101c35 전체 | stable samples 개념 DESIGN_REFERENCE; 두 수치/timeout proceed를 exact stable/absence proof로 채택하지 않음 |
| LiteLLM/gpu_admission.py f48193f2d928137c92a0fc06654e5b20a6ca614f L81–끝 / tests/test_gpu_admission.py 427a02ba4e6ad09a42d7c919e3f756ca3a00ec52 L1–105 | UUID/monotonic deadline/Redis lease, TTL은 release 아님. P3 권한 참조만, Redis 의존/코드 이식 금지 |
| scripts/recipe_tool.py 814b1bf46c471aed36862f85a9b45036e7b7587c L159–283 | 제한 recipe/HF path/argv, PLE manifest 및 FS identity의 대체 아님 |
| llama-swap/scripts/launch-vllm-auto.sh 59fc57b56de991d621ef7a046221bd71f2273620 L137–160 | KV estimate 참고, 실측 PLE/상주 및 새로운 threshold 보증 아님 |

[권리 게이트 G1~G8](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [기존 고지](../../../THIRD-PARTY-LICENSES.md) 및 [위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md) 유지. 실제 ADAPT/ADOPT 외부 source 없음, R01 자체 patch만. 외부 시험 NOT_RUN.

## 4. 다음 순서 및 발견 사항 추적

| 추적 | 수용 방향 / 실제 수정 후보 및 남은 게이트 |
|---|---|
| PS-01 | KEEP legacy flash ATS rc0 fallback; 자동 exact device UNKNOWN/STALE 차단은 P2.1 evidence 소비자가 갖춰질 때까지 BLOCKED, 기존 단일 GPU check를 자동 승인으로 쓰지 않음 |
| PS-02/03/04/08 | EXTEND 기존 ple-table.py 우선. D-P23-01: 기본 HOME/flash-local-ple는 명시 --dir과 달리 cache symlink 경계 검사를 거치지 않음(L79–98). D-P23-02: replacement에 명시 pin이 있어도 이미 존재하는 blob basename과 비교하지 않음(L165–191); named 미다운로드 future target은 유지. D-P23-03: table index의 snapshot 이름과 resolved blob scope 확인 부족; shared store/legitimate symlink 호환을 검토한 뒤 scope 보강. size-only mounts는 content proof 아님; copy의 SHA 검증 재사용. PLE logical/allocated/resident 분리, read-only plan. |
| PS-05/06 | EXTEND 기존 room_per_disk/registry/cockpit 관측에 한정. D-P23-04: df -BG 반올림/apparent size 및 room의 size-only missing 추정을 exact free/quota/inodes나 staging proof로 사용 금지. 자동 admission은 정확 증거 없으면 BLOCKED. |
| PS-07/RL-04 | D-P23-05: scan_hf_cache 1차 st_ino만 dedup 및 OSError 생략; hub_bytes는 dev+ino/blocks지만 partial은 absence 아님. 정확한 회계/unknown과 보호, 삭제 크레딧 금지. |
| RL-01/02/05 | DEFER durable reservation/commit/auto gate에 P3 단일 authority, P5 revision/P8 복구; 실제 caller 부재인 새 standalone ledger를 먼저 만들지 않음. 기존 read-only view/합성 조건만 검토. |
| RL-03 | REUSE 누적 preflight 관측; 기존 bounded wait는 exact stable release proof 아님. fresh distinct samples+owner/absence 및 cancellation/timeout 불충족 시 자동 release BLOCKED. |

D-P23-01~05는 이 Task의 발견 사항 ID이며 별도 신규 Phase/독립 관리자 신설이 아니다. 다음 체크 2에서 01~03을 기존 경로·시험으로 검증/보강, 체크 3에서 04~05, 체크 4에서 PS/RL 소비 경계 확인; 기존 PS/RL 전체 조건 및 체크 5 P9 이관 유지. 신규 core/storage, reservation/release, admission_ports/memory_policy 경로는 과거 제안일 뿐 구현 지시 아님. 실제 writer의 lock/TOCTOU/manifest/restoration은 별도 권한·근거와 연결, 실제 운영 변경 없음.

기존 격리 회귀 후보: tests/test_ple_table.py 1dbbae2bf107247537b6fbe05c1847a867c4cb8b (FakeCache L35–60, table/copy/hash/room/directory), tests/test_flash_ats_check.py ce879ad31fd23aff9508e9d4806ba2839e0fca71 (ATS/HMM/UNKNOWN/timeout/installer), tests/test_flash_local_stage.py 599346a55e824d1c551753866219413ecfae1c54 (L918 pin/missing), tests/test_ckpt_whole.py eec79ae27af0379caaf749abc5f9bfdcec6ce29b (structure), dashboard/tests/test_registry.py a4d582806ea34cd011719d9a73b64894a1f6e0f7, test_registry_delete_repo.py 5aefaad67b3030d2b785a050b35b000801d273f9, test_registry_stale_incomplete.py 433bc172991d8e636b56bead91ecfd44a52a437a; P2.1 test_resource_host_observation/test_resource_gpu_observation/test_resource_observation_contract. 현재 이 목록은 시험 선정 근거, NOT_RUN. 실제 변경에 관련된 기존 격리 시험만 우선 수행, 신규 fixture/실기 금지. 원래 13 PS/RL 그룹 전체 P9 NOT_RUN / NOT_CERTIFIED.

체크 1은 비교 및 수정 범위 확정 완료, 소스 변경/제품 시험은 체크 2 이후다. 새 head CI는 원격 반영 후 확인한다.

문서 검증: staging 이전 추적 경로 검사가 신규 링크를 인식하지 못해 실패, 신규 문서를 index에 등록한 후 `python3 tools/platform_ci.py` 1480 추적 경로 PASS. `python3 tests/test_layout.py` 8/8, `python3 tests/test_platform_ci.py` 9/9 PASS, `git diff --cached --check` PASS. 제품 시험과 별도.

2026-12-21 D-P23-03 [2-B 후속](CHECK-2-B-PLE-SNAPSHOT-SCOPE.md): 정적 snapshot/shared scope 부분 수용; 신규 D-P23-06 (기존 임시 파일/manifest writer 취약 경계) 재현/BLOCKED, 체크 2 종료 전 보강.
