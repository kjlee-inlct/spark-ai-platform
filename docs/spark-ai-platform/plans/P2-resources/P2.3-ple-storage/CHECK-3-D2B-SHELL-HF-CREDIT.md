# 체크 3-D2B1 — 기존 Text/vLLM 캐시 사전 추정 및 3-D2A CI 정정

2026-12-22 KST / SOURCE_ONLY. 입력 PR #16 Draft head `173b91d757b90f99c6d09a95946efdad2f92f552`, tree `ec26c058c4cd2063a4d6eb0e834361f682892809`, develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, 15 ahead/0 behind. [입력 CI 50930455968](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50930455968) **FAIL**, policy 157221228330 33/35 성공, 1 FAIL, 1 SKIPPED; 선택 2 SKIPPED. 실패 step 32 `test_room_unit_and_lane_names.py::ARoomMessageSaysGiB.test_the_fetch_says_gib_of_the_free_side_and_gb_of_the_need`: 기존 정적 f-string 변수명 free_gb 고정, 3-D2A는 byte 관측을 GiB로 floor하여 표시. 실패 실제 로그 확인. 제품 출력 검증으로 강화하며 기존 단위/기능 조건 삭제하지 않음. 문법 step 미실행은 PASS 아님.

## 작성 전 원본/참고/시험 선택

- R01 Alzeo `d4d82c196e378133670f1c8825537845974c0ce5`: lanes/lanes.sh blob `d75c47ba8ab76d76bab06bbda481a70a25d92814`, current `4b4dbcb935e4779ae54d9a3f97a3bff908f7d1ce` ckpt_room_gb L1029–1036 (Switch 및 prepare-lane); vllm-lane.sh baseline `52c3ba9a792b9bd2194064e2a727e225669dfe6a`, current `74bfa5ae4bc4b8e71b8d037a5f07afdf1c78af51` vlane_room L296–320 (기존 vLLM installers). 각각 du apparent-size로 임의 파일·디렉터리·중복 partial 등을 차감, vLLM 여럿 repo에 공유된 inode 중복. 기존 helper `hf-progress.py` current `77f1ea9c47c759148e3d6c4a2b4f79dfbb2c871c` repo_bytes_here 재사용(3-D2A). 기존 `tests/test_install_docker_room.py::TheCheckpointsRoomIsInOnePlace`, `tests/test_vllm_lane_room.py` 대조: 정상 credit fixture는 유효 HF 이름의 sparse 파일로 현실화, 기존 값 유지; 신규 malformed 및 shared alias 회귀 추가. Text 전체 cached 1 GiB, 미완료 10 GiB floor, vLLM GB→GiB ceil, prepare/units·Docker/device 분기 그대로.
- [체크 1](CHECK-1-INPUT-REVIEW.md#3-실제-참고-코드-대조-복사-없음) 고정 R02/R03 원문과 [3-D2A](CHECK-3-D2A-HF-FALLBACK-CREDIT.md) 비교 재사용: Spark Studio recipe/hostinfo 및 R03 recipe_tool/gpu_admission은 HF 캐시 ID·공유 store의 직접 대체 아님. 기존 stdlib helper REUSE/EXTEND, 새 관리자/외부 이식 없음. 동결 Switch/root 파일 및 Legacy pin 규칙 변경 금지; Switch의 기존 ckpt_room_gb 공유 호출 자체 유지. Image/H3/Video 및 transformed cache apparent size는 다음 3-D2B2에서 개별 rounding/정상 경로 확인 후 처리.

## 구현 및 시험 근거

- 기존 hf-progress.py `repo_bytes_here` 에 공유 seen 집합 인자 및 stdlib-only `--repo-bytes BLOB_DIR ...` 관측 CLI 추가. Shell 공통 `hf_repo_bytes`가 호출, 오류/누락/비정상 숫자·signed 64-bit 초과는 0 크레딧. `ckpt_room_gb`/ `vlane_room` 기존 단위·floor·mode를 그대로 사용, 단일/다중 repo의 정상 파일과 partial만 관측하며 (dev, ino) 중복 차감하지 않음. 기존 실제 다운로드 및 소유권 경로는 비변경.
- RED: 신규 Text 무관 파일, vLLM 무관/stale/invalid final 및 공유 inode 합산 3 methods FAIL. GREEN: 기존 Text 2/2, vLLM+공통 18/18 (helper 비정상 결과 7 subcases 포함). Switch/prepare 기존 fixture 3 FAIL도 확인: 비해시 blob 및 복제 fixture에 실제 helper 부재. 기존 정상 수치 기대값 유지, 유효 HF ID 및 실제 read-only helper 복제로 fixture 정정. Switch script 및 XFAIL 규칙 변경 없음.
- 입력 CI FAIL의 정적 단위 시험은 실제 explicit free·partial metadata+statvfs·전체 metadata+statvfs 3 경로에서 같은 정확 GiB/GB 메시지, rc!=0 및 online fetch 미호출을 검증. 기존 오표기 정적 검사·다른 8 methods 유지. 9/9 PASS.
- 변경 관련 policy 세 단계 전부 로컬: 공통 디스크 134 PASS/3 기존 XFAIL (vLLM 18, Text 2, Switch 13+3 XFAIL, Fetch 46, vLLM 준비 4, Text 준비 30, wait 11, Embed 5, Clipstral 5); HF revision 50 PASS(37+7+6); 설치 디스크 100 PASS(12+14+31+4+23+9+7). **284 PASS/3 기존 XFAIL**. Legacy 단위 44/44 및 계약 12/12 PASS. 전체 PLE XFAIL 2는 기존 차단 유지, 이 구간 미재실행. 실제 장비/모델·네트워크 다운로드/운영 변경 없음.
- 기존 policy 공통 디스크 step에 `test_install_docker_room.py TheCheckpointsRoomIsInOnePlace` 2건 추가, 원래 단계·게이트 유지. 다음 원격 exact CI 확인.

## 잔여/재개

1/5 유지, 체크 2/3 미완료. 다음 **3-D2B2** Image/Image-H3/Video 기존 HF apparent-size/rounding 및 Video transformed cache 추정; 실제 원본·fixture·동결 경계 선확인. exact revision, 물리 allocation/extent, partial 실제 resume, refs/PLE size-only·quota/inodes/mount, 예약/반환 증거 미수용. Root/Switch 동결 및 D-P23-08/10 5 XFAIL Merge BLOCKED 유지. 실제 GB10/P9 NOT_RUN, 운영 NOT_CERTIFIED.

최종 로컬 문서/Task/경로 1491 PASS, 정책 9/9, layout 8/8, develop 대비 문법 64 경로 PASS(기존 SyntaxWarning), staged diff check PASS, Legacy 보호 pin·동결 Switch/root 불변. 원격 exact head/CI 제출 후 확인.

## 제출 검증

exact head `62a304cda0bf2cd0a7f7195d8a4e7abc11278d50`, tree `84694f8394b606ef9d4e7790002ea30f52de1ff3`, [CI 50932417905](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50932417905) SUCCESS(policy 157227848786 35/35, 선택 2 SKIPPED), 원격 일치 25/25·16 ahead/0 behind·Alzeo ancestor. [3-D2B2](CHECK-3-D2B2-MULTIMODAL-CREDIT.md)로 진행, XFAIL/동결 및 전체 체크 미완료 유지.
