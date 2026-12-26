# P2.3 체크 2-A — 원본 PLE 경로 및 명시 pin 검증 보강

2026-12-21 KST / SOURCE_ONLY / P2.3 1/5, 체크 2 진행 중. [체크 1](CHECK-1-INPUT-REVIEW.md) commit `0790a5be32754d4f78c4975914a950417360c366`, tree dfbf0564ff27a04529420225b62b180ed7cb792f 독립 fetch 일치, PR #16 Draft / [CI 50694830993](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50694830993) SUCCESS (policy 156430148796 30/30, 선택 2 SKIPPED). 실제 외부 복사/장비 변경 없음.

## 변경·수용 경계

| ID | 원본 동작/결함 | 최소 패치/상태 |
|---|---|---|
| D-P23-01 / PS-04, PS-08 | 명시 --dir만 unit 경로 및 resolved cache containment 검사; 다른 disk의 기본 HOME/flash-local-ple는 예외 | lanes/ple-table.py::where의 기존 검사를 공통 적용. in-place (none 및 같은 st_dev), 외부의 정상 copy 경로, 명시 경로 및 check/room/plan/mounts 기존 형태 유지. 기본 경로가 cache의 symlink인 경우 선택 거부. |
| D-P23-02 / PS-03, PS-08 | replacement에 --replace-sha256 명시 후 실제 blob이 나타나면 basename pin 불일치 무검사 | replacement에서 기존 containment 검사 이후 pin이 주어진 경우 basename 비교, 불일치 시 실패. 이전 미다운로드 named/mounts placeholder 및 미지정 legacy 호환 유지. byte hash 증명이 아니며 기존 copy의 SHA 검증은 변경하지 않음. |
| D-P23-03 / PS-03/04 | snapshot index name/path와 blob scope | OPEN. 공유 store/정상 symlink 및 nested tensor path와 호환하는 검증 필요, reader/TOCTOU 및 writer lock은 별도 책임. |

실제 caller install-flash-local.sh::lane_table은 pin이 있는 미다운로드 render 분기와 기존 fetch SHA 검증을 그대로 사용한다. 명시 pin을 전달하지 않는 legacy path까지 검증된 것으로 표시하지 않는다. 현재 패치는 제품의 독립 resource manager나 새 writer 없이 기존 PLE 경로만 EXTEND. 실제 physical FS/residency, manifest freshness, root handle, mount identity, TOCTOU/reader/owner는 미확인; 자동 admission/release BLOCKED. `where` 검사는 path 검사 시점의 resolved 경계이며, root 변경 경합 또는 외부 symlink/hardlink의 모든 문제를 해결했다고 주장하지 않는다.

## 시험 근거

기존 tempdir FakeCache/Box 그대로 활용, 신규 fixture 파일 없음. Python 3.12.16, nonroot uid 1000, subprocess is isolated, known fake cache, stage/guard/room harness; 실제 엔진, GPU, download, systemd, 운영 캐시 없음. 기존 test fixture의 자기 임시 파일 정리 외 실제 삭제 없음.

- RED (원본 blob 0dc953032a773a4019c4c8d39a5d5862a29016b8, 새 테스트만 추가): `PYTHONDONTWRITEBYTECODE=1 python3 tests/test_ple_table.py TableFiles.test_default_copy_folder_inside_the_cache_is_refused` 1 FAIL (SystemExit 없음), `PYTHONDONTWRITEBYTECODE=1 python3 tests/test_flash_local_stage.py TheHeadNotFetchedYetWaitsForTheLoad.test_an_existing_replacement_must_match_the_supplied_pin` 1 FAIL (plan/mounts/named 3 subtests rc0). 실제 재현.
- GREEN (패치 blob e3a004df1a814cab0560f118f7f2aa47437b4cff, test blobs a89d2b679b586c85df3e55099e040f05efe96efc / 5e8723f955346c534b44ab29eb56d82303cc7594): `PYTHONDONTWRITEBYTECODE=1 python3 tests/test_ple_table.py` 21/21 PASS (2.163s), `PYTHONDONTWRITEBYTECODE=1 python3 tests/test_flash_local_stage.py TheHeadNotFetchedYetWaitsForTheLoad` 5/5 PASS (1.640s); `PYTHONDONTWRITEBYTECODE=1 python3 tests/test_flash_local_stage.py TheStagedUnit CopiesDeletedAreTheLoadsToMakeAgain` 20/20 PASS (14.430s); 기존 late mount test에서 unclosed file ResourceWarning 2건 (시험은 PASS, 이 변경과 관련성 미확인, P9 테스트 정리 후보).
- 총 46/46 관련 시험 PASS. 관련 CI 지속 회귀를 위해 기존 platform-ci policy에 첫 두 격리 명령(26 tests, 로컬 총 3.803s)을 한 step으로 추가, 기존 검사를 삭제/완화하지 않는다. remote 결과 확인 전 PENDING.
- 나머지 PS/RL variant, 전체 CPU/coverage/fuzz, 실제 GB10/모델/운영 NOT_RUN. D-P23-01/02의 좁은 source regression만 완료, 체크 2 전체 미수용. 다음 D-P23-03 및 ATS/PLE capability/manifest/observed scope와 logical/allocated/resident 계약의 실제 경계. D-P23-04/05 이후 체크 3; 체크 4/5 순서 유지.

로컬 현 변경: `git diff --cached --check`, `python3 tools/platform_ci.py` 1481 추적 경로, `python3 tools/platform_ci.py --syntax --base be3d51d89127201d07f12b0dfba8b05544e43aac`, layout 8/8 및 policy 9/9 PASS.

2026-12-21 실제 head 110410c6278bbccebb35957d9167bf3a2837ba27 / CI 50695184143 SUCCESS. [2-B 후속](CHECK-2-B-PLE-SNAPSHOT-SCOPE.md).
