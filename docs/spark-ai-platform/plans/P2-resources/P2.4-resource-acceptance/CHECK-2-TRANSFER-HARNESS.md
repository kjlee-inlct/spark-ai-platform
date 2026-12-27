# P2.4 체크 2 — 이관 원장 및 test-only 수용 harness

2026-12-27 KST / SOURCE_ONLY / PR #17 `test/p2.4-resource-acceptance`.
체크 1 exact head `3663d1aaa121c8d5bc7749410f5efcc2f26cc2fd`, tree `99a40184a5d4fe74af15ed627db6c8fb5fa77ef5`, CI 52051408542 SUCCESS (필수 35/35, 선택 2 SKIPPED).
입력 develop `b902f06b606470790baea89dfb098b1800a8e927`, tree `83878af667941e7e4c2f985239b71dd94961c45d`. [체크 1](CHECK-1-INPUT-REVIEW.md)의 R01/R02/R03 원본 및 권리·소스 대조를 재사용한다. 신규 외부 원본 채택, 제품 코드 변경 또는 실행 승인 없음.

## 구성 및 독립 검증

- [이관 인벤토리](../../../../../tests/fixtures/p2/acceptance/transfer_inventory.json): P2.1 RO 8/80 + P2.2 MP 10/63 + P2.3 PS/RL 13/77 = 31 owner-qualified groups / 220 variants. 고정 입력의 index 3개 및 group shard 31개의 원문 SHA256, 각 원 ID/variant/상태/목적지 일대일 비교. 139 TEST_DEFERRED / 81 BLOCKED, P9.1 155 / P9.2 65, 전부 NOT_RUN. 기존 원장 변경 없음.
- RA-01~08 원 명세 행 및 범위 처분 보존. 15개 의미 변형: 각 RA의 source-boundary 8 TEST_DEFERRED, RA-01~07 actual-feature 7 BLOCKED. P9.2 및 RA-08의 원 P9.1/2 유지(복수 route는 실행 횟수가 아님). 모두 P9 NOT_RUN; 실제 실행 selector/fixture 미정인 상태에서 null/empty 유지. 기존 대표 명령은 독립 allowlist와 대조하는 포인터로만 존재; manifest 명령 실행 금지. 실제 권한과 책임은 [P2.3 범위 처분](../P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md) 유지.
- [수용 manifest](../../../../../tests/fixtures/p2/acceptance/acceptance_manifest.json), [Fake 입력](../../../../../tests/fixtures/p2/acceptance/fake_gb10.json), [adapter](../../../../../tests/p2_acceptance.py), [고정 case registry](../../../../../tests/p2_resource_cases.py): P1 CaseKey/CaseOutcome/RunContext/수용 evaluator 및 Probe REUSE, 제품의 ScriptedObservationReader/collection/current-source/ownership 계약 REUSE. 합성 clock 및 cancellation, fixed expected assertion counts; P1 estimate와 실제 관측/FS/PLE를 분리. 제품 admission, CAS, reservation/release, journal, engine, P3 authority를 구현하지 않음.
- 고정 5 case / 27 assertions, manifest와 별도 registry, identity는 spec+manifest+fixture+inventory의 SHA256 및 명시 context에 결합. context는 고정 입력 commit/tree를 이용한 합성 evidence 계약 시험이며 이번 커밋 exact CI receipt 자체가 아니다. 실제 head/CI는 GitHub 별도 기록. In-process spy는 순수 case 함수의 명시 low-level entry point 24개에 적용; OS sandbox 또는 실제 host 접근 부재의 포괄적 증명 아님. 원문 git read/fixture read는 case spy 밖, loopback proxy 기존 시험도 별도.
- [RO 대표 시험](../../../../../tests/integration/test_p2_resource_acceptance.py) 및 [RA-08/RA-04 거부 시험](../../../../../tests/integration/test_p2_evidence_acceptance.py). 엄격한 JSON duplicate key/원장 shape, 누락/중복/추가/상태/route/path/pin, 무단 실제 selector, expected registry/명령 injection, identity/exit/spy 불일치 및 강제 부작용/실패 검출. 원 RA-04 actual CAS는 BLOCKED.

## 체크 3 최소 대표 실행 근거 (local; exact CI 별도)

