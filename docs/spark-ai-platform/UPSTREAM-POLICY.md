# Upstream and branch policy

Origin: kjlee-inlct/spark-ai-platform. Upstream: hasso5703/alzeo. Baseline branch upstream/alzeo-baseline at d4d82c196e378133670f1c8825537845974c0ce5 is read-only by project policy; preserve original SHA and inherited history. main is stable integration/release branch; develop is the initial integration branch; task branches and PR rules are defined in [Git workflow](workflow/GIT-WORKFLOW.md). Existing diverged branches are preserved and audited before any merge.

Use non-force commits and task PRs by default. No rewriting original authorship or tags, no force push, no branch deletion unless explicitly approved. Keep inherited release tags separate from new project tags (e.g. spark-ai-platform/v0.1.0); no claim that inherited release artifacts belong to the new project.

Local upstream configuration: git remote add upstream https://github.com/hasso5703/alzeo.git (if absent); git remote set-url --push upstream DISABLED. Fetch with --no-tags for routine comparisons. Prefer small cherry-picks with -x or documented independent ports after review. Prioritize security, GB10 memory, ATS/PLE, engine pins, compatibility and regression fixes. Do not blindly merge upstream main.

For each port record upstream SHA, affected paths, compatibility impact, tests, and rollback plan. Review upstream URLs in installer/updater before rebranding; do not redirect a production install to unreviewed branches. Branch protection and remote push restrictions are recommended but not configured by this documentation commit.

정상 Task PR 통합은 Git 정책의 상시 위임과 검증 게이트에 따른다. 한국어 커밋·PR·Merge 메시지를 사용하며 기존 upstream 이력은 그대로 유지한다.

## 원본 Alzeo 신규 커밋 대응 절차 (2026-12-15 사용자 요청)

목적: 원본의 개선을 계속 활용하되 독립 프로젝트의 기능·보안·계약·이력과 진행 중인 Task를 보호한다. 새 원본 커밋 발견은 **검토 대상 발견**이며 자동 채택, 실제 설치 또는 운영 전환의 승인이 아니다. 이 절차는 모든 Phase와 릴리스 이후 유지보수에 적용한다. 현재 원본 변경분을 실제 포팅하거나 신규 자동화/스케줄을 실행하는 작업은 아니다.

### 1. 기준선과 추적 정보

| 항목 | 관리 원칙 |
|---|---|
| 최초 계승 기준선 | `upstream/alzeo-baseline` 및 d4d82c196e378133670f1c8825537845974c0ce5 영구 보존 |
| 원본 관측 head | 원본 repo/ref, 관측 UTC, 정확 SHA, tag(존재 시), ancestry/조회 상태 기록. 비교 시 고정 SHA 사용 |
| 검토 경계 | 마지막으로 전체 범위를 분류한 원본 SHA와 그 근거. 최초는 계승 기준선부터 시작하고 기존 검토 증거를 재사용 |
| 채택 이력 | 원본 commit SHA → 프로젝트 commit/PR/merge SHA 및 채택 방법. 일부 채택 시 path/hunk/기능 범위 기록. 단일 최신 SHA만으로 모든 이전 커밋 채택을 주장하지 않음 |
| 보류/거부/차단 | 원본 SHA별 판정, 이유, 책임 Task, 재검토 조건 및 미해결 종속성 유지. 검토 경계를 올려도 backlog 누락 금지 |

P0.8에서 영구 추적 인덱스(예정 `workflow/UPSTREAM-SYNC-REGISTER.md`)의 경로/필드/초기 기준을 확정한다. 실제 포팅 건은 이 인덱스와 분할 근거 문서로 연결하며, 기존 source inventory/SA/위험/권리 원본은 보존한다. 최초 기준선은 마지막 원본 관측 또는 검토 SHA로 이동시키지 않는다.

### 2. 발견 → 검토 → 선별 반영 → 검증 → 통합

