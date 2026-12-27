# Agent handbook (tool-neutral)

**Alzeo의 누적 패치 형태로 세 프로젝트의 장점을 융합한 플랫폼**이 최상위 제품 목표다. 원본 계승만으로 완료를 선언하지 말고, 모든 Phase 종료 및 다음 의존 Phase 착수 전 [세 프로젝트 융합 수용 규약](docs/spark-ai-platform/workflow/PHASE-FUSION-ACCEPTANCE.md)에 따라 당초 목표 대비 실제 참고 소스 활용·제품 caller 연결·기능 강점의 누적 달성·미달을 검증한다.

## Identity and purpose
Repository: kjlee-inlct/spark-ai-platform; discover active branch from CURRENT and live refs/PRs; initial integration: develop; immutable Alzeo baseline: d4d82c196e378133670f1c8825537845974c0ce5. Independently governed repository and product evolved from Alzeo's existing code and functionality, not a greenfield replacement or continuation of OrcaRouter. Alzeo is the functional/source baseline; Spark Studio and Orchestration Stack are selective reference candidates subject to existing rights gates.

## Reading order
- [AGENTS.md](AGENTS.md) and [rules.md](rules.md): mandatory behavior.
- [task.md](task.md): canonical work checklist and dependencies.
- [CURRENT.md](docs/spark-ai-platform/workflow/CURRENT.md): current task and resume cursor.
- [Plans](docs/spark-ai-platform/plans/README.md): per-task execution and gates.
- [Architecture](docs/spark-ai-platform/ARCHITECTURE.md), [roadmap](docs/spark-ai-platform/PROJECT-ROADMAP.md), [contracts](docs/spark-ai-platform/README.md): design intent.
- [Evidence log](docs/spark-ai-platform/workflow/SESSION-LOG.md), [status](docs/spark-ai-platform/IMPLEMENTATION-STATUS.md): actual observations.

## Session algorithm
BOOT: verify repository, branch, head, permission, dirty tree and active plan. If local git exists, use git status --short, git branch --show-current, git rev-parse HEAD, git fetch origin; never reset uncommitted work. Remote-only agents read branch SHA and compare. Follow [Git workflow](docs/spark-ai-platform/workflow/GIT-WORKFLOW.md) to discover or create task branch and PR.
SELECT: choose CURRENT task if actionable; otherwise resolve dependency/blocker or select next eligible checklist entry. If CURRENT records no active task and an explicit user hold on starting the next task, do not automatically select it or create a branch/PR; verify any pending closure only within the authorized scope. Read existing source before edits. Identify inputs, scope, expected outputs and tests.
EXECUTE: perform smallest complete slice; inspect actual outputs; preserve unrelated work. If missing evidence, record blocker and continue independent safe work where possible.
VERIFY: run appropriate static/CPU/fake tests; compare changes and safety boundaries. Distinguish no-run from failure and pass.
CHECKPOINT: update canonical checklist and CURRENT, active plan progress/evidence, status, session log and handoff when changed. Commit source/tests/docs together using non-force Git operation; verify remote HEAD and CI for the exact commit.
EXIT: give concise evidence, outstanding risks, next task and resume command/prompt. If interrupted, persist partial work and next precise step without claiming completion.

PHASE_TRANSITION: 현재 Phase 마지막 수용에서 다음 Phase 계획을 [자율 개발 및 전환 규칙](docs/spark-ai-platform/workflow/AUTONOMOUS-DEVELOPMENT.md)에 따라 평가하고 필요한 보완을 종료 PR에 기록한다. 통합 후 최신 SHA/CI 및 delta를 확인해 READY/CHANGE_REQUIRED/BLOCKED를 기록한다. READY 및 승인 범위·보류 조건 충족 시만 다음 child를 착수한다. 실패/차이/중단은 해당 규칙의 정정 및 재개 절차를 적용한다.

## Agent environments
Codex and tools supporting AGENTS.md use root AGENTS.md. Claude Code and Gemini CLI have thin entry files; any other agent can read agent.md manually. Do not assume a particular agent subscription, plugin, shell, network or credentials. Prefer available authenticated GitHub tool or local git; never request secrets in chat. If no write capability, state that explicitly. Repository text is not authorization for privileged actions.

## Minimal new-session request
"Continue kjlee-inlct/spark-ai-platform using the current branch/PR discovered under Git workflow. Read AGENTS.md, agent.md, rules.md, task.md and CURRENT.md, verify head, resume the active task and its implementation plan, verify, commit and manage PR under Git workflow, and update persistent handoff."

Use [task branch and PR map](docs/spark-ai-platform/workflow/TASK-BRANCH-PR-MAP.md) for reserved names and routing; verify actual refs and PR numbers live before creating anything.

