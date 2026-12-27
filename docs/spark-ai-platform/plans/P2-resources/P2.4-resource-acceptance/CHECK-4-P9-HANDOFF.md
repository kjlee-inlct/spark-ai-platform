# P2.4 체크 4 — P9 이관 및 SA 마감

2026-12-27 KST / SOURCE_ONLY / PR #17. [체크 2 및 source 대표](CHECK-2-TRANSFER-HARNESS.md).
정확한 대표 구현 `62634ac60b74f650170face13f6c555f8a9ef4d8` / tree `b9c97c1201619e64c84820ca1bbcff0077ddd2fb`.
[CI 52053352166](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52053352166) SUCCESS, policy job 160949344196 필수 36/36, 선택 history/probe SKIPPED (2). 신규 P2 수용 11/11·관련 legacy 경량 CI 성공. 체크 3 DONE.

## 이관 계약

[RA 이관 인덱스](../../../../../tests/manifest/p9/p2.4-ra-transfer.json), [고정 P2.4 인벤토리](../../../../../tests/fixtures/p2/acceptance/transfer_inventory.json), [P9 원 그룹](../../P9-validation/TRANSFER-GROUP-INDEX.md), [P9 원장 계약](../../P9-validation/P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md).

- P2 전체 39 owner-qualified original groups / 235 의미 variant: RO8/80·MP10/63·PS/RL13/77은 원 소유·ID·원장·220 variants reference-only, RA8/15 신규 등록. P2 합계 147 TEST_DEFERRED / 88 BLOCKED, 모두 P9 NOT_RUN. 원 572 groups/35 child, P9 자체 134 불변.
- RA-08은 한 의미 변형의 원 P9.1/P9.2 공통 요구이고 실제 route별 실행 타깃은 각각 별도 키다. RA 15 variants → 16 targets (P9.1 1, P9.2 15), 중복 집계 금지. 각 key는 owner + original group + immutable variant + destination. P9.1/2 actual complete selectors/fixtures, exact integrated revision, expanded oracle, environment/timeout/receipt 확인은 별도. 모든 command_argv=null 및 required_fixtures=[] 유지; source 대표 커맨드를 actual P9 selector로 복사 금지.
- 역사 대표 5 case/27 assertions, 11 integration methods 및 10 legacy methods는 정확한 위 source snapshot과 6 fixture/test file SHA256에 묶은 별도 source evidence. 이번 신규 [route/receipt 검증 시험](../../../../../tests/integration/test_p2_transfer_acceptance.py)의 2 methods는 다른 증거이며 원 variant PASS 아님.
- P9.3 실제 GB10 device/ATS/PLE/engine/ownership/verified release, P9.4 peak/pressure/stability/threshold calibration, P9.5 승인된 storage/install/recovery. 각 별도 승인 REQUIRED/NOT_RUN, 실환경·실기·운영 인증 금지. [P9.3](../../P9-validation/P9.3-gb10-engine/implement_plan.md), [P9.4](../../P9-validation/P9.4-performance-stability/implement_plan.md), [P9.5](../../P9-validation/P9.5-install-recovery/implement_plan.md).

## SA·권리·미완료 경계

| 근거 | 소스 대표 검증 | 실제 미완료 |
|---|---|---|
| SA-04 / F01/F02/F11 | P1 estimate와 RO 관측 분리, ATS/PLE, FS·artifact·registry의 unknown 및 legacy preflight/floor 경계 | P2.2 D1~D5 HOLD, 33 MP BLOCKED, 48 PS/RL BLOCKED, actual composed RA-01/02/03/05/06, 실제 backing/peak/quota/TOCTOU/reader proof |
| SA-05 / F02 | RO diagnostic ownership/cancel, RA-04/08 fake CAS/receipt 승격 거부 | actual RA-04/07, single durable writer/fence/CAS/liability/settlement/rollback P3.1/P3.2/P3.3, 외부·unknown ownership 변경 금지 |
| 권리·실기 | source-only 기존 테스트 및 P1 helper REUSE, P2.4 제품 diff 없음 | R03 404/UNKNOWN, G7/R09/B02 등 권리 및 복원 증거 미확정, 운영 별도 승인; 신규 참조 채택 없음 |

[SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [P2.3 범위 처분/48 책임](../P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md), [P2.2 HOLD](../P2.2-memory-policy/SOURCE-FIRST-ARCHITECTURE-HOLD.md). 이 마감은 P2.4 기존 source/test 범위만 해당한다. 실제 미구현은 BLOCKED, 승인·실기·P9는 NOT_RUN; 기존 위험 원문 및 이전 FAIL/권리 보존.

## 실행

`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/integration -p 'test_p2*acceptance.py' -q` 13/13 local PASS (기존 11 + 이관 2). 독립 historical pin 및 tree, 16 route targets, duplicate/wrong route/PASS promotion/re-registration/digest/approval/proof/selector 대입 거부. P2.4 exact 새 head CI 및 최종 P2/P3 평가 대기.

2026-12-27 exact 이관 head `16744e3707597e39438046f01705eaffc9cb82a3` / [CI 52053851795](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52053851795) SUCCESS, policy 160950963994 36/36, 선택 2 SKIPPED. 신규 이관 검증 2 포함 경량 P2 수용 단계 및 기존 필수 단계 성공. [최종 소스 평가](FINAL-EVALUATION.md).
