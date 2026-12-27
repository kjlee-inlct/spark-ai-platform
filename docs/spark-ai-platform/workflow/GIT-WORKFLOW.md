# Git, branch, commit and PR workflow (normative)

## Discover before selecting
The newest commit by date is not necessarily the correct working branch. Read repository default branch, all relevant remote refs, open PRs (head/base/state), current task cursor and recorded checkpoint. Read the policy and cursor on the integration branch and, if a task branch is recorded, its own current cursor and diff. Verify ancestry, ahead/behind, permissions, local dirty work and existing task ownership. Never choose a branch by timestamp alone or assume develop is always the work branch.

Selection order: explicit user branch/scope (subject to safety); recorded active task branch with matching task and valid ancestry; existing open PR for the same task; otherwise create a task branch from current integration HEAD. If cursor and PR conflict, inspect evidence; do not merge unrelated or stale branches. Record unresolved conflict as BLOCKED. For local git use fetch (no reset), status, branch -vv, log, merge-base; for remote agents use equivalent GitHub reads.

## Branch roles
| Role | Initial name | Policy |
|---|---|---|
| Release | main | only reviewed release PR from integration; explicit release authorization |
| Integration | develop | current default target for task PRs; role may change only by documented decision |
| Immutable upstream baseline | upstream/alzeo-baseline | never write or merge into |
| Task | feat/<task>-<slug>, fix/<task>-<slug>, docs/<task>-<slug>, test/<task>-<slug>, refactor/<task>-<slug> | one coherent task per branch |
| Upstream/reference port | sync/alzeo-<sha-or-version>, sync/ref-r02-<sha-or-version>, sync/ref-r03-<sha-or-version> | [UPSTREAM-POLICY](../UPSTREAM-POLICY.md)의 저장소별 검토·권리 확인·선별 포팅; blind merge 금지, 기존 책임 Task와 중복 PR 금지 |
| Release preparation | release/<version> | separate approved release workflow |

Existing inherited feat/platform-doctor and claude/epic-mccarthy-evpuhg are divergent reference branches, not active task branches. Preserve them. Do not force push or delete branches/tags. Direct integration commits only for explicitly authorized bootstrap/emergency exception, documented in session log; normal work uses PR.

## Commit rules
Use atomic, reviewable commits with source, tests, task evidence and related docs. Message: type(scope): 한국어 변경 요약; e.g. docs(p0.2): 기존 소스 파일 인벤토리 작성. Commit body, PR title/body and merge title/body use Korean; preserve technical identifiers. Types feat, fix, docs, test, refactor, chore, ci, perf, security. Do not commit secrets, models, caches, raw logs or unrelated changes. Verify expected parent and remote head before writing; reconcile concurrent commits without force. Keep task ID and rationale in body when useful. Use non-force merge commits for synchronization if needed; avoid history rewriting on shared branches.

## PR lifecycle
Create or reuse one PR per coherent task to integration. Draft while incomplete; include task ID, scope, source/base/head SHA, changed behavior, verification commands/results, blockers, risks, rollback, and linked plan. Review exact diff and tests, resolve conflicts and review threads, refresh base and head, re-run affected checks after changes. Self-review is not independent approval. Mark ready only when task acceptance is satisfied. Merge under the standing SOURCE_ONLY delegation below only when applicable mandatory lightweight CI and change-related tests are green on current head, no unresolved blocking findings, and allowed scope. Do not bypass checks or fake approvals. If mandatory CI is pending, absent, or failed, record it and keep PR open; no automatic exception. Documentation-only PRs follow same policy unless an explicit documented exception is approved. Preserve history via merge commit by default; no squash/rebase of inherited history. Verify merged SHA and integration ref; update next-task cursor via reviewed checkpoint. Release PR to main requires separate approval and operational gates; no release/tag/deploy implied by task merge.

## Resume and checkpoints
CURRENT.md records integration branch, active task branch (or NONE), PR number/state (or NONE), last verified prior SHA, task ID, next step and blockers. Read live PR/ref each session. Task branch may contain more recent checkpoint than integration; inspect it before resuming. Never embed a commit's own SHA as a preclaimed result. Record confirmed SHA in subsequent checkpoint or report. Keep unfinished branch and draft PR discoverable; do not start duplicate PRs. After merge, verify integration and clear/advance cursor. If tool cannot create PR or merge, report capability limit and leave branch intact.

## Enforcement status
2026-12-11: GitHub branch metadata reported protected=false for main, develop and baseline; no open PRs at policy drafting. These rules are repository policy, not server-side enforcement. Configure rulesets/required checks separately with explicit authorization; do not claim enabled protections. platform-ci triggers on pull_request and integration/release push; full inherited ci.yml is manual-only.

## Task routing
[Task branch and PR map](TASK-BRANCH-PR-MAP.md) reserves names for all current tasks and proposed phase children. Create only eligible leaf task branches from latest integration. Do not create duplicate umbrella and child PRs. Discover actual PR numbers and state live.