| 단계 | 수행 내용 및 종료 조건 |
|---|---|
| 1. 발견 | 세션 재개·Task 착수/수용·릴리스 검토 또는 사용자 요청 시 원본 ref를 읽고 기존 관측/검토 SHA와 비교. 변경 없음, 신규, 이력 변경, 조회 불가를 구분. 네트워크/권한 오류는 UNKNOWN이지 변경 없음 아님 |
| 2. 범위 고정 | 원본 후보 head와 이전 검토 경계, 최신 develop SHA, 활성 Task/PR을 고정. 원본 commit graph, 추가/수정/삭제/rename 및 merge·tag/LFS/submodule 변경을 확인. 이력 rewrite/비조상은 자동 진행 중지, 원인 검토 |
| 3. 영향 및 분류 | 원본 delta와 프로젝트 delta를 각각 비교해 SA/기능/계약/ADR/위험/권리/시험/Task에 연결. 보안·권한·소유권·GB10 메모리/ATS/PLE·engine pin·회귀 우선 검토. 각 커밋을 ADOPT(전체), ADAPT(선별·독립 포팅), ALREADY_PRESENT, DEFER, REJECT, BLOCKED로 분류; 병합 commit의 포함 변경과 종속 commit도 추적. 원본 변경이 기존 완료 판정이나 증거의 유효성을 바꾸는 경우 영향 범위만 재검토 |
| 4. 작업 조정 | 일반 변경은 현재 Task의 범위를 섞지 않고 다음 안전한 통합 경계에서 처리. 긴급 보안/차단은 영향·재개 위치·보류 이유를 기록하고 기존 Task를 안전하게 checkpoint한 뒤 승인된 우선순위로 별도 처리. Phase 0 문서 범위에서 제품 포팅/실제 시험/운영을 선행하지 않음; P0.8 계획에 영향 반영 또는 별도 승인된 정정 Task |
| 5. 분리 작업 | 승인된 포팅 범위에 대해 최신 develop에서 `sync/alzeo-<sha-or-version>` 브랜치 및 개별 PR을 사용. 기존 동일 후보 PR 있으면 재사용. 원본 ref/baseline/main에 쓰지 않음. 작은 cherry-pick -x 또는 독립 포팅으로 출처·저자·MIT/기타 고지 보존. 변경 충돌은 의미를 검토하여 해결; 기존 안전/호환 개선을 덮어쓰지 않음. 원본 전체 blind merge, 자동 충돌 해결, 강제 push 금지 |
| 6. 검증 | 적용 G1~G8, source/manifest/image/model pin, 변경 관련 L1~L3 정상·부정·회귀, 기존 공개 인터페이스/계약, 소유권/권한 경계, 필수 platform-ci를 확인. 해당 범위 미검증/차단은 명시하고 실제 변경 관련 필수 검사 실패 시 통합 금지. 전체 CPU/실기/운영은 기존 별도 게이트 유지 |
| 7. 통합·재개 | 최신 head/base/CI, diff 및 차단 검토를 확인한 뒤 정상 Task 위임 범위의 merge commit으로 develop 통합. 실제 merge SHA/통합 CI 확인, 추적 인덱스 및 영향받은 계획·SA·위험·권리·증거·CURRENT/로그 갱신. 활성 Task가 있으면 새 develop과 안전한 비강제 동기화 후 재검증. 통합 후에도 main 릴리스/설치/서비스 변경은 별도 |
| 8. 실패·재검토 | 미수용 변경은 PR 보류 및 이유 기록. 통합 후 결함은 별도 추적 PR의 소유 변경 revert 또는 정정으로 복구; 다른 Task/원본 이력 삭제·reset/force 금지. 보류 항목은 후속 조건 충족 시 재검토 |

### 3. 읽기 전용 비교 예시 (로컬 개발 환경에서만)

```sh
# 기존 upstream URL과 push 차단 설정을 먼저 검증한다.
git remote -v
git ls-remote --heads upstream refs/heads/main
git fetch --no-tags upstream refs/heads/main:refs/remotes/upstream/main
git rev-parse refs/remotes/upstream/main
# REVIEWED_SHA / CANDIDATE_SHA / DEVELOP_SHA는 확인된 정확 SHA로 치환한다.
git merge-base --is-ancestor "$REVIEWED_SHA" "$CANDIDATE_SHA"
git log --topo-order --reverse --oneline "$REVIEWED_SHA..$CANDIDATE_SHA"
git diff --find-renames --name-status "$REVIEWED_SHA" "$CANDIDATE_SHA"
git diff --stat "$REVIEWED_SHA" "$CANDIDATE_SHA"
git diff --stat upstream/alzeo-baseline "$DEVELOP_SHA"
```

