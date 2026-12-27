# P9 시험 이관 등록부 — 계획 인벤토리

입력 3380872de5c15f4be0611cddb0cd985334831d86, PR #9, platform-ci 49826539192 SUCCESS. P0.8-5.9 부분 A. [P9 상위](implement_plan.md), [P9.1](P9.1-unit-contract/implement_plan.md), [등록부 계약](P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md), [정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). 상태 PLANNED / NOT_RUN. P1~P8 8개 수용 문서에 명시된 그룹 행만 정적 추출: 35 child, 572 qualified groups; 실제 variant 및 test count 미확정. 신규 P9 자체 검증 그룹은 별도, 원 572 그룹에 합산하지 않는다.

| Phase | 그룹 | 원 수용 문서 |
|---|---:|---|
| P1 | 29 | [수용](../P1-core/P1-PLAN-ACCEPTANCE.md) |
| P2 | 39 | [수용](../P2-resources/P2-PLAN-ACCEPTANCE.md) |
| P3 | 62 | [수용](../P3-orchestration/P3-PLAN-ACCEPTANCE.md) |
| P4 | 80 | [수용](../P4-gateway/P4-PLAN-ACCEPTANCE.md) |
| P5 | 74 | [수용](../P5-registry/P5-PLAN-ACCEPTANCE.md) |
| P6 | 104 | [수용](../P6-lab/P6-PLAN-ACCEPTANCE.md) |
| P7 | 90 | [수용](../P7-cockpit/P7-PLAN-ACCEPTANCE.md) |
| P8 | 94 | [수용](../P8-release/P8-PLAN-ACCEPTANCE.md) |
| 합계 | 572 | 35 child |

## ID 충돌 발견 및 해결 계약
원 ID 단독으로는 고유하지 않다: 550 distinct labels, 14 collision labels, 22 excess occurrences. RA prefix는 P2.4 resource, P5.4 registry, P8.4 release에서 재사용한다. 원 ID를 변경하거나 병합하지 않는다. 등록 키 `owner_task + original_group_id`, variant key adds immutable variant_id, execution target and attempt are separate. 예: P2.4:RA-01, P5.4:RA-01, P8.4:RA-01. 정확한 원 ID 및 Phase/owner를 보존하며 suffix만 보고 join/dedup 금지. 동일 owner+ID 중복은 오류. 기존 원문/위험 ID/시험 결과 상태 변경 없음.
| 충돌 원 ID | 책임 |
|---|---|
| RA-01 | P2.4, P5.4, P8.4 |
| RA-02 | P2.4, P5.4, P8.4 |
| RA-03 | P2.4, P5.4, P8.4 |
| RA-04 | P2.4, P5.4, P8.4 |
| RA-05 | P2.4, P5.4, P8.4 |
| RA-06 | P2.4, P5.4, P8.4 |
| RA-07 | P2.4, P5.4, P8.4 |
| RA-08 | P2.4, P5.4, P8.4 |
| RA-09 | P5.4, P8.4 |
| RA-10 | P5.4, P8.4 |
| RA-11 | P5.4, P8.4 |
| RA-12 | P5.4, P8.4 |
| RA-13 | P5.4, P8.4 |
| RA-14 | P5.4, P8.4 |
[원 그룹 P1~P4](TRANSFER-GROUPS-P1-P4.md), [원 그룹 P5~P8](TRANSFER-GROUPS-P5-P8.md). 572/572 원 행 owner/ID/주요 목적지 일치 확인(Phase 1은 원문의 공통 P9.1/2 명시 적용). 보충 actual route는 원 수용 문서 및 child 조건에서 -5.9/-6에 전수 확인. P9.1은 전체 인벤토리의 variant 분류/완전성 검증을 담당하지만 P9.2~6 전용 시험을 P9.1에서 실행하지 않는다. 모든 계획 원문 및 과거 FAIL 보존. -6 의미적 누락/조건 전수, -7 구조/실행 가능성, 실제 P1부터 test assets와 result ledger 누적.

## 실제 Child 이관 등록 (계획 인벤토리와 별도)

