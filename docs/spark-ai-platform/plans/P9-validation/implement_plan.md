# P9 — 집중 통합 검증 및 안정화

Status: TODO / 계획 예약; Dependencies: P8 SOURCE_VERIFIED 및 실제 통합/READY. SOURCE_ONLY 기본, 실기/실제 환경 변경/릴리스는 별도 승인. [시험 시점 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증 게이트](../../workflow/VERIFICATION-GATES.md), [P8 계획](../P8-release/implement_plan.md). P0.8-5.9에서 6 child 상세 계획을 작성하고 -6/-7/-8에서 전체 정합성 확인. 이 문서는 예약 상위 계획이며 실제 시험/실기 승인 아님. [P8 수용](../P8-release/P8-PLAN-ACCEPTANCE.md) 94 그룹/45 위험 및 F01/F11/F12, HW 실제 실행 및 RA evidence를 -5.9 상세 계획에 연결한다. [P9.1 상세 계획](P9.1-unit-contract/implement_plan.md) 및 [원 그룹 인벤토리](TRANSFER-GROUP-INDEX.md) 작성(572 qualified groups / 35 child, RA ID collision namespace); 실제 TODO. [P9.2 상세 계획](P9.2-cpu-integration/implement_plan.md), [실행 격리 계약](P9.2-cpu-integration/CPU-INTEGRATION-CONTRACT.md) 작성(IV22). [P9.3 상세 계획](P9.3-gb10-engine/implement_plan.md), [실기 실행 계약](P9.3-gb10-engine/GB10-EXECUTION-CONTRACT.md) 작성(GV22). [P9.4 상세 계획](P9.4-performance-stability/implement_plan.md), [측정 실행 계약](P9.4-performance-stability/PERFORMANCE-STABILITY-CONTRACT.md) 작성(PV24). [P9.5 상세 계획](P9.5-install-recovery/implement_plan.md), [실행 계약](P9.5-install-recovery/INSTALL-RECOVERY-EXECUTION-CONTRACT.md) 작성(RV26), [P9.6 상세 계획](P9.6-release-acceptance/implement_plan.md), [최종 증거 계약](P9.6-release-acceptance/FINAL-EVIDENCE-CONTRACT.md) 작성(FV24). [P9 계획 수용](P9-PLAN-ACCEPTANCE.md).

## 목표 및 순서
P1~P8에서 보존·이관한 모든 원 시험 조건을 최종 통합 HEAD에 연결하여 전체 검증·안정화·운영 및 릴리스 수용을 수행한다. 구현 중 최소 관련 시험을 생략하지 않으며 P9에서 이전 실패/미실행/승인 제한을 보존한다. 새 외부 권리/운영 권한 자동 승인 금지. P9 umbrella 별도 PR 없이 child 직접 develop 통합.
| 예약 Child / 선행 | 책임 / 예상 산출물 | 예약 branch |
|---|---|---|
| P9.1 / P8 | 전체 unit/contract/negative, 이관 ID/variant manifest 및 actual result ledger | test/p9.1-unit-contract |
| P9.2 / P9.1 | CPU/Fake GB10 전체 통합·회귀, 실패/경합/복구/보안 및 기존 기능 | test/p9.2-cpu-integration |
| P9.3 / P9.2 | 별도 승인된 실제 GB10/Engine/API 기능 및 자원 검증, identity-bound evidence | test/p9.3-gb10-engine |
| P9.4 / P9.3 | 별도 승인된 benchmark·성능·안정성·장시간/pressure 및 재현 가능한 evidence | test/p9.4-performance-stability |
| P9.5 / P9.4 | 별도 승인된 install/update/migration/backup/restore/recovery/cleanup 검증 | test/p9.5-install-recovery |
| P9.6 / P9.5 | 결함 정정의 영향 시험 재검증, 원 조건 추적·권리·최종 수용 보고서 및 release readiness | docs/p9.6-release-acceptance |

## 계획 단계의 필수 작업
- [x] P0.8-5.9: 6 child 독립 계획, source/파일/API/test manifest, 명령/환경/timeout/합격·실패·rollback/승인, exact route.
- [x] P0.8-6/7: 원 시험 명세와 P9 이관 범위 전수 대조, 누락/중복/순환 및 실제 실행 가능성 검토.
위 두 항목은 계획 준비 기록이며 실제 P9 DONE 체크 아님. 상세 Task 경로는 -5.9에서 등록.

