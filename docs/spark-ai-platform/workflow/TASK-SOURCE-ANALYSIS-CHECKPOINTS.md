# Task별 소스 분석 체크포인트 — 분리 관리

[현재 task.md](../../../task.md)의 규범적 분석 체크포인트 전체를 이 문서로 분리한다. 입력 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/26c6b10e03842965891d280e8d2801e30c55bacd/task.md), blob 71ce2c85a599426464dba8ae83390d8ab3ccb249, L120–141. 아래 원문과 표/순서/조건은 그대로 유지하며, Task ID·완료 상태의 canonical source는 task.md이다. 이 문서의 분리는 규칙 변경이나 분석 완료 판정이 아니다.

## Task별 소스 분석 체크포인트
기존 Task 순서와 수용 조건을 유지한다. 분석은 별도 일괄 Phase가 아니라 해당 Task의 내부 단계이며 아래 시점에 필요한 범위만 수행한다. 각 implement_plan.md에 체크포인트를 삽입하고 P1~P8 child Task 생성 시 상속한다.

| Task | 분석 파트 | 실행 시점 |
|---|---|---|
| P0.2 | SA-01/02/05 | 진입점 매핑 전 |
| P0.3 | SA-08 | CI 및 CPU 시험 전 |
| P0.4 | SA-01/02/04/05/06/09 | 설치·권한·보안 감사 전 |
| P0.5 | SA-10 | 출처 및 라이선스 판단 전 |
| P0.6 | SA-03/07/11 | Lane 매핑 및 ADR 전 |
| P0.7 | SA-03/07/11 | 범위 및 수용 조건 확정 전 |
| P0.8 | SA-01~11 (기존 근거·변경 영향 중심) | Phase 0 종합 점검 및 후속 계획 확정 전 |
| P1 | SA-03/07 | Recipe 및 Adapter 구현 전 |
| P2 | SA-04/05 | 자원 정책 구현 전 |
| P3 | SA-02/05 | Lifecycle 및 Journal 구현 전 |
| P4 | SA-06 | 프로토콜 구현 전 |
| P5 | SA-07/10 | Registry 및 Forge 구현 전 |
| P6 | SA-08 | Benchmark 및 평가 구현 전 |
| P7 | SA-09/06 | Cockpit 및 CLI 구현 전 |
| P8 | SA-01/02/05/08/10 | 설치·복구·릴리스 준비 전 |

구현 전 기존 분석과 기준 SHA를 확인하고 검증 후 변경 근거를 누적한다. 기존 기록을 삭제하거나 요약으로 대체하지 않는다.
