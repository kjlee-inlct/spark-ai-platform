# Task branch and PR routing

Canonical planned branch names and PR routing. Status and dependencies are authoritative in root task.md; live refs and PR state are authoritative on GitHub. This map reserves names, not actual refs or PR numbers.

## Rules
- All executable task PRs target the current integration role (initially develop). No task PR targets main or upstream/alzeo-baseline. Release PR is separate: integration or approved release branch -> main.
- Create a branch only when task is eligible and no existing matching branch/PR exists. Base from latest verified integration HEAD after prerequisite PRs merge. Never create all planned refs upfront.
- One executable leaf task = one branch = one PR. Multiple sessions/commits continue the same branch and PR. Search open AND closed/merged PRs by exact head and Task ID before creation; do not reopen merged work. Follow-up fixes use new tracked task ID and branch.
- PR title: [TASK-ID] type: 한국어 작업 요약; PR body includes stable Task ID, plan path, base/head, dependencies, tests and blockers. Actual PR numbers are assigned by GitHub; record only observed numbers. Draft for incomplete work; ready/review/merge under GIT-WORKFLOW.md.
- P0 leaf tasks use listed branches. P1–P9 are umbrella phases; once child tasks are approved in task.md and plans, use child branches directly into integration, NOT a long-lived phase branch plus nested PRs. Umbrella names are reserved fallback only if phase remains a single coherent task by documented decision; do not create both.
- Default serial order: next task starts after prerequisite PR integration and verified gates. P0.3/P0.4/P0.5 may run independently after P0.2, but shared checklist/cursor edits require coordination and conflict review; single-agent sequential execution is default. No stacked PRs without documented exception.
- After merge verify integration ref and record PR/merge SHA in session log and cursor; retain branch until explicit deletion approval. A merged PR does not certify hardware. Normal Task merges are covered by standing delegation in GIT-WORKFLOW.md; release approval remains separate.

## Current tasks and reserved names
| ID | Branch | PR title | Prerequisites | Observed/planned state |
|---|---|---|---|---|
| P0.1 | `docs/p0.1-foundation` | [P0.1] docs: 기반 문서 및 기준선 | NONE | Historical direct bootstrap; do not create retroactive PR |
| GOV-01 | `docs/git-workflow-policy` | [GOV-01] docs: Git 개발 정책 및 Task 경로 정의 | P0.1 | PR #1 MERGED (observed); existing branch exception |
| P0.2 | `docs/p0.2-source-inventory` | [P0.2] docs: 소스 인벤토리 및 이력 일치 검증 | GOV-01,P0.1 | PR #2 MERGED |
| GOV-02 | `docs/gov-02-task-closure` | [GOV-02] docs: Task 종료 정합성 정정 | P0.2 | #4 MERGED |
| P0.3 | `test/p0.3-ci-baseline` | [P0.3] test: CI 및 CPU 기준선 검증 | P0.2,GOV-02 | PR #3 MERGED |
| P0.4 | `docs/p0.4-safety-audit` | [P0.4] docs: 설치·실행·보안 감사 | P0.2 | DONE / PR #5 MERGED |
| P0.5 | `docs/p0.5-source-provenance` | [P0.5] docs: 외부 소스 및 라이선스 감사 | P0.2 | DONE / PR #6 MERGED |
| P0.6 | `docs/p0.6-lane-mapping` | [P0.6] docs: Lane 매핑 및 설계 결정 | P0.3,P0.4,P0.5 | DONE 7/7 / PR #7 MERGED |
| P0.7 | `docs/p0.7-p1-scope` | [P0.7] docs: P1 범위 및 수용 조건 확정 | P0.6 | DONE 7/7 / PR #8 MERGED |
| P0.8 | `docs/p0.8-phase-closure` | [P0.8] docs: Phase 0 종합 점검 및 후속 구현 계획 | P0.7 | PR #9 MERGED / DONE 16/16 |
| P1 | `feat/p1-core` | [P1] feat: Recipe 및 엔진 Adapter | P0.8 | DONE 4/4 source; #13 MERGED |
| P2 | `feat/p2-resources` | [P2] feat: GB10 자원 관리자 | P1 | IN_PROGRESS umbrella |
| P3 | `feat/p3-orchestration` | [P3] feat: Runtime 및 오케스트레이션 | P2 | PLANNED umbrella |
| P4 | `feat/p4-gateway` | [P4] feat: Gateway 및 프로토콜 | P3 | PLANNED umbrella |
| P5 | `feat/p5-registry` | [P5] feat: Registry 및 Forge | P4 | PLANNED umbrella |
| P6 | `feat/p6-lab` | [P6] feat: Benchmark 및 AI Lab | P5 | PLANNED umbrella |
| P7 | `feat/p7-cockpit` | [P7] feat: Cockpit 및 CLI | P6 | PLANNED umbrella |
| P8 | `feat/p8-release` | [P8] feat: 설치 및 릴리스 준비 | P7 | PLANNED umbrella |
| P9 | `feat/p9-validation` | [P9] test: 집중 검증 및 안정화 | P8 | PLANNED umbrella |

