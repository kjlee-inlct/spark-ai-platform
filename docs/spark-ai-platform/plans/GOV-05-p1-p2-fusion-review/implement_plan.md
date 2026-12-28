# GOV-05 — P1/P2 원래 계획 대비 실제 융합 정식 재평가

상태 TODO / SOURCE_ONLY / 2026-12-28. 선행 GOV-04 실제 통합/필수 CI. 기존 [초기 재점검](../../audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md)의 후속 책임이며 이전 P1/P2 소스 수용/시험 및 #18 기존 작업을 폐기하지 않는다. 예약 branch `docs/gov-05-p1-p2-fusion-review`, 새 PR은 eligibility 확인 후 생성. 이 Task는 감사/정정 후보 및 필요한 후속 구현 Task 지정용이며 신규 제품 코드·권리·운영 변경 승인 아님.

- [ ] 최초 P0.8 계획 및 P1/P2 원 상위/child 요구·F01/F02/F07/F11, 원 판정/변경 승인과 세 원본의 pin/기존 시험을 고정. due 및 NOT_DUE 분리, 원래 요구 분모와 변경 이력 유지.
- [ ] P1 전 due 요구별 R-01 실제 Alzeo 기능 및 R-02/R-03 참조 코드/시험/ADAPT 의사결정, develop 실제 caller/호환 경로·최소 검증 대조. 미확인은 UNKNOWN, 변경 필요/차단은 구분.
- [ ] P2 전 due 요구별 동일 평가; D1~D5 HOLD, PS/RL, 39/235(147 TEST_DEFERRED/88 BLOCKED) 이관 및 actual caller/권리/의존성 명시. 기존 미실행은 PASS 금지.
- [ ] [융합 규약](../../workflow/PHASE-FUSION-ACCEPTANCE.md)의 9축 누적 표/요구별 판정, 정식 Phase 판정 및 부족한 기능의 책임·정정 Task/검증/승인 조건 등록. 미구현 기능을 완료로 해석하거나 DUE 요구를 임의 삭제·이관하지 않는다.
- [ ] #18의 선행 게이트/정확 다음 독립 작업과 영향받는 구현 READY를 갱신. 문서/관련 검증·Git 정책·CI 확인. 실제 구현 보완은 필요한 별도 승인된 Task로; 선행 판정 미달 시 제품 융합 PASS/의존 READY 금지.

P1/P2 정식 재평가를 P3 독립 소스 검토와 분리하여 추적한다. R-03 권리 G7/복원 UNKNOWN, 기존 P2 HOLD, P9/운영 승인 유지. P3.1의 독립적 안전 검토는 지속 가능하나 그 결과로 관련 미달을 우회하지 않는다.
