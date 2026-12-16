# P0.8-6 — 전체 계획 원본·추적 인덱스

입력 1ad0392948e5b0516bf3be62e5cc53f64f5460d6 / platform-ci 49902362241 SUCCESS. [상위 계획](implement_plan.md), [전수 요구](FINAL-EVALUATION-AND-SOURCE-LINKS.md). SOURCE_ONLY. -6 IN_PROGRESS, P0.8 13/16. 9 parent + 41 child = 50개 implement_plan.md tree 인벤토리 확인. Phase 순서대로 원본과 분석을 직접 연결하고 기존 F/위험/권리/시험 조건 및 source sync delta를 대조한다. LINKED_WITH_LIMITATIONS는 연결 작성 범위이며 -7 전수 검증 또는 실제 채택 완료 아님.

| Phase | 대상 | 직접 연결 | 상태/근거 |
|---|---:|---:|---|
| P1 | 5 | 5 | LINKED_WITH_LIMITATIONS / [상위](../P1-core/SOURCE-REFERENCES.md) |
| P2 | 5 | 5 | LINKED_WITH_LIMITATIONS / [상위](../P2-resources/SOURCE-REFERENCES.md) |
| P3 | 6 | 0 | TODO |
| P4 | 6 | 0 | TODO |
| P5 | 5 | 0 | TODO |
| P6 | 6 | 0 | TODO |
| P7 | 5 | 0 | TODO |
| P8 | 5 | 0 | TODO |
| P9 | 7 | 0 | TODO |
| 합계 | 50 | 10 | -6 미체크, -7 전수 검증 미실행 |

## 부분 A — P1
- P1: [계획](../P1-core/implement_plan.md), [원본·분석](../P1-core/SOURCE-REFERENCES.md)
- P1.1: [계획](../P1-core/P1.1-recipe-schema/implement_plan.md), [원본·분석](../P1-core/P1.1-recipe-schema/SOURCE-REFERENCES.md)
- P1.2: [계획](../P1-core/P1.2-engine-contract/implement_plan.md), [원본·분석](../P1-core/P1.2-engine-contract/SOURCE-REFERENCES.md)
- P1.3: [계획](../P1-core/P1.3-lane-adapters/implement_plan.md), [원본·분석](../P1-core/P1.3-lane-adapters/SOURCE-REFERENCES.md)
- P1.4: [계획](../P1-core/P1.4-core-acceptance/implement_plan.md), [원본·분석](../P1-core/P1.4-core-acceptance/SOURCE-REFERENCES.md)
13개 R-01 계승 경로 A=D SAME_BLOB(12개 tree + switch 직접 조회/비교); B 비교 4개 변경(install.sh, 두 flash installer, switch-model.sh), 나머지 9개 동일. P1.4 layout 별도 ADAPT, project-only policy 도구 2개. R-02 고정 3개 파일 직접 지정 줄 조회, REFERENCE/INDEPENDENT, R05 조건부. R-03 공개 tree 404, 역사적 source pins 및 [보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md) 재사용; 접근 UNKNOWN/권리 G7 BLOCKED 유지. 새 소스 포팅/권리 해제 없음. P1 F01/F03/F07 및 기존 RC11/EA12/LG6/4 직접 위험/9 직접 후보, P9.1/2 원 조건 연결. 전체 의미·모든 줄/variant 대조 및 P1 실제 READY는 -7/-8, 실제 구현 시 재확인.

## 부분 B — P2
- P2: [계획](../P2-resources/implement_plan.md), [원본·분석](../P2-resources/SOURCE-REFERENCES.md)
- P2.1: [계획](../P2-resources/P2.1-resource-observation/implement_plan.md), [원본·분석](../P2-resources/P2.1-resource-observation/SOURCE-REFERENCES.md)
- P2.2: [계획](../P2-resources/P2.2-memory-policy/implement_plan.md), [원본·분석](../P2-resources/P2.2-memory-policy/SOURCE-REFERENCES.md)
- P2.3: [계획](../P2-resources/P2.3-ple-storage/implement_plan.md), [원본·분석](../P2-resources/P2.3-ple-storage/SOURCE-REFERENCES.md)
- P2.4: [계획](../P2-resources/P2.4-resource-acceptance/implement_plan.md), [원본·분석](../P2-resources/P2.4-resource-acceptance/SOURCE-REFERENCES.md)
R-01 15 고유 경로(12 code/test + 3 보고 문서) A=B=D SAME_BLOB; R-02 hostinfo/vitals/oomguard 3개 지정 줄 직접 조회. R-03 고정 launcher contents 404(부분 A tree 404 유지), 기존 분석만 재사용. F01/F02/F11, RO8/MP10/PS8/RL5/RA8=39 그룹 및 [23 위험/권리/P9 이관](../P2-resources/P2-PLAN-ACCEPTANCE.md) 연결. 독립 구현 방향, 기존 권리/승인/위험 유지. 정적 tree/기존 줄 근거 범위, -7 전수 의미/줄 확인 별도.

## 잔여 및 재개
다음 P3 상위 + P3.1~5; 이후 P3~P9 40개 연결, 전체 F01~12/88 위험/24 후보/G1~8/572+134 그룹·교차 계약/원본 갱신 구간 및 보류 backlog 전역 대조. -6 완료 후 -7 독립 전수 검증, -8 최종 평가 및 동일 PR 종료. 실제 P1~P9 TODO, 운영 NOT_CERTIFIED. [기존 갱신 경계](SOURCE-SYNC-BOUNDARIES.md), [변경 영향](../../audits/P0.8-CONSISTENCY-REVIEW-B.md).
