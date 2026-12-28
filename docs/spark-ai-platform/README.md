# Spark AI Platform — 독립 프로젝트 개발 문서

[원본·참고 코드 재사용·ADAPT 규약](workflow/REFERENCE-REUSE-STANDARD.md) — 확장 포함 모든 Task의 필수 개발 판단.

최신 작업 상태는 [CURRENT](workflow/CURRENT.md), [정식 Task](../../task.md), [실제 구현 상태](IMPLEMENTATION-STATUS.md) 및 원격 PR을 기준으로 한다. P1/P2 소스 수용 이력과 융합 수용 CHANGE_REQUIRED를 구분한다. [전체 영구 문서 감사](audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md); 기존 상태 요약의 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/fc073a65dca0e03c231d900e782096a30a7e209e/docs/spark-ai-platform/README.md) 보존.

이 디렉터리는 Alzeo 기반 확장 프로젝트의 규범 문서다. Alzeo 기존 코드 및 기능이 개발 출발점이며 Spark Studio/Orchestration Stack은 선택적 참고·통합 대상이다. 루트 README와 기존 docs의 계승 자료, 기존 동작 및 저작권 고지를 보존한다. [원본 계승 우선 절차](workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)를 따른다. 원본 기능 설명은 신규 플랫폼 검증 완료를 뜻하지 않는다.

| 문서 | 역할 |
|---|---|
| [PROJECT-VISION](PROJECT-VISION.md) | 목표, 범위, 제품 방향 |
| [ARCHITECTURE](ARCHITECTURE.md) | 책임 경계와 통합 구조 |
| [PROJECT-ROADMAP](PROJECT-ROADMAP.md) | 단계별 구현 및 수용 조건 |
| [BASELINE-AUDIT](BASELINE-AUDIT.md) | 확인된 Git 기준선 및 감사 과제 |
| [SOURCE-PROVENANCE](SOURCE-PROVENANCE.md) | 외부 출처 및 코드 재사용 정책 |
| [THIRD-PARTY-LICENSES](THIRD-PARTY-LICENSES.md) | 라이선스 감사 |
| [UPSTREAM-POLICY](UPSTREAM-POLICY.md) | 브랜치 및 동기화 규칙 |
| [DEVELOPMENT-RULES](DEVELOPMENT-RULES.md) | 변경, 검증, 운영 승인 |
| [IMPLEMENTATION-STATUS](IMPLEMENTATION-STATUS.md) | 실제 진행 상태 |
| [SESSION-HANDOFF-PROMPT](SESSION-HANDOFF-PROMPT.md) | 다음 세션 진입점 |
| [Recipe](contracts/RECIPE.md), [Engine](contracts/ENGINE.md), [Runtime](contracts/RUNTIME.md) | 실행 계약 초안; [Engine 확장성 ADR](adr/ADR-0005-ENGINE-EXTENSIBILITY.md) |
| [Resource](contracts/RESOURCE.md), [Gateway](contracts/GATEWAY.md), [Orchestration](contracts/ORCHESTRATION.md) | 운영 계약 초안 |
| [Integration matrix](INTEGRATION-MATRIX.md) | 원본 기능별 통합 계획 |

