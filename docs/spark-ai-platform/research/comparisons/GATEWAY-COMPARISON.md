# C-06 - Gateway 및 API 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P4
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| 항목 | Alzeo | Spark Studio | Orchestration Stack |
|---|---|---|---|
| 외부 API | proxy 30001 | dashboard 7860, engine endpoint /api/engine/v1 | LiteLLM 14000, Ollama 11434 |
| 내부 engine | loopback 30000 | runner별 경로 | swap 28080, persistent 18000/19000 (문서) |
| 인증 | OpenAI/Anthropic auth, cockpit code/key | 기본 없음 | 구성별 검증 필요 |
| 보호 | auth before body, SSE, disconnect abort, prompt/KV/logprob guard | watchdog | admission/priority hooks |

Native proxy를 기본으로 보존/범용화. OpenAI, Anthropic, Ollama protocol adapter, streaming SSE/error format, request cancellation, auth/rate limit, model capabilities, prompt/KV ceiling. 서비스별 엔진 endpoint는 loopback/internal, gateway 우회 금지. Gateway가 lease를 취득/해제하며 exactly-once release를 검증. 선택적 LiteLLM 통합도 단일 Runtime Authority 유지. OpenWebUI 등 OpenAI /v1 및 Ollama 호환은 별개 계약.
[R-01](../repositories/ALZEO-ANALYSIS.md), [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md), [Gateway 계약](../../contracts/GATEWAY.md).
