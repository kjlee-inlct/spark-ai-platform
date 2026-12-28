# P1/P2 세 프로젝트 융합 수용 초기 재점검

상태: CHANGE_REQUIRED (예비 점검, 정식 수용 아님) / GOV-03 / 2026-12-28 KST / SOURCE_ONLY. 입력 develop `4fb10dc7a777b7f33892d9266e8a72e372459cd5`, P0.8 기준 `c2dec65c7f8aafb47badaa0d9eb4407be21effdd`; P3.1 PR #18 Draft head `b5bfe23836cee8c68bff5e0b6b0a07d1c522f7ac`, CI 52183284187 SUCCESS(36/36). [필수 융합 수용 규약](../workflow/PHASE-FUSION-ACCEPTANCE.md).

## 기존 증거와 구분

| 범위 | 당시 수용(보존) | 신규 융합 수용 관점의 초기 차이 및 해소 |
|---|---|---|
| P1 | [P1 종료](P1-CLOSURE.md), PR #13 MERGED, source-only | [P1 원본 재평가](P1-PATCH-REASSESSMENT.md), [실제 코드/참고 재점검](P1-P2.2-SOURCE-REUSE-P1.md): Alzeo Lane/recipe source-backed projection 및 시험, 실제 adapter 호출/실제 provider 연결 부족·시험용 synthetic 구분. 당초 P1 요구에 한해 기존 native 접점, 확장 계약 및 실제 외부 참조 채택 차이를 재확인. |
| P2 | [P2.4 최종 평가](../plans/P2-resources/P2.4-resource-acceptance/FINAL-EVALUATION.md), PR #17 선행 통합, source-only | [P2 원본 재평가](P1-P2.2-SOURCE-REUSE-P2.md), [P2 상위 원 계획](../plans/P2-resources/implement_plan.md): fixed/adaptive/profiled·ATS/PLE/storage의 actual 미구현 및 fake GB10의 실제 release/authority 검증 2개 상위 체크 미완료. D1~D5 HOLD, PS/RL BLOCKED 유지. 기존 Alzeo caller 좁은 패치는 보존; 권리·실제 책임·의존성을 대조해 필요한 차이를 정식 처분. |
| R-02/R-03 | [참조 원문 및 채택 재점검](P1-P2.2-SOURCE-REUSE-REASSESSMENT.md), [권리 게이트](EXTERNAL-SOURCE-AUDIT-P0.5-7.md) | 기존 비교/ADAPT 후보 증거는 있으나 이 점검 입력에서 P1/P2의 R-02/R-03 강점이 당초 목표에 따라 제품 caller에 ADAPT/REUSE되어 동작한다는 완전한 증거를 확인하지 못했다. 미확인과 미채택을 구분하여 해당 계획/함수/target 및 시험을 재대조. R-03 G7 권리 범위 차단 유지. |

P2 최종 평가의 39그룹/235 variant(147 TEST_DEFERRED/88 BLOCKED; P9 NOT_RUN)는 시험 이관 규모이지 융합 완료율이 아니다. 두 Phase의 기존 DONE은 해당 당시 소스 수용 범위이고 세 프로젝트의 융합 완료 증거가 아니다. 현재 SOURCE_ONLY 문서 및 고정 소스/기존 평가 확인만 수행하며 새로운 제품 시험/실기/운영 수용은 NOT_RUN. 데이터/소스 삭제 없음.

## 남은 책임 및 재개 조건

- P1/P2의 원래 상위/child 계획 및 D-02·R/I/D 후보·SA 근거를 고정하고 위 규약에 따라 해당 due 요구 전체, 9축(후속 책임은 NOT_DUE), 실제 Alzeo 제품 caller·참고 repo@SHA/blob/function·시험/권리 및 기존 수용 범위를 대조한다. 필요한 정정은 기존 완료 이력을 훼손하지 않는 별도 tracked Task/PR으로 계획·권리·시험과 함께 등록한다. 원본에 없는 요구를 무조건 새 관리자로 만들지 않는다.
- 기존 P3.1 Draft의 source review에서 위 격차에 의존하는 계약/책임을 확인한다. 미달/미확인 해소 또는 승인된 책임 재배치 전 영향받는 P3 실제 제품 구현의 READY를 선언하지 않는다. 독립적인 검토/정책 정정은 허용. 기존 HOLD/권리/운영 승인 및 P9 이관은 유지한다.
- GOV-03은 평가 기준과 초기 재점검 문서의 마감만 담당하며, P1/P2 요구별 정식 재평가 및 기능 보완은 미완료. 기준 추가를 제품 융합 PASS로 표기하지 않는다.

GOV-04 책임 확정: [GOV-05 정식 요구별 재평가 계획](../plans/GOV-05-p1-p2-fusion-review/implement_plan.md) TODO. 제품 보완은 해당 정식 평가/권리/필요 시 별도 추적 Task로 수행한다. 이 문서의 예비 판정·기존 source DONE은 유지.
