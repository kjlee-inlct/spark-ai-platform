# D-01 - Alzeo 기반 선정 근거

**최신 실행 해석(GOV-04):** 아래 초기 제안/비교표는 HISTORICAL_REVIEW 또는 목표 설계 이력. [ADR-0001](../../adr/ADR-0001-ALZEO-BASE.md), [원본·참고 재사용](../../workflow/REFERENCE-REUSE-STANDARD.md), [Phase 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md), [G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [P9 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md)이 우선한다. 독립 저장소는 Alzeo 누적 패치 기반이며 greenfield 또는 F04/R09 독립 구현 강제를 뜻하지 않는다. 참조 원문/권리/실제 caller를 우선; R-03 G7 차단 유지. 초기 P8 실기/운영 수용 표현은 P8 준비와 별도 승인 P9 실제 실행으로 구분한다. 원래 F/Task/시험/표는 보존.

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.6
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 배경
사용자 요구는 세 프로젝트의 장점을 병합한 완전히 새로운 독립 프로젝트(기존 OrcaRouter/Blazux 작업의 후속 아님). 단일 GB10 128GB 우선, 기능의 출처·운영 안전·개발 도구를 함께 고려.
| 대안 | 장점 | 선택하지 않은 이유/보완 |
|---|---|---|
| Alzeo 계승 | GB10 Lane, PLE/ATS, 설치/서비스·인증·실측 및 시험 | Lane 결합과 자동 오케스트레이션 추상화 필요 |
| Spark Studio 기반 | 개발자 UI, Forge/Registry, 실험/Agent/bench | 운영/인증/권한 경계 및 GB10 운영 성숙도 추가 검토 |
| Orchestration Stack 기반 | API admission 및 on-demand 모델 | 라이선스 미확인, 운영 제어권/권한 및 안전 검증 부담 |
| 세 전체 합병 | 기능 빠른 결합 가능성 | 다중 제어권 및 충돌, 라이선스·회귀 부담 |

## 결정
Alzeo Git 이력과 MIT notice를 보존하는 독립 저장소 선택(사용자 실제 생성/브랜치 완료). 기준선 d4d82c196e378133670f1c8825537845974c0ce5, main/기준선 보호 및 develop 통합. Spark Studio 개발 기능은 라이선스 감사 후 필요한 것만, Orchestration Stack은 독립 구현의 설계 참조. 공식 LiteLLM/llama-swap 연동은 선택적. 
이 문서는 최초 선정 근거의 기록이지 신규 ADR 승인 또는 전체 라이선스 감사 완료가 아니다. P0.6 정식 ADR과 연결하고 변경 시 기존 결정 보존. [C-01](../comparisons/ARCHITECTURE-COMPARISON.md), [D-03](SOURCE-REUSE-CANDIDATES.md).

## P0.4-8 재점검 B — 최초 선정 평가 복원 (2026-12-12)
출처: 첨부 DGX Spark 비교 분석 export, 2026-12-11 13:49 응답, 1절. HISTORICAL_REVIEW / 정성 평가이며 실기 측정이 아니다.

| 평가 항목 | 가중치 (%) | Orchestration | Studio | Alzeo |
|---|---:|---:|---:|---:|
| 소프트웨어 확장성 | 15 | 4.0 | 4.5 | 4.0 |
| GB10 최적화 | 15 | 4.0 | 3.5 | 5.0 |
| 운영 안정성 설계 | 15 | 3.5 | 3.0 | 4.5 |
| 소스 구조 | 10 | 3.0 | 4.0 | 4.5 |
| 테스트 체계 | 10 | 3.0 | 4.0 | 5.0 |
| 모델 관리 유연성 | 10 | 5.0 | 5.0 | 3.0 |
| API/Gateway | 10 | 5.0 | 3.0 | 4.0 |
| UI/편의성 | 5 | 2.0 | 5.0 | 4.5 |
| 라이선스 명확성 | 5 | 1.0 | 5.0 | 5.0 |
| 개발 지속성 | 5 | 5.0 | 2.5 | 5.0 |
| 합계 (100점 환산) | 100 | 74.5 | 77.5 | 88.0 |

재계산: sum(weight_percent * score / 5), 세 값 모두 첨부 원래 합계와 일치. 가중치나 평가 기준의 객관성/현재 타당성까지 검증한 것은 아니다. 기존 선정 변경 없음.
초기 대안: 일반 Fork는 upstream 추적 편의와 장기 충돌 부담, 완전 신규 구현은 구조 자유도와 검증 기능 재개발 부담, 이력 보존 독립 저장소는 두 장점을 절충하되 선별 upstream 변경 관리가 필요. Alzeo의 실제 generation 검증, PLE/ATS, 인증 Cockpit, 부팅 상태와 장애 감지, 설치·갱신·제거 및 CI가 고비용 운영 기반이라는 판단을 보존한다. 상세 ADR 확정은 P0.6.