## 실제 수용
- [ ] P1~P8 SOURCE_VERIFIED 및 이관 manifest complete, latest develop SHA/CI, dependency 및 P9.1 READY.
- [ ] P9.1~2 전체 해당 시험 및 negative/regression, 실제 result ledger/관련 결함 정정 및 재실행.
- [ ] P9.3~5 실제 실행별 별도 승인·사전 환경/복구 보호, 증거 identity 일치, 필수 시험 결과. 권한·환경 없으면 BLOCKED, 미실행/실패를 PASS로 기록 금지.
- [ ] P9.6 기존 원 조건과 최종 SHA/evidence, 영향 재검증·권리/운영 제한·정확 scope, 미해결 필수 결함 없음. 실제 수용 범위만 VERIFIED/CERTIFIED. main 릴리스/태그/배포 별도 승인.
실제 결과 NOT_RUN/NOT_CERTIFIED. 실패 시 기존 Git/rollback 정책, owned 변경만, 운영 복구는 승인 범위. 단계별 로그/증거/Task/CURRENT/status/routes 갱신. P9 종료 후 유지보수 계획 재평가. P0.8-5.9 DONE(계획), P9.1~6 6/6; 실제 child branch/PR 미생성. 다음 -6/-7/-8.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

2026-12-17 P0.8-7 [전수 수용](../P0.8-phase-closure/PLAN-VERIFICATION-ACCEPTANCE.md) DONE_WITH_LIMITATIONS(계획), 실제 P9 TODO/NOT_RUN. 원 시험 조건 및 실제 승인/variant 제한 유지.

## 원본 계승 우선 실행 검토 (2026-12-18)
[자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 요구를 child 착수 및 전환 평가에 적용. 검토 범위: 기존 Alzeo test/bench/설치·복구 및 신규·참고 시험 중복/누락, 전체 이관 원 명세와 실제 증거/승인. 실제 고정 원본/참고 소스·caller/시험, 재사용/최소 변경·NEW 이유, 권리/안전/호환·회귀 기록. 현재 재검토 요구 등록이며 개별 child 평가/코드 변경/READY 아님. 기존 ID/의존/체크박스/수용 조건 불변.

5R-2B4 [상세 검토](../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md): 6/6 child, 47 고정 참조 중 45 일치/2 현재 delta. 원 572 qualified groups/35 child 및 P9 자체 134, 11 nested files manifest 필요. 기존 runners/CI 및 실제 승인 게이트 유지, 실제 TODO/NOT_RUN.

2026-12-19 [P1.2 5D 이관](../P1-core/P1.2-engine-contract/TRANSFER-AND-CONSUMER-HANDOFF.md): EA12/110(93 P9.1/17 P9.2), 기존 P1.1 RC11/64 참조·불변. P1 누적 23 groups/174 variant records, 기존 원 572/35 및 P9 자체 134 불변. 128 representative minimum method/역사적 FAIL 보존. 실제 full collection와 P9 실행 NOT_RUN, 선행·승인 유지.

2026-12-26 P2.3 [PS/RL 예비 인계](../P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md): 13/13 기존 원 그룹 primary route 유지, variant manifest/authority 미확정, 5 XFAIL 및 BLOCKED 원 상태 유지. P9 TODO/NOT_RUN.

2026-12-27 [P2.3 체크 5-A](../P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) [PS/RL 인덱스](../../../../tests/manifest/p9/p2.3-ps-rl-transfer.json): 13/77 의미 변형(43 P9.1/34 P9.2, 29 TEST_DEFERRED/48 BLOCKED), 역사 56 blob/67 representative method refs; 정적 7+대표 67 PASS, exact CI 대기. 원 572 그룹 및 P9 자체 134 불변. 전체 P9 NOT_RUN, 실제 FS/reader 및 P2.2/P3 authority와 RL 차단 유지. P2.3 3/5, 체크 4/5 미완료.

## Phase 융합 수용 직접 연결 (GOV-04)
마지막 수용 P9.6에서 [필수 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
