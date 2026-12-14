# ADR-0001 — Alzeo 기준선 및 호환 계승

상태: PROPOSED / P0.6-1 입력 연결 초안. 최종 결정·대안·영향·검증 및 수용은 P0.6-5 책임이며 현재 구현/운영 승인 아님.
입력: cf8ab420f515d6fdd97f05a75ffa29dffa1731f5; 비교 C-01/C-02/C-03/C-10, D-01/D-03/D-04; 기능 F01/F03/F08/F11/F12.

## 비교 및 결정 입력
계승 기준선 및 기존 Lane/installer/systemd 경로를 유지하고 호환 Adapter로 점진 분리. 전체 프로젝트 합병이나 역사적 분기 전체 merge를 제외한다.

## 연결 근거
[통합 매트릭스](../INTEGRATION-MATRIX.md), [비교 인덱스](../research/README.md), [기능 추적표](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [P0.5 권리 게이트](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [ENGINE 계약](../contracts/ENGINE.md), [P0.6 계획](../plans/P0.6-lane-mapping/implement_plan.md).

## 후속 검토
SA-03/07/11 및 Lane·제어 경로 매핑 결과를 대조한 후 대안, 결정 이유, 결과, 호환/검증 조건을 구체화한다. Migration 및 rollback 순서는 P0.6-6에서 확정한다. 권리 G1~G8 및 기존 위험/실패 상태 유지. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.
