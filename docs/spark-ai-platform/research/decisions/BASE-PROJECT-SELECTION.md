# D-01 - Alzeo 기반 선정 근거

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
