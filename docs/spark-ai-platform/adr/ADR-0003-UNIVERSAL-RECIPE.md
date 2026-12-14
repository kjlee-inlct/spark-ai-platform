# ADR-0003 — 범용 immutable Recipe 및 Engine Adapter

상태: PROPOSED / P0.6-1 입력 연결 초안. 최종 결정·대안·영향·검증 및 수용은 P0.6-5 책임이며 현재 구현/운영 승인 아님.
입력: cf8ab420f515d6fdd97f05a75ffa29dffa1731f5; 비교 C-02/C-03/C-04/C-07/C-08/C-09, D-02/D-03/D-04; 기능 F01/F02/F07/F08/F09.

## 비교 및 결정 입력
Recipe와 engine/model identity, resource policy, 검증 증거를 분리하고 구조화 계획만 허용한다. 원본 모델·recipe의 권리 및 실제 artifact는 별도 검증.

## 연결 근거
[통합 매트릭스](../INTEGRATION-MATRIX.md), [비교 인덱스](../research/README.md), [기능 추적표](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [P0.5 권리 게이트](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [RECIPE 계약](../contracts/RECIPE.md), [P0.6 계획](../plans/P0.6-lane-mapping/implement_plan.md).

## 후속 검토
SA-03/07/11 및 Lane·제어 경로 매핑 결과를 대조한 후 대안, 결정 이유, 결과, 호환/검증 조건을 구체화한다. Migration 및 rollback 순서는 P0.6-6에서 확정한다. 권리 G1~G8 및 기존 위험/실패 상태 유지. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.