| Owner | 원 그룹 | 등록 variant | 근거 / 상태 |
|---|---:|---:|---|
| P1.1 | 11 | 64 | [이관/소비 계약](../P1-core/P1.1-recipe-schema/TRANSFER-AND-CONSUMER-HANDOFF.md), [JSON 원장](../../../../tests/manifest/p9/p1.1-rc-transfer.json), TEST_DEFERRED / P9 NOT_RUN, P1.1 source 수용·통합 완료(원장 작성 당시 상태 보존) |
| P1.2 | 12 | 110 | [이관/소비 계약](../P1-core/P1.2-engine-contract/TRANSFER-AND-CONSUMER-HANDOFF.md), [JSON 인덱스](../../../../tests/manifest/p9/p1.2-ea-transfer.json), 93 P9.1 / 17 P9.2; TEST_DEFERRED / P9 NOT_RUN, 5D DONE(CI 50409344839 SUCCESS), child 최종 수용 전 |
| P1.3 | 5 | 47 | [이관/소비 계약](../P1-core/P1.3-lane-adapters/TRANSFER-AND-CONSUMER-HANDOFF.md), [JSON 인덱스](../../../../tests/manifest/p9/p1.3-lg-transfer.json), 33 P9.1 / 14 P9.2; TEST_DEFERRED / P9 NOT_RUN, 체크 5 DONE, 체크 6 별도 |

원 572 그룹 총계/원문 불변. 실제 variant는 의미 단위 등록으로 test method 수와 다르며 P9에서 full collection/selector 검증 및 원 조건 대조 필요.

- P1.1 체크 5 [보충 실행 원장](../../../../tests/manifest/p9/p1.1-rc-review-receipt.json): 기존 원장 11/64 및 역사적 43 method 유지, 수정 head 48 method PASS와 신규 5개 대표 시험 연결. 전체 P9 NOT_RUN, 최종 source acceptance는 체크 6.

2026-12-18 [5R-2B4 계획 인계](../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md): 입력 16eb1c289d3da40c2ae50e2a98ba1bc149716c8f, 두 원 그룹 상세에서 572/572 owner-qualified IDs 및 35 child 정적 대조. 기존 P1.1 11/64 원장 불변. P1.2 EA-01~12와 5B/5C 추가 variant는 5D에서 actual stable ID/selector/receipt/destination 등록 예정, 미등록/NOT_RUN이며 현재 4/6 및 5B-1 CI FAIL. 현재 중첩 11 test files(10 unit, 1 contract)는 기존 비재귀 수집 보완 필요. 원 572 및 별도 134 총계 불변.

2026-12-19 5D actual 이관 작성: P1.2 12 원 EA / 110 variants(70 원 조건+40 확장성, 93 P9.1/17 P9.2). index+4 group shards, [CI receipt](../../../../tests/manifest/p9/p1.2-ea-minimum-receipts.json), [RC crosslinks](../../../../tests/manifest/p9/p1.2-rc-crosslinks.json)에서 P1.1 RC 11/64 참조(55 연결/9 원 소유 범위)만, RC 레코드 중복 0. 등록 합계 P1 두 child 23 원 groups/174 variants(P9.1 147/P9.2 27), 572 원 그룹/35 child 및 P9 자체 134 불변. 128 minimum CI method는 실제 full variant count 아님. 최신 nested 14 파일(12 unit/2 contract) 정적 method 128/128 exact CI 일치. 기존 비재귀 runner 누락 방지/독립 collection 및 전체 variants execution P9 responsibility. 5D DONE(CI 50409344839 SUCCESS; 원격 7/7 blob, 기존 P1.1 원장 불변), P9 NOT_RUN.

2026-12-19 P1.2 [최종 평가](../P1-core/P1.2-engine-contract/FINAL-EVALUATION.md): 소스 DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED, EA 12/110(P9.1 93/P9.2 17) 및 RC 11/64 참조 원장 불변. 128 최소 CI historical method와 FAIL 보존. 전체 P9 NOT_RUN, 통합 게이트 별도.

2026-12-19 P1.3 이관: 원 LG 5 groups/47 variants(33 P9.1/14 P9.2), index+5 shards, 37 RC/EA ID 참조만(원장 불변), LG-06은 P1.4. actual 누적 28 groups/221 variants(180/41); 원 572/35 child 및 P9 자체 134 불변. CI 50450965294 SUCCESS(주요 234 methods)와 의미 variant count 분리, P9 NOT_RUN. 체크 5 DONE, 최종 소스 수용 및 exact 마감 head CI 별도. [인계](../P1-core/P1.3-lane-adapters/TRANSFER-AND-CONSUMER-HANDOFF.md).