위 명령은 절차 예시이며 이번 실행 결과가 아니다. origin/upstream URL 및 local worktree의 상태를 확인하고 fetch 실패나 ancestry 불일치 시 중지한다. 원격-only Agent는 가능한 읽기/compare/commit 조회로 대체하되 전체 그래프·LFS·tag 등 확인 불가능한 범위를 명시한다. 단순 commit count나 diff가 같다는 이유로 cherry-pick 성공·권리·실기 검증을 주장하지 않는다.

### 4. 계획과 검증 책임

[P0.8](plans/P0.8-phase-closure/implement_plan.md) -3/-4에서 갱신 정책·차단/진행 중 Task 처리·공통 경계, -5.1~5.8에서 영향받는 Phase별 재검토, -6/-7에서 추적 구조와 정상/예외 흐름의 계획 검토, -8에서 최종 수용을 담당한다. P8의 설치/업데이트/릴리스 설계는 이 절차와 호환하되 GitHub 원본 동기화와 실제 DGX 설치 업데이트를 분리한다. 실제 후보의 발견/분류/포팅은 별도 승인 범위와 기존 Git/CI 정책을 따른다. 자동 polling, GitHub workflow 또는 자동 merge는 이 문서로 활성화하지 않는다.

## 참고 저장소 신규 커밋 대응 (2026-12-15 사용자 범위 확대)

Alzeo뿐 아니라 [외부 비교 연구 인덱스](research/README.md)에 등록된 참고 저장소도 지속적으로 관측·변경 분석한다. 계승 원본과 참고 저장소의 역할은 다르다. 앞 절의 발견, 고정 SHA, delta 검토, 변경 분류, backlog, Task 보호, 검증, 통합 및 rollback 원칙을 공통 적용하되 참고 저장소는 다음 별도 경계를 따른다.

