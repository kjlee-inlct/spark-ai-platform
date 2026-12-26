# P2.3 체크 3-C2 — Image·H3·Video·Speech installer 디스크 경계

2026-12-21 KST, SOURCE_ONLY. 입력 PR #16 Draft head `14c7657088a24a4d3d7ab95adf9432b84281ceaa`, tree `cd2f2fc1db38b7d494ba5f0d3e49d1d805d94f0b`, [CI 50732278271](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50732278271) SUCCESS 33/33(policy 156548701264), 선택 2 SKIPPED. develop `be3d51d89127201d07f12b0dfba8b05544e43aac`. [3-C1 정정](CHECK-3-C1-DISK-CALLERS.md#4-제출-ci-실패-및-원본-복구-2026-12-21) D-P23-10 Switch 3 XFAIL 및 D-P23-08 caller pin 2 XFAIL은 미해결. 독립 작업만 진행.

## 1. 원본 우선 비교

[체크 1 원문](CHECK-1-INPUT-REVIEW.md) 및 [3-B](CHECK-3-B-DISK-AVAILABILITY.md) 재사용. R01 Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5`와 입력 HEAD의 4개 실제 blob 동일. R02 hostinfo/vitals/registry 및 R03 recipe_tool/gpu_admission의 기존 비교 범위에 이 FS/GiB installer 대응 없음. 이번 체크에서 외부 저장소 재조회·외부 코드 이식 없음. 기존 Legacy 고정 SHA 검사 및 profile-pins에서 아래 4개는 직접 동결 대상이 아님을 확인. 보호 자산을 변경하지 않는다.

| 원본 경로 | 입력·baseline 공통 blob | 실제 변경 |
|---|---|---|
| lanes/install-image.sh | d1031bd5b9389fd3beb809d38b54abe897eb2a72 | HF/runtime 중복 df 및 장치 분기 → room_per_disk |
| lanes/install-image-h3.sh | 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4 | checkpoint/encoder/runtime 원 PARTS → room_per_disk |
| lanes/install-video.sh | d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a | 원 PARTS 및 두 first-start cache → room_per_disk |
| lanes/install-speech.sh | cc87122b36745055b31595a2e0c8a0994d334783 | 단일 경로의 중복 existing/df → free_gb_at |

REUSE/EXTEND: 기존 helper에 내부 선택 인자 `--setup "HF_CACHE or …_LANE_DIR"`만 추가해 설치 오류의 경로·원인·이동 안내 보존. 기본 first Load 오류 문구 및 기존 인자 형식 동일. 양수 수요에 대해서만 device stat, device별 합산, 최소 가용량·UNKNOWN sticky, byte FLOOR로 검사한다. 같은 device라도 마지막 관측 또는 특정 경로 하나로 덮어쓰지 않음. Speech는 단일 FS/기존 수요 및 오류 안내 유지. 기존 full/prepare/units-only, 다운로드 책임 및 예상 GiB(캐시 apparent-size 차감 포함)·encoder/cache 정책 유지. 신규 manager·엔진·API 없음. Switch/root install 고정 소스와 해당 시험 변경 없음.

## 2. 검증 근거

- RED: 새 `SharedInstallerDiskPreflight` 6 methods를 입력 HEAD 4개 원본 블록에 적용(읽기 전용 git show overlay): 17 subtest FAIL, 0 error. GREEN: 6 신규 + 6 기존 = 12 PASS. 순서 양방향 최소/UNKNOWN, stat 실패, prepare 0 수요, 별도 장치 및 1 byte 부족/정확 경계( Speech 포함). 가짜 df/stat/du 및 임시 경로만 사용.
- 추가 회귀: Image TheInstaller 14, Video TheInstaller 31, H3 TheWeights/TheEncoderRuleIsReadOnce 4, Speech 23, room unit/lane names 9, Image/Video 두 단계 + Turbo adapter 7 = 88 PASS. 기존 준비 fixture가 runner의 실제 4 GiB에 의존해 최초 6 methods 중 8 subtest FAIL(용량 부족). fixture에 -B1/-BG 1000 GiB 가짜 df를 추가했으며 용량 경계는 별도 시험으로 검증, 기존 성공/실패 기대값 유지. 관련 100 methods를 platform-ci에 한 단계 추가, 기존 단계 및 XFAIL 유지.
- 공유 helper/vLLM 15, Flash/27B 준비 30, vLLM 두 단계 4 추가 재검증 = 49 PASS. 변경 관련 총 149 PASS(신규 CI 단계 100 + 기존 49; 전체 CPU suite 아님). 실제 모델, GPU, 서비스, 다운로드, 운영/삭제 미실행. 실기 NOT_RUN, 운영 NOT_CERTIFIED.

## 3. 잔여 및 재개 위치

3-C2 독립 installer 가용량만 SOURCE_VERIFIED; 체크 3 전체 미완료, P2.3 **1/5**. 다음 3-D: 기존 cached/apparent-size, partial/ref/allocated/shared extent 및 PLE size-only 관측의 실제 caller/원문·pin 확인 후 최소 보강. Video Switch 쪽 device별 cache 합산, root install 동결, D-P23-08/10은 승인된 명시 처분 필요; XFAIL 5 유지, Merge BLOCKED. FS namespace/mount 변경, quota, inode, DockerRootDir fallback/소유·상주량은 이 관측만으로 증명 불가. 실제 reservation/release/cleanup credit 금지, P9/운영 게이트 유지.

로컬 문서/Task/경로 1488 PASS, 정책 9/9, layout 8/8, Legacy 단위 44/44·계약 12/12 PASS, develop 기준 변경 문법 51 경로 PASS(기존 SyntaxWarning), staged diff check PASS. 원격 exact head/CI는 제출 후 확인하며 다음 세션에서 근거 연결.

2026-12-22 exact head a22baf59bdfa45b5bfe3af4bfe0768af59b0078d / [CI 50800897323](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50800897323) SUCCESS 34/34, 선택 2 SKIPPED. 다음 [3-D1](CHECK-3-D1-HF-CACHE-CREDIT.md).

2026-12-26 최신 [D-P23-08/10 처분](PIN-DISPOSITION-D-P23-08-10.md): 두 결함 과거 원복·FAIL 이력 보존. 실제 기존 수정본 복구 및 pin 출처 검증, 5 XFAIL 로컬 정상 PASS; exact CI 대기. root install/Video Switch 잔여 및 P2.2/P3 authority 보류와 실제 PS/RL NOT_RUN 불변.

2026-12-26 [최신 source receipt](PIN-DISPOSITION-D-P23-08-10.md) CI 51928825336 SUCCESS, D-P23-08/10 5 XFAIL 정상 해소, 체크 2 SOURCE_VERIFIED(2/5). 다음 [3-E](CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video RED 및 별도 pin 처분, 체크 4 authority/5 미완료. 이전 5 XFAIL/동결 충돌은 역사, P2.2 D1~D5 HOLD/실제 P9 NOT_RUN 불변.