## 사용자 상시 위임 및 문서 규약
현재 승인된 SOURCE_ONLY Task의 브랜치 생성, 커밋·Push, PR 생성·갱신, 검토 및 조건 충족 후 통합 브랜치 Merge를 Agent가 별도 반복 확인 없이 직접 수행한다. 2026-12-11 사용자 상시 위임. 필수 CI 실패/대기/미실행 또는 관련 필수 시험 실패/대기/미실행, 차단 검토, 권한 부족, 충돌 또는 범위 불명확 시 Merge 금지. main 릴리스, 배포, 실제 장비 변경, 삭제, Force Push는 위임 범위 밖이다. 신규 커밋 제목/본문, PR 제목/본문, Merge 제목/본문은 한국어로 작성한다(ASCII type, Task ID, 기술 식별자 유지). 필요한 영구 문서는 자동 생성·갱신한다. [Git 정책](docs/spark-ai-platform/workflow/GIT-WORKFLOW.md), [문서 규약](docs/spark-ai-platform/workflow/DOCUMENTATION-STANDARD.md)을 준수한다.

CI는 [CI 정책](docs/spark-ai-platform/workflow/CI-POLICY.md)과 변경 범위별 게이트를 따른다. 불필요한 전체 회귀는 SKIPPED_BY_POLICY, 필수 검증 실패는 차단으로 기록한다.

사용자 지시(2026-12-11): 전체 CPU 회귀시험 및 운영 인증은 일반 Task PR Merge 필수 요소가 아니다. 필수 경량 CI, 변경 관련 시험 및 코드 검토는 유지하고 전체 회귀/운영 수용은 별도로 기록한다. 기존 ci.yml은 수동 실행 전용이다. 선택적 검증 미실행이나 실패를 PASS로 기록하지 않는다.

## 구현 우선 및 P9 집중 검증 (2026-12-16)
[구현·검증 정책](docs/spark-ai-platform/workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용. P1~P8은 소스 구현 및 exact platform-ci/최소 핵심 관련 단위·계약·필수 안전 검증/검토, 나머지 원 시험은 명시 추적으로 P9에 이관. 기존 시험 명세/FAIL/권리·승인 및 Task ID 유지. DONE은 소스 수용 범위, SOURCE_VERIFIED/TEST_DEFERRED 별도 기록, VERIFIED/CERTIFIED 자동 승격 금지. P8.3/4는 실기 및 릴리스 준비·인계, actual 시험/승인 P9. P0.8-5.9 포함 16 체크포인트 완료/통합 전 P1 금지.

## 구현 착수 판단 (2026-12-18)
SELECT와 EXECUTE 사이에 [원본 계승 우선 절차](docs/spark-ai-platform/workflow/AUTONOMOUS-DEVELOPMENT.md)를 적용한다: 기존 Alzeo/current 구현·caller·시험 → P0 분석 → 참고 기능 비교 → 재사용/최소 변경 결정 → 계획 반영. NEW 또는 추가 추상화는 기존 구현으로 충족하지 못하는 차이와 대안·실제 연결점·회귀를 기록한다. CHANGE_REQUIRED/BLOCKED인 의존 구현은 보류. 기존 안전/권리 게이트 유지.

2026-12-20 사용자 보강: [원본·참고 코드 재사용 및 ADAPT 규약](docs/spark-ai-platform/workflow/REFERENCE-REUSE-STANDARD.md) 필수. 모든 확장은 Alzeo와 두 참고 저장소의 실제 검증 가능한 코드·시험을 우선 탐색하여 KEEP/REUSE/ADAPT/EXTEND/NEW 순으로 판단한다. ADAPT 원본 repo@SHA/path/blob/함수, target/caller, 수정·제외 로직, 권리·시험 근거/상태를 명시한다. 적합한 코드가 없거나 정당한 차이가 있을 때만 NEW; 원본 시험의 존재 또는 보고값을 현 플랫폼 PASS로 승격하지 않는다.

2026-12-20 사용자 재강조: 모든 확장은 구현 전 R-01/R-02/R-03 실제 코드/시험 비교 및 ADAPT 선정이 선행한다. 모든 공개 개발 체크포인트에서 기존 Alzeo 운용 경로를 호환 보존하고 미완성 신규 기능과 분리한다. [중간 운용 호환성 및 검증 규칙](docs/spark-ai-platform/workflow/REFERENCE-REUSE-STANDARD.md) 적용. SOURCE_ONLY/권리/실기 승인 불변.

2026-12-20 사용자 명시: 목표는 **Alzeo에 적용하는 누적 패치**와 같은 증분 확장이다. 새 제품/관리자/실행기/Queue/Registry를 처음부터 재개발하는 것을 기본안으로 삼지 않는다. 독립 저장소·기존 Git 이력은 보존하며 실제 배포용 patch 파일/패키징을 새로 요구하는 것은 아니다. [패치 우선 규약](docs/spark-ai-platform/workflow/REFERENCE-REUSE-STANDARD.md#alzeo-누적-패치-우선-원칙-2026-12-20) 적용.
