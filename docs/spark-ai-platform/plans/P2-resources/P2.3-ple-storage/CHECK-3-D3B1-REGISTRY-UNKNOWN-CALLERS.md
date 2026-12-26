# 체크 3-D3B1 — Registry 불완전 관측의 기존 소비자 전달

2026-12-26 KST / SOURCE_ONLY. 입력 PR #16 Draft head `c50a26268b054913e643c86b6b05a01dba8b7418`, tree `f0db3badb30524caa40e6dcf536a171dc753c36f`, develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, 18 ahead/0 behind. [입력 CI 50946783483](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50946783483) SUCCESS, policy 157276103750 35/35 및 선택 2 SKIPPED (PR 기록 및 exact run 재확인). 기존 D-P23-08/10 동결, 5 XFAIL 및 Merge BLOCKED 유지.

## 작성 전 원본·참고 및 선택

- [3-A](CHECK-3-A-REGISTRY-DEVICE-INODE.md), [3-D3A](CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) 연속: R01 Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5`, 현재 registry.py blob `7904d0e227085f6d115cb874306633aa509748b2` L308–390, cockpit.py `04c76d476ebc0584598a1c479736f2af5698c6d5` L9581–9730, recipes.py `8b76892e26c1f36a56c33ddb992df54b184cc5cb` L479–515. 기존 registry scan의 root glob/snapshot walk/stat 오류 누락, cockpit scan 예외 pass, recipes managed missing/legacy fallback, Library stray/repo delete의 기존 partial 차단 경로 확인. 이 구조 REUSE/EXTEND, 새 Registry/별도 관리자/API 경로 없음.
- [체크 1](CHECK-1-INPUT-REVIEW.md#3-실제-참고-코드-대조-복사-없음) 고정 R02 registry.py/hostinfo, R03 recipe_tool.py/gpu_admission.py 원문 대조 재사용: HF snapshot 오류·기존 Cockpit partial gate와 직접 대응 없음. 외부 복사/ADAPT 없음.
- 기존 scan의 root/dir 열람 실패 및 repo의 blob/snapshot 관측 누락을 구분. 기존 정상 부재/완성 및 legacy registry 입력 호환. Library의 기존 partial gate(삭제 요청 전 재관측) 및 recipe presence의 None, target state unknown 활용. 불완전 cache 루트는 전역, 관측된 repo 오류는 repo 단위 존재 판정에 보수적 unknown; 기존 삭제 gate는 global partial이면 거부. 오직 소스와 임시 fixture 시험. 실제 refs/main, shared .refs 및 삭제 직전 계획 자체 fail-closed, TOCTOU/권한·reader ownership, hub_bytes partial은 별도 3-D3B2 이후 범위.

## 실제 구현·검증

- root `iterdir`로 목록 오류 전파(기존 glob의 무음 누락 방지), snapshot별 walk onerror/stat/비정규/링크 디렉터리 및 index read OSError를 관측 실패로 구분. repo `snapshot_scan_complete`, revision `scan_complete` 추가, 기존 boolean complete 및 apparent bytes 유지(부분합은 observed만). 끊어진 snapshot entry도 보수적으로 unknown; 실제 shard 부재(관측 가능한 정상 미다운로드)는 종전 incomplete. 기존 snapshot_complete 기본 계약 보존, strict opt-in.
- Cockpit 기존 lane_caches의 Registry 전용 include_unknown으로 접근 실패/비정규/깨진 cache 후보 누락 방지. scan OSError는 `cache_scan_incomplete` 및 기존 `partial`, repo flag 실패는 repo 단위 unknown 및 partial에 전달. 기존 stray/repo delete preview/job의 partial 차단 재사용, 변경된 target/drafter 상태 unknown 유지. 정상 cache scan 후 기존 상태 복구. 실제 삭제/다운로드 없음; 정상 경로는 기존 시험으로 검증.
- `dashboard/recipes.py` 직접 변경 시 로컬 Legacy test_reference_blobs 43/44 PASS 1 FAIL (고정 blob 8b76892e26c1f36a56c33ddb992df54b184cc5cb 불일치), 제출 전 byte-exact 복구. 기존 유일 제품 caller `cockpit.py::recipes_snapshot`에서 `recipe_presence`가 기존 rp.presence 결과의 관측 불완전 model/drafter만 None 처리. 기존 helper/직접 호출 계약·동결 pin 그대로; 실제 consumer 수정, core standalone helper에는 신규 flag 전파 없음. 기존 recipe cache TTL 경계 유지. 신규 별도 평가 계층 아님.
- RED 신규 6 methods(3 FAIL/3 ERROR); 구현 후 수정 과정에서 27B draft가 target이 아니라 prepare 의존임을 확인하여 실제 LFM25 draft fixture로 정정. 최종 신규 7 methods(Registry 4 및 Cockpit 3), 기존 Registry 필수 45 PASS, 기존 Registry delete plan/Cockpit stray·repo·load plan 및 recipe 143 PASS = 188 PASS. 필수 기존 Registry CI step에 신규 Cockpit 3 methods 추가(기존 tests 유지). Legacy 44+12 PASS(복구 후). 실제 운영/삭제/다운로드/GB10 NOT_RUN. 새 CI exact head 확인 예정.

## 다음 및 제한

D-P23-05 부분 SOURCE_VERIFIED, 1/5, 체크 2/3 미완료. cache root 오류=global unknown, repo 관측 오류=해당 repo unknown, 기존 global partial deletion gate; 미관측을 회수 가능/실제 allocation/release proof로 승격 금지. 다음 **3-D3B2** 기존 refs/main, refs/.refs 무결성 및 직접 deletion_plan/repo_deletion_plan의 목록·권한 실패/보호 경계, hub_bytes partial 여부 검토. 현재 scan 이후 경로 변화/경쟁, 별도 reader/ownership/lease 및 실제 파일시스템 quota/physical extent는 미수용. 3-D3C PLE size-only 잔여. D-P23-08/10 5 XFAIL 동결 BLOCKED 유지, Merge 금지.

추가 검증: 기존 Cockpit fetch/collectors 및 lifecycle.RegistryParsers 150/150 PASS(상기 188와 별도 모듈), CI에 명시한 세 methods 단독 3/3 PASS(상기 188에 포함). 문서/Task/경로 1494 PASS, 정책 9/9, layout 8/8, develop 대비 syntax 68 경로 PASS(기존 SyntaxWarning), staged diff 및 동결 원본/P22 pin 비교 PASS. Library 기존 global partial 안내와 서버 plan 거절을 재사용하므로 별도 revision UI/other_models 할당·unknown 표시 개선은 잔여; 기존 웹 버튼 자체를 없애는 변경은 아님.

2026-12-26 exact head 038b9496f48c28cbcbdc854fb2d9f6b3e4698c74, tree 1873f055317d65e58429addb047439acf8076084, [CI 51874325734](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/51874325734) SUCCESS, policy 160378643708 35/35, 선택 2 SKIPPED.