| RA | 실제 기존 소스 경계 | local 결과 / 제한 |
|---|---|---|
| RA-01 | ResourceEstimate 분리, typed UMA/FS | 고정 case 6 assertions PASS; composed admission BLOCKED |
| RA-02 | stale/wrong scope/boot/ATS/artifact; legacy ATS 2 + PLE 1 | 6 assertions + 3 methods PASS; composed gate BLOCKED |
| RA-03 | memory pressure UNKNOWN, swap/compute 관측; legacy preflight 2 + proxy floor 1 | 5 assertions + 3 methods PASS; liability/READY BLOCKED |
| RA-04 | evidence-only 금지 및 scope/selector 검증 | 관련 부정 검증 PASS; actual CAS BLOCKED |
| RA-05 | 기존 preflight start/driver refusal | 2 methods PASS; stable distinct sample/reassessment actual BLOCKED |
| RA-06 | separate FS/PLE 및 partial, legacy registry device/unknown | 5 assertions + 2 methods PASS; exact domain release BLOCKED |
| RA-07 | missing authority 및 cancel, read count 0 | 5 assertions PASS; durable reconciliation BLOCKED |
| RA-08 | evidence 및 side-effect 거부 | 신규 두 test files 합계 11 methods PASS (3 resource + 8 evidence); actual P9 NOT_RUN |

실행: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/integration -p 'test_p2*acceptance.py' -q` → 11/11, 5 고정 case의 27 assertions 및 12 spy categories 0, 부정 시험의 강제 effect는 FAIL 확인. 별도 legacy 10/10 PASS (`PYTHONPATH=tests PYTHONDONTWRITEBYTECODE=1 python3 -m unittest <아래 10 selectors> -v`); proxy는 기존 loopback FakeEngine이며 실제 engine/network operation 아님. 각 method는 원장 representative_commands에 고정.

- test_flash_ats_check.TheCheck.test_hmm_and_none_are_refused_with_the_reason
- test_flash_ats_check.TheCheck.test_what_nvidia_smi_does_not_name_leaves_the_engine_to_decide
- test_ple_table.TableFiles.test_index_rejects_absolute_and_parent_relative_shard_names
- test_engine_preflight.WhatBlocksAStart.test_unknown_memory_accounting_never_claims_release
- test_engine_preflight.WhatBlocksAStart.test_duplicate_known_gpu_rows_cannot_credit_release_twice
- test_proxy_floor_stop.FloorStop.test_invalid_memory_cannot_end_the_existing_floor_episode
- test_engine_preflight.WhatBlocksAStart.test_nothing_held_starts_at_once
- test_engine_preflight.WhatBlocksAStart.test_a_driver_that_does_not_answer_is_refused
- dashboard.tests.test_registry.WhatARevisionTakes.test_repository_blob_identity_includes_device
- dashboard.tests.test_registry.WhatARevisionTakes.test_unreadable_blob_is_not_a_complete_zero

추가 local 회귀: P1 integration 31/31, P2.3 transfer 9/9, platform_ci policy 10/10, layout 8/8; 문서/Task/경로 1,528개 통과, 변경 문법 검사 11개 통과, git diff --cached --check 통과.

[P2 경량 CI](../../../../../.github/workflows/platform-ci.yml)에 신규 두 files 고정 수집 추가. 체크 2 구현 완료; 체크 3 exact 변경 head 필수 CI 및 관련 회귀/검토 후 확정. 체크 4에서 P9 actual 목적지/수집 및 SA04/05 receipt/마감, 체크 5 P2/P3 평가 후에만 Merge. P2.2 D1~D5 HOLD, MP 33 BLOCKED/PS·RL 48 BLOCKED, 실제 RA 7 BLOCKED 불변. 운영·GPU·배포·삭제·전체 P9 미실행.

2026-12-27 exact 구현 head `62634ac60b74f650170face13f6c555f8a9ef4d8` / tree `b9c97c1201619e64c84820ca1bbcff0077ddd2fb` [CI 52053352166](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52053352166) SUCCESS, policy 160949344196 36/36, 선택 2 SKIPPED. 체크 3 DONE: 신규 P2 수용 단계 및 기존 관련 필수 단계 PASS, 원 RA 전체/actual P9 NOT_RUN. [체크 4](CHECK-4-P9-HANDOFF.md).
