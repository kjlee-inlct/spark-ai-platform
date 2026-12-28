# P2.5 — 관측·메모리 정책의 원본 제품 연결

상태 TODO / SOURCE_ONLY / 신규 정정 leaf. 선행 P1.5 통합 및 GOV-05 판정. [GOV-05 정식 판정](../../GOV-05-p1-p2-fusion-review/CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md)에서 원 due 요구를 유지한다. branch는 Task 예약이며 실제 생성/PR은 선행 통합 및 최신 원격 확인 후. 기존 Alzeo baseline과 Git 이력 보존, 단일 native 권한, 운영/실기 변경 별도 승인. source-only PR의 DONE과 Phase 융합 PASS는 별도.

## 범위
- P2.1 RO-01~08: native raw telemetry와 strict typed coverage/freshness/owner/clock을 read-only로 연결한다.
- P2.2 MP-01~10: native boxmem/preflight/pool/limit 원본을 확장해 fixed/adaptive/profiled·ledger/liability·bounded proposal을 원 요구대로 구현한다. D1~D5 HOLD의 중복 관리자 위험을 먼저 해결한다.
- MP 30 TEST_DEFERRED/33 BLOCKED와 RO 80 이관 변형을 유지하며, 새 관련 필수 시험과 P9 전수 실행을 구분한다.

## 체크리스트
- [ ] 원본 memory/preflight/pool/pressure 및 P1.5 연결/권리·HOLD 재평가
- [ ] raw sample strict RO 계약을 native consumer에 연결, UNKNOWN/owner/clock 시험
- [ ] 중복 관리 없는 bounded MP proposal/회계, D1~D5 해소 증거
- [ ] 원본 fit/limit/endpoint/기본값 회귀와 관련 필수 시험/CI/리뷰
- [ ] 원 요구별 미해소 BLOCKED 기록 및 P2.6 인계

## 수용 및 차단
제품 파일/함수·실제 native caller·diff·원 요구 ID별 증거, R-01/R-02/R-03의 실제 source/시험·권리 및 KEEP/REUSE/ADAPT/EXTEND/NEW 선택을 기록한다. 필수 관련 단위/계약/회귀와 경량 CI 및 코드 검토·Git 통합을 확인한다. 실행하지 않은 시험 PASS 금지. P9 전수/실기/운영 인증은 별개. P2 D1~D5 HOLD와 G7/복원 UNKNOWN은 해당 범위에서 해소되기 전 차단이다.