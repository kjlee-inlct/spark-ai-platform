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
| P1 | `feat/p1-core` | [P1] feat: Recipe 및 엔진 Adapter | P0.8 | DONE 4/4 source; #13 통합 gate |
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
| P1.4 | `test/p1.4-core-acceptance` | [P1.4] test: Core 수용 시험 | P1.3; DONE 6/6 source, #13 최종 gate |
| P2.1 | `feat/p2.1-resource-observation` | [P2.1] feat: 자원 상태 관측 | Previous phase acceptance; 조건부 READY (#13 통합 CI 후) |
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

[이전 P0.4~P0.8 라우팅 기록](TASK-BRANCH-PR-MAP-HISTORY-05.md) — 원문 보존.

2026-12-17 P1.1 PR #10 Draft, feat/p1.1-recipe-schema, base develop, DONE 6/6 산출물 SOURCE_VERIFIED/TEST_DEFERRED, 통합 전. [최종 평가](../plans/P1-core/P1.1-recipe-schema/FINAL-EVALUATION.md). 최종 head CI/review와 실제 merge/develop CI는 원격 확인. P1.2 이후 예약 유지.

2026-12-18 P1.1 DONE 6/6, PR #10 MERGED, develop 7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c / push CI 50158413670 SUCCESS; 최종 head 9e0e8229ce33d7485c835c43ddad4e14a6a36178 / CI 50096194078 SUCCESS (48 tests OK). P1.2 IN_PROGRESS 1/6(착수 입력 확인), feat/p1.2-engine-contract; PR #11 Draft. 다음 체크 2 공통 contract/ports 및 dispatch 구현. 신규 제품 코드/시험 NOT_RUN. [착수 근거](../plans/P1-core/P1.2-engine-contract/START-READINESS.md).

2026-12-18 P1.2 PR #11 Draft, IN_PROGRESS 2/6. 체크 2 DONE(공통 계약 범위), head 04e947c1c41a8666fdabd470d5d99cedf66628de / CI 50171634829 SUCCESS, Engine 21 tests OK (2A 9 + 2B 12), Recipe 48 tests OK. 다음 체크 3 vLLM 독립 validator/builder 및 fixture. 실제 운영 NOT_CERTIFIED. [공통 계약 근거](../evidence/P1.2/2026-12-18-COMMON-PLANS-PORTS.md).

2026-12-18 P1.2 PR #11 Draft, IN_PROGRESS 3/6. 체크 3 DONE(CA02 합성 범위), head 48d36ca6a89555730d30dde48a395d25db10fd5f / CI 50172577344 SUCCESS, Engine 29 tests OK (vLLM 8), Recipe 48 tests OK. 다음 체크 4 llama.cpp 독립 validator/builder 및 fixture. [CA02 근거](../evidence/P1.2/2026-12-18-VLLM-ADAPTER.md).

2026-12-18 P1.2 PR #11 Draft, IN_PROGRESS 4/6. 체크 4 DONE(CA03 합성 범위), head 56c6a1ebe1af45fe0b275616c84fae7740c799fe / CI 50175432617 SUCCESS, Engine 38 tests OK (llama.cpp 9), Recipe 48 tests OK. 다음 체크 5 양 family 통합 계약/EA·RC/P9 이관. [CA03 근거](../evidence/P1.2/2026-12-18-LLAMACPP-ADAPTER.md).

2026-12-18 P1.2 PR #11 Draft, 4/6, 5B-1 CI 50178988604 FAIL. [5R 원본 계승 재평가](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md) 선행. Task ID/branch/의존 순서 불변, Merge 차단.

2026-12-19 최신: P1.2 DONE 6/6 (SOURCE_VERIFIED + TEST_DEFERRED, PR #11 통합 전). 평가 head aadf354b31692871df96110546c6aca8d1f1c557, tree b9f21c01d8a13f82ef96dd51568cbc24e39f86c1, [CI 50409669486](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50409669486) SUCCESS, policy job 155532619287 step 3~12 SUCCESS; Recipe 58/58, Engine 56/56, 교차 계약 14/14, 128 methods. EA 12/110 (P9.1 93/P9.2 17), RC 11/64 참조·불변; P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. 최종 문서 exact head CI·검토·권한·충돌 확인 및 실제 merge/develop push CI 확인 후에만 P1.3 착수. [최종 평가](../plans/P1-core/P1.2-engine-contract/FINAL-EVALUATION.md). P1.3 예약 branch/의존 유지, 실제 착수 전 통합 확인.

2026-12-19 P1.2 DONE 6/6, SOURCE_VERIFIED + TEST_DEFERRED, PR #11 MERGED; 최종 head accc5bd10cc4100ffc3a0593aa4fee57a2cc028a / PR CI 50411422802 SUCCESS; develop 103a56670a436a339d0247bfe6af5f758fbdd4b0 / push CI 50411576964 SUCCESS (58 Recipe + 56 Engine + 14 교차 계약 = 128 methods). P1.3 IN_PROGRESS 1/6, refactor/p1.3-lane-adapters, 체크 1 착수 입력 READY(정적 대조), Draft PR 생성 예정. 다음 체크 2 immutable declaration reader/CA map/target index 및 독립 golden inventory. 제품 변경/관련 P1.3 시험 NOT_RUN. [착수](../plans/P1-core/P1.3-lane-adapters/START-READINESS.md). 기존 예약 ID/branch/의존 불변, 실제 신규 branch 생성 확인. PR 번호 생성 후 기록.

2026-12-19 실제: PR #12 Draft, 착수 head 294b3d21a09cf2b4d5f4c6b004cde291fd401f7f, tree a7af806df42fd206522c433cdf74ca035c8cf591, [CI 50413333895](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50413333895) SUCCESS, policy job 155545016222 step 3~12 SUCCESS; 실제 checkout a0d6b82860d42af4b54f852fa8d454257ee2d518 tree 일치, 128 methods(58/56/14), SA08-F05 guard PASS. 19 Markdown 변경, 삭제 0, 이력 원문 2/2 blob exact. 다음 체크 2 한정 READY(마감 문서 exact CI 및 최신 delta 확인 후). [P1.3 착수](../plans/P1-core/P1.3-lane-adapters/START-READINESS.md).

2026-12-19 P1.3 PR #12 Draft: 체크 2 Catalog/독립 golden 구현·로컬 22+15 PASS, exact PR CI PENDING(1/6 유지). [SA-03/07/11 구현 및 검증 근거](../evidence/P1.3/2026-12-19-LEGACY-CATALOG.md). 기존 source/권리 및 P9 NOT_RUN 보존.

2026-12-19 체크 2 마감: P1.3 2/6 / PR #12 Draft, head b4b9ee29c277af94352826a2532db2474186b46a, CI 50418856195 SUCCESS; 165 methods(58/56/14/22/15), tree exact. 다음 체크 3 profile/alias/target resolver 및 strict synthetic provider 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후). [근거](../evidence/P1.3/2026-12-19-LEGACY-CATALOG.md).

2026-12-19 P1.3 체크 3 profile/target/alias 및 합성 provider 구현·로컬 183 PASS, exact PR CI PENDING(2/6 유지). [SA-03/07/11 근거](../evidence/P1.3/2026-12-19-LEGACY-PROFILE-PROVIDER.md). 기존 권리/FAIL/운영 미검증 유지.

2026-12-19 체크 3 마감: P1.3 3/6 / PR #12 Draft. 구현 head aad1aaf96be4c6a674ad125d166a96941780e2b9, tree abd647f26017d2a1e212f1cae4778913665bfc46, [CI 50421809311](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50421809311) SUCCESS; policy job 155573708425 step 3~15 SUCCESS. 실제 checkout a6363d112f24dd9d058976d7d06194c08e096a7f tree 및 두 부모 exact; Recipe 58/Engine 56/교차 14/Legacy unit 31/Legacy contract 9/boxmem 15 = 183 methods OK, SA08-F05 guard PASS. 다음 체크 4 read-only observation projection 및 P08-C02/C03 fallback/note/identity 부정 시험 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후). P9 NOT_RUN / 운영 NOT_CERTIFIED. [근거](../evidence/P1.3/2026-12-19-LEGACY-PROFILE-PROVIDER.md).

2026-12-19 체크 4 구현 제출: 체크 4 read-only observation projection 및 LG-05 대표 13개 로컬 PASS / exact PR CI PENDING (3/6 유지). 다음 exact CI 및 체크 4 마감; 체크 5 보류. 선행 마감 head 7a04df7c1692da034ac82b6902df22501adda7ed, [CI 50426289555](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50426289555) SUCCESS, 183 methods, tree exact. 기존 실행 경로·권리·FAIL/운영 미검증 유지. [근거](../evidence/P1.3/2026-12-19-LEGACY-OBSERVATION.md).

2026-12-19 체크 4 DONE(합성 관측 범위), P1.3 4/6, PR #12 Draft; CI 50449081535 SUCCESS, 196 methods. 다음 체크 5 LG-01~05 및 관련 RC/EA 필수 기존 회귀·diff/no-effect·P9 원 명세 이관 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후). [근거](../evidence/P1.3/2026-12-19-LEGACY-OBSERVATION.md).

2026-12-19 체크 5 교차 계약 3개 추가·로컬 관련 184 methods PASS, 기존 35 Lane Registry method 경량 CI 추가, exact PR CI PENDING(4/6 유지). 다음 CI/기존 회귀 판정 및 P9 이관 등록. [근거](../evidence/P1.3/2026-12-19-LEGACY-REGRESSION.md).

2026-12-19 체크 5 DONE(필수 회귀/이관 범위), CI 50450965294 SUCCESS(주요 234 methods), LG-01~05 47 variants(P9.1 33/P9.2 14) 등록, P9 NOT_RUN. 다음 체크 6 최종 SA/수용 검토 한정 READY(마감 head exact CI 확인 후). P1.3 5/6, PR #12 Draft. 구현 head `11d9018b2ee7d209a862bd0b21e16bced969ec7e`, tree `425244730696488bba53599702caa9e09b238237`, [CI 50450965294](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50450965294) SUCCESS; policy job 155668773702 step 3~16 SUCCESS. 실제 checkout `47244e99c2a6b2c85ee60264443f0be0ce8d1ac9`, tree 및 develop/head 부모 exact. [근거](../evidence/P1.3/2026-12-19-LEGACY-REGRESSION.md). 마감 head CI 재확인, 최종 SA/수용 전 Merge 보류. P9 NOT_RUN, 권리/FAIL/운영 상태 불변.

2026-12-19 P1.3 산출물 DONE 6/6, SOURCE_VERIFIED + TEST_DEFERRED, PR #12 최종 gate 대기. 체크 5 마감 head 534dd2da7598d59a32da618740e7f34a10f5d6e8 / CI 50451501706 SUCCESS(주요 234 methods). 평가 head `534dd2da7598d59a32da618740e7f34a10f5d6e8`, tree `8d29863993103a685657c0fa35075d35faff695c`, [CI 50451501706](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451501706) SUCCESS, policy job 155670466709, 실제 checkout `0f4439ee56db2c3eea4397fc56706a89915336e0`, tree 및 develop/head 부모 exact. [최종 평가](../plans/P1-core/P1.3-lane-adapters/FINAL-EVALUATION.md). 실제 Merge/통합 CI는 원격에서 별도 확인. P1.4 조건부 READY(통합 CI 이후만 착수), P9 NOT_RUN/운영 NOT_CERTIFIED.

2026-12-19 P1.3 DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #12 MERGED, 최종 head fec034cf05ad341af7fe6a6a51fa7b45b8273e34 / [PR CI 50451866306](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451866306) SUCCESS, develop e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5, tree 43a34cc7fd20f1d6b3cd0e0856f92295c6521e04, [push CI 50451962177](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451962177) SUCCESS(주요 234 + 별도 34 unittest methods, SA08-F05 guard PASS). 실제 checkout/부모 exact. P1.4 IN_PROGRESS 0/6, `test/p1.4-core-acceptance`, PR #13 Draft. 착수 준비만 완료, 체크 1 변경 API/SA/F/위험/권리 상세 확인부터. 신규 harness/fixture/시험 NOT_RUN; P9 NOT_RUN, 운영 NOT_CERTIFIED. 새 ref는 최신 develop에서 non-force 생성, 기존 브랜치 삭제 없음. [착수 입력](../plans/P1-core/P1.4-core-acceptance/START-READINESS.md).


2026-12-19 **최신:** P1.4 IN_PROGRESS 1/6, PR #13 Draft. 체크 1 DONE(정적 입력 검토), 체크 2 독립 manifest/ledger/runner 및 부정 시험 한정 READY(새 문서 head exact CI SUCCESS 이후). 신규 P1.4 harness/fixture/시험 NOT_RUN; P9 NOT_RUN, 운영 NOT_CERTIFIED. 평가 입력 `85151f70104752e0a953164e7d35a4969cc55f3f`, [CI 50452210680](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50452210680) SUCCESS. 13/13 pins, RC11/64+EA12/110+LG5/47=28/221 unique, LG-06 책임 및 위험·권리 보존. [체크 1](../plans/P1-core/P1.4-core-acceptance/CHECK-1-INPUT-REVIEW.md).


2026-12-19 체크 2 DONE(독립 manifest/ledger/runner 및 부정 검증), P1.4 2/6. 실제 CI 50458484123 SUCCESS: 21 methods PASS, 별도 CLI 2/2 case·4 assertions·12 spy·0 attempts, Python 3.12.3. 체크 3 두/제3 합성 family E2E 및 LG-06 scope/legacy 한정 READY(마감 exact CI 이후). P9 NOT_RUN, 운영 NOT_CERTIFIED. [체크 2 근거](../evidence/P1.4/2026-12-19-ACCEPTANCE-RUNNER.md).


2026-12-19 체크 3 DONE(3 family synthetic E2E/10연산, LG-06 scope·identity/history, 5 legacy read-only chain), P1.4 3/6. CI 50473270518 SUCCESS: 25 integration methods(신규 4), 기존 234+34 및 별도 HARNESS CLI 2/2 PASS. 체크 4 전체 29그룹 manifest/원장 이관·최소 필수 검증 한정 READY(마감 exact CI 이후), P9 NOT_RUN/운영 NOT_CERTIFIED. [체크 3 근거](../evidence/P1.4/2026-12-19-CORE-E2E.md).

2026-12-19 **최신:** 체크 4 구현 제출: 29 원 그룹/242 의미 Variant(기존 221 + LG-06 21, P9.1 197/P9.2 45), 기존 원장 12 blob 고정, 신규 정적 대조 및 부정 시험 6 methods. exact PR CI 확인 전 공식 3/6 유지; P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md).

2026-12-19 **최신:** 체크 4 DONE(정적 29그룹/242 의미 Variant 이관, 197 P9.1/45 P9.2, 10연산/3 합성 family/9모듈/legacy 22/29/8/9), P1.4 4/6. [CI 50474776421](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50474776421) SUCCESS, 31 integration methods(신규 6), 기존 234+34 및 독립 HARNESS CLI 2/2 PASS. 체크 5 실패·SA·권리·P1 종료 보고서 검토 한정 READY(마감 exact CI 이후), P9 NOT_RUN/운영 NOT_CERTIFIED. [근거](../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md).

2026-12-19 체크 5 DONE(Phase 1 소스 종료 평가, SA-03/07/11, 원본/실패·위험·권리·29/242 이관 대조), P1.4 5/6. 입력 CI 50474900028 SUCCESS(31 integration methods 및 기존 필수 검사); 평가 문서 exact CI 후 체크 6 P2 계획 평가/최종 통합. P9 NOT_RUN, 운영 NOT_CERTIFIED. [종료 평가](../audits/P1-CLOSURE.md).

2026-12-19 체크 6: P2 계획 재평가 PASS(필요 보완 반영); P1/P1.4 산출물 DONE(4/4 child, 6/6, SOURCE_VERIFIED + TEST_DEFERRED). 평가 head `5fd77a54f5d93a8d65b44bc0d3ea7bd9bb224436`, CI [50477061027](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50477061027) SUCCESS, 31 integration + 기존 234+34 methods, HARNESS CLI 2/2; P1.4 최종 문서 head CI/검토·PR #13 merge 및 실제 develop push CI는 별도 gate. P2.1 조건부 READY, P9 NOT_RUN, CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [재평가](../plans/P2-resources/P1-TO-P2-READINESS.md).
