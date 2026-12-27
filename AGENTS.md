# Agent entry point — Spark AI Platform

**Alzeo의 누적 패치 형태로 세 프로젝트의 장점을 융합한 플랫폼**이 최상위 제품 목표다. 원본 계승만으로 완료를 선언하지 말고, 모든 Phase 종료 및 다음 의존 Phase 착수 전 [세 프로젝트 융합 수용 규약](docs/spark-ai-platform/workflow/PHASE-FUSION-ACCEPTANCE.md)에 따라 당초 목표 대비 실제 참고 소스 활용·제품 caller 연결·기능 강점의 누적 달성·미달을 검증한다.

Applies to all agents and all paths in this repository unless a narrower instruction is compatible with these rules. Start here even in a new conversation with no history.

1. Read [agent.md](agent.md), [rules.md](rules.md), [task.md](task.md) and [CURRENT.md](docs/spark-ai-platform/workflow/CURRENT.md).
2. Read the active task's linked implementation plan, relevant contracts, [project index](docs/spark-ai-platform/README.md) and [handoff](docs/spark-ai-platform/SESSION-HANDOFF-PROMPT.md).
3. Discover integration/active task branches and open PRs using [Git workflow](docs/spark-ai-platform/workflow/GIT-WORKFLOW.md); verify SHA, ancestry and working tree; reconcile changes since checkpoint. Do not assume the conversation is current.
4. Resume the first actionable unchecked task whose dependencies are satisfied. Execute within user-authorized scope, verify, and commit coherent changes on the task branch and create/reuse a PR under the Git workflow. Update task checklist, current pointer, plan evidence, implementation status and session log together.
5. Report exact commit, tests, blockers and next task. Never treat planned or upstream-reported features as locally validated.

Default SOURCE_ONLY. No live GPU, downloads, system/service changes, deletion, or deployment without separate operator approval. Preserve original Alzeo history, main and baseline. Never force push. Do not copy unlicensed third-party code.

For environments without GitHub connector, use local git/gh if available; otherwise prepare a patch and explicitly report no commit. Do not fabricate a successful tool action.

Use [task branch and PR map](docs/spark-ai-platform/workflow/TASK-BRANCH-PR-MAP.md) for reserved names and routing; verify actual refs and PR numbers live before creating anything.

## 사용자 상시 위임 및 문서 규약
현재 승인된 SOURCE_ONLY Task의 브랜치 생성, 커밋·Push, PR 생성·갱신, 검토 및 조건 충족 후 통합 브랜치 Merge를 Agent가 별도 반복 확인 없이 직접 수행한다. 2026-12-11 사용자 상시 위임. 필수 CI 실패/대기/미실행 또는 관련 필수 시험 실패/대기/미실행, 차단 검토, 권한 부족, 충돌 또는 범위 불명확 시 Merge 금지. main 릴리스, 배포, 실제 장비 변경, 삭제, Force Push는 위임 범위 밖이다. 신규 커밋 제목/본문, PR 제목/본문, Merge 제목/본문은 한국어로 작성한다(ASCII type, Task ID, 기술 식별자 유지). 필요한 영구 문서는 자동 생성·갱신한다. [Git 정책](docs/spark-ai-platform/workflow/GIT-WORKFLOW.md), [문서 규약](docs/spark-ai-platform/workflow/DOCUMENTATION-STANDARD.md)을 준수한다.

CI는 [CI 정책](docs/spark-ai-platform/workflow/CI-POLICY.md)과 변경 범위별 게이트를 따른다. 불필요한 전체 회귀는 SKIPPED_BY_POLICY, 필수 검증 실패는 차단으로 기록한다.

사용자 지시(2026-12-11): 전체 CPU 회귀시험 및 운영 인증은 일반 Task PR Merge 필수 요소가 아니다. 필수 경량 CI, 변경 관련 시험 및 코드 검토는 유지하고 전체 회귀/운영 수용은 별도로 기록한다. 기존 ci.yml은 수동 실행 전용이다. 선택적 검증 미실행이나 실패를 PASS로 기록하지 않는다.

모든 소스 분석은 [문서 규약 8절](docs/spark-ai-platform/workflow/DOCUMENTATION-STANDARD.md) 및 [소스 분석 통합 인덱스](docs/spark-ai-platform/audits/source-analysis/README.md)에 따라 파트별 영구 문서에 기록하고 갱신한다.

소스 분석은 필요한 Task 내부 시점에 수행하고 기존 분석 및 근거를 삭제·요약 대체하지 않는다. task.md의 배치와 문서 규약 9절을 준수한다.

Task 종료 상태 문서를 반드시 해당 Task PR의 최종 head에서 갱신하고 최신 CI 후 통합한다. 다음 Task에 이전 완료 처리 책임을 전가하지 않는다. [Git 정책](docs/spark-ai-platform/workflow/GIT-WORKFLOW.md) 및 문서 규약 10절 적용.

