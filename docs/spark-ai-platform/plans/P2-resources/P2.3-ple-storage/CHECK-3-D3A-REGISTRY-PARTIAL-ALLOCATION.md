# 체크 3-D3A — 기존 Registry의 부분 다운로드와 할당 관측

2026-12-22 KST / SOURCE_ONLY. 입력 PR #16 Draft head `f2c6a3ee180438a56022381b58b7bbe5bceb02bb`, tree `21ea42be07650f4f60e660ce16f4447a4fb0937f`, develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, 17 ahead/0 behind; [CI 50940263516](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50940263516) SUCCESS, policy 157254341094 35/35, 선택 2 SKIPPED. 5 기존 XFAIL 및 동결 충돌 D-P23-08/10 유지.

## 작성 전 원본 및 참고 대조

- [3-A 원본 대조](CHECK-3-A-REGISTRY-DEVICE-INODE.md), R01 Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5`, `dashboard/registry.py` baseline `14c9f22c35d28bbb8ec873b2a8e95482d46ad202`, 입력 `e8bf700e13b4ed9e0fdd9b96428e3d1c2d279a5d` L307–365/563–584: REUSE/EXTEND 기존 scan_hf_cache, hub_bytes. 기존 complete apparent bytes와 partial 파일 이름 개수/최근 mtime, mount별 st_blocks×512 및 dev+ino dedup 유지. Stat 실패를 조용히 건너뛰고 논리/할당/부분 크기를 구분하지 않는 repo 관측 보강 필요. 디렉터리/FIFO는 blob 데이터가 아님.
- [체크 1](CHECK-1-INPUT-REVIEW.md#3-실제-참고-코드-대조-복사-없음) R02 registry.py recipe clone/index 및 hostinfo, R03 recipe_tool.py/gpu_admission.py 실제 고정 원문 비교 재사용: HF repo partial 및 FS 할당 관측 직접 대체 없음. 외부 복사·ADAPT 없음. 기존 `cockpit.py::registry_snapshot`/classify가 managed model row를 그대로 전달, `recipes.py::presence`는 revision complete/active를 소비; 기존 정상 다운로드/중단 semantics 보존. 새 registry/권한/실행 경로 없음.
- 단계 경계: per-repo blob 관측의 additive fields로 먼저 구분; snapshot/refs 완전성, root scan 불확실성 및 기존 Library/recipe/삭제 계획의 unknown 전달은 다음 3-D3B에서 별도 원문·회귀 대조. 관측 결과를 admission/cleanup credit 또는 실제 회수 증명으로 소비하지 않음.

## 구현 및 검증

- `scan_hf_cache` 기존 keys/형식 유지 + `partial_bytes`(부분 이름의 regular apparent), `allocated_bytes`(final/partial 전체 regular st_blocks×512, repo별 dev+ino once), `blob_scan_complete`(관측 entry 오류/비정규/깨진 blobs link에서 false) 추가. 동일 inode의 final/partial 이름은 각 apparent 범주에 포함될 수 있어 합산 금지. 실제 shared extent/다중 repo 중복/회수 가능량 아님. hub_bytes의 기존 mount별 집계 필터를 regular-file로 좁힘, shared store sidecar 유지. 정상 missing blobs 폴더는 known empty, 디렉터리 목록 읽기 실패는 기존 OSError 전파 유지. Snapshot revision/size/complete 및 root glob, 삭제 plan, recipes, UI 구현은 변경하지 않음.
- 초기 5 신규 시험 RED(추가 필드 없음), 최종 8 methods: sparse/할당, final·partial 또는 partial alias, 비정규/깨진 링크, stat permission mock, 빈 repo, 깨진 blobs 링크, list permission mock, hub 비정규. 기존 파일 identity, stale/fresh partial 및 legacy revision 등 함께 Registry 필수 41/41; hub/delete plan 20/20; 기존 Cockpit delete strays/repo/load plan 모의 회귀 40/40. 합 **101 PASS**, 이 단계 XFAIL 없음(동결 관련 5 기존 XFAIL 미해소, 재실행 대상 아님). 실제 삭제/다운로드/GB10/운영 변경 없음. 삭제 시험은 임시 fixture/mocked 환경만.
- 리뷰: 현재 `blob_scan_complete`는 managed row에 전달되지만 기존 UI/recipe/삭제 계획은 관측 flag를 판정에 사용하지 않는다. `hub_bytes` OSError skip/partial 합계 및 root/snapshot scan 예외/누락 역시 여전히 unknown 전달 없음. 이 데이터를 삭제/회수/용량 차감 근거로 승격하지 않으며 기존 삭제 기능의 권한/정책은 이 단계에서 변경하지 않음. 다음 단계에서 독립 검토. 기존 동작 및 키 보존으로 중간 소스 호환, 실기 운용 인증 아님.

## 다음

P2.3 1/5, 체크 2/3 미완료. D-P23-05 blob partial/alloc 관측 SOURCE_VERIFIED(부분), 다음 **3-D3B** Registry root/snapshot/refs 불확실성과 기존 caller/보호 경계; 이후 **3-D3C** PLE size-only 검토. D-P23-08/10 pin 동결 및 5 XFAIL Merge BLOCKED 유지. 전체 CPU/Coverage/Fuzz/P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED. 원격 exact head/CI 제출 후 확인.

Legacy 44 단위 + 12 계약 PASS, 문서/Task/경로 1493 PASS(신규 파일 index 등록 후), 정책 9/9, layout 8/8, develop 대비 문법 67 경로 PASS(기존 SyntaxWarning), diff/동결 pin 비교 PASS, baseline ancestor 확인. 최초 문서 검사는 미추적 신규 문서 링크가 FAIL이었으며 index 등록 후 재검증 PASS.

## 원격 확인 (2026-12-26)

exact head `c50a26268b054913e643c86b6b05a01dba8b7418`, tree `f0db3badb30524caa40e6dcf536a171dc753c36f`, [CI 50946783483](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50946783483) SUCCESS (policy 157276103750 35/35, 선택 2 SKIPPED, PR 기록 및 exact run 재확인), develop 대비 18 ahead/0 behind, baseline ancestor PASS. [다음 3-D3B1](CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md), Merge BLOCKED 유지.
