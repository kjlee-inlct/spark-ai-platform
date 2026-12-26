# P2.3 체크 2-D — 기존 ATS·교체 pin·용량 관측 경계

**최신 수용:** [D-P23-08/10 한정 처분](PIN-DISPOSITION-D-P23-08-10.md) 및 CI 51928825336 SUCCESS로 체크 2 기존 source patch 범위 수용(2/5). 아래 6a843c52 최초 제출 CI FAIL/원본 복구 및 이전 XFAIL은 역사로 보존. actual capability/device/reader/P9 미인증.

2026-12-21 KST / SOURCE_ONLY. 입력 PR #16 head `0bc1ebf8f56888f6b19302657ca0bc77e2bfe331` / tree `7052f035a25d95081b712914b03210eac2a0e1a5`, [CI 50717227609](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50717227609) SUCCESS, policy 156501055729 31/31, 선택 2 SKIPPED. 실제 PR head/base, 독립 fetch exact, develop be3d51d89127201d07f12b0dfba8b05544e43aac, 6 ahead/0 behind. [2-C](CHECK-2-C-PLE-WRITER-BOUNDARY.md) 62/62 기존 근거 유지.

## 1. 원본/참고 및 실제 caller

[체크 1 원문 비교](CHECK-1-INPUT-REVIEW.md) R01/R02/R03 고정 원문 및 권리 판단 재사용. R02 hostinfo/vitals 및 R03 gpu_admission/recipe_tool/launch-vllm-auto는 legacy exact device/PLE manifest/allocated·resident 검증의 동일 caller가 아니며 새 외부 복사/ADAPT 없음. R03 G7/R09/B02/B03 유지. 새 manager/registry/port/threshold 없이 다음 Alzeo 기존 경로만 EXTEND/기존 P2.1 관측 KEEP.

| 입력 경로 / blob | 기존 역할·실제 caller와 차이 |
|---|---|
| lanes/flash-ats-check.sh `d9f5e43919383884d2c241ee1a70908f204ae828` L19–32 | lanes.sh::flash_cannot_start → install/prepare/switch 및 systemd/qwen38-flash-launch.sh.template L21; launcher docker --gpus all L110. 첫 행 판단은 여러 GPU에서 실행 장치 identity가 아님 (D-P23-07). |
| lanes/install-flash-local.sh `be99cb7a26c2a3953b51efa677df41952a338731` L145–157, 344–398, 478–542 | ckpt-fetch.py::pinned가 fetch 시 검증하지만 flash_local_mtp_if_absent는 캐시 file 존재만 검사, lane_table은 기존 file에 pin 미전달; named 실패를 fallback으로 취급 (D-P23-08). |
| lanes/ple-table.py `13a278e75781497c83e6739de3da06c1d2e9c46b` L286–310, 354–411 | 기존 copy SHA 검사 및 plan/mounts/named, in-place copy no-op; replacement target이 selected table에 없을 때도 성공 및 잘못된 mount 문자열 생성 (D-P23-09). |
| core/resources/gpu_parsers.py `44cd92db92e3b2deaee34cca4f6e6d4ffeb4a510` L24–110; host_parsers.py `cc8646b74e3df90ec9e6e209ed983eab77fec508` L155–171 | 기존 P2.1 exact UUID, ATS/HMM/NONE/UNKNOWN, coverage, PLE expected_manifest 및 논리/할당/상주 개별 typed field; collection.select_current_sources의 독립 required scope/freshness 재사용. Actual platform/backend 및 관측 manifest digest 자체는 아님. |
| dashboard/cockpit.py::flash_local_copies L8757–8779; systemd/qwen38-flash-launch.sh.template L27–64 | 기존 manifest 목록의 존재 및 sparse rewrite 실제 경로, size/정책은 독점 할당·상주율/소유권 증거 아님. 별도 consumer/delete 및 runtime/P5 authority 변경 안 함. |

## 2. 최소 수정 및 실제 결과