## 자율 개발 및 Phase 전환
[자율 개발 판단 및 Phase 전환 검토 규칙](docs/spark-ai-platform/workflow/AUTONOMOUS-DEVELOPMENT.md)을 모든 Agent가 적용한다. 승인 범위 안의 실패·계획 차이·변경·세션 재개를 근거 기반으로 처리하며 현재 Phase 마감 시 다음 Phase 계획을 평가한다. 실제 통합/검증 후 최신 기준으로 전환 판정을 확인하고 READY일 때만 다음 child를 시작한다. 사용자 보류 및 별도 승인 게이트 유지.

## 구현 우선 및 P9 집중 검증 (2026-12-16)
[구현·검증 정책](docs/spark-ai-platform/workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용. P1~P8은 소스 구현 및 exact platform-ci/최소 핵심 관련 단위·계약·필수 안전 검증/검토, 나머지 원 시험은 명시 추적으로 P9에 이관. 기존 시험 명세/FAIL/권리·승인 및 Task ID 유지. DONE은 소스 수용 범위, SOURCE_VERIFIED/TEST_DEFERRED 별도 기록, VERIFIED/CERTIFIED 자동 승격 금지. P8.3/4는 실기 및 릴리스 준비·인계, actual 시험/승인 P9. P0.8-5.9 포함 16 체크포인트 완료/통합 전 P1 금지.

## 원본 계승·개선·확장 우선 (2026-12-18)
Spark AI Platform은 Alzeo의 기존 구현을 기술적 기반으로 하는 독립 관리 프로젝트이며 greenfield 재개발이 아니다. 기존 소스를 우선 유지·재사용·개선·확장하고 Spark Studio와 Orchestration Stack의 장점을 권리/안전 확인 후 선별 반영한다. 모든 구현 Task는 [원본 계승 우선 절차](docs/spark-ai-platform/workflow/AUTONOMOUS-DEVELOPMENT.md)의 착수·수용 판단을 거친다. 실제 파일/함수/caller/기존 시험 및 P0 SA/R/C/D/F 근거를 먼저 확인하고 기능별 재사용·차이·NEW 필요성을 기록한다. 별도 중복 관리자/실행 경로/registry/기능을 기본안으로 삼지 않는다. 기존 기능과 승인/권리/안전·단일 Runtime·회귀 조건 유지. CURRENT의 재평가 보류 우선.

2026-12-20 사용자 보강: [원본·참고 코드 재사용 및 ADAPT 규약](docs/spark-ai-platform/workflow/REFERENCE-REUSE-STANDARD.md) 필수. 모든 확장은 Alzeo와 두 참고 저장소의 실제 검증 가능한 코드·시험을 우선 탐색하여 KEEP/REUSE/ADAPT/EXTEND/NEW 순으로 판단한다. ADAPT 원본 repo@SHA/path/blob/함수, target/caller, 수정·제외 로직, 권리·시험 근거/상태를 명시한다. 적합한 코드가 없거나 정당한 차이가 있을 때만 NEW; 원본 시험의 존재 또는 보고값을 현 플랫폼 PASS로 승격하지 않는다.

2026-12-20 사용자 정정: 실제 기존 제품 caller/권한 및 남는 기능 차이의 검토 없이 신규 독립 계층·모든 Target 투영부터 구현하지 않는다. [구현 착수 보류 및 해소 절차](docs/spark-ai-platform/workflow/AUTONOMOUS-DEVELOPMENT.md) 필수. P2.2 D1~D5 보류가 앞선 재개 지시보다 우선한다. [현재 설계 재평가](docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/SOURCE-FIRST-ARCHITECTURE-HOLD.md).

2026-12-20 사용자 재강조: 확장 기능도 **설계·작성 전에** R-01/R-02/R-03 실제 원문/시험 비교와 재사용·ADAPT 선택을 기록한다. Alzeo는 완성된 운용 기반이므로 각 공개 Commit 체크포인트·Task PR·통합 상태에서 기존 실행 경로와 설정·API·데이터 호환·단일 권한을 유지하고 미완성 확장 때문에 기존 운용을 차단하지 않는다. [확장 선행 및 중간 운용 호환성 불변조건](docs/spark-ai-platform/workflow/REFERENCE-REUSE-STANDARD.md) 필수. 실제 GB10/운영 인증 및 배포는 별도 승인/검증.

2026-12-20 사용자 명시: 목표는 **Alzeo에 적용하는 누적 패치**와 같은 증분 확장이다. 새 제품/관리자/실행기/Queue/Registry를 처음부터 재개발하는 것을 기본안으로 삼지 않는다. 독립 저장소·기존 Git 이력은 보존하며 실제 배포용 patch 파일/패키징을 새로 요구하는 것은 아니다. [패치 우선 규약](docs/spark-ai-platform/workflow/REFERENCE-REUSE-STANDARD.md#alzeo-누적-패치-우선-원칙-2026-12-20) 적용.
