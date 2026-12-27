# 체크 3-F — H3 Image Switch의 공통 HF 크레딧 소비

2026-12-27 KST / SOURCE_ONLY / PR #16 Draft. 입력 `565562e3f4fc2ded01d053179b36895aa84e0fa5`, tree `47c0d7f44fca5d462cfe3c07c98bfbd2cd586094`, develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, [CI 51979744978](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/51979744978) SUCCESS 35/35, 선택 2 SKIPPED. 직전 H3 해당 결함과 exact Legacy pin에 한정한 질문에 사용자 “계속”을 좁은 SOURCE_ONLY 범위의 착수로 해석. 기존 P2.2 D1~D5 HOLD, baseline, 권리 및 운영 승인 제한 불변.

## 작성 전 원본/참고 비교 및 최소 변경 판단

- R01 baseline `d4d82c196e378133670f1c8825537845974c0ce5`, `switch-model.sh` blob `2bc44c0102b505e117d60dc056b3b7416575848f`; 현재 `f78c767304644fabab1f904c009139cdcf626c7d` L1475~1535 실제 pending unit → H3 model/revision/HF_HOME → H3_HAVE_B(구 du apparent) → H3_NEED 64 GiB, floor 10, whole 1 → encoder 63 GiB unless existing whole → dl_free_gb → 두 실제 fetch로 이어진다. [3-E RED 및 근거](CHECK-3-E-ROOT-VIDEO-ROOM.md#다음-3-f--d-p23-04-잔여-h3-image-switch-신규-발견-red)를 재사용.
- 실제 `lanes/install-image-h3.sh` 현재 blob `65dd9d819f737dde6aeb9718e2c5a1cf63fe3a7a` L285~296은 이미 hf_repo_bytes를 사용한다. `lanes/lanes.sh` blob `419b14aa4a039cf9966b7c3f5d6a894e39ea7cb5` L948 및 1048, `lanes/hf-progress.py` blob `b56470175b4d14ab92b739d1e2e6f24eaf27b9e6` repo_bytes_here와 scope/partial/identity 처리를 실제 원문 확인. 공통은 valid 40/64hex final / newest regular partial, invalid final의 stale partial 배제, canonical/shared store, device+inode 한 번, 실패 0. legacy logical estimate이지 exact revision membership/physical/resumability 증명은 아님.
- 이전 실제 고정 원문의 비교 [체크 1 R02/R03](CHECK-1-INPUT-REVIEW.md#3-실제-참고-코드-대조-복사-없음), [3-D2A fallback](CHECK-3-D2A-HF-FALLBACK-CREDIT.md), [3-D2B2 H3 installer](CHECK-3-D2B2-MULTIMODAL-CREDIT.md)를 재사용. R02 `6062680394b43e487a175c55c877350929fad2b6` registry/hostinfo, R03 `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd` recipe_tool/gpu_admission 비교에서 직접 대체 경로 확인되지 않음. 새 외부 소스/코드/권리 채택 없음. REUSE 기존 hf_repo_bytes를 H3 caller에 한 줄 EXTEND.
- 보존: pending/installed unit, selected HF_HOME·revision·whole checkpoint 1, partial floor 10, encoder pinned 63/whole skip 규칙, df 바이트 floor/UNKNOWN, fetch-only 및 actual fetch/실행/권한/라이선스 경로. H3 모델 사용/다운로드 없음. 새 source blob만 별도 exact oracle 갱신; Root·7 profile fixture/registry 공통 source SHA와 보호 4개 pin은 변경하지 않는다(Switch는 7개 profile에 없음). 실제 새 source commit 및 부모/변경 path를 독립 대조 후 historical oracle과 신규 oracle을 모두 검증한다.
- 시험: 기존 `tests/test_switch_room.py` H3 실제 block에서 unrelated sparse, stale partial/final, duplicate inode, valid partial/whole/encoder costs, df failure/floor 및 no-fetch boundary. 기존 테스트 의미 및 CI selector 유지. PASS는 SOURCE_ONLY 격리 검증에 한정.

## 구현 및 실제 검증

- 원본 actual block RED: `PYTHONPATH=tests python3 -m unittest test_switch_room.TheH3ImageSwitchChecksForRoomToo`에 해당하는 H3 6 methods 실행에서 unrelated sparse 및 stale partial/final 2 subcase 합계 3 실패(NEED=10/ROOM-OK, 정상 NEED=64 또는 60/거부). 상세 클래스 이름과 전체 GREEN 명령은 아래. 실제 서비스/다운로드 없이 tempdir/fake df. 기존 whole 및 valid alias/partial 대조군 유지.
- 기존 `H3_HAVE_B` 1줄만 `hf_repo_bytes "$H3_MODEL_DIR/blobs"`로 교체. 공유 helper와 나머지 제품 경로 불변. valid partial, hardlink alias, stale partial/final, selected HF_HOME, whole checkpoint, encoder 63 GiB 및 df unknown/floor, fetch 미도달을 시험.
- source-only Git 객체 `33a3d5cb3a8fba81cad7d49d21b53616a5a3359e`, tree `5ec8707d28962083433514667bdae8836163ea05`, 부모 입력 `565562e3f4fc2ded01d053179b36895aa84e0fa5`, 독립 Git fetch와 diff-tree에서 Switch 한 경로만 확인. 이전 blob f78c767304644fabab1f904c009139cdcf626c7d → `5da3bb1bb55d400d83d7b14c7b95976b140c2bea`. source 객체만 별도 head 공개하지 않고 시험·문서/정확 pin을 포함한 descendant fast-forward 예정.
- `tests/test_platform_ci.py::test_p23_repin_only_exact_historical_caller_and_provenance`와 `tests/unit/test_legacy_catalog.py` 신규 pin 및 historical 3-E oracle 모두 검증. profile-pins 52970ab4ab79d2528cfc7a2b60286ee21c5242f7, inventory fd599e24d393ad44620bd1296aa1d698fbea480a, 3 합성 blob, 보호 검증 알고리즘/registry source/기존 P9 fixture 불변(원 Git 객체 bytes 동등).
- `PYTHONPATH=tests python3 -m unittest test_switch_room test_hf_progress test_image_h3_lane test_lane_on_demand.TheImageAndVideoLanesInTwoHalves test_room_unit_and_lane_names test_disk_checks_follow_symlinks test_docs_facts` 127/127 PASS (13.229s).
- `PYTHONPATH=tests python3 -m unittest test_switch_fetch_only test_switch_model_cache test_image_turbo_switch test_switch_unchanged_unit test_switch_running_check` 56/56 PASS (8.259s). Legacy unit 44/44, contract 12/12, memory 26/26, P1 integration 31/31 (stdlib discover), policy 10/10, layout 8/8 PASS; bash syntax/diff check PASS.
- 정적 추가 확인: install.sh, switch-model.sh, lanes/*.sh의 기존 disk preflight에 직접 du --apparent-size 또는 df -BG avail을 이용한 계산 잔여 없음. 출력용 du -sh 및 원 주석은 유지. 공통 free_gb_at의 df -B1, HF logical estimate 및 Registry shared store/partial/identity/refs 경계 재사용. 전체 시스템/실기 coverage 주장 아님.

## 체크 3 수용 후보 및 남은 명세

| 원 ID | 기존 소스 범위의 최소 검증 | 미검증 또는 후속 소유 |
|---|---|---|
| PS-05 / D-P23-04 | 3-B/C/E/F 기존 가용량 FLOOR/UNKNOWN/device minimum, H3 공통 크레딧 | 실제 mount/namespace, inode/quota 및 동시 관측 정합성 TEST_DEFERRED |
| PS-06 / D-P23-04 | 3-D1/D2/E/F 기존 image/HF partial cache credit, 기존 peak/floor, 3-D3C PLE size boundary | actual image compressed/unpacked, staging/rewrite/rollback peak 및 allocation TEST_DEFERRED, 실행 P3/P5/P8 |
| PS-07 / D-P23-05 | 3-A/D3A/B1/B2 기존 Registry dev+ino, partial/refs/unknown/read-only plan 경계 | exact content/revision/reader/writer lock·TOCTOU·physical reclaim, owner 정산 BLOCKED/TEST_DEFERRED |

SOURCE_ONLY 기존 caller의 좁은 경계 수용 후보. 실제 filesystem·운영 전체 시험 또는 PS/RL 합격이 아님. exact CI 및 코드 검토 전까지 체크 3 미체크(2/5). 체크 4는 P2.2 HOLD/P3 단일 authority 미확정으로 BLOCKED, 독립 신규 관리자·권한 발급 없음. 체크 5 variant manifest 준비는 독립 수행 가능하지만 최종 수용/merge는 미완료. 전체 P9 NOT_RUN, 운영 NOT_CERTIFIED, P2.4 TODO.

문서 검사 최초 미추적 신규 상세 파일 때문에 link 누락 FAIL(17곳), staging 후 재실행 1501/1501 추적 경로 PASS. syntax 98개 PASS(기존 SyntaxWarning 1); staged diff check PASS.

## exact 원격 수용 (2026-12-27)

- [x] 최종 소스/시험/문서 제출 head `4399f92e74d116f22c03b21c3927bc33530d13d7`, tree `d93a23c50f5e93445feedd575b6510417643d766`, 원격 blob 22/22(소스 1+descendant 21) 및 독립 fetch/index 동일. 비강제 ref update, 원격 branch 및 PR head 일치, develop 28 ahead/0 behind, Alzeo baseline ancestor PASS, working tree clean. [PR #16](https://github.com/kjlee-inlct/spark-ai-platform/pull/16) Draft/mergeable true(수용 의미 아님).
- [x] [CI 52030412223](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52030412223) SUCCESS, policy 160875248205 35/35 success, 선택 history-evidence 및 p03-runner-probe 2 SKIPPED. 기존 필수 source hold/Legacy/P1 및 disk/HF/H3 검사 통과. Clean local P1 acceptance 2/2 PASS, run 4671d83e58a242fea4342cfb4b721c77, assertions 4, 12 spies/0 attempts, Python 3.12.16, exact head/tree/base 동일.
- [x] 기존 source-first 체크 3 수용: 최소 대표 회귀 및 actual caller 검토에 한해 SOURCE_VERIFIED + TEST_DEFERRED, 3/5. 3-F에서 D-P23-04 해당 legacy caller source defect 보완을 마무리; 위 PS-05~07 잔여 및 D-P23-05 actual reader/quota/physical/TOCTOU 보류. 기존 P2.2 D1~D5 HOLD, actual PLE/GPU/모델/서비스/삭제/운영 NOT_RUN/NOT_CERTIFIED. 4 authority BLOCKED, 5 variant manifest 독립 준비 가능하나 최종 이관 및 Merge 금지, P2.4 TODO. 전체 P9 NOT_RUN. receipt head CI 별도 확인.
