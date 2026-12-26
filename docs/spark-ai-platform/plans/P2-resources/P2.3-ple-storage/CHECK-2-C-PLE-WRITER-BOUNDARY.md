# P2.3 체크 2-C — 기존 PLE 임시 파일·Manifest 경계

2026-12-21 KST / SOURCE_ONLY / P2.3 1/5. 입력 PR #16 head f670811980a7ae7eaa62cbc829e00a022fda8ee8, tree 6846876474ec778ebb3ad7b2d8592b41f45bbfe1/18 blob exact, 독립 fetch 및 [CI 50705742026](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50705742026) SUCCESS, policy 156464719188 31/31, 선택 2 SKIPPED. [2-B](CHECK-2-B-PLE-SNAPSHOT-SCOPE.md) D-P23-06 재현 기록 보존.

## 1. 실제 경계 및 최소 수정

Alzeo 기존 lanes/ple-table.py의 kept, keep_list, whole_copy, copy 반복 및 stale list 처리만 EXTEND. 원본 blob 0dc953032a773a4019c4c8d39a5d5862a29016b8, 2-B e2217c81190df9b115346bcb3500fa242a7a43af. 실제 caller install-flash-local.sh::lane_table 및 manifest 소비 경로 dashboard/cockpit.py TABLE_COPIES/flash_local_copies, uninstall.sh 그대로 유지. 원본 .part 및 manifest 명명, fsync→rename→folder fsync, cut/corrupt 복사 재작성, 기존 자기 목록 stale 정리 및 Docker의 빈 copy 디렉터리 복구 동작 보존. 외부 참고 [체크 1](CHECK-1-INPUT-REVIEW.md) 고정 비교 결과 유지, 참조 범위에 직접 대응 writer 미확인, 외부 코드 복사 없음.

- D-P23-06/SA04-F05/F13/PS-04/07/08: copy 전에 기존 manifest/part/current/stale 슬롯을 lstat 및 정규 파일/single link/owner(Uid) 확인. 실제 writer는 O_NOFOLLOW/O_NONBLOCK, fstat 검증 **이후** ftruncate, 동일 fd에 쓰기·hash·fsync, promotion 전 경로/열린 fd의 identity 재확인. manifest reader 역시 fd 검증; symlink/hardlink/foreign file을 자기 목록 또는 새 copy로 인정하지 않음.
- 기존 plan/mounts/named/room의 whole_copy는 링크 및 공유 inode를 valid copy로 인정하지 않음. 기존 missing/디렉터리/size-only 판정 구분 유지. 기존 정상 소유 정규 .part 재작성 동작 유지. stale path의 안전한 슬롯만 기존 정리 대상으로 전달.
- source copyfile에서 검증된 descriptor로 copyfileobj(16 MiB buffer) 사용 결정. SHA 및 fsync 순서 유지, 실제 GB10 copy throughput/메모리 차이 NOT_RUN. 운영 폴더에서 실행한 것 아님; no new writer/lock/registry.

## 2. 검증 및 제한

기존 FakeCache/TableFiles 테스트 내에서만 sentinel 및 경로를 구성. 새 fixture 파일 없음. Python 3.12.16 nonroot.
- RED: 입력 2-B writer에 4개 test 실행. data part symlink/hardlink 및 manifest part symlink/hardlink, existing manifest alias, whole copy alias 2종 총 7 subtest/test 실패, 3개 test 실패; interrupted regular .part 1 PASS. 실제 외부 sentinel 변경의 2-B 기존 증명 유지.
- GREEN 최종 lanes/ple-table.py blob 13a278e75781497c83e6739de3da06c1d2e9c46b, tests/test_ple_table.py blob ff26475a9dc0317b3490e2ec31b06c3488a6e3a2: PYTHONDONTWRITEBYTECODE=1 python3 tests/test_ple_table.py 35/35 (3.767s); PYTHONDONTWRITEBYTECODE=1 python3 tests/test_flash_local_stage.py TheHeadNotFetchedYetWaitsForTheLoad TheStagedUnit CopiesDeletedAreTheLoadsToMakeAgain 27/27 (16.099s). 총 62/62 PASS; 기존 late mount ResourceWarning 유지. 추가 직접 descriptor 시험: 사전 lstat 없이 링크 open 거부 및 open 후 교체된 이름 검출.
- 기존 platform-ci PLE step 유지 (35+7=42건), 전체 CPU/실제 GPU/engine/mount/운영 NOT_RUN.
- D-P23-06의 **재현된 정적 alias 덮어쓰기** SOURCE_VERIFIED 격리 PASS. 전체 path-component/root handle 보호, preflight 이후 외부 concurrent writer가 hardlink나 디렉터리를 교체하는 경합 또는 check↔rename/unlink 원자성, active reader lease, P3/P5/P8 reconciliation/ownership 및 durable journal은 미검증/BLOCKED. 기존 single-user 실행 경로 보강이지 자동 mutation 허용 또는 운영 인증 아님. 실제 concurrent root 변경 및 device identity 필요 시 추가 승인/근거.
- 체크 2는 capability exact device/ATS fallback, manifest identity 및 logical/allocated/resident 경계 평가 미완료. 1/5 유지, 다음 2-D 해당 항목 대조. D-P23-04/05는 체크 3에서 진행, 체크 4/5 순서 유지; PR Draft.

별도 소비자 cockpit flash_local_copies 및 uninstall manifest 읽기/삭제 경계는 이 patch의 대상이 아니며 P2/P3/P8 소유·참조 검증에 연결한다. 로컬 최종 문서/Task/경로 1483 PASS, 문법 23 대상 PASS, layout 8/8, policy 9/9, diff check PASS.

2026-12-21 원격 head 0bc1ebf8f56888f6b19302657ca0bc77e2bfe331 / [CI 50717227609](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50717227609) SUCCESS, policy 156501055729 31/31, 선택 2 SKIPPED, 독립 fetch 및 tree exact. 후속 [2-D](CHECK-2-D-PLE-CAPABILITY-AND-PIN.md).
