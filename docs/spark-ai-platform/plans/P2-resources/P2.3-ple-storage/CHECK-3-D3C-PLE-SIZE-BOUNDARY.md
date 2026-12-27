# 체크 3-D3C — PLE size-only 경계

2026-12-26 KST / SOURCE_ONLY. [3-D3B2](CHECK-3-D3B2-REGISTRY-REFS-PLANS.md)과 동일 checkpoint. 원본 R01 baseline 및 [2-B](CHECK-2-B-PLE-SNAPSHOT-SCOPE.md), [2-C](CHECK-2-C-PLE-WRITER-BOUNDARY.md), [2-D](CHECK-2-D-PLE-CAPABILITY-AND-PIN.md) 재사용. 실제 입력 lanes/ple-table.py blob `ed39e48975be9e0709c749bfa66bec01db7ba9a2` snapshot_blob/whole_copy/plan,mounts,named,copy; lanes/flash-local-files.sh `69879f6115560ea06db894af4daa17c81799f827` first_missing; cockpit lane_startable. 기존 prepare에서 hash 검증, 기존 light render 및 start size-only는 성능과 호환을 보존하며 구조/양수 크기/실패 처리만 보강. SHA content/reader/device/mount proof를 신규로 주장하지 않음. R02/R03 고정 원문 [체크 1](CHECK-1-INPUT-REVIEW.md) 직접 PLE 대체 없음. 독립 실행기 신규/외부 복사 없음. 동결 install-flash-local.sh / Switch 수정 금지.

## 구현·검증

- 기존 snapshot_blob에서 0 byte source 거절, whole_copy는 positive regular source 및 기존 check_slot과 정확 size 검사. 기존 start shell first_missing에 빈 weight_map/절대·상위 traversal/비문자 shard 경로, Python 실패, source stat 실패, separate copy symlink/hardlink 및 size 0/불일치 거절. 기존 repository in-place 경로는 shared blob을 사용할 수 있음. Cockpit 별도 copy lane_startable에서도 regular single-link lstat 검사. 신규 별도 관리자·실행 경로 없음.
- `bash -n lanes/flash-local-files.sh` PASS; `python3 tests/test_ple_table.py -q` 36/36 PASS, `python3 tests/test_flash_local_stage.py TheHeadNotFetchedYetWaitsForTheLoad TheStagedUnit CopiesDeletedAreTheLoadsToMakeAgain -q` 30 PASS/2 XFAIL (32 methods, rc0, 기존 동결 installer D-P23-08; 기존 ResourceWarning). Legacy unit 44/44 PASS. 기존 prepare hash 및 size-only start 비용/호환 보존. hash 재검증, reader/write race, exact device/manifest, same-size wrong bytes, 실제 mount/resident는 size만으로 수용 불가.
- 실제 모델/장비/서비스/파일 삭제는 NOT_RUN. 3-D3B2와 함께 source 검증 중; 전체 체크 2/3 remains BLOCKED. 다음 [체크 4 원본 책임 대조](CHECK-4-RESERVATION-BOUNDARY.md).

추가 `python3 tests/test_flash_ats_check.py -q` 20/20 PASS(rc0). 동일 소스 head의 [exact CI](CHECK-3-D3B2-REGISTRY-REFS-PLANS.md#exact-ci-및-인수인계) SUCCESS, PLE/Registry 필수 단계 SUCCESS. 전체 PS/RL NOT_RUN.

2026-12-26 최신 [D-P23-08/10 처분](PIN-DISPOSITION-D-P23-08-10.md): 두 결함 과거 원복·FAIL 이력 보존. 실제 기존 수정본 복구 및 pin 출처 검증, 5 XFAIL 로컬 정상 PASS; exact CI 대기. root install/Video Switch 잔여 및 P2.2/P3 authority 보류와 실제 PS/RL NOT_RUN 불변.
