# P2.3 체크 3-A — 기존 Registry 장치·Inode 구분

2026-12-21 KST / SOURCE_ONLY. 입력 PR #16 head `d4d94356477ae5c1433c718a8475f6dd8c975673`, tree `510912b3fd1ba96ef4b179f788d35f7e2d27e175`, 독립 fetch 및 17/17 blob exact. develop be3d51d89127201d07f12b0dfba8b05544e43aac, 8 ahead/0 behind, baseline ancestor PASS. [2-D 정정 및 차단](CHECK-2-D-PLE-CAPABILITY-AND-PIN.md#5-동결-충돌-정정-및-재검증-2026-12-21): D-P23-08 caller pin 동결 충돌 BLOCKED, 141 PASS/2 XFAIL, 실제 Merge 차단. 사용자 지시로 차단과 독립인 3-A만 진행. 체크 2/3 완료 체크 없음, 1/5.

## 1. 실제 기존 구현·참고 및 필요한 최소 보강

[체크 1](CHECK-1-INPUT-REVIEW.md) R01/R02/R03 고정 실제 원문 및 권리 비교를 재사용. R02 registry.py recipe clone/index, R03 recipe_tool.py 및 gpu_admission.py는 HF storage actual filesystem/inode/allocated 처리 직접 대응 없음(검토 범위 내). 기존 Alzeo scan_hf_cache/hub_bytes 우선 REUSE/EXTEND, 외부 코드 복사·ADAPT 없음.

- `dashboard/registry.py::scan_hf_cache` 입력 blob `14c9f22c35d28bbb8ec873b2a8e95482d46ad202` L307–365: repo blobs에서 st_ino만 dedup 후 st_size 합산, revision별 경로는 이미 (st_dev, st_ino) 사용. 한 repo 안의 shared backing/relocated blob이 별도 FS에 같은 inode 번호를 갖는 경우 총 apparent bytes가 누락된다. `dashboard/cockpit.py` L9723 기존 Library disk_bytes 표시 소비.
- 같은 원본 registry.py::hub_bytes L561–584는 이미 (st_dev, st_ino) 및 st_blocks×512 사용, 물리 할당 관측 개념(독점 extent/회수 proof 아님). 해당 함수와 기존 deletion 동작을 변경하지 않음. scan_hf_cache의 JSON 키/기존 UI 동작(논리 st_size) 보존하되 repo-level dedup key를 기존 revision 및 hub_bytes와 같은 device+inode로 보강. docstring의 physical 오해를 apparent로 정정. 실제 disk allocation/readiness/reader/ref/cleanup 권한 아님.
- D-P23-05 / PS-07/05 / SA04-F07/F08/F10: **cross-filesystem inode 충돌** 부분 SOURCE_VERIFIED. OSError skip/partial, shared extent/refs, quota/inode availability, existing allocation credit, actual cleanup/ownership 및 D-P23-04 room_per_disk는 별도 미완료. 기존 사용자 데이터·정리·장치 변경 및 새 scanner 불필요. UNKNOWN/partial을 absence/zero/free로 자동 승격 금지.

## 2. RED/GREEN 및 인계

기존 `dashboard/tests/test_registry.py::WhatARevisionTakes`의 fake_repo 및 Path.stat mock만 활용. 다른 device + 같은 inode인 두 blob(2,10 bytes): 입력 RED 10 != 12, 3 test 1 fail. GREEN 4/4 PASS, 실제 임시 디렉터리의 두 hardlink 이름(same device/inode) 1회 집계 검증도 추가. `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest dashboard.tests.test_registry dashboard.tests.test_registry_stale_incomplete -q` 33/33 PASS(0.560s). 신규 fixture 파일/실제 external disk mount 없음. source blob e8bf700e13b4ed9e0fdd9b96428e3d1c2d279a5d, test blob 36d0d0b847dc57a77b8f91c21891379d37cb56cd. 기존 관련 33건을 platform-ci에 한 단계 추가, 이전 요구/실패/XFAIL 유지. 실제 GB10/운영 및 전체 P9 NOT_RUN/NOT_CERTIFIED.

다음: D-P23-04의 legacy room_per_disk/free_gb_at 및 PLE room의 rounding/경로·unknown 범위, D-P23-05 partial/ref/공유 extent 차이의 기존 소비자 대조. 체크 2의 pin 차단은 사용자 명시 처분 대기, 독립 3-A는 부분 보강일 뿐 체크 3 완료 아님.

입력 정정 head d4d94356477ae5c1433c718a8475f6dd8c975673 [CI 50720814651](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50720814651) SUCCESS, policy 156512383135 31/31 단계 성공, 선택 2 SKIPPED. 이 CI SUCCESS는 D-P23-08 XFAIL 2건의 해결/운영 허가가 아니다. 이후 3-A head 별도 CI 필요.

로컬 최종 문서/Task/경로 1485 PASS, layout 8/8, policy 9/9, exact develop SHA 기준 변경 문법 29 경로 PASS, staged diff check PASS. 신규 Registry 33건은 기존 관련 CI에 추가했으며 D-P23-08 및 P2.2 동결 자산은 변경하지 않았다.

3-A 원격 head 1c15c95c3412b378a2157475495114d06879c2a9 / [CI 50721226379](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50721226379) SUCCESS 32/32, 선택 2 SKIPPED. 다음 [3-B](CHECK-3-B-DISK-AVAILABILITY.md).