## 상시 자동 실행 위임 (2026-12-11 사용자 지시)
승인된 Task의 브랜치 생성 → 구현·검증 → 커밋/Push → PR 생성/갱신 → CI/검토 확인 → 조건 충족 시 Merge → 원격 검증 → 다음 Task 체크포인트를 자동 수행한다. 매 작업마다 사용자의 재확인을 요구하지 않는다. 이는 통합 브랜치로의 정상 Task PR에 대한 상시 Merge 위임이다. 일반 Merge의 필수 경량 CI, 변경 관련 시험, 검토, 충돌 및 권한 조건은 유지한다. 별도 Phase/운영 수용 조건은 일반 Merge에 적용하지 않는다. 필수 독립 승인이나 권한이 없으면 차단 상태로 기록하고 우회하지 않는다. main 릴리스, 태그/배포, 삭제, Force Push, 실제 DGX 운영 변경은 별도 승인 대상이다. Agent 실행 중 자동 수행이며 GitHub Auto-merge 설정, 백그라운드 실행 또는 서버 측 강제 정책의 활성화를 뜻하지 않는다.

## 한국어 메시지 규약
- 커밋: `docs(p0.2): 기존 소스 인벤토리 작성`; 본문에는 변경 이유, 검증, 제한을 한국어로 기록한다.
- PR: `[P0.2] docs: 기존 소스 인벤토리 및 이력 검증`; 본문·갱신·검토 의견도 한국어 기본.
- Merge: `merge(p0.2): 소스 인벤토리 검증 통합 (#N)`; 본문에 Task, PR, 주요 변경, 검증 결과를 한국어로 기록하고 merge commit 방식을 사용한다. 지원되는 API의 commit title/body를 명시적으로 지정한다. 한국어 메시지 지정이 불가능하면 다른 승인된 Git 경로를 사용하거나 차단 기록을 남긴다.
- 브랜치 이름, Conventional Commit type/scope, Task ID, 경로 및 SHA는 ASCII 유지. 기존 역사적 커밋은 재작성하지 않는다.
- PR/커밋/merge 결과 확인 후 실제 SHA, PR 번호, CI, 상태 및 다음 업무를 영구 문서에 기록한다. 자신을 참조하는 SHA를 만들기 위한 무한 커밋 금지. [문서 규약](DOCUMENTATION-STANDARD.md) 적용.

## 변경 범위별 CI
[CI 정책](CI-POLICY.md) 및 [검증 게이트](VERIFICATION-GATES.md)에 따라 적용되는 검사만 필수로 판단한다. 전체 CPU 회귀 및 운영 인증은 일반 Task Merge 필수 요소가 아니다. 전체 회귀는 수동 검증이며 미실행은 NOT_RUN 또는 SKIPPED_BY_POLICY, 실패는 FAIL로 기록한다. CI 정책 변경은 자체 검증 및 diff 검토 필수.

## Task 종료 문서 게이트 (사용자 지시 2026-12-11)
현재 Task의 수용 조건을 충족하면 **같은 Task PR의 최종 head**에 task.md DONE, 계획 DONE 및 체크리스트, CURRENT, 구현 상태, 세션 로그, 라우팅/인수인계를 함께 반영한다. 그 head에서 필수 CI와 diff를 검토한 뒤 Merge한다. DONE은 산출물 수용 상태이며 PR 실제 통합 여부는 원격 기록과 별도 표기로 구분한다. 아직 발생하지 않은 merge SHA 또는 MERGED 상태를 기록하지 않는다. 실제 merge SHA는 GitHub PR 기록으로 확인하며 후속 Task에 이전 종료 문서 수정을 전가하지 않는다. 이미 통합된 Task의 종료 누락은 별도 추적된 정정 PR로 복구한다. 정정 PR 통합 전 다음 Task 작업 금지. 이미 열린 다음 PR은 비강제 동기화로 중복 diff를 제거한다.

## Phase 전환 계획 검토
[자율 개발 및 Phase 전환 규칙](AUTONOMOUS-DEVELOPMENT.md)에 따라 현재 Phase 종료 수용 PR에서 다음 Phase 계획 평가/필요한 인계 보강을 기록하고 최종 head 필수 CI/검토 후 통합한다. 실제 merge/develop CI 및 변경 delta를 확인한 뒤 READY인 경우만 다음 leaf Task를 시작한다. 일반 Task merge와 Phase 수용을 구분하며 별도 검토 PR이나 umbrella를 기본 추가하지 않는다. 사용자 보류, 승인 및 정정 PR 조건 유지.

## 구현 우선 검증 및 P9
[구현·검증 정책](IMPLEMENTATION-VALIDATION-POLICY.md)에 따른 필수 최소 검사와 이관 기록을 종료 PR에 포함한다. 기존 exact head platform-ci/검토/권리/충돌/통합 CI 조건 유지. P1~P8 source DONE과 P9 검증/운영 인증 구분, P9 child는 기존 정상 Task 통합 절차를 사용하고 실제 장비/Release 승인 범위 확대 금지.

## 세 프로젝트 융합 수용 (GOV-03)
[필수 Phase 종료 수용 규약](PHASE-FUSION-ACCEPTANCE.md): Phase 마지막 수용 child의 종료 문서에서 융합 수용 판정을 별도로 기록하며, 통합 후 다음 의존 Phase READY를 재확인한다. 이미 통합된 종료 기록의 누락은 정상 tracked 정정 PR로 처리한다. 일반 PR 필수 CI 및 운영 승인 불변.
