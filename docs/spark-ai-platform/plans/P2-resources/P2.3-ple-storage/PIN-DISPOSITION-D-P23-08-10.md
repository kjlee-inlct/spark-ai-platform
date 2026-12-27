# D-P23-08/10 — 기존 Caller 결함 한정 Source Pin 처분

2026-12-26 KST / SOURCE_ONLY / PR #16 Draft. 입력 head `2bc0e5538c296320567a527349b5167bd279b055`, develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, [CI 51926395413](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/51926395413) SUCCESS, 35/35. 직전 보고에서 두 결함에 한한 Legacy source pin 갱신·5 XFAIL 정상화를 제안했고 사용자 후속 지시는 “계속”이었다. 이를 명시된 직전 좁은 소스 수정 작업 계속 지시로 해석한다. D1~D5 합성 기반 동결·P3 authority·실기·root install 등 다른 보류의 해제는 아님.

## 작성 전 원본·참고 및 최소 수정 결정

- [2-D 원문/실제 caller·R02/R03 대조](CHECK-2-D-PLE-CAPABILITY-AND-PIN.md), [3-C1 원문/실제 caller·R02/R03 대조](CHECK-3-C1-DISK-CALLERS.md) 및 실제 Git diff를 재검토. 동일 R01 EXTEND의 이전 제출본을 정확히 복구한다. 새로운 외부 ADAPT/코드 복사/관리자 없음. 기존 2차 권리 및 실기 차단 유지.
- D-P23-08: `lanes/install-flash-local.sh` 현재 `be99cb7a26c2a3953b51efa677df41952a338731`; commit `6a843c528cd93aa5dc261ffca4128df680c18014`의 검토된 최소 patch blob `720644174dbe13d8ce1a410b95c97c4c7559baa1`을 복구. 기존 named/mounts/copy 경로, future Load를 위한 missing path, 실제 cached pin propagation 및 invalid named fallback 거부 확인. 합성 fixture만 테스트용 SHA로 치환, production override 금지.
- D-P23-10: `switch-model.sh` 현재 `2bc44c0102b505e117d60dc056b3b7416575848f`; commit `cfb9b25f147e23eef226b1d3710fadb4c71a6a18`의 검토된 `de8614875cf897ff9fa8b84fd5981b9406627025` 복구. 기존 helper `free_gb_at` 호출, sub-GiB floor/negative/failed stdout 거부. 기존 호출자 경로/계약, 선언/target을 변경하지 않는다.
- `legacy_profiles.load_profile_rules`는 catalog 및 7개 ProfileSourcePin의 동일 commit을 요구하고 각 blob을 일치시킨다. 6a843c52 실제 tree의 registry와 7 profile source를 직접 비교: registry blob `2359d5456e19f589bab3fd5ccf46c2060ee0772a`와 installer 외 6개 profile blob은 기존 동일. registry golden의 source_sha와 7개 profile의 공통 source_sha를 6a843c52로 변경, installer 한 row의 blob만 변경하고 golden의 22 lane·29 target·기타 선언 값은 그대로. 이전 fixture는 `2bc0e5538c296320567a527349b5167bd279b055`와 원 P1 history에서 확인 가능. P9 과거 원장 byte exact 보존.
- Switch 독립 source blob oracle만 갱신하되 기준 SHA와 변경 blob을 명시. `tools/platform_ci.py`에서 동결된 profile-pins 파일의 exact hash만 새 실제 fixture blob으로 갱신, 다른 3개 동결 blob·신규 core/resources 경로 차단 및 알고리즘 불변. 별도 provenance 검증은 old/new 실제 Git object 대조 및 선언 불변·비대상 pin 불변을 강제. 선언·권한·원본 보호 완화 금지.
- Merge 차단은 두 결함 외 PS/RL 계약 범위와 관련 시험/CI 평가 후 재판정한다. 체크 2/3 완료는 국소 실제 시험 및 exact CI 후만. 실제 삭제, 배포, GPU, 모델, 운영 및 전체 P9 NOT_RUN.

## 로컬 실행 및 보존 근거