- D-P23-07/PS-01·SA04-F03: legacy ATS 응답이 복수 행이면 first-row ATS/HMM/NONE 판정 대신 명시적 ambiguous/engine decides. 단일 ATS rc0, HMM/None rc1, timeout/미지원/미보고 rc0 fallback 유지. 복수 GPU에서 첫 행 unsupported라서 이전에 거부했던 경우에도 ambiguous이면 engine 판단으로 위임하는 의도적 차이. rc0은 capability/자동 admission 아님. vLLM io_uring에 ATS를 강제하지 않음. exact backend/device mapping·driver support·runtime sandbox·freshness 실제 증거 BLOCKED.
- D-P23-08/PS-03/04/08·SA04-F04/F12: lane_table은 명시 recipe SHA를 cached replacement에도 전달, pin/snapshot invalid이면 named 성공 fallback으로 숨기지 않고 unit render 중단. 미다운로드 named는 현행 동작(고정 pin 미래 경로, no fetch) 보존. 기존 copy의 hash 검증 재사용, in-place copy 준비 시에는 명시 replacement content SHA도 확인(동일 크기 wrong bytes 차단). plan/mounts/named는 여전히 경량 render/size-only, 전체 shard hash 또는 actual mount receipt 아님. 실제 4.86 GB hash 비용/측정 NOT_RUN; 동시 변경, active reader 및 root identity 증명은 2-C와 동일 BLOCKED.
- D-P23-09/PS-03: replacement logical target이 기존 index의 selected table blob에 있어야 함. unknown target은 plan/copy/mounts/named에서 stdout mount 없이 오류. 실제 repo/rev/hash 및 mapping은 명시 pin 범위에서만 보강; 전체 model immutable manifest digest/required shard 목록/format/stable read 검증은 P5/P9 조건.
- P2.1 기존 observation 계약에 실제 소비자 부정시험 추가: required GPU UUID mismatch, 복수 row, [N/A], stale 및 PLE expected_manifest 누락은 selection 성공하지 않음. HMM/NONE은 known observation(ATS 필수 SGLang 허용 아님). DEVICE COMPLETE ≠ exact backend capability; expected_manifest는 기대 digest(실제 content 검증 아님). 기존 host parsers/collection 수정 또는 새 admission/manifest manager 없음.

## 3. PLE 전략 및 용량 계약 처분 (PS-02/03/08)

원본 plan은 selected shard source의 st_size 합(논리 크기), missing은 size-only copy 추정. Copy hash와 render 분리 유지. SGLang rewrite의 sparse 47.7 GiB/8 budget 및 FP4-Local 26.8 GiB vs shard 전체 약 32 GB는 [체크 1](CHECK-1-INPUT-REVIEW.md)의 상이한 범위/UPSTREAM_REPORTED. P2.1 fixture 관측에서 logical 8192 / allocated 4096 / resident UNKNOWN 또는 0을 독립 유지; 합성 consumer는 8192/4096/1024 구분. 실제 allocated Linux st_blocks×512와 device·inode, shared extent/FS/inodes/demand는 체크 3 D-P23-04/05, 실제 resident/no double count와 P2.2/예약 제안 조건은 체크 4; 모르면 UNKNOWN/BLOCKED, 삭제 credit 0. 기존 plan/room의 size-only 값은 exact allocation·resident·reclaimable 또는 P3 승인 근거가 아니다. 독립 추정치/스캐너 신설 불필요. [계약](PLE-STORAGE-CONTRACT.md)과 권한/실기 원 조건 유지.

## 4. 검증 결과 및 수용 범위

RED: 2-C 입력에서 multi GPU test 4 subtest fail, cached wrong pin mounts/copy 2 subtest fail, same-length wrong in-place 1 fail. selected target 추가 재현은 plan/copy/mounts/named 모두 rc0(4 subtest fail). GREEN 전 중간 Stage harness가 bash -c에서 BASH_SOURCE 미설정으로 19 failures; 기존 Box의 synthetic MTP hash와 위치만 바꾼 임시 installer script(실제 실행 구조 및 BASH_SOURCE 유지)를 사용, production pin override 없음. 기존 shell block harness도 synthetic pin만 동일하게 적용. 새 추적 fixture 파일 없음.

