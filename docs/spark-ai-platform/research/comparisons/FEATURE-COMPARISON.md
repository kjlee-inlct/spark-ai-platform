# C-02 - 기능 및 채택 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.6, P0.7
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| 기능 | Alzeo | Spark Studio | Orchestration Stack | 목표 |
|---|---|---|---|---|
| 설치/서비스/버전 pin | 강점 | 개발용 엔진 이미지 | Compose | Alzeo 보존 |
| 모델 전환 | 수동 단일 주 Lane | UI/runner | request-driven swap | 단일 Runtime |
| GPU admission/pin | 사전검증·Lane 조건 | memory guard | lease/priority/pin | 독립 구현 |
| PLE/ATS | 세부 GB10 경로 | 일반 엔진 가드 | adaptive 추정 | Alzeo 근거+자원 계약 |
| API | native OpenAI/Anthropic | engine endpoint | LiteLLM/Ollama | 통합 Gateway |
| Recipe/registry | pin/Lane | Forge/Registry | SparkRun import | 안전한 범용 Recipe |
| Benchmark | 운영 실측 | 자동 비교/Tool Eval | resource 관측 | 동일 workload/품질 |
| Agent Lab/Auto-Fix | 일부 client/agent | 강점 | 미확인 | 격리 제안 |
| UI/설치 프로파일 | Cockpit | R&D UI | 주로 API/구성 | 역할별 UI |
| 인증/권한 | auth/sudoers | 기본 auth 없음 | socket/프록시 | fail-closed |

이는 초기 기능 조사 결과이지 완전한 feature support 인증이 아니다. 세부 근거는 R 문서 및 C-03~C-10, 실제 도입 결정 및 후속 Task는 [D-02](../decisions/FEATURE-ADOPTION-MATRIX.md).

## P0.4-8 재점검 E — 최초 비교 기록 보존 (2026-12-12)
출처: 첨부 최초 DGX Spark 비교 분석 export 및 앞선 R/D 복원 기록. HISTORICAL_REVIEW 또는 DESIGN_PROPOSED(제안), 명시된 원본 수치는 UPSTREAM_REPORTED. 신규 상세 분석·시험·채택 결정 없음.

최초 첨부 10절의 목적별 정성 평가(5점 척도)는 다음과 같다. 실제 측정이나 현재 채택 확정 점수가 아니다.

| 평가 항목 | Orchestration | Studio | Alzeo |
|---|---:|---:|---:|
| 멀티 모델 자동 전환 | 5 | 2 | 3 |
| API 통합/라우팅 | 5 | 3 | 4 |
| 커스텀 레시피 유연성 | 5 | 5 | 3 |
| 개발/오류 분석 | 3 | 5 | 3 |
| 성능 최적화 도구 | 3 | 5 | 4 |
| GB10 특화 운영 | 4 | 4 | 5 |
| 모델 재현성 설계 | 3 | 3 | 5 |
| 기본 보안 설계 | 3 | 1 | 4 |
| Flash-Next 자료 가치 | 4 | 3 | 5 |

이 표는 [D-01](../decisions/BASE-PROJECT-SELECTION.md)의 별도 가중 선정표와 구분한다. 최초 첨부 8절의 P0/P1/P2 우선순위는 이전 OrcaRouter/Blazux 환경 관점의 평가로, 현재 독립 플랫폼의 Phase/Task 번호와 무관하다. 현 Task 순서 변경 없음.

## 세 프로젝트 융합 수용 (2026-12-28, GOV-03)
[필수 Phase 종료 융합 수용 기준](../../workflow/PHASE-FUSION-ACCEPTANCE.md) 적용. 최초 비교 9축의 강점 외곽선 확장을 목표로 당초 Phase 요구 대비 실제 원본/참조 코드 활용·제품 연결·보존/증분·검증 및 미달을 별도 판정한다. 정성 비교 점수·계획·기존 소스 수용을 실제 융합 PASS로 간주하지 않는다. P1/P2 기존 종료·시험 이력 유지.
