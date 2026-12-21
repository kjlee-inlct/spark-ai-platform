# P2.3 체크 3-C1 — 기존 vLLM·Switch·Checkpoint 가용량 소비자

2026-12-21 KST / SOURCE_ONLY. PR #16 Draft 입력 head `dae60fa1e74f120db4250b33104b0d547243ed3c` / tree `1c11200f829ab8f4f21c5471bb516265da2b7d90`; [CI 50730692465](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50730692465) SUCCESS, policy 156543647795 33/33, 선택 2 SKIPPED. develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, 10 ahead/0 behind, 독립 fetch/PR head 일치, 충돌 없음. [3-B](CHECK-3-B-DISK-AVAILABILITY.md) 102 PASS. [2-D 정정](CHECK-2-D-PLE-CAPABILITY-AND-PIN.md) D-P23-08 caller pin 동결 충돌 BLOCKED, 141 PASS/2 XFAIL 및 기존 실패 CI 이력 유지. 체크 3-C는 독립 호출자와 cache/refs가 남아 분할, 전체 체크 2/3 미완료(1/5), Merge 금지.

## 1. 실제 원본·비교 및 최소 변경 결정

- [체크 1](CHECK-1-INPUT-REVIEW.md) 고정 R01/R02/R03 원문 비교와 [3-B](CHECK-3-B-DISK-AVAILABILITY.md) 호출자 대조 재사용. R01 Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5` 및 현재 입력의 아래 3개 blob byte-exact 일치. R02 hostinfo/vitals/registry 및 R03 recipe_tool/gpu_admission 검토 범위 내 해당 GiB/FS/demand 소비자 직접 대응 없음. REUSE/EXTEND 기존 helper·caller·오류 메시지, 외부 이식/신규 계층 없음.
- `lanes/vllm-lane.sh::vlane_room` blob `52c3ba9a792b9bd2194064e2a727e225669dfe6a`, L296–332, Kolibri/Nemotron/Super/Flash-Local/LFM/Inkling/Qwen4 등 기존 installer 공통 경로. 이전에는 동일 장치 판정에서 Docker free 무시, stat 실패/비숫자 identity 비교, 0 수요에도 불필요 관측. 두 양수 수요의 device 성공·숫자 확인, 같은 장치 최소/UNKNOWN sticky, 별도 장치 개별 검사, 0 수요 disk 조회 생략. 기존 GiB 수요·이미지 cached/prepare/units-only 및 기존 사용자 오류 안내 3종 유지. 기존 helper `free_gb_at` 사용. 종전 두 경로 합계 메시지를 유지하기 위해 신규 generic formatter/추상화 대신 이 경로만 최소 수정. 소스 blob `74bfa5ae4bc4b8e71b8d037a5f07afdf1c78af51`.
- `switch-model.sh::dl_free_gb` blob `2bc44c0102b505e117d60dc056b3b7416575848f` L169, 기존 default HF_CACHE 및 호출 인자 유지하면서 공유 `free_gb_at`로 위임. 9개 ckpt-fetch --free-gb 호출 및 직접 Flash/27B/Video/H3 용량 체크가 동일 FLOOR/UNKNOWN 관측 사용. 소스 blob `de8614875cf897ff9fa8b84fd5981b9406627025`. Video 독립 device 및 cache grouping은 다음 3-C2에서 별도.
- `lanes/ckpt-fetch.py::room/gb/main` blob `afb117c839171bc4c57dd5426521ee2191b73fbf`, L175–205/249–274. 이전에는 명시 0 GiB와 empty/omitted 모두 int(0), 메타데이터 미수신 시 용량 검사 생략, 수신 시 statvfs로 바뀜. explicit 0 또는 1 GiB 미만의 conservative floor는 0으로 유지하여 양수 수요 거부; whole offline hit는 disk gate 전에 기존대로 성공. empty/omitted는 None, 기존 정책(메타데이터 있을 때 statvfs, 없을 때 skip) 보존. 이는 UNKNOWN 자동 admission/정확 물리 용량 인정 아님. 소스 blob `612434dbe9b83b7f121118b9ea059ece68e8c7e0`. 명시 free-gb 인자의 새 해석은 0에 한정; 호출 경로, --need-gb 및 pin/refs 정책 보존.

## 2. 검증

- RED: 신규 vLLM 4 methods 포함 15건 중 6 subtest 실패, Switch 신규 1 method 3 subtest 실패, ckpt 명시 0 신규 1 method 실패(총 10 실패). GREEN: vLLM 15, Switch 14, ckpt-fetch 38(메타데이터 있는 0 및 UNKNOWN fallback 추가 포함), 3개 vLLM lane prepare/units-only 4 = 71 PASS. 3-B 관련 Flash/27B 30, load wait 11, embed/clipstral 5+5 = 51 PASS 재검증. 기존 플랫폼 CI 같은 단계 122건(15+14+38+4+51), 기존 게이트 유지.
- 추가 격리 좁은 회귀: switch_fetch_only 15, switch_model_cache 4, image turbo TheRoomCheck 2, room unit/lane names 8 = 29 PASS. 총 151 PASS (CI 관련 122 + 추가 29). test blobs: vLLM `e1c20ec84cdff126f73b72cd7ded2dd891642e6f`, switch `09e264cac31cca88029a3d8e07a4b83fbaaef5b1`, ckpt `c1f9e9ba0b44771280afa4f84cd483da699f6d7a`. 기존 fake df/stat/HF만 활용, 실제 GPU/다운로드/서비스/삭제 없음. 전체 CPU/P9/실기 NOT_RUN/NOT_CERTIFIED.

## 3. 잔여 및 다음 체크포인트

D-P23-04/05 일부만 SOURCE_VERIFIED. 3-C2 기존 diffusion/image-h3/video/speech 독립 df 및 video switch 장치별 cache 합산, root install.sh 동결 pin의 별도 처분 필요. 이후 apparent-size/partial/ref/shared extent 및 PLE size-only, 캐시 credit (기존 ckpt-fetch의 metadata 없는 fallback), quota/inode/namespace, DockerRootDir fallback 및 시간 변화는 정확 admission 근거가 될 수 없음. UNKNOWN에 대해 자동 reservation/release/cleanup credit 금지. D-P23-08 XFAIL 2와 동결 자산 유지, 체크 2 및 3 미완료, 다음 3-C2. 실기 및 외부 참조 시험은 미실행.

로컬 최종 문서/Task/경로 1487 PASS, policy 9/9, layout 8/8, develop 기준 변경 문법 46 경로 PASS(기존 test_update_no_boot_lane.py SyntaxWarning 유지), staged diff check PASS.
