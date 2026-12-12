# C-09 - 벤치마크 관측 수치 및 비교 조건

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P6
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 최초 분석에서 보존한 upstream 보고값
Alzeo `docs/flash-local-lane.md`의 2026-10-19/20 ASUS GX10 비교로 기록된 값. UPSTREAM_REPORTED, 이번 실측 NOT_RUN, 정확한 원본 revision/측정 스크립트 및 개별 조건은 재확인 필요. 서로 다른 checkpoint 및 quantization이므로 엔진 자체 우열의 통제된 비교가 아니다.

| 항목 | SGLang Flash | vLLM FP4-Local |
|---|---:|---:|
| checkpoint 크기 (GB) | 135.3 | 102.3 |
| weight 메모리 (GiB) | 81.31 | 70.32 |
| KV token pool / dtype | 467328 BF16 | 921090~984833 FP8 |
| context | 262144 | 262144 |
| 단일 decode tok/s | 43.8 | 47.4 |
| 동시 8 요청 aggregate tok/s | 123.7 | 106.6 |
| 32K prefill tok/s | 1617 | 2141 |
| 100K prefill tok/s | 1638 | 2079 |
| available GiB | 9.2~12.1 | 16.6~19 |
| 후속 boot | 12~15분 | 5.5분 |
| GSM8K (%) | 97.49 | 97.64 |
| HumanEval (%) | 96.95 | 98.17 |

원본 README/문서의 별도 보고값: GGUF 약 69.4 tok/s code; Qwen4 35B SGLang 118, 27B 74.1~77.4, Flash SGLang 47.9 code, Nemotron Bolt 140, Super 69.5 tok/s. workload/context/quant/동시성 일치 여부 미확인; 이 값들을 단일 순위로 합치지 않는다.

## 세 프로젝트 평가 방법 비교
Alzeo는 실기 운영 문서와 bench 수치, Spark Studio는 자동 benchmark 및 optimize rollback/Tool Eval, Orchestration Stack은 adaptive 자원 추정과 admission 정책 중심. Spark Studio/Orchestration Stack의 동일 조건 실기 수치는 초기 기록에서 확보되지 않았다. 
신규 P6에서는 model/checkpoint/engine/image/quant/draft/context/prompt corpus, seed, concurrency, temperature, warmup, 반복 횟수, TTFT, prefill/decode, aggregate TPS, p50/p95 latency, peak memory/available, error/quality/tool-call success, rollback 및 stability를 고정 기록. 성능이 높아도 품질/안정성 하락이면 자동 채택하지 않는다. 
[R-01](../repositories/ALZEO-ANALYSIS.md), [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md).

## P0.4-8 재점검 E — 최초 비교 기록 보존 (2026-12-12)
출처: 첨부 최초 DGX Spark 비교 분석 export 및 앞선 R/D 복원 기록. HISTORICAL_REVIEW 또는 DESIGN_PROPOSED(제안), 명시된 원본 수치는 UPSTREAM_REPORTED. 신규 상세 분석·시험·채택 결정 없음.

최초 첨부 4.3/4.5절의 기존 누락 보고값 복원: Kolibri-1 78B(vLLM) 48.0, Ornith 1.5 122B(vLLM) 42.2~42.4, LFM2.5 24B-A2B(SGLang) 102.2, LFM3 1.7B(vLLM) 90.7, Inkling 2 Mini(SGLang) 62.6, Qwen4 35B-A3B FP8(TensorFold) 135.2, Cyber-Frost 35B FP8(TensorFold) 144.1 tok/s. 역사적 upstream 보고값이며 이 수치들의 exact revision/workload 재조회는 미완료. 단일 순위 금지.
Flash 비교 표의 PLE 47.7/26.8 GiB는 [R-01](../repositories/ALZEO-ANALYSIS.md) 재점검 C에서 원본 L31 재확인. 원본 L40의 GSM8K 1314문제, temperature 0, 동시 8개 조건에서 132.1/114.6 tok/s, 2297/2765초 및 HumanEval 164문제 pass@1 159/161개(L41) 보고값도 함께 기록한다. 원본 측정과 독립 재현은 구별하며 P6 상세 벤치마크 미수행.
