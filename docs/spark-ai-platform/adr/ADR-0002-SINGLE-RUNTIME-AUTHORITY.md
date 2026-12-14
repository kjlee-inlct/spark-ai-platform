# ADR-0002 — Runtime Manager 단일 실행 권한

상태: PROPOSED / P0.6-1 입력 연결 초안. 최종 결정·대안·영향·검증 및 수용은 P0.6-5 책임이며 현재 구현/운영 승인 아님.
입력: cf8ab420f515d6fdd97f05a75ffa29dffa1731f5; 비교 C-01/C-02/C-04/C-05/C-06/C-08/C-10, D-02/D-04; 기능 F02/F03/F04/F05/F06/F09/F10/F11/F12.

## 비교 및 결정 입력
Runtime Manager가 start/stop/switch/recover를 독점한다. Resource/Orchestrator는 관측·정책·lease, Gateway/UI/Lab은 요청만 담당. Manual/exclusive 기본; R09는 G7 조건부.

## 연결 근거
[통합 매트릭스](../INTEGRATION-MATRIX.md), [비교 인덱스](../research/README.md), [기능 추적표](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [P0.5 권리 게이트](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [RUNTIME 계약](../contracts/RUNTIME.md), [P0.6 계획](../plans/P0.6-lane-mapping/implement_plan.md).

## 후속 검토
SA-03/07/11 및 Lane·제어 경로 매핑 결과를 대조한 후 대안, 결정 이유, 결과, 호환/검증 조건을 구체화한다. Migration 및 rollback 순서는 P0.6-6에서 확정한다. 권리 G1~G8 및 기존 위험/실패 상태 유지. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.