- 현지 Python 3.12 격리 시험: Legacy unit 44/44, contract 12/12, memory 26/26, PLE table 36/36, ATS 20/20, Switch room 16/16 PASS. Flash Local 전체 54 methods 중 53 PASS·1 SKIPPED (pinned real checkpoint config bytes 없는 조건, 다운로드 금지, 기존 ResourceWarning), D-P23-08 2개 및 D-P23-10 3개 former XFAIL 정상 PASS. 기존 실패 assertion/증인을 제거하거나 완화하지 않음. 기존 Switch fetch only 15/15 및 cache 4/4, P1 integration 31/31, 정책 10/10 PASS. local P1 acceptance CLI는 dirty checkout에서 invalid input/checkout/report BLOCKED (통과 아님, clean exact CI에서 재검증). shell syntax PASS.
- 추가 발견: 기존 `tests/test_disk_checks_follow_symlinks.py` 실행 3 methods 중 direct stat literal 검사 1 method에서 install-image/video 2 subtest FAIL (기존 3-C2 shared helper 위임 후 stale selector). 기존 요구/부정검사를 보존하며 source+room_per_disk 호출 및 shared helper의 dereferencing stat 검사로 대상을 맞춤, 실제 격리 다른 device symlink 및 fake df로 분리 2+2 각 3 GiB 허용/동일 장치 4 GiB 거부 확인. 최종 4/4 PASS, 기존 경량 공통 디스크 단계에 추가. 별도 제품 수정 없음.
- 새 fixture `profile-pins.json` Git blob `cbdf63d452cee4e492926f5c530318993cc16634` (원 `77cbd5acf91c0d2e29a7d9ee729af0903730f930`), `lane-inventory.json` `e3b570fe9cdd4e3c4134ec839ebc915d51f8bdc8` (원 `45ceaa28330c4ed354bb9facca369195d2887d4b`). 정책 test_p23_repin_only_exact_historical_caller_and_provenance가 실제 Git 객체/old fixture/new fixture/동결 합성 3 blob을 검증. 입력 소스 2bc0e553, 원 pin provenance 103a56670, new profile 6a843c52, switch cfb9b25f 각각 역사 보존. P9 과거 fixture identity refs는 historical 원장이므로 변경하지 않았고 현 소비자 검증은 신규 receipt와 분리.
- 본 변경의 exact CI 확인 전까지 1/5 체크 2 부분 진행, 3~5 미완료. D-P23-08/10 5 XFAIL 로컬 해소; root install 별도 pin 보류, Switch Video device/cache grouping 및 P2.2/P3 권한 계약 BLOCKED. 실제 GPU/승인된 실기/전체 CPU/P9 NOT_RUN. 운영 NOT_CERTIFIED.

## exact CI 및 수용

소스 head `fcec43f08d143c2eea0cfaf2255c654e27c40fa2`, tree `44ecd23278eecb43eae6b57baaab4f5afd37b809`, [CI 51928825336](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/51928825336) SUCCESS, policy 160552915862 35/35, 선택 2 SKIPPED. 33/33 blob exact, 독립 fetch 및 develop 22 ahead/0 behind, baseline ancestor, PR #16 Draft. Clean exact checkout P1 acceptance 2/2 PASS (report run 891e93b7b9b6482c8582bf19ba597037, assertions 4, spies 12/0 attempts), dirty checkout BLOCKED 역사 유지. 문서/Task 1499, layout 8, policy 10, syntax 81, diff PASS.
D-P23-08/10 좁은 결함 해소 SOURCE_VERIFIED. 체크 2 기존 source patch 범위 수용 **2/5**, actual manifest/device/reader/resident 및 P9 NOT_RUN, BLOCKED/TEST_DEFERRED 유지. 체크 3 [3-E](CHECK-3-E-ROOT-VIDEO-ROOM.md) 추가 RED 실제 source 재현, root/Video pin 처분 별도. 체크 4 P2.2/P3 authority 및 5 최종 이관 미완료. Merge 금지.

2026-12-27 후속 [3-E 한정 처분](CHECK-3-E-ROOT-VIDEO-ROOM.md): 기존 두 caller 처분과 별개인 root/Video exact source 객체 c28e38eb0a298d7a69d1ccee364359d3e4616b4b, fixture 두 provenance 갱신; 역사 및 3 합성 blob/HOLD 보존. 213 PASS 로컬, exact CI 대기. 다음 3-F H3 별도 잔여.

2026-12-27 [3-E exact receipt](CHECK-3-E-ROOT-VIDEO-ROOM.md) CI 51979245304 SUCCESS, root/Video SOURCE_VERIFIED. 체크 3 전체/H3 3-F 및 authority/PS·RL 잔여, 2/5 유지.

2026-12-27 [3-F](CHECK-3-F-H3-SWITCH-CREDIT.md): H3 Switch D-P23-04 unrelated/stale/alias credit 최소 보강, 127/127 PASS 로컬, exact Switch pin 및 원격 CI 대기. 실제 quota/physical/reader/authority/P9 미인증, P2.2 D1~D5 HOLD, 2/5 유지.

2026-12-27 [3-F exact 수용](CHECK-3-F-H3-SWITCH-CREDIT.md) CI 52030412223 SUCCESS, 체크 3 기존 소스 SOURCE_VERIFIED + TEST_DEFERRED(3/5). D-P23-04 해당 caller 소스 보강 완료, D-P23-05 actual reader/quota/physical/TOCTOU 미검증. 체크 4 authority BLOCKED 및 5 variant/최종 수용 미완료, 전체 P9 NOT_RUN.
