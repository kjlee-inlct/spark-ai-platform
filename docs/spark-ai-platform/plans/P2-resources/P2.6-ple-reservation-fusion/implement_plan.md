# P2.6 — PLE·ATS·저장공간 및 예약·반환 제품 연결

상태 TODO / SOURCE_ONLY / 신규 정정 leaf. 선행 P2.5 통합. [GOV-05 정식 판정](../../GOV-05-p1-p2-fusion-review/CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md)에서 원 due 요구를 유지한다. branch는 Task 예약이며 실제 생성/PR은 선행 통합 및 최신 원격 확인 후. 기존 Alzeo baseline과 Git 이력 보존, 단일 native 권한, 운영/실기 변경 별도 승인. source-only PR의 DONE과 Phase 융합 PASS는 별도.

## 범위
- P2.3 PS-01~08/RL-01~05: 기존 ATS/PLE/registry writer/owner를 재사용해 실제 capability/device/artifact/FS/reader proof와 순수 reservation/release·CAS 평가를 연결한다.
- P2.4 Fake GB10 수용 자산은 이미 source 수용. 39/235(147 TEST_DEFERRED/88 BLOCKED)의 원 분모와 P9 routing을 유지하고 이번 제품 연결 범위의 필수 시험을 추가한다.
- 안정 반환/실제 writer 변경·P3 durable authority는 별도 원 소유권/승인 조건 없이 추정하지 않는다.

## 체크리스트
- [ ] native ATS/PLE/registry reader·writer, R-02/R-03 후보·권리 및 P2.5 선행 검토
- [ ] capability/artifact/FS/reader 증거의 fail-closed read-only 연결
- [ ] pure reservation/release/CAS·경합·부분 실패 회귀와 PS/RL BLOCKED 해소
- [ ] Fake GB10 관련 필수 계약/회귀, 경량 CI·리뷰·Git 조건
- [ ] 39/235 원장 보존, Phase 융합 재판정 및 P3 영향 READY 게이트 인계

## 수용 및 차단
제품 파일/함수·실제 native caller·diff·원 요구 ID별 증거, R-01/R-02/R-03의 실제 source/시험·권리 및 KEEP/REUSE/ADAPT/EXTEND/NEW 선택을 기록한다. 필수 관련 단위/계약/회귀와 경량 CI 및 코드 검토·Git 통합을 확인한다. 실행하지 않은 시험 PASS 금지. P9 전수/실기/운영 인증은 별개. P2 D1~D5 HOLD와 G7/복원 UNKNOWN은 해당 범위에서 해소되기 전 차단이다.