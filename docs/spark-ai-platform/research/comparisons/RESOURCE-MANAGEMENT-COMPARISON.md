# C-04 - GB10 메모리·PLE·자원 관리 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P2
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| 항목 | Alzeo | Spark Studio | Orchestration Stack |
|---|---|---|---|
| 메모리 추정 | 실측 Lane별 설정/guard | prelaunch guard | checkpoint/config/MemAvailable 기반 |
| 운영 관측 | PLE/ATS, RSS/allocator 사례 | hostinfo/vitals/watchdog | headroom/admission |
| OOM 대응 | preflight, 실패 진단 | OOM score/stop/wait/override | tier/exclusive/lease |
| PLE | ATS 파일 기반 및 로컬 NVFP4 | 세부 미확인 | 세부 미확인 |

GB10 128 GB unified memory는 별도 GPU VRAM처럼 취급하면 과다할당 가능. cgroup RSS와 cudaMalloc 구분, file PLE resident/page cache, transient 25~40 GB 보고, OS/외부 작업 여유, 관측 신선도, 예상치 오차를 분리. SGLang 47.7 GiB sparse 파일(실제 디스크/메모리 별개), vLLM local 26.8 GiB PLE, ATS gate를 engine-specific으로 적용. 초기 adaptive launcher .55~.92/4 GiB safety/6.3 overhead/117.81 ceiling은 특정 설정 관측이지 보편 공식이 아님. 실제 pressure/release 조건은 별도 측정.
고정(Fixed), 추정(Adaptive), 실측(Profiled) 정책 및 명시적 override 승인. stale/unknown observation fail closed; disk/inode, PLE ATS, 보호 외부 자원, owner identity 확인. 테스트: stale sample, pressure, release failure, external owner, estimate exceeded, ATS unsupported. 
[R-01](../repositories/ALZEO-ANALYSIS.md), [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md), [자원 계약](../../contracts/RESOURCE.md).

## P0.4-8 재점검 E — 최초 비교 기록 보존 (2026-12-12)
출처: 첨부 최초 DGX Spark 비교 분석 export 및 앞선 R/D 복원 기록. HISTORICAL_REVIEW 또는 DESIGN_PROPOSED(제안), 명시된 원본 수치는 UPSTREAM_REPORTED. 신규 상세 분석·시험·채택 결정 없음.

최초 첨부 4.6절의 메모리 설정 보고값 추가: Nemotron Bolt vLLM .70, Nemotron Super VL vLLM .75. 기존 27B native .50/1M .76, Flash SGLang .85, FP4-Local vLLM .80과 함께 모델별 관측으로만 사용한다. 동일 설정을 다른 모델에 적용할 근거 없음.

최초 통합 제안 8절의 10개 자원 영역: weight 크기(Orchestration), KV 추정(Orchestration), draft/speculative(Alzeo), PLE/page cache(Alzeo), CUDA graph/autotuner(Alzeo), OOM 우선순위(Studio), 종료 후 메모리 안정화(Orchestration), 실시간 관측(세 원본), admission(Orchestration), 장애 감지/recovery(Alzeo). 이는 책임 분리 제안이며 신규 정책이나 측정 완료가 아니다. launcher 입력·제약의 선별 대조는 R-03 재점검 C에 연결, P2 상세 분석 유지.