| 연구 ID / 저장소 | 역할 및 대표 검토 영역 (기존 F/Task 연결 활용) | 이전 관측 SHA (2026-12-12, 역사적 메타데이터) |
|---|---|---|
| R-01 / [hasso5703/alzeo](https://github.com/hasso5703/alzeo) | 유일한 계승 원본; Lane/installer/engine/resource/runtime/gateway 및 운영 호환 | 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 |
| R-02 / [TheAwaken1/Spark-Studio](https://github.com/TheAwaken1/Spark-Studio) | 참고; Recipe/Forge/Registry, AI Lab/Auto-Fix, UI/Doctor/복구. F07~F11 관련 P1/P2/P5~P8, 실제 기능 추적표 기준 | 6062680394b43e487a175c55c877350929fad2b6 |
| R-03 / [mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama) | 참고; adaptive memory/admission/lease, orchestration, gateway, recipe. F02/F04/F06/F07 관련 P2~P5, 실제 기능 추적표 기준 | eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd |

위 SHA는 기존 연구 인덱스의 관측값이며 지금의 HEAD, 전체 변경 검토 경계, 도입 승인 또는 실제 채택 SHA가 아니다. R-01~03은 연구 원본 ID이고 권리 후보 R01~R09와 다른 식별자다. 각 저장소의 ref/관측·검토·채택 SHA는 독립 관리한다. 참고 저장소에는 계승 baseline branch를 만들지 않으며, 초기 검토 경계는 P0.8에서 기존 파일별 고정 근거를 대조하여 설정한다. 미확인 구간은 UNKNOWN/미검토로 유지한다.

### 참고 저장소 전용 변경 검토 및 반영

1. 세션 재개·관련 Task 착수/수용·릴리스 검토 또는 사용자 요청 시 등록된 세 저장소의 ref를 읽어 관측 결과를 구분한다. 참고 저장소는 관련 기능의 변경 여부를 먼저 선별하고 변경 또는 실제 누락만 상세 조사한다. 매회 전체 코드 재감사를 요구하지 않는다. 관측 불가를 변경 없음으로 기록하지 않는다.
2. 신규 commit과 관련 dependency/라이선스/README/설계·시험 주장의 차이를 고정 SHA로 확인하고 R/C/D 연구 문서, F01~F12 추적표, 해당 SA/계약/ADR/Task 및 기존 권리 후보에 연결한다. 실제 원본이 주장하는 성능·호환성은 UPSTREAM_REPORTED이며 로컬 PASS가 아니다. 기존 분석·실패·권리 제한을 보존한다.
3. 공통 판정 ADOPT/ADAPT/ALREADY_PRESENT/DEFER/REJECT/BLOCKED를 기능·파일별로 적용하되 ADOPT는 권리 확인된 명시적 범위의 재사용 후보를 뜻하며 참고 저장소 전체의 병합을 의미하지 않는다. ADAPT/ADOPT 및 확장 코드 선택에는 [재사용 규약](workflow/REFERENCE-REUSE-STANDARD.md)의 정확 원문/대상/차이/회귀 기록을 적용한다. 연구만 갱신하는 경우 포팅 PR은 불필요하다. 설계 아이디어는 독립 구현 가능 범위에서 검토하고 코드 복사·의존성 추가는 [G1~G8](audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)의 적용 조건을 충족해야 한다. Spark Studio의 MIT 메타데이터는 모든 외부 자산의 권리 증명이 아니며 Orchestration Stack의 사용자 보고 MIT 개별 허가와 G7 원문/권리자/범위 확인 조건, R09 조건부·B02 차단은 그대로 유지한다. LiteLLM/llama-swap 등 공식 프로젝트의 실제 dependency 채택은 별도 출처/버전/권리 검증 대상이다.
4. 승인된 참고 기능은 기존 책임 Task에서 구현하거나 별도 검토된 `sync/ref-r02-<sha-or-version>`, `sync/ref-r03-<sha-or-version>` Task PR로 독립·선별 포팅한다. 현재 Task와 중복 PR을 만들지 않고 기존 Git 정책을 적용한다. 참고 저장소의 전체 이력 merge, 무단 cherry-pick, 원격 push, 독립 Runtime 실행권 도입, 모델/이미지 다운로드 및 운영 변경은 금지한다. 권리·안전·계약 검토 없는 자동 반영 금지.
5. P0.8에서 기존 예정 `workflow/UPSTREAM-SYNC-REGISTER.md`를 세 저장소 공통 추적 인덱스로 구체화한다. 저장소 ID/repo/ref와 full commit SHA의 복합키, 각 관측/검토 경계, 변경별 판정·범위·근거·권리/의존성·담당 Task·보류 조건, 관련 R/C/D/F/SA·계약·시험, 채택 commit/PR/merge 및 검증·rollback 결과를 관리한다. 관측된 commit, 검토된 commit, 실제 채택된 변경을 분리한다. 새 참고 저장소는 명시적으로 등록하여 출처/역할/고정 근거/권리 경계를 정의한 뒤 동일 절차를 적용한다.

P0.8-3/-4 공통 정책, -5.1~5.8 관련 기능 계획, -6/-7 추적 및 검증, -8 수용에 함께 반영한다. 이 단계에서 세 저장소의 신규 HEAD 조회, 실제 비교/포팅, 추적 자동화 및 제품/장비 실행은 수행하지 않는다. 기존 15개 체크포인트와 예약 Task는 그대로 유지한다.

## 외부 원본 소스 독립 보존 및 복원 (2026-12-15 사용자 요청)
[원본 소스 보존·복원 정책](workflow/UPSTREAM-SOURCE-PRESERVATION.md)을 R-01~03의 비교 및 선별 포팅에 적용한다. 최초 계승 baseline과 비교 snapshot, 관측/보존/검토/채택 SHA를 구분한다. 과거 source pin/blob/분석 자료는 독립 백업이 아니다. 권리·장소·접근이 확인된 외부 보존 영역, immutable archive refs, 독립 bundle/복원 증거 및 A→B/A↔D/B↔D 비교와 Port Mapping을 정의한다. 실제 mirror/복제/외부 전송은 별도 승인 범위, 원본/참고 저장소 전체 blind merge 금지. P0.8 기존 단계에서 실제 보존 상태와 구축/복원 책임·시점·차단을 평가한다.

사용자 승인 별도 private 원본 보존 영역의 실제 구축 근거는 [보존 상태](workflow/UPSTREAM-ARCHIVE-STATUS.md)를 확인한다. 원본/제품 repo에 원격 push하지 않으며 승인된 별도 archive 대상의 non-force Push만 허용한다. 최초 기준선·원본 관측·보존 ref·검토·채택 SHA와 권리 상태는 계속 구분한다.

P0.8-6 부분 J: [영구 원본 갱신 등록부](workflow/UPSTREAM-SYNC-REGISTER.md) 신규. 최초 계승, 비교 pin, 관측/검토/채택 및 backlog 구분. 기존 규칙과 역사적 근거 보존.
