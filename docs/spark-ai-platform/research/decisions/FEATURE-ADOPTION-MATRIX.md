# D-02 - 기능 채택 및 Task 추적표

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.6, P0.7, P1~P8
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| ID | 기능 | 원본/비교 | 채택 방향 | Task 및 검증 |
|---|---|---|---|---|
| F01 | Lane/Installer/Engine | Alzeo, [C-03](../comparisons/ENGINE-COMPARISON.md) | 호환 adapter | P1/P8: fixture/설치·복구 |
| F02 | resource/PLE/ATS | Alzeo + 독립 adaptive, [C-04](../comparisons/RESOURCE-MANAGEMENT-COMPARISON.md) | fixed/adaptive/profiled | P2: stale/pressure/ATS/storage |
| F03 | lifecycle/journal/ownership | Alzeo, [C-05](../comparisons/ORCHESTRATION-COMPARISON.md) | 단일 관리자 | P3: crash/race/release |
| F04 | admission/priority/pin/TTL | Orchestration 설계 참조, C-05 | 독립 구현 | P3: fairness/cancel/lease |
| F05 | native gateway | Alzeo, [C-06](../comparisons/GATEWAY-COMPARISON.md) | OpenAI/Anthropic/Ollama adapter | P4: auth/SSE/guard |
| F06 | LiteLLM/llama-swap | 공식 upstream, C-06/C-05 | 선택적; 제2 권한 금지 | P3/P4: adapter/ownership |
| F07 | Forge/Registry/Recipe/import | Spark Studio + 설계 참조, [C-07](../comparisons/RECIPE-REGISTRY-COMPARISON.md) | 안전 schema/activation | P1/P5: digest/negative/crash |
| F08 | Bench/Tool Eval/Agent Lab | Alzeo+Studio, [C-08](../comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C-09](../comparisons/BENCHMARK-COMPARISON.md) | 격리된 개발 도구 | P6: workload/quality |
| F09 | Auto-Fix/Optimizer | Studio, C-08 | proposal-only/rollback | P6: isolation/regression |
| F10 | Cockpit/CLI/Profile | Alzeo+Studio, C-08 | 역할별 UI | P7: auth/role/CSRF |
| F11 | Doctor/recovery/cleanup | Alzeo+Studio, [C-10](../comparisons/SECURITY-COMPARISON.md) | 읽기 전용 진단 및 소유권 복구 | P0.4/P2/P8: ownership/rollback |
| F12 | 원본 설치/안전·release | Alzeo, C-10 | 운영 검증 별도 | P8: 승인/복구/실기 |

미채택: 세 실행 관리자 동시 제어, unlicensed source 복사, 무조건적 upstream merge, 무제한 shell/host 권한, 모델 동시 실행 보장, 전체 weight 다운로드, 성능 단일 수치로 품질 인증. 단계·시험은 계획이며 실제 완료가 아님. [기존 통합 매트릭스](../../INTEGRATION-MATRIX.md)와 P0.6/P0.7에서 정합화.
