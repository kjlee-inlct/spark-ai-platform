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
