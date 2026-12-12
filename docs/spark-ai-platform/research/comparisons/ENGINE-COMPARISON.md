# C-03 - 엔진 및 checkpoint 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P1, P2
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| 엔진 | Alzeo | Spark Studio | Orchestration Stack |
|---|---|---|---|
| vLLM | pinned FP4-Local 등 Lane | runner/image/recipe | persistent/on-demand adaptive | 
| SGLang | GB10 최적화 Lane 및 파일 PLE | runner | compose 관측 |
| llama.cpp | GGUF/DFlash2 Lane | runner | llama-swap service |
| Ollama | 직접 지원 세부 미확인 | 세부 미확인 | compose/Ollama API |
| TensorFold | Lane | 미확인 | 미확인 |
| WebGPU/SparkRun | 범위 별도 | 지원 보고 | SparkRun import (제한) |

Adapter 계약: discover, capabilities, validate, estimate, build, observe, health, generation, stop, metrics. Recipe에는 engine/checkpoint/digest/quant/context/PLE/draft/compatibility를 분리. 같은 모델 이름이라도 tensor layout, quant, MTP, engine image/patch가 다르면 교환 가능하지 않다. NVIDIA FP4-Local과 RadixArk PLE, GGUF를 분리한다. OrcaRouter 176B와 27B Vtuber-plan 혼동 금지.
P1 첫 두 engine fixture는 실제 운영 대신 CPU/Fake에서 계약 검증, 원본 Lane 호환을 별도로 검토. [R-01](../repositories/ALZEO-ANALYSIS.md), [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md), [엔진 계약](../../contracts/ENGINE.md).

## P0.4-8 재점검 E — 최초 비교 기록 보존 (2026-12-12)
출처: 첨부 최초 DGX Spark 비교 분석 export 및 앞선 R/D 복원 기록. HISTORICAL_REVIEW 또는 DESIGN_PROPOSED(제안), 명시된 원본 수치는 UPSTREAM_REPORTED. 신규 상세 분석·시험·채택 결정 없음.

최초 첨부 5.1절에서 축약된 지원 비교를 복원한다. O는 당시 기능 관측이며 모든 모델/레시피의 호환성 보장이 아니다.

| 영역 | Orchestration | Studio | Alzeo |
|---|---|---|---|
| Custom Docker | 유리 | 유리 | 별도 Lane 통합 필요 |
| NVFP4 / GGUF | O / O | O / O | O / O |
| MTP/DFlash2 | O | 레시피 의존 | O |
| PLE offload | 전용 launcher 존재(최초 기록) | 레시피 의존 | 전용 Lane |
| SparkRun | 변환 | 직접 연동 | 일부 레시피 활용 |

Orchestration의 launcher 존재는 실제 PLE 파일 backend 호환이나 시험을 뜻하지 않으며 세부는 위 기존 표 및 R-03의 미확인 상태 유지. Alzeo Ollama는 최초 기록상 기본 Lane 없음, 별도 통합 가능성 미확인. 체크포인트·엔진별 상세 검증은 P1/P2.
