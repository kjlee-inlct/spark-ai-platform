# P2.3 — 원본 누적 패치 수용 범위 및 순환 의존 처분

2026-12-27 KST / SOURCE_ONLY / PR #16. 결정 입력 `f0ddd2e13380cb5648121a39ec895784c7c15b09`, tree `1fb288adbc48c85812c635f6fa5f926676bf2dbe`, [CI 52043213471](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52043213471) SUCCESS, policy 160916594170 35/35, 선택 2 SKIPPED. develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, PR Draft, 32 ahead/0 behind. [5-B exact evidence](CHECK-5-PS-RL-TRANSFER.md), [이전 차단 및 대안](CHECK-4-RESERVATION-BOUNDARY.md#2026-12-27-착수-순환-의존-검토).

## 결정 및 범위

직전 세션에서 제안한 “P2.3은 기존 Alzeo 누적 패치 및 소스 검증으로 수용, 미구현 권한 기능은 실제 P3/P5/P8 등 소유 단계에서 해결” 권고에 대한 사용자의 후속 재개 지시 “계속”을 그 좁은 순서·범위 처분에 대한 동의로 적용한다. 이전 사용자 명시 P2.2 D1~D5 HOLD, 실제 운영/별도 승인, G1~G8, R03 UNKNOWN, 단일 Runtime 권한, 기존 소스 및 실제 FAIL 보존은 그대로다. 신규 제품 구현·HOLD 해제·실제 launch/cleanup 승인으로 해석하지 않는다.

- 선택: P2.2 원본 패치 한정 수용 선례([최종 평가](../P2.2-memory-policy/FINAL-EVALUATION.md))와 동일하게 P2.3 체크 4의 **기존 source/read-only 책임 대조 및 관련 검증 + 명시적 미구현 인계**로 소스 수용 기준을 정정. P2.3에서 실제 신규 독립 reservation view/CAS/ledger/release evaluator를 만들지 않는다. 체크 5는 원 시험 원장/검증/SA·결함·권리 인계 및 최종 통합 절차. 기존 원 명세의 안전 조건, 77개 variant, 48 BLOCKED/29 TEST_DEFERRED, 모든 P9 NOT_RUN 유지.
- 기각: upstream과 별개인 합성 관리자/독립 권한 또는 임의 fake CAS를 구현해 완료로 표시하는 경로. 기존 실제 소비 없는 P2.2 synthetic 경로를 인위적으로 연결하는 것도 기각. 실제 권한의 변경 및 관리 모드 전환은 기존 ADR-0002를 따른다.
- 순환 해소: P2.4는 P2.1~2.3 **source-only** 수용 및 실제 develop 통합/CI 뒤에만 착수. P2.4가 P3 이전인 관계로 이미 존재하는 legacy/RO 소비·실제 test evidence harness만 필수 검증한다. RA-01~07 실제 권한·합성 구조 미구현 부분은 BLOCKED로 분리, 원 RA/시험 ID·안전·합격 조건은 보존. RA-08 실제 증거 harness 최소 시험은 필수. P2.4 자체 미구현/실패 기능 또는 현재 변경 관련 결함은 이 처분으로 PASS/이관하지 않는다.
- P3.1~3.3의 실제 소비 요구 및 P5/P8 실제 artifact/권한 경계는 구현 담당 Task에서 원본·참고 검토, 실제 caller 및 기존 구현에 대한 차이 근거, P2.2 HOLD의 명시 해소, 계약/권리·정확 검증으로 각각 재판정. P3 READY는 P2.4 마감 평가와 통합 CI 이후 판단. 실제 P9 조건은 해당 통합 SHA/fixture/승인 및 실측 후에만 실행, 미구현은 TEST_DEFERRED로 변경하지 않는다.

## 48 BLOCKED의 책임 및 해소 조건

[원장 index source_scope_disposition](../../../../../tests/manifest/p9/p2.3-ps-rl-transfer.json)에는 48개의 정확한 variant ID, 첫 실제 구현/증거 검토 책임 Child, 협력 Task, 해소 조건 및 RA-01~08 범위를 등록했다. 원 owner P2.3 및 P9 경로/시험 ID/결과는 보존하며 새 Task ID를 만들지 않는다. 다음 표는 첫 검토 책임이지 정해진 새 모듈 구현 의무가 아니다.