최종 Python 3.12, 격리 tempdir/mock, `PYTHONDONTWRITEBYTECODE=1`:
- `python3 tests/test_ple_table.py` 35/35 PASS, `python3 tests/test_flash_ats_check.py` 20/20 PASS.
- `python3 tests/test_flash_local_stage.py TheHeadNotFetchedYetWaitsForTheLoad TheStagedUnit CopiesDeletedAreTheLoadsToMakeAgain` 30/30 PASS (13.373s); 기존 late mount ResourceWarning 유지.
- `python3 -m unittest discover -s tests/unit -p 'test_resource*.py'` 49/49 PASS; `python3 -m unittest discover -s tests/contract -p 'test_resource*.py'` 8/8 PASS. 기존 합성 PLE/ATS 필드 및 side effect spies 포함. 총 142/142 PASS; platform-ci 기존 PLE 항목에 위 원본 85건 포함, 기존 resource 57건 항목 유지.
- 실제 GPU/SMI 호출/엔진/운영 FS·전체 P9/실기 NOT_RUN, 운영 NOT_CERTIFIED.

체크 2의 **실제 기존 caller에 대한 계약 대조·원본 필요 보강/격리 검증 범위** SOURCE_VERIFIED. 2-A~D 소스 단계 완료(2/5), 자동 capability, full manifest/current mount/reader/ownership, exact GPU backend 및 실제 resident/기기 검증은 BLOCKED/TEST_DEFERRED, PS-01~04/08 전체 PASS 아님. 남은 PS/RL 원 요구·위험은 체크 3/4 및 체크 5 P9 이관에서 명시. 신규 독립 manager나 자동 승인 경로를 시작하지 않음. 다음 **체크 3 D-P23-04/05**, 기존 room_per_disk/registry에서 FS·inode·quota·partial/ref 회계 대조 후 최소 보강. PR #16 Draft 유지, 변경 head의 CI는 원격 반영 후 확인.

최종 staged source blob: flash-ats-check.sh a0db003ffe032efd707f2474f303e0c668029b9e, install-flash-local.sh 720644174dbe13d8ce1a410b95c97c4c7559baa1, ple-table.py d95254cb406e247e7053c9de8f8ea2aa892fa88f; 기존 시험 test_flash_ats_check.py c7bce947c6161ee269da9f90fbe7fe1633201569, test_flash_local_stage.py 218f91d5f97a86f1312197b500c2d86bdd18bdf0, test_resource_observation_contract.py 34f0111a0f969c5e0c8707a6cfe1bff1f6e544cb. 문서/Task/경로 1484 PASS, layout 8/8, policy 9/9, exact develop SHA 기준 변경 문법 24 경로 PASS, staged diff check PASS, baseline ancestor PASS. 최초 symbolic ref syntax 실행은 전체 1484 경로 검사 fallback PASS(기존 SyntaxWarning 1), exact SHA로 재검사. 기존 TEST_DEFERRED 및 NOT_RUN 상태 불변.

## 5. 동결 충돌 정정 및 재검증 (2026-12-21)

