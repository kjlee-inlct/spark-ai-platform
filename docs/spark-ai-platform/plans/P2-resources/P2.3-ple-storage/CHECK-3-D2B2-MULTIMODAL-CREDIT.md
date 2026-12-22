# 체크 3-D2B2 — 멀티모달 사전 HF 및 Video 변환 캐시 추정

2026-12-22 KST / SOURCE_ONLY. 입력 PR #16 Draft head `62a304cda0bf2cd0a7f7195d8a4e7abc11278d50`, tree `84694f8394b606ef9d4e7790002ea30f52de1ff3`, develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, 16 ahead/0 behind. [입력 CI 50932417905](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50932417905) SUCCESS, policy 157227848786 35/35, 선택 2 SKIPPED. 직전 3-D2A CI FAIL 정정 확인, D-P23-08/10 기존 차단 5 XFAIL 유지.

## 작성 전 원본 및 참고 대조

- R01 Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5`. `lanes/install-image.sh` baseline/current `d1031bd5b9389fd3beb809d38b54abe897eb2a72`/`46e7c2c5bc92fabff7192e98ca3edc2724e907d0` L288–307; `install-image-h3.sh` `97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4`/`da3ed6a0b1a0633dd483ede5ffd0e0fe4619e5af` L285–297; `install-video.sh` `d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a`/`048dc2e9d23d86159ecc90e0a97fd74a164412b4` L288–298. 기존 du apparent-size credit은 무관 파일, 디렉터리, stale partial 포함. [3-D2B1](CHECK-3-D2B-SHELL-HF-CREDIT.md) `hf_repo_bytes` 및 `hf-progress.py` current `2b17f24dbcff91371c9bb2c53aa0838cde084d15` 직접 REUSE. 원본의 whole GiB down(30.86/31, 144028299157/135)과 encoder skip/prepare/units, runtime room 같은 동작 유지.
- `lanes/lanes.sh` baseline/current `d75c47ba8ab76d76bab06bbda481a70a25d92814`/`5bf069dbe3781d5073d2d7bf953bdc5391e45739` L995–1011 video_first_start_caches, installer 및 동결 Switch 공통 실제 소비자. 기존 [video 문서](../../../../video-lane.md) 12/5 GiB 추정, host_spill 및 decode_dtype_store 서로 다른 cache writer, 완성 artifact manifest는 이 저장소에 없음. 기존 `dashboard/cockpit.py::tree_bytes/bytes_by_mount` baseline `5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4` / current `04c76d476ebc0584598a1c479736f2af5698c6d5` (lstat, dev+ino once, st_blocks*512)는 실제 삭제 표시용 allocation 관측이므로 직접 호출/삭제 로직 이식 금지. 동일 read-only 순회/identity 개념 REUSE하여 기존 HF host stdlib observer에서 변환 cache 전용 logical regular-file 추정 확장(파일명 HF ID 가정 금지). 한 관측에서 두 roots inode 중복 제외; 디렉터리·symlink·비정규 또는 다른 dev의 중첩 tree 크레딧 없음. 오류 시 0. 원래 cache별 수요와 rounding·경로 레코드 형식 유지.
- [체크 1](CHECK-1-INPUT-REVIEW.md#3-실제-참고-코드-대조-복사-없음), [3-D2A](CHECK-3-D2A-HF-FALLBACK-CREDIT.md) 고정 R02/R03 읽기 결과 재사용: Spark Studio recipe/hostinfo, Orchestration recipe_tool/gpu_admission은 이 Alzeo 설치·변환 cache의 직접 대체 없음. 외부 이식/실행 없음, 기존 코드 최소 EXTEND. 동결 root/Switch 소스 및 pin 정책 유지. 해당 정적 추정은 actual target revision/content/writer/extent/mount/quota/재사용·release 증명 아님.

## 구현·검증 근거

- 세 installer의 기존 `HAVE_B`만 HF 공통 `hf_repo_bytes`로 교체. 기존 `WEIGHTS_NEED` whole GiB down, 정상 HF 이동/shared store, H3 encoder 별도 비용·prepare/units/runtime budget 보존. 단위·기존 완료 캐시 fixture의 값은 변경하지 않고 실제 HF blob ID로 정정.
- `video_first_start_caches`는 기존 두 경로의 논리 regular bytes를 한 번에 관측: stdlib `--cache-tree-bytes`, 경로별 결과, (dev, ino) 한 번, 디렉터리·symlink·FIFO·다른 dev 하위 제외, 오류/overflow 시 해당 tree 0 및 미완료 seen 반영 금지. 다중 줄 개수/정수 값 검증, CLI 실패는 0. 기존 12/5 GiB 및 레코드·rounding 유지. 정확한 writer 완성/target membership·cross HF/tree identity·파일 물리 allocation 증명이나 cleanup credit 아님. 동결 Switch 내부 변경 없이 기존 공유 호출에만 적용.
- RED: 세 installer 무관/stale partial 사례 3 subtest FAIL, 변환 cache 공유 inode·비정규 항목으로 조기 통과 2 methods FAIL, 빈 폴더 사례는 RED 아님. GREEN: installer 13/13, video installer 35/35(새 4 methods 포함); 변환 cache 직접 단위 3/3(공유 링크/누락·unreadable/다른 dev mock) 및 helper 오류/잘못된 출력 회귀 PASS. 실제 모델·권한/장비·서비스 미조작, 임시 sparse/작은 파일·mock·실제 shell preflight 블록만.
- 변경 관련 policy 세 단계 재실행: 공통 디스크 134 PASS/3 기존 XFAIL (18+2+13+46+4+30+11+5+5), HF revision 53 PASS(40+7+6), 설치 디스크 105 PASS(13+14+35+4+23+9+7), 합 **292 PASS/3 기존 XFAIL**. Legacy 단위 44 + 계약 12 PASS. PLE XFAIL 2는 기존 차단(이 구간 로컬 미실행). 기존 CI step/게이트 유지, 새 methods는 기존 시험 클래스에 포함. 전체 CPU 및 실제 GB10/P9 NOT_RUN, 운영 NOT_CERTIFIED.

## 남은 작업

D-P23-04/05 부분 SOURCE_VERIFIED. P2.3 1/5, 체크 2/3 미완료. 다음 **3-D3** 기존 registry의 partial/refs/allocated 및 PLE size-only 경계, 실제 caller/기존 보강 및 동결 확인 후 최소 patch. Root/Switch 내부 apparent-size와 floor, D-P23-08/10 5 XFAIL 및 동결에 따른 Merge BLOCKED 유지. 기존 cache credit은 근사치이고 exact artifact membership/resume/physical extent/quota/inode/ownership 및 예약·반환 증거 미수용. 변환 캐시에 writer manifest가 없는 상태에서 모든 regular-file 크기를 재사용 가능한 정품/완성 데이터로 승격 금지. 원격 exact head/CI 제출 후 확인.

로컬 문서/Task/경로 1492 PASS, 정책 9/9, layout 8/8, develop 대비 문법 66 경로 PASS(기존 SyntaxWarning), diff/동결 pin 비교 PASS 및 baseline ancestor 확인. 원격 exact head/CI 결과 제출 후 확인.

## 원격 확인 (2026-12-22)

exact head `f2c6a3ee180438a56022381b58b7bbe5bceb02bb`, tree `21ea42be07650f4f60e660ce16f4447a4fb0937f`, [CI 50940263516](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50940263516) SUCCESS(policy 157254341094 35/35, 선택 2 SKIPPED), 원격 develop 대비 17 ahead/0 behind, baseline ancestor PASS. [다음 3-D3A](CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md), Merge BLOCKED 유지.