P0.1 was completed as direct bootstrap commits on develop, not on its reserved historical name. GOV-01 PR #1 merged; normal task flow applies.

## Proposed child task reservations (not yet activated)
These are initial names and sequential dependencies within each phase; prior phase must be accepted first. P0.8 consolidates all P1–P9 child plans and routing before activating P1. P0.8-5.1~5.9은 각 Phase별 독립 계획 체크포인트(동일 P0.8 브랜치/PR, 별도 구현 Task/PR 아님)이며 예약 child ID를 그대로 사용한다. [상세 계획](../plans/P0.8-phase-closure/implement_plan.md). Preserve existing IDs and do not pre-create future refs or PRs. Expand task.md and individual implement_plan.md before creation, revise against audit findings through reviewed changes. Every row targets integration directly. Acceptance child closes phase only if all mandatory gates are satisfied.

| ID | Reserved branch | Planned PR title | Dependency |
|---|---|---|---|
| P1.1 | `feat/p1.1-recipe-schema` | [P1.1] feat: Recipe 스키마 및 Digest | P0.8 acceptance/integration |
| P1.2 | `feat/p1.2-engine-contract` | [P1.2] feat: 엔진 계약 및 Fixture | P1.1 |
| P1.3 | `refactor/p1.3-lane-adapters` | [P1.3] refactor: 기존 Lane Adapter | P1.2 |
| P1.4 | `test/p1.4-core-acceptance` | [P1.4] test: Core 수용 시험 | P1.3; DONE 6/6 source, #13 MERGED |
| P2.1 | `feat/p2.1-resource-observation` | [P2.1] feat: 자원 상태 관측 | Previous phase acceptance; READY (#13 통합 CI SUCCESS), DONE 5/5 SOURCE_VERIFIED/TEST_DEFERRED; PR #14 MERGED·통합 CI SUCCESS |
| P2.2 | `feat/p2.2-memory-policy` | [P2.2] feat: 메모리 정책 | P2.1 MERGED·CI SUCCESS; 5/5 SOURCE_VERIFIED/TEST_DEFERRED 원본 패치 한정, PR #15 MERGED/CI 50688314815 SUCCESS; 33 BLOCKED |
| P2.3 | `feat/p2.3-ple-storage` | [P2.3] feat: PLE·ATS·저장 공간 | P2.2 MERGED/CI SUCCESS; 3/5 체크 2-D 과거 141 PASS/2 XFAIL, D-P23-08 해소/CI SUCCESS, 독립 3-A 33 PASS, 3-B 62 PASS, 3-C1 121 PASS/3 XFAIL(D-P23-10 Switch pin BLOCKED), [3-C2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md) 100 PASS, [3-D1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md) 97 PASS, [3-D2A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) 104 PASS(로컬, 제출 CI FAIL); [3-D2B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) Text/vLLM 및 단위 시험 정정 284 PASS/3 XFAIL (CI 50932417905 SUCCESS); [3-D2B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 멀티모달 292 PASS/3 XFAIL (CI 50940263516 SUCCESS); [3-D3A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) Registry partial/alloc 101 PASS (CI 50946783483 SUCCESS); [3-D3B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) root/snapshot/caller unknown 188 PASS, CI 51874325734 SUCCESS; [3-D3B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) refs/plan/hub 131 PASS; [3-D3C](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3C-PLE-SIZE-BOUNDARY.md) PLE 66 PASS/2 XFAIL; [4](../plans/P2-resources/P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md) authority BLOCKED, [5](../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13 그룹 예비 이관; 소스 CI 51926000510 SUCCESS, [D-P23-08/10 처분](../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md) 좁은 수정/5 XFAIL 정상 해소, CI 51928825336 SUCCESS; 다음 [3-E](../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video SOURCE_VERIFIED, 213+129 PASS/CI 51979245304 SUCCESS; [3-F](../plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md) H3 SOURCE_VERIFIED, 127+56 PASS/CI 52030412223 SUCCESS; 체크 3 기존 소스 수용(TEST_DEFERRED), 다음 체크 4 authority BLOCKED 및 [체크 5-A](../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13/77 의미 원장(29 TEST_DEFERRED/48 BLOCKED, 5-A CI 52042087944 SUCCESS, 5-B 교차 위험 7개·정적 8+대표 67 PASS, CI 52042775311 SUCCESS·권한 순환 의존 BLOCKED); 최종 수용 미완료, PR #16 Draft |
| P2.4 | `test/p2.4-resource-acceptance` | [P2.4] test: Fake GB10 수용 시험 | P2.3 |
| P3.1 | `feat/p3.1-runtime-journal` | [P3.1] feat: Runtime Journal 및 소유권 | Previous phase acceptance |
| P3.2 | `feat/p3.2-lifecycle-manager` | [P3.2] feat: Lifecycle 및 모델 전환 | P3.1 |
| P3.3 | `feat/p3.3-admission-queue` | [P3.3] feat: Admission 및 Queue | P3.2 |
| P3.4 | `feat/p3.4-pin-ttl` | [P3.4] feat: Pin·Priority·TTL | P3.3 |
| P3.5 | `test/p3.5-runtime-acceptance` | [P3.5] test: 복구 및 경합 수용 시험 | P3.4 |
| P4.1 | `refactor/p4.1-native-gateway` | [P4.1] refactor: Native Gateway 범용화 | Previous phase acceptance |
| P4.2 | `feat/p4.2-openai-anthropic` | [P4.2] feat: OpenAI 및 Anthropic 계약 | P4.1 |
| P4.3 | `feat/p4.3-ollama-adapter` | [P4.3] feat: Ollama Adapter | P4.2 |
| P4.4 | `feat/p4.4-litellm-integration` | [P4.4] feat: 선택적 LiteLLM 통합 | P4.3 |
| P4.5 | `test/p4.5-gateway-acceptance` | [P4.5] test: 프로토콜 수용 시험 | P4.4 |
| P5.1 | `feat/p5.1-registry` | [P5.1] feat: 불변 Registry | Previous phase acceptance |
| P5.2 | `feat/p5.2-sparkrun-import` | [P5.2] feat: 안전한 SparkRun 가져오기 | P5.1 |
| P5.3 | `feat/p5.3-recipe-forge` | [P5.3] feat: Forge 및 활성화 | P5.2 |
| P5.4 | `test/p5.4-registry-acceptance` | [P5.4] test: Registry 수용 시험 | P5.3 |
| P6.1 | `feat/p6.1-benchmark` | [P6.1] feat: Benchmark 시험 체계 | Previous phase acceptance |
| P6.2 | `feat/p6.2-tool-agent-eval` | [P6.2] feat: Tool 및 Agent 평가 | P6.1 |
| P6.3 | `feat/p6.3-auto-fix` | [P6.3] feat: 제안 전용 Auto-Fix | P6.2 |
| P6.4 | `feat/p6.4-optimizer` | [P6.4] feat: 성능 최적화 | P6.3 |
| P6.5 | `test/p6.5-lab-acceptance` | [P6.5] test: AI Lab 수용 시험 | P6.4 |
| P7.1 | `feat/p7.1-control-api` | [P7.1] feat: Control API 및 인증 | Previous phase acceptance |
| P7.2 | `feat/p7.2-cockpit` | [P7.2] feat: Cockpit 화면 | P7.1 |
| P7.3 | `feat/p7.3-cli-profiles` | [P7.3] feat: CLI 및 Profile | P7.2 |
| P7.4 | `test/p7.4-ui-acceptance` | [P7.4] test: UI 수용 시험 | P7.3 |
| P8.1 | `feat/p8.1-installer` | [P8.1] feat: 설치 및 Migration | Previous phase acceptance |
| P8.2 | `feat/p8.2-backup-recovery` | [P8.2] feat: 백업·복구·정리 | P8.1 |
| P8.3 | `test/p8.3-hardware-acceptance` | [P8.3] docs: 실제 장비 시험 준비 및 인계 | P8.2 |
| P8.4 | `docs/p8.4-release-readiness` | [P8.4] docs: 릴리스 후보 준비 및 P9 인계 | P8.3 |
| P9.1 | `test/p9.1-unit-contract` | [P9.1] test: 전체 단위 및 계약 시험 | Previous phase acceptance |
| P9.2 | `test/p9.2-cpu-integration` | [P9.2] test: CPU 및 Fake GB10 통합 시험 | P9.1 |
| P9.3 | `test/p9.3-gb10-engine` | [P9.3] test: 승인된 GB10 및 Engine 시험 | P9.2 |
| P9.4 | `test/p9.4-performance-stability` | [P9.4] test: 성능 및 안정성 시험 | P9.3 |
| P9.5 | `test/p9.5-install-recovery` | [P9.5] test: 설치 및 복구 시험 | P9.4 |
| P9.6 | `docs/p9.6-release-acceptance` | [P9.6] docs: 최종 검증 및 릴리스 수용 | P9.5 |

[P0.8 부분별 라우팅 이력 02](TASK-BRANCH-PR-MAP-HISTORY-02.md) — -5.5~5.8 상세 이력 원문 및 이전 이력 01 연결 유지.

## PR tracking record

P1/P1.4 DONE 4/4·6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #13 MERGED, 최종 head `3dabd44f1915f3802c4427c09845b5f2086f40b9` / [PR CI 50480457305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480457305) SUCCESS; develop `63c20c902e263d1190c127bb3590768b971745fa`, tree `cd740e817e6c65edf1fd340e0e1644928c4f2f43`, [push CI 50480555464](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480555464) SUCCESS, policy job 155761491853. 실제 checkout/tree/base exact; 필수 검사·31 integration methods·HARNESS CLI 2/2 (4 assertions, 12 spy/0 attempts) SUCCESS. P2.1 READY/IN_PROGRESS 0/5, 신규 구현·관측·시험 NOT_RUN; P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.

- P2.1 실제 branch `feat/p2.1-resource-observation` 생성, develop 기준. PR #14 Draft(실제 번호 확인).
- [이전 P1 종료 시 전체 매핑 및 PR 이력 원문](TASK-BRANCH-PR-MAP-HISTORY-P1-FINAL.md) (입력 63c20c902e263d1190c127bb3590768b971745fa, 동일 디렉터리 exact 보존). 위 canonical reservation/rules 유지.

2026-12-20 실제 통합 및 다음 착수: P2.1 DONE 5/5 SOURCE_VERIFIED + TEST_DEFERRED, PR #14 MERGED, 최종 head `11103fbde4cdd0d4679eb43e19de8749244b03e1` / [PR CI 50505882244](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505882244) SUCCESS; develop `3037677434886a569dd64232cde22311cc80db23`, tree `f7ed02b42fe7fb5a11c5f05f3293d5254015d620`, [push CI 50505974144](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505974144) SUCCESS, policy job 155839490539 checkout exact, 필수 steps 3~20 및 Resource 49+7 methods PASS. Merge 부모 63c20c902e263d1190c127bb3590768b971745fa 및 11103fbde4cdd0d4679eb43e19de8749244b03e1. P9 NOT_RUN, 운영 NOT_CERTIFIED. P2.2 0/5 착수 준비, PR #15 Draft 확인, 첫 체크 1 미착수.