제출 head `6a843c528cd93aa5dc261ffca4128df680c18014`, tree `583a4f45d2a083fb957bcd78cb3fa948e64b3918` 22/22 blob exact, 독립 fetch 및 baseline ancestor PASS. [CI 50720103642](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50720103642) **FAIL** policy 156510109609, Legacy Lane 선언 호환 필수 단계 FAIL, 후속 단계 SKIPPED(미실행). 로컬 재현 Legacy unit 36 PASS/8 FAIL, PROFILE_SOURCE_MISMATCH. 원인: install-flash-local.sh 원본 blob be99cb7a26c2a3953b51efa677df41952a338731 → 720644174dbe13d8ce1a410b95c97c4c7559baa1. P1 profile-pins는 103a56670a436a339d0247bfe6af5f758fbdd4b0 당시 원문 7개, 현재 파일과 hash 대조. P2.2 [동결 정책](../P2.2-memory-policy/SOURCE-FIRST-ARCHITECTURE-HOLD.md#3-실행-가능한-보류-게이트-및-해소-절차) 4개 blob 및 정책 검사 보호가 우선. 해당 pin 갱신/동결 검사 우회/fixture provenance 위조/force push 금지. 보호 pin JSON 77cbd5acf91c0d2e29a7d9ee729af0903730f930 그대로, 설치기 원본 blob be99cb7a26c2a3953b51efa677df41952a338731 byte exact 복구, 기존 stage fixture runner도 원복; 기존 Legacy 관련 시험 및 정책 수정 없음.

- D-P23-07/09 보강 유지, D-P23-08의 in-place content-vs-blob SHA 확인은 explicit pin 없는 기존 caller에도 실행하도록 최소 PLE 수정. 명시 pin은 기존 replacement()에서 logical blob과 대조, 단 **un-pinned legacy caller에서 같은 revision의 다른 유효 SHA Blob까지 막지는 못한다**. D-P23-08의 cached recipe pin propagation 및 invalid named render fallback 방지는 BLOCKED(원본 installer 복구로 앞선 구현의 해당 범위 SUPERSEDED). 실제 cached wrong recipe pin mounts 및 copy 두 시험은 기존 실행 경로에서 재현된 XFAIL 2건, 성공으로 세지 않음. 추후 원본 선언 동등성·exact old/new provenance 및 동결 정책에 대한 사용자 명시 처분 후 해당 caller 보강/2개 XFAIL 제거/CI 검증 필수. 현재 Merge 차단, 독립 체크 3 준비 및 D-P23-04/05는 계속 가능. 별도 명시 승인 없이 동결을 완화하지 않음.
- 최종 product blob: flash-ats-check.sh a0db003ffe032efd707f2474f303e0c668029b9e 그대로, ple-table.py ed39e48975be9e0709c749bfa66bec01db7ba9a2; test_flash_local_stage.py 4c4ba912902d2ff3f15fe7d983c76004b82016aa. 관련 시험 35 PLE +20 ATS +29 Stage PASS +2 XFAIL +49 Resource unit +8 Resource contract = **141 PASS, 2 XFAIL** (Stage 31건 실행, 14.417s). 기존 Legacy 44/44 unit, 12/12 contract, memory 26/26 PASS. 223 PASS + 2 XFAIL 총 225 실행, 실제 GB10/운영/전체 P9 NOT_RUN, NOT_CERTIFIED. 필수 CI latest는 정정 commit 후 재검증. 체크 2 완료 체크를 되돌려 현재 1/5, 2-D 부분/실제 차단 등록. 체크 3은 독립적으로 검토/구현 가능하나 체크 2/Task 완료 또는 Merge와 구분.

정정 staged 검증: 문서/Task/경로 1484 PASS, exact develop 기준 syntax 30 경로 PASS, policy 9/9, layout 8/8, staged diff check PASS. 원본 installer와 보호 fixture blob exact. 2-D 최초 실패 head의 이력과 실제 실패는 보존한다.

정정 head d4d94356477ae5c1433c718a8475f6dd8c975673 / tree 510912b3fd1ba96ef4b179f788d35f7e2d27e175, [CI 50720814651](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50720814651) SUCCESS(policy 156512383135 31/31, 선택 2 SKIPPED), 17/17 blob 및 독립 fetch exact. D-P23-08 XFAIL 2건 명시/BLOCKED 및 Merge 금지 불변. 독립 [3-A](CHECK-3-A-REGISTRY-DEVICE-INODE.md) 진행.

2026-12-26 최신 [D-P23-08/10 처분](PIN-DISPOSITION-D-P23-08-10.md): 두 결함 과거 원복·FAIL 이력 보존. 실제 기존 수정본 복구 및 pin 출처 검증, 5 XFAIL 로컬 정상 PASS; exact CI 대기. root install/Video Switch 잔여 및 P2.2/P3 authority 보류와 실제 PS/RL NOT_RUN 불변.

2026-12-26 [최신 source receipt](PIN-DISPOSITION-D-P23-08-10.md) CI 51928825336 SUCCESS, D-P23-08/10 5 XFAIL 정상 해소, 체크 2 SOURCE_VERIFIED(2/5). 다음 [3-E](CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video RED 및 별도 pin 처분, 체크 4 authority/5 미완료. 이전 5 XFAIL/동결 충돌은 역사, P2.2 D1~D5 HOLD/실제 P9 NOT_RUN 불변.
