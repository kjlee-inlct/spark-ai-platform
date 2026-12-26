# P2.3 체크 3-B — 기존 디스크 가용량 및 장치별 수요 보강

2026-12-21 KST / SOURCE_ONLY. PR #16 Draft 입력 head `1c15c95c3412b378a2157475495114d06879c2a9`, tree `b74e8833ec7233384557d0d6d0277af662c28d27`. [입력 CI 50721226379](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50721226379) SUCCESS (32/32 단계, 선택 2 SKIPPED), develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, 9 ahead/0 behind. 독립 fetch 및 baseline ancestor 확인. [3-A](CHECK-3-A-REGISTRY-DEVICE-INODE.md) 33 PASS. [2-D](CHECK-2-D-PLE-CAPABILITY-AND-PIN.md) D-P23-08 pin 동결 충돌 BLOCKED, 141 PASS/2 XFAIL 및 실패 CI 이력 보존. 체크 2/3 완료 아님, 1/5 및 Merge 금지.

## 1. 원본과 실제 소비자 검토

- [체크 1](CHECK-1-INPUT-REVIEW.md) 고정 R01/R02/R03 실제 소스 비교 재사용. Alzeo `lanes/lanes.sh` 입력 blob `d75c47ba8ab76d76bab06bbda481a70a25d92814` L963–1049, 기존 `existing/free_gb_at/room_per_disk` 우선 EXTEND. R02 hostinfo/vitals/registry 및 R03 recipe_tool/gpu_admission은 검토 범위 내 해당 FS 단위/회계 직접 대체 없음. 새 계층·외부 코드·ADAPT 없음.
- 기존 `df -BG`는 가용량을 올림(1 GiB 미만도 1G); 문자 제거는 음수, 여러 행, 오류 시 부분 stdout까지 숫자로 오판 가능. 동일 장치 demand 합계에서 마지막 관측이 앞선 더 적은 값/UNKNOWN을 덮음. 유효하지 않은 숫자 수요는 기존 정수 비교 실패 후 continue로 누락. D-P23-04/PS-05/06/SA04-F07/F08 관련 최소 보강.
- 실제 호출: `lanes/prepare-lane.sh::room_or_die`, Flash/27B 첫 Load의 `room_per_disk`, `lanes/vllm-lane.sh::vlane_room` 및 embeddings/clipstral/ocr/transcribe/flash-unsloth/cyber-frost/qwen4-fp8 공유 helper. 이전 caller 이름/전체 GiB stdout/empty UNKNOWN, 양수 수요 거부 및 정상 cached 0 수요 유지. Pin 동결 installer 및 다른 보호 자산 수정 없음.

## 2. 최소 소스 패치 및 범위

- `free_gb_at`: GNU `LC_ALL=C df -B1 --output=avail --` 성공한 엄격한 단일 바이트 관측만 수용, signed 64-bit 상한 검증, 2^30으로 FLOOR, 알려진 0은 `0`, 실패/음수/형식·범위 오류는 empty. 요구량과 단위 유지. `room_per_disk`: 유효 decimal 수요(0은 조회 없이 skip), signed 바이트 표현 가능 범위의 합계 검사, device stat 성공/숫자 확인, 같은 장치 최소 가용량 및 UNKNOWN sticky. 기존 장치별 합계·실패 안내/기존 경로 유지. 소스 blob `72de9883d2b9d7c897070bc7db1bc3ffee6f3bb0`.
- 이 값은 legacy whole-GiB preflight 관측으로서 exact quota/inode/allocated/ownership/reservation 증명 아님. 시간차와 mount 변경/namespace/Docker root fallback/장치별 quota·같은 장치 별도 mount는 원래 경계. `vlane_room`의 직접 두 경로 합산에서 두 번째 free 무시/unknown device 비교, `switch-model.sh::dl_free_gb`, root install.sh 및 image/video의 독립 df -BG, cached apparent-size/PLE room size-only, D-P23-05 partial/refs/shared extent는 **잔여**, 후속 3-C에서 원본·Pin 경계 재검토. 정확한 admission 및 cleanup credit 금지 유지.

## 3. 격리 검증

- RED: 기존 함수에 신규 5 methods 실행 → 17 subtest failures. GREEN: 동일 5 + sum overflow 1, 기존 vLLM 5, 합 11/11 PASS. test blob `182c2699eb2ad07dfa251262f0d8919060838fd6`. 0/미만/정확 경계/상한, 음수·문자·여러 행·df 오류·unknown, 같은 device 순서/최소/unknown sticky, 다른 device, zero demand, stat 실패/출력, 수요 합계 초과. 신규 영구 fixture 없음. 기존 df stub은 -B1에 바이트 / -BG에 기존 GiB를 반환하도록 변경; 제품 parser를 가짜 출력에 맞춰 완화하지 않음.
- Flash/27B `test_lane_on_demand.py TheFlashPreparation TheTwentySevenBPreparation` 30 PASS; `test_prepare_load_wait.py` 11 PASS. Vector `test_embed_lane.py`, `test_clipstral_lane.py` ItsFirstLoad 각각 최초 2 PASS/3 FAIL (실행 플랫폼 x86_64 vs ARM64 검사), 기존 ProofRunTests와 동일한 임시 uname ARM64 stub, 128 memory-class 명시 후 각각 5/5 PASS. 실제 GB10을 가정하지 않음. 위 62건을 기존 platform-ci 한 단계에 추가하고 기존 게이트 모두 보존.
- 추가 좁은 회귀: Inkling/LFM3/LFM2.5/Qwen4 TheSwitch 합 9 PASS, Image Turbo TheRoomCheck 2 PASS, switch_fetch_only 15 PASS, switch_model_cache 4 PASS, update_no_boot_lane NoLaneAtBoot 10 PASS(66.2s). 총 102 PASS (62 필수 + 40 추가). 전체 CPU/P9/coverage/fuzz/실제 GPU/외부 다운로드/운영 NOT_RUN/NOT_CERTIFIED. P2.3 최종 수용 아님.

로컬 최종 문서/Task/경로 1486 PASS, policy 9/9, layout 8/8, exact develop 기준 변경 문법 검사 32 경로 PASS, staged diff check PASS.

3-B 원격 head dae60fa1e74f120db4250b33104b0d547243ed3c / [CI 50730692465](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50730692465) SUCCESS 33/33, 선택 2 SKIPPED. 다음 [3-C1](CHECK-3-C1-DISK-CALLERS.md).
