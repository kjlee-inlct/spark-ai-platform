# 외부 저장소 비교 분석 통합 인덱스

- 상태: ACTIVE / SOURCE_ONLY / P0.4-8 문서 복원 DONE; 상위 P0.4 문서 감사 8/8 DONE
- 관련 Task: P0.5, P0.6, P0.7 및 P1~P8
- 현재 프로젝트의 선택 기준선: Alzeo d4d82c196e378133670f1c8825537845974c0ce5.
- 이번 문서 복원 입력 프로젝트 SHA: 7693f5dfb2adb450e87d71d48d89f6493e10628f. 당시 P0.4 기존 감사 범위 및 Merge 보류 유지 (역사적 기록).

## 근거 구분 및 출처
HISTORICAL_REVIEW는 최초 대화의 저장소 메타데이터, README/tree/선별 소스 검토를 복원한 기록이다. 당시 원시 응답 전체와 외부 commit/blob SHA, 정확한 줄 범위가 남아 있지 않은 부분은 재구성한 요약이며 완전한 소스 감사가 아니다. UPSTREAM_REPORTED는 원본 문서의 수치/지원 주장으로 실제 시험 재현이 아니다. METADATA_VERIFIED는 이번 조회의 GitHub 메타데이터만 의미한다. DESIGN_PROPOSED는 신규 플랫폼 선택/후보, TEST_VERIFIED는 실제 시험 근거가 있을 때만 사용한다. 모든 외부 수치에 대해 이번 실제 실행은 NOT_RUN. 최초 분석과 신규 조회를 동일 revision으로 간주하지 않는다.

| 원본 | 이번 확인 default HEAD (METADATA_VERIFIED) | 라이선스 메타데이터 | 조회 시 stars/forks |
|---|---|---|---|
| [Alzeo](https://github.com/hasso5703/alzeo) | 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 | MIT | 299/28 |
| [Spark Studio](https://github.com/TheAwaken1/Spark-Studio) | 6062680394b43e487a175c55c877350929fad2b6 | MIT | 72/13 |
| [Orchestration Stack](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama) | eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd | null (미확인) | 48/12 |

위 HEAD는 2026-12-12 조회값일 뿐 최초 분석 소스의 SHA를 증명하지 않으며 도입 승인도 아니다. Alzeo 기준선은 현재 upstream HEAD와 다르다. 라이선스 원문 및 외부 파일별 근거는 P0.5에서 검증한다. GitHub 공개 여부만으로 코드 재사용 권한을 부여하지 않는다.

## 원본별 분석
| ID | 문서 | 범위 |
|---|---|---|
| R-01 | [Alzeo](repositories/ALZEO-ANALYSIS.md) | 설치, Lane, PLE, 운영 관리, API, benchmark |
| R-02 | [Spark Studio](repositories/SPARK-STUDIO-ANALYSIS.md) | Forge, Registry, 엔진, AI Lab, 복구 |
| R-03 | [Orchestration Stack](repositories/ORCHESTRATION-STACK-ANALYSIS.md) | LiteLLM, llama-swap, GPU admission, adaptive memory |

## 기능별 비교
| ID | 문서 | 연계 |
|---|---|---|
| C-01 | [아키텍처](comparisons/ARCHITECTURE-COMPARISON.md) | P0.6/P1/P3 |
| C-02 | [기능](comparisons/FEATURE-COMPARISON.md) | P0.6/P0.7 |
| C-03 | [엔진](comparisons/ENGINE-COMPARISON.md) | P1 |
| C-04 | [자원 관리](comparisons/RESOURCE-MANAGEMENT-COMPARISON.md) | P2 |
| C-05 | [오케스트레이션](comparisons/ORCHESTRATION-COMPARISON.md) | P3 |
| C-06 | [Gateway](comparisons/GATEWAY-COMPARISON.md) | P4 |
| C-07 | [Recipe/Registry](comparisons/RECIPE-REGISTRY-COMPARISON.md) | P5 |
| C-08 | [개발 도구](comparisons/DEVELOPMENT-TOOLS-COMPARISON.md) | P6/P7 |
| C-09 | [Benchmark](comparisons/BENCHMARK-COMPARISON.md) | P6 |
| C-10 | [보안/운영](comparisons/SECURITY-COMPARISON.md) | P0.4/P7/P8 |

## 판단 근거
| ID | 문서 |
|---|---|
| D-01 | [기반 프로젝트 선정](decisions/BASE-PROJECT-SELECTION.md) |
| D-02 | [기능 채택 추적표](decisions/FEATURE-ADOPTION-MATRIX.md) |
| D-03 | [소스 재사용 후보](decisions/SOURCE-REUSE-CANDIDATES.md) |
| D-04 | [통합 전략](decisions/INTEGRATION-STRATEGY.md) |

## 관리 경계
이 영역은 외부 저장소 비교 연구의 단일 탐색 지점이다. 현재 개발 저장소의 실제 파일/함수 분석은 [SA 인덱스](../audits/source-analysis/README.md), 채택 요약은 [통합 매트릭스](../INTEGRATION-MATRIX.md), 출처 및 라이선스 승인 근거는 [출처](../SOURCE-PROVENANCE.md)와 [라이선스](../THIRD-PARTY-LICENSES.md), 규범 설계는 [아키텍처](../ARCHITECTURE.md) 및 후속 ADR/계약이 담당한다. 연구 문서는 계약이나 구현 완료를 의미하지 않는다. 상세 기록은 날짜·revision·범위별로 추가하고 삭제하거나 덮어쓰지 않는다.

## 후속 확인
P0.5에서 정확한 external SHA/라이선스/파일별 근거를 확보하고 P0.6에서 비교 및 ADR을 정합화한다. P0.7에서 채택 항목의 Task/계약/검증 연결을 확인한다. P1~P8에서 관련 C/D 및 SA 근거를 필요한 시점에 재검토한다. 이번 복원은 P0.4의 기존 단계 수용, 완료 상태, Merge 보류 및 P0.5 착수 보류를 변경하지 않는다.

## 기존 연구 상세 이력 분할 (2026-12-18)
[원문 이력 01](RESEARCH-INDEX-HISTORY-01.md) — 입력 16eb1c289d3da40c2ae50e2a98ba1bc149716c8f, blob ded828e31b6ce46867e36e009fed705f6256ceb0, 원문 L54~EOF(11613 bytes) 동일 폴더로 그대로 이동, prefix+tail 원문 16296 bytes 재결합 EXACT. 이하 기존 제목은 링크/anchor 연속성 유지용이며 세부 근거는 원문 이력 파일에 보존. 기존 판단·권리/검증 상태 변경 없음.

## P0.4-8 업무 등록 (2026-12-12)
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

## P0.4-8 재점검 A (2026-12-12)
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

### 원본 선별 재조회
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

### 보존성 재점검 중 발견한 누락 후보
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

## P0.4-8 재점검 B~E 및 수용 근거 (2026-12-12)
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

### 원격 보존성 검증
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

### 기존 Task 연계 확인 및 해석 보완
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

## 상위 감사 종료 상태 (2026-12-13)
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

## 외부 저장소 지속 갱신 관리 (2026-12-15 사용자 요청)
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

## 원본 보존 근거 보강 (2026-12-15)
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

## P0.8-1 신규 원본 관측 (2026-12-15)
[해당 원문 이력](RESEARCH-INDEX-HISTORY-01.md).

## 최신 연구/계승 진행
2026-12-18 5R-2B4 [P8](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P8-RELEASE.md)/[P9](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md): 68/72 일치·4 현재 delta 대조, 계획 범위 완료. 권리/차단 유지. 다음 5R-3.

2026-12-18 [5R-3 종합 판정](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R3-DISPOSITION.md) DONE: 37/37 후속 계획, 175/179 project·28/28 external 고정 참조 일치/4 delta 대조. 5B-1 exact CI 50235248135 SUCCESS. 실제 외부 채택 없음, R-03 차단/ds4 DEFER, 5B-2 한정 READY.

2026-12-20 [P1~P2.2 참고 코드 재평가](../audits/P1-P2.2-SOURCE-REUSE-REASSESSMENT.md): R-02 기존 pin 실제 원문 및 R-03 보존 pin 선별 소스·시험 재확인. ADAPT 후보별 원본/target/차이·검증/권리를 P1/P2 상세에 보강. R-03 G7/R09/B02 차단 유지, 실제 코드 채택·시험 NOT_RUN.
