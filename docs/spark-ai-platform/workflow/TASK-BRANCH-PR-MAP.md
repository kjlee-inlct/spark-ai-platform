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
| P1 | `feat/p1-core` | [P1] feat: Recipe 및 엔진 Adapter | P0.8 | IN_PROGRESS umbrella |
| P2 | `feat/p2-resources` | [P2] feat: GB10 자원 관리자 | P1 | PLANNED umbrella |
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
| P1.4 | `test/p1.4-core-acceptance` | [P1.4] test: Core 수용 시험 | P1.3 |
| P2.1 | `feat/p2.1-resource-observation` | [P2.1] feat: 자원 상태 관측 | Previous phase acceptance |
| P2.2 | `feat/p2.2-memory-policy` | [P2.2] feat: 메모리 정책 | P2.1 |
| P2.3 | `feat/p2.3-ple-storage` | [P2.3] feat: PLE·ATS·저장 공간 | P2.2 |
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
For active leaf task record task ID, actual branch, integration target, creation base SHA, current head (observed), PR number/state, dependency PRs, review/CI status, merge SHA and next action in CURRENT and SESSION-LOG. Use NONE for nonexistent PR; PLANNED is not created. Closed unmerged PR is not DONE. If policy changes, update this map and task.md together.

P0.4-8은 상위 P0.4 내부 단계(외부 비교 분석 보존)이며 동일 브랜치 docs/p0.4-safety-audit / PR #5 Draft를 사용한다. 별도 leaf Task 브랜치/PR은 생성하지 않는다. 기존 PR #5 MERGE_HOLD 및 P0.5 착수 보류 유지.


## 2026-12-13 P0.4 통합 전 종료 기록
2026-12-13 통합 전 종료 체크포인트: P0.4 8/8 DONE / SOURCE_ONLY 문서 범위. 수용 head d806c0a18ffffb0145dfcfcc479a2def142dc43b, platform-ci 48999301335 SUCCESS; 기준 develop 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380. 위험 88개(87 REVIEW/NOT_RUN, SA08-F05만 CLOSED/PASS_SOURCE_ONLY), 연구 18개 문서, 기존 미확인 경계/FAIL 보존. 사용자 조건부 Merge 승인에 따라 이 종료 기록을 PR #5에 포함하고 해당 최종 head의 필수 CI 및 차단 검토/충돌 여부를 확인한 뒤 merge commit 방식으로 통합한다. 실제 Merge SHA와 결과는 아직 미발생이며 GitHub PR 기록 및 통합 커밋을 권위 있는 근거로 사용한다. 이 기록은 완료 처리의 책임을 다음 Task로 넘기지 않는다. 통합 후 P0.4 재개 금지, 활성 Task/브랜치 없음; P0.5는 TODO / 착수 금지(사용자 별도 지시 대기). 이번 변경은 문서만, 신규 시험/제품/운영 변경 없음.


2026-12-13 P0.5 착수: 사용자 진행 승인으로 기존 착수 보류 해제. PR #5 MERGED, develop 5c5bfa09c519ea8690ab0dab507be0e5300f8426, 통합 platform-ci 49001461437 SUCCESS. 기존 P0.5 브랜치 동일 SHA에서 재개. P0.5-1 부분 근거: 3개 LICENSE 원문 조회 및 Orchestration tree/개별 MIT 허가 사용자 확인. 0/8, 다음 D-03 후보 파일/함수/줄/의존성 대조. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 이 변경의 CI/PR은 원격 확인.


2026-12-13 P0.5-1 부분 대조 A: 입력 4bb69b4cd672a5d2a56d2d019c2028a349727109, PR #6 OPEN Draft, platform-ci 49002995392 SUCCESS. 외부 고정 revision 18개 파일(각 원본 6개)의 blob/선언 행/직접 import 근거 기록. 전체 함수 및 파일별 권리 감사 아님. 0/8 유지. 다음 Studio benchmark/agent/engine 및 Orchestration launcher/guard/recipe 후보, Alzeo 기존 SA 범주 대조. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 2026-12-14 P0.5 통합 전 종료
2026-12-14 P0.5-8: 입력 f13ca8fa7091ee46131eafc2d8781343d0de84ba, platform-ci 49202488501 SUCCESS. PR #6은 develop 기준 53 commits ahead/0 behind, 105개 변경(Markdown 99/감사 JSON 6), 삭제 및 제품 변경 없음. manifest 6/6 JSON parse, pin 16개/고지 85개/구조 오류 0, 후보 ID 24/24 및 게이트 8개, 선별 문서 상대 링크 160/160 유효. SA-10 및 감사 인덱스·인수인계 최신화. P0.5 DONE 8/8 (단계 4 제한 수용 포함), 실제 채택 권리 게이트 미통과 및 운영 NOT_CERTIFIED. 신규 제품 시험 NOT_RUN. 최종 종료 commit의 CI/검토 후 PR #6 통합; 이후 P0.6 첫 체크리스트.
[최종 근거](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-8.md). 실제 Merge 결과는 원격 PR 기록 참조.

