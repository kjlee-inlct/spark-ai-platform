# P2.3 체크 3-D2A — HF metadata 불완전·부재 fallback 크레딧

2026-12-22 KST / SOURCE_ONLY. 입력 PR #16 Draft head `880e1669f65b77f663ec977d737d9f518a7782b0`, tree `e7080a5eb0d3727d8ab3f9d3c2508f918534f161`, [CI 50905415231](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50905415231) SUCCESS(policy 157136247971 35/35, 선택 2 SKIPPED), develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, 14 ahead/0 behind. D-P23-08/10 5 XFAIL·동결 충돌 및 Merge BLOCKED 유지.

## 1. 원본 대조 및 결정(작성 전)

- R01 Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5`, `lanes/ckpt-fetch.py` baseline `afb117c839171bc4c57dd5426521ee2191b73fbf`, current `10b1fe8168189632dd1ca4838a5287d0ff9ebffa` L153–205 (3-C1/3-D1 누적), `lanes/hf-progress.py` baseline `daae721fc4f880bb3fea953aa27ebe81686a4369`, current `4958c6680e9ac2acfd0f1264719484c671ddae9a`(3-D1). 실제 소비자 공통 Fetch; [3-D1](CHECK-3-D1-HF-CACHE-CREDIT.md) 진행률/용량 관측 경계와 기존 시험 재사용. 기존 registry/PLE의 shared store 형식과 dev+ino 관측 [3-A](CHECK-3-A-REGISTRY-DEVICE-INODE.md), [2-B](CHECK-2-B-PLE-SNAPSHOT-SCOPE.md) 대조. 현재 fallback은 `os.scandir`로 모든 regular-followed 파일의 st_size 합산, 같은 ID final/partial·중복 partial·하드링크·외부 alias·sidecar 중복, 불완전 metadata의 알려진 부족량까지 유실. D-P23-04/05 PS-06/07 하위 결함. 두 소스/시험 직접 동결 대상 아님.
- R02/R03 [체크 1 고정 원문 비교](CHECK-1-INPUT-REVIEW.md#3-실제-참고-코드-대조-복사-없음) 및 [3-D1](CHECK-3-D1-HF-CACHE-CREDIT.md) 기존 비교 일치 재사용. R02 recipe registry/hostinfo 및 R03 recipe tool/GPU admission에는 이 로컬 HF blob fallback 직접 대체가 확인되지 않음. EXTEND 기존 helper/Fetch, 외부 코드 이식·권리 변경·신규 관리자 없음.
- 먼저 3-D2A Fetch에서 existing repo apparent estimate의 잘못된 중복과 비정상 파일 크레딧을 제거: 기존 ID/partial name, final 우선, 가장 최근 partial 1개(동일 mtime은 작은 값), regular 및 canonical/shared scope, device/inode 한 번. Hub metadata 일부 유효하면 그 subset의 최소 부족량을 fallback 추정의 하한으로 유지. 전체 metadata 없음 + 자유 공간 관측 없음의 legacy 무검사, 전체 offline snapshot, 정상 partial 재개·오류 안내 및 단위(GB vs GiB) 보존. helper 없음/읽기 오류는 크레딧을 증명하지 못하므로 0 credit. 물리 할당/정확 revision·partial resume·release 증명은 아님.
- 실제 Shell 선행 추정은 `lanes/lanes.sh` ckpt_room_gb/video_first_start_caches, `vllm-lane.sh` vlane_room, Image/H3/Video installer 및 frozen Switch/root에 별도 `du --apparent-size` 존재. 서로 다른 목적·수요 rounding 및 기존 fake fixture(비해시 파일/du stub) 확인, 이 커밋에 임의 교체하지 않고 다음 3-D2B에 실제 호출자별 최소 적용 및 기존 시험 유지. PLE size-only/refs/실제 quota·inode·shared extent는 잔여.

## 2. 구현 및 검증

- `hf-progress.py`: 3-D1의 정상 partial 관측과 scope 판단을 내부 helper로 재사용. `repo_bytes_here`는 동일 ID final이 있으면 prior partial을 합산하지 않으며 invalid/dangling final도 stale partial로 대체하지 않음. 최신 regular partial 하나(시간 동률이면 작은 관측), canonical/shared 40/64hex regular final만, (st_dev, st_ino) 중복 제외. 유효 외부 relocation/공유 store alias 보존. 기존 byte 진행률과 known-metadata room 경계 유지.
- `ckpt-fetch.py::left_to_fetch/room`: usable subset 부족량과 전체 metadata size completeness 구분. 전체 size 있을 때 기존 5%/최대 1GB margin 유지. 부분 metadata 있을 때 기존 repo 추정의 하한에 known subset estimate 포함; caller free 미지정 시에도 positive subset은 statvfs 관측으로 검사. 전부 metadata 부재+free 관측 미지정인 기존 경로, offline-first whole snapshot, 정상 partial resume, GB/GiB 단위·사용자 오류 안내 유지. helper 관측 실패는 credit 없음. 실제 물리 quota/extent/정확 파일 identity 증명 아님.
- RED: 입력 원본에 신규 Fetch 4 methods(9 subtest FAIL, 0 error): 임의 파일/foreign alias, 중복 partial/final, hardlink/shared alias, 일부 metadata 부족(명시 free/미지정). GREEN: Fetch 46/46(신규 4), progress 37/37(신규 3: 동률/invalid final/부재, 기존 relocation fixture 추가 assertion), one_fetch 7/7, Xet 6/6(기존 fake ResourceWarning). 96/96 CI 관련 + ckpt_whole 8/8(81.202s, 3 reader/layout 교차 확인) = **104 PASS**. 정상 기존 기대값 변경 없음. 실제 download/서비스/실기/삭제 없음, fake Hub/임시 sparse fixture만 사용.

## 3. 잔여 및 정확 재개 위치

D-P23-04/05 부분 SOURCE_VERIFIED, 1/5, 2/3 전체 미완료. **3-D2B**: Shell 실제 `ckpt_room_gb`, `vlane_room`, diffusion installer apparent-size 및 Video transformed cache 추정의 원본·시험·동결 경계 대조, 동일 HF helper 재사용 가능성 및 caller별 단위/호환 검증. Frozen Switch/root 변경 금지. Repository fallback은 metadata 없을 때 target revision 소속/실제 partial 재사용/파일 내용과 allocation을 증명하지 않음; unproven refs/extent, PLE size-only, quota/inodes/mount 및 권한 실측 잔여. Exact admission/reservation/release/cleanup credit 금지. D-P23-08/10 5 XFAIL·Merge BLOCKED; SOURCE_ONLY, GB10/P9 NOT_RUN, 운영 NOT_CERTIFIED.

입력 기존 시험 current fetch blob `24382ba41fdf08e735d4640343d9e903e40e2517`, progress `a18a65c536d6f6be3bf3f10b6b23681bbaec1f93`. 최종 로컬 문서/Task/경로 1490 PASS, 정책 9/9, layout 8/8, Legacy 단위 44/44·계약 12/12 PASS, develop 대비 문법 63 경로 PASS(기존 SyntaxWarning), staged diff check 및 동결 자산 비교 PASS. 원격 exact head/CI는 제출 후 확인.

## 4. 제출 CI 실패 및 후속 정정

exact head `173b91d757b90f99c6d09a95946efdad2f92f552` / [CI 50930455968](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50930455968) FAIL (policy 157221228330, 33 성공/1 FAIL/1 SKIPPED, 선택 2 SKIPPED). 기존 GB/GiB 메시지 정적 assertion이 내부 변수명을 고정한 회귀 FAIL, 실제 출력 단위는 정상. 다음 [3-D2B1](CHECK-3-D2B-SHELL-HF-CREDIT.md)에서 3가지 실제 오류 출력 및 다운로드 미수행 검증으로 강화, 전체 영향받은 세 policy step 로컬 재검증. 이 head를 CI SUCCESS로 승격하지 않는다.