2026-12-19 P1.3 [최종 평가](../P1-core/P1.3-lane-adapters/FINAL-EVALUATION.md): 산출물 DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED; 5/47(33/14) 및 37 reference-only IDs, 기존 원장 및 원 572/35/P9 134 불변. 체크 5 마감 CI 50451501706 SUCCESS, 전체 P9 NOT_RUN. LG-06/P1.4 및 P9 최종 execution 별도.

2026-12-19 P1.3 PR #12 MERGED, develop e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5 / push CI 50451962177 SUCCESS. 28 actual groups/221 variants(180/41) 유지; P1.4 PR #13 착수 준비, LG-06/29 전체 정합·추가 실제 등록 책임. P9 NOT_RUN.

2026-12-19 P1.4 [LG-06 등록 및 전체 추적](../P1-core/P1.4-core-acceptance/implement_plan.md): [원장](../../../../tests/manifest/p9/p1.4-lg06-transfer.json), [정적 추적](../../../../tests/fixtures/p1/transfer_trace.json), 1/21(17/4) 신규, P1 누적 29/242(197/45), 기존 원장 불변. 검증 CI 대기, P9 NOT_RUN. 572/35 child 및 P9 자체 134 불변.

2026-12-19 P1.4 체크 4 DONE: 29/242(197/45), 신규 6 static reconciliation methods 및 기존 필수 CI 50474776421 SUCCESS. [근거](../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md). 원 572/35/P9 자체 134 및 원 12 blob 불변, P9 NOT_RUN.

2026-12-27 [P2.3 체크 5-A](../P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) [PS/RL 인덱스](../../../../tests/manifest/p9/p2.3-ps-rl-transfer.json): 13/77 의미 변형(43 P9.1/34 P9.2, 29 TEST_DEFERRED/48 BLOCKED), 역사 56 blob/67 representative method refs; 정적 7+대표 67 PASS, exact CI 대기. 원 572 그룹 및 P9 자체 134 불변. 전체 P9 NOT_RUN, 실제 FS/reader 및 P2.2/P3 authority와 RL 차단 유지. P2.3 3/5, 체크 4/5 미완료.

2026-12-27 [P2.3 체크 5-B](../P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 원장 cross_phase_trace; SA01/SA02 7개 risk 및 5 pin, P3/P5/P8 실제 책임·권한 순환 차단. 13/77 및 전체 원 그룹 수, P9 NOT_RUN 불변.

2026-12-27 [P2.3 source 범위 처분](../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): 48 BLOCKED 원 ID/owner와 13 group actual 후속 책임/RA8 인계 보존; 기존 77 variant, 29 TEST_DEFERRED/48 BLOCKED 및 원 P9 NOT_RUN/원 572 group 불변. 시험 승인 아님.

2026-12-27 P2.4 체크 2 [구현](../P2-resources/P2.4-resource-acceptance/CHECK-2-TRANSFER-HARNESS.md), [합성 인벤토리](../../../../tests/fixtures/p2/acceptance/transfer_inventory.json): 기존 31/220(139 TEST_DEFERRED/81 BLOCKED) reference-only, RA8/15 신규 의미 변형(8 TEST_DEFERRED/7 BLOCKED, RA-08 P9.1/2·나머지 P9.2), 모두 NOT_RUN. 원 572/35 및 P9 자체 134 불변. 고정 RO 5 case/27 assertions와 실제 P9 selector/receipt는 별개, 체크 4 actual 이관 확정 전.

2026-12-27 P2.4 체크 4 [RA 이관 index](../../../../tests/manifest/p9/p2.4-ra-transfer.json), [P9/SA 인계](../P2-resources/P2.4-resource-acceptance/CHECK-4-P9-HANDOFF.md): 39/235(기존 31/220 reference-only, RA 8/15 추가), 147 TEST_DEFERRED/88 BLOCKED, RA 16 route targets, 전부 NOT_RUN. P9.3/4/5 별도 승인. 대표 exact CI 52053352166 SUCCESS, 신규 이관 검증 2 포함 로컬 13/13 PASS; 이관 head CI 대기. 572/35/P9 134 불변.