규범 문서 간 충돌 시 운영 안전성 및 명시적 승인 경계가 우선한다. 최신 [권리 게이트](audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [융합 수용](workflow/PHASE-FUSION-ACCEPTANCE.md), [패치 우선](workflow/REFERENCE-REUSE-STANDARD.md), [P9 이관 정책](workflow/IMPLEMENTATION-VALIDATION-POLICY.md)이 초기 제안/역사 기록보다 우선한다. 기존 요구와 권리·실패를 삭제하거나 축소하지 않는다. 변경 시 관련 계약·상태·인수인계를 같은 커밋에 갱신한다.

## Agent-independent workflow
Start at [AGENTS.md](../../AGENTS.md), [agent.md](../../agent.md), [rules.md](../../rules.md), [task.md](../../task.md), [CURRENT](workflow/CURRENT.md) and [implementation plans](plans/README.md). [Session log](workflow/SESSION-LOG.md) records evidence.

[Git workflow](workflow/GIT-WORKFLOW.md) is the normative branch discovery, commit and PR policy.

[Task branch and PR routing](workflow/TASK-BRANCH-PR-MAP.md) reserves names and PR targets; actual state must be verified live.

[상시 문서 생성·갱신 규약](workflow/DOCUMENTATION-STANDARD.md) 및 [문서 템플릿](workflow/DOCUMENT-TEMPLATE.md): 모든 Agent의 지속적 문서 관리 기준.

[CI 정책](workflow/CI-POLICY.md), [시험 규약](workflow/TESTING-STANDARD.md), [검증 게이트](workflow/VERIFICATION-GATES.md), [기존 CI 감사](audits/LEGACY-CI-REVIEW.md).

[P0.2 소스 인벤토리](audits/SOURCE-INVENTORY.md) 및 [재사용 매트릭스](audits/REUSE-REFACTOR-MATRIX.md): 입력 SHA 기준 파일 목록과 초기 분류. [P1~P2.2 실제 구현 재평가](audits/P1-P2.2-SOURCE-REUSE-REASSESSMENT.md): 누적 코드/원본 및 보완 추적.

[소스 분석 통합 인덱스](audits/source-analysis/README.md): 기능 파트별 영구 분석 문서의 단일 진입점. 분석 작성·갱신 규칙은 문서 규약 8절.

[Git 이력 및 기준선 일치 감사](audits/GIT-HISTORY-PARITY.md): 원격 ref/tree 대조 및 로컬 검증 제약.

[P0.2 분석 마감 및 변경 검토](audits/P0.2-CLOSURE.md): 검토 범위, 보존 근거 및 후속 연결.

[외부 저장소 비교 분석 통합 인덱스](research/README.md): 최초 세 원본 저장소의 상세 조사, 기능별 비교, 선정/채택/재사용 판단 및 후속 검증. 현재 개발 저장소의 SA 분석과 구분한다.

초기 외부 비교 연구의 영구 복원 업무: [P0.4-8](plans/P0.4-safety-audit/implement_plan.md). 후속 정밀 검증은 기존 P0.5 이후 계획에 따른다.

## P0.4 감사 산출물
[종료 계획](plans/P0.4-safety-audit/implement_plan.md), [설치 감사](audits/INSTALLER-AUDIT.md), [실행 소유권 감사](audits/RUNTIME-OWNERSHIP-AUDIT.md), [보안 감사](audits/SECURITY-AUDIT.md), [위험 등록부](audits/RISK-REGISTER.md) 및 [재사용·재설계 매트릭스](audits/REUSE-REFACTOR-MATRIX.md). 문서 수용은 위험 해결이나 실기 인증이 아니다.


## P0.6 설계 산출물
[종료 근거](audits/P0.6-CLOSURE.md). [Lane 지도](audits/LANE-CONTRACT-MAP.md), [호환 Adapter/제어권 지도](audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [ADR-0001](adr/ADR-0001-ALZEO-BASE.md)~[ADR-0004](adr/ADR-0004-NATIVE-GATEWAY.md), [migration/rollback 설계](plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md). 목표 설계 수용 범위이며 실제 제품·운영 미인증.

## Phase 0 최종 점검 및 후속 계획
[P0.8 실행 계획](plans/P0.8-phase-closure/implement_plan.md): P0.1~P0.7 종합 점검, P1~P8 구현 및 P9 집중 검증 상세 계획(-5.1~5.9, 전체 16단계) 및 P1 착수 게이트. P0.7의 P1 기술 설계 결과를 재사용한다. P0.7 이후 실행했으며 기존 감사 근거 및 승인 경계를 보존한다. [P0.8 최종 평가](plans/P0.8-phase-closure/P0.8-FINAL-EVALUATION.md), 실제 통합/READY 전 P1 금지.

## 문서 크기 및 분할 관리
[문서 규약](workflow/DOCUMENTATION-STANDARD.md), [정리 현황](workflow/DOCUMENT-SIZE-REGISTER.md), [P0.5 외부 감사 인덱스](audits/EXTERNAL-SOURCE-AUDIT.md), [Task별 세션 로그](workflow/SESSION-LOG.md). 기존 상세 근거와 과거 상태는 분할 문서에서 조회한다.

[구현 우선 및 집중 검증 정책](workflow/IMPLEMENTATION-VALIDATION-POLICY.md): P1~P8 소스 수용/필수 최소 검사, 원 상세 시험은 P9.1~6에서 집중 실행. [P9 상위 계획](plans/P9-validation/implement_plan.md). 별도 실기·운영 승인 유지.

## Phase 1 Core 소스 종료 평가
[종료 평가](audits/P1-CLOSURE.md): 기존 Alzeo 계승, Recipe/Engine/Legacy/Core 수용의 실제 관련 검증 및 29그룹/242 의미 Variant P9 이관; 체크 6 계획 평가와 통합 전 P1 DONE/P2 READY 아님.

## 세 프로젝트 융합 수용 (2026-12-28, GOV-03)
[필수 Phase 종료 융합 수용 기준](workflow/PHASE-FUSION-ACCEPTANCE.md) 적용. 최초 비교 9축의 강점 외곽선 확장을 목표로 당초 Phase 요구 대비 실제 원본/참조 코드 활용·제품 연결·보존/증분·검증 및 미달을 별도 판정한다. 정성 비교 점수·계획·기존 소스 수용을 실제 융합 PASS로 간주하지 않는다. P1/P2 기존 종료·시험 이력 유지.