## 2026-12-14 P0.6 통합 전 종료
P0.6 DONE 7/7 (정적 분석·설계 산출물 수용): 입력 c71db21b924d9d06ac6ae50e4be882c9bc9a432c, platform-ci 49249089782 SUCCESS. 전체 PR 입력 Markdown 29개, 신규 10/수정 19/삭제 0, 상대 경로 529/529, 원본 SA 9개 및 문서/계약 18개, Lane unit/installer 22/22 행 blob 일치. 기존 위험·권리 미변경. 종료 head의 CI/검토 및 PR #7 통합 후 P0.7. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [종료 근거](../audits/P0.6-CLOSURE.md). 실제 merge SHA는 원격에서 확인; P0.7은 아직 PLANNED, 통합 검증 전 시작 금지.

2026-12-16 [구현·검증 정책](IMPLEMENTATION-VALIDATION-POLICY.md): 기존 P1~P8 child ID/branch/의존 보존, 수용 child는 소스 수용/시험 자산/이관 및 다음 계획 평가. P8.3/4 기존 branch 유지, PR 제목과 실제 책임만 준비/인계로 조정. P9.1~6 예약(상세 계획 -5.9), 실제 branch/PR 미생성. 기존 35+6 child, 9 parent.


2026-12-16 P0.8-5.8 DONE(계획 4/4, IN28+BR28+HW20+RA18=94 그룹, 45 위험); 다음 P0.8-5.9 P9.1 전체 unit/contract 계획. 입력 47ba24b07f58986c27417e4fd1489033d458bd88 / CI 49819969538 SUCCESS(policy SUCCESS). [P8.4](../plans/P8-release/P8.4-release-readiness/implement_plan.md), [P8 수용](../plans/P8-release/P8-PLAN-ACCEPTANCE.md), [45 위험](../plans/P8-release/P8-RISK-TRACE.md). 실제 P1~P9 TODO, 제품/fixture/GB10 NOT_RUN, 운영 NOT_CERTIFIED; PR #9 Draft.


[라우팅 이력 03](TASK-BRANCH-PR-MAP-HISTORY-03.md) — P9.1~2 부분 계획 원문 보존.





[라우팅 이력 04](TASK-BRANCH-PR-MAP-HISTORY-04.md) — P9.3~4 원문 보존.





2026-12-17 P0.8-5.9 부분 E [P9.5](../plans/P9-validation/P9.5-install-recovery/implement_plan.md) 및 [설치·복구 실행 계약](../plans/P9-validation/P9.5-install-recovery/INSTALL-RECOVERY-EXECUTION-CONTRACT.md) 계획 작성(5/6), 입력 41f043a3fbf0234e0f53cd26ee8122dc8913e156 / CI 49898953807 SUCCESS. 10 고정 project source/test blob, RV26, IN28+BR28+HW6+RA9=71 명시 P9.5 major route 및 P2~P7 보충 경로 연결. Installed receipt vs clone, atomic file vs transaction, no-boot/pending, backup/isolated restore/live recovery 및 선택 제거 별도 승인. 실제 설치/backup/restore/삭제/승인/시험 NOT_RUN/TBD, 운영 NOT_CERTIFIED. 다음 P9.6 최종 검증·릴리스 수용 계획. P0.8 12/16, -5.9 미체크, 실제 P1~P9 TODO.

2026-12-17 P0.8-5.9 DONE(계획 6/6): [P9.6](../plans/P9-validation/P9.6-release-acceptance/implement_plan.md), [P9 계획 수용](../plans/P9-validation/P9-PLAN-ACCEPTANCE.md). 입력 e8808cf0ccf2a5084af19059b6810781b9f2c32f / CI 49899872799 SUCCESS. 원 572 복합 키/35 child 유지, P9 자체 134 그룹(VL16/IV22/GV22/PV24/RV26/FV24), P9.6 major route 16, 고정 project blob 6개. 실제 variant/권리/실행 가능성 및 50개 원본 연결 -6/-7, 종합 평가 -8. 실제 P1~P9 TODO, 제품/GB10/릴리스 NOT_RUN, 운영 NOT_CERTIFIED. P0.8 13/16, 다음 P0.8-6. P9.6 예약 경로 및 P9.5 선행 유지, 신규 branch/PR 미생성.

2026-12-17 P0.8-6 DONE(계획), 14/16, -7 다음. [전역 검토](../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [등록부](UPSTREAM-SYNC-REGISTER.md). PR #9 Draft, 예약 child 41/branch/선행 변경 없음.

2026-12-17 P0.8-7 DONE_WITH_LIMITATIONS, 15/16, 다음 -8. [전수 수용](../plans/P0.8-phase-closure/PLAN-VERIFICATION-ACCEPTANCE.md). PR #9 Draft, 예약 41 child/순서/branch 유지.

2026-12-17 P0.8 16/16 산출물 DONE, [최종 평가·merge 근거](../plans/P0.8-phase-closure/P0.8-FINAL-EVALUATION.md). 실제 통합/CI/READY 전 P1.1 금지. 예약 41 child 유지.

2026-12-17 P1.1 PR #10 Draft, feat/p1.1-recipe-schema, base develop, DONE 6/6 산출물 SOURCE_VERIFIED/TEST_DEFERRED, 통합 전. [최종 평가](../plans/P1-core/P1.1-recipe-schema/FINAL-EVALUATION.md). 최종 head CI/review와 실제 merge/develop CI는 원격 확인. P1.2 이후 예약 유지.

2026-12-18 P1.1 DONE 6/6, PR #10 MERGED, develop 7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c / push CI 50158413670 SUCCESS; 최종 head 9e0e8229ce33d7485c835c43ddad4e14a6a36178 / CI 50096194078 SUCCESS (48 tests OK). P1.2 IN_PROGRESS 1/6(착수 입력 확인), feat/p1.2-engine-contract; PR #11 Draft. 다음 체크 2 공통 contract/ports 및 dispatch 구현. 신규 제품 코드/시험 NOT_RUN. [착수 근거](../plans/P1-core/P1.2-engine-contract/START-READINESS.md).

2026-12-18 P1.2 PR #11 Draft, IN_PROGRESS 2/6. 체크 2 DONE(공통 계약 범위), head 04e947c1c41a8666fdabd470d5d99cedf66628de / CI 50171634829 SUCCESS, Engine 21 tests OK (2A 9 + 2B 12), Recipe 48 tests OK. 다음 체크 3 vLLM 독립 validator/builder 및 fixture. 실제 운영 NOT_CERTIFIED. [공통 계약 근거](../evidence/P1.2/2026-12-18-COMMON-PLANS-PORTS.md).

2026-12-18 P1.2 PR #11 Draft, IN_PROGRESS 3/6. 체크 3 DONE(CA02 합성 범위), head 48d36ca6a89555730d30dde48a395d25db10fd5f / CI 50172577344 SUCCESS, Engine 29 tests OK (vLLM 8), Recipe 48 tests OK. 다음 체크 4 llama.cpp 독립 validator/builder 및 fixture. [CA02 근거](../evidence/P1.2/2026-12-18-VLLM-ADAPTER.md).

2026-12-18 P1.2 PR #11 Draft, IN_PROGRESS 4/6. 체크 4 DONE(CA03 합성 범위), head 56c6a1ebe1af45fe0b275616c84fae7740c799fe / CI 50175432617 SUCCESS, Engine 38 tests OK (llama.cpp 9), Recipe 48 tests OK. 다음 체크 5 양 family 통합 계약/EA·RC/P9 이관. [CA03 근거](../evidence/P1.2/2026-12-18-LLAMACPP-ADAPTER.md).

2026-12-18 P1.2 PR #11 Draft, 4/6, 5B-1 CI 50178988604 FAIL. [5R 원본 계승 재평가](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md) 선행. Task ID/branch/의존 순서 불변, Merge 차단.