| 그룹 | BLOCKED | 첫 검토 | 실제 해소 책임 |
|---|---:|---|---|
| PS-01 | 4 | P3.3 | exact device/backend/recipe 및 기존 caller, P3.2/P9.3 |
| PS-02 | 4 | P3.3 | P2.2 HOLD 해소 및 UMA/backing·peak, P5.1/P8.1/P9.3/4/5 |
| PS-03 | 2 | P5.1 | exact artifact/manifest 및 실제 prepare P3.2/P8.1 |
| PS-04 | 2 | P5.1 | exact root/mount/reader/writer P3.2/P8.1/P8.2 |
| PS-05 | 2 | P8.1 | exact FS/quota/inode P3.3/P5.1 |
| PS-06 | 3 | P8.1 | unpack/staging/rewrite/rollback peak P5.1/P8.2/P3.3 |
| PS-07 | 2 | P5.1 | actual refs/reader/physical reclaim P8.2/P3.2 |
| PS-08 | 4 | P3.3 | 실제 P2 소비·conjunction 및 P3 authority/P5.1/P8.1 |
| RL-01 | 5 | P3.1 | durable revision/CAS/fence/intent P3.3 |
| RL-02 | 5 | P3.1 | exact lifecycle 및 retained liability P3.2/P3.4 |
| RL-03 | 6 | P3.2 | 실제 consumer 및 안정 반환 증거 P3.1/P3.3/P9.3/4 |
| RL-04 | 5 | P3.1 | separate settlement P3.2/P5.1/P8.2 |
| RL-05 | 4 | P3.2 | conditional feasibility/reestimate P3.1/P3.3/P5.1/P8.1 |
| 합계 | 48 | | 모든 P9 NOT_RUN |

## RA 횡단 수용 경계

P2.4의 RA 원 시나리오와 합격 기준은 삭제하지 않는다. 기존 제품 경로를 합성 입력·mock으로 실제 실행 가능한 좁은 범위에서 대표 검증하되 조합 기능을 시험하지 않았다면 실제 RA 전체 PASS가 아니다. 독립 테스트 결과/명령과 준비되지 않은 variant의 BLOCKED/NOT_RUN을 구분한다.

| RA | P2.4 필수 검토·시험 대상 | 미구현 책임 |
|---|---|---|
| 01 | P1/RO와 legacy storage 입력 독립 계약 | 실제 composed admission P3.3/P5.1 |
| 02 | existing freshness/ownership/ATS/artifact guard | exact composed gate P3.3/P5.1 |
| 03 | 기존 pressure/preflight/pool/floor 경계 | durable liability/failed start P3.1/2 |
| 04 | 증거 원장: 미구현 CAS의 PASS/selector 승격 거부 | actual CAS/concurrency P3.1/3 |
| 05 | 기존 preflight 거부·rc0 경계 | actual stable release/reassessment P3.2/1 |
| 06 | 독립 storage refs/device/unknown 보호 | actual separate settlement 및 reader P3.1/P5.1/P8.2 |
| 07 | diagnostic identity 및 test-only no-effect 경계 | actual crash/reconcile/cancel P3.1/2 |
| 08 | 실제 harness, 누락/중복/잘못된 scope·SHA·FAIL 거부 | 실제 P2.4 필수 구현 및 검증 |

RA-04의 원 CAS 시험은 구현이 없는 상태에서는 BLOCKED이지 대체 증거 PASS가 아니다. 실제 제품/fixture/시험 경로를 P2.4 착수에서 대조해 최소 목록 및 명령·정확 입력을 확정한다. P2.4는 준비 평가와 범위 내 기존 소스에 새로운 결함이 발견되면 정정하고 필수 관련 시험을 수행한다. 이 처분은 후속 PR의 경량 CI/관련 시험/검토를 면제하지 않는다.

## 검증·상태

기존 engine-preflight 격리 회귀 42/42 PASS(54.616s, `PYTHONDONTWRITEBYTECODE=1 python3 tests/test_engine_preflight.py -q`, fake /proc/SMI/Docker, rc0), 선행 5-A/B 정적 8 및 기존 67 대표 PASS, 각각 exact CI SUCCESS. 진짜 권한 실제 시험/실기/운영은 NOT_RUN/NOT_CERTIFIED. 새 정적 검사 9/9 PASS(1.863s, rc0)로 정확 48 variant·13 group·RA 8 원 명세의 소유권/상태/dispatch 불변을 대조했다. 신규 실행기, 실제 제품 소스, 동결 4 pin 및 CI step/권한 변경 없음. 최종 평가/현재 head CI 전 Merge 금지.
