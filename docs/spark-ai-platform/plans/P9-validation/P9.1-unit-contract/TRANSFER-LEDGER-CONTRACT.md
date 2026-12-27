# P9.1 — 시험 이관 및 결과 등록부 계약 (계획)

[계획](implement_plan.md), [원 그룹 인벤토리](../TRANSFER-GROUP-INDEX.md), [시험 규약](../../../workflow/TESTING-STANDARD.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). SOURCE_ONLY, proposed schema; actual code and fixture NOT_RUN. Existing original test IDs/expected conditions, failures, rights and approvals are immutable evidence; corrected specification is versioned with rationale and original retained.

## 1. Identity and separation
| record | required fields |
|---|---|
| group | owner_task, original_group_id, source_phase, spec_repo/commit/path/blob/range, requirement/contract/risk/rights references, expected variant coverage, source acceptance link |
| variant | group key + stable variant_id, spec revision, level L0~L6, normal/negative/boundary/regression, fixture identities/digests, expected assertions and outcome, applicable route(s), prerequisites, approval scope, timeout, command argv, working dir, environment allowlist and isolation |
| transfer | variant key, from task/commit/tree, minimum required vs deferred, prior result receipt refs, reason, P9 target, source acceptance evidence, unresolved risk/rights/approval, due stage |
| execution | variant key + target stage + attempt_id, exact tested commit/tree and test/fixture/config digest, runner and environment identity, selected command/selector, expected/collected/executed/pass/fail/error/skip counts, start/end/rc/timeout, actual assertion/evidence hash and protected locator, scope/approval reference, redaction, outcome |
| decision | exact evaluated commit/tree + applicable variant inventory revision, required evidence IDs, missing/stale/blocked/failed/excluded with reason, impact/retest map, review identity, status and next Task |

Composite canonical key owner_task:original_group_id; stable variant_id is scoped to that key; multiple destinations do not duplicate variant count. Use versioned strict JSON schema, reject duplicate keys and unknown enum; arrays for distinct routes and attempt references; use canonical serialization/digest and content-addressed immutable records. No raw tokens/private archive locators, production paths or customer data in public Git. Proposed future source paths: tests/manifest/p9/ for synthetic specifications, tools/validation/ for pure validator/selector, tests/contract/test_validation_ledger.py for schema negative tests. These paths are not yet created; confirm naming and existing layout on actual P1/P9 start. Actual protected raw evidence stays approved local storage; Git holds redacted index and hashes.

## 2. State and acceptance
Planning status and actual results separate. NOT_RUN, SKIPPED_BY_POLICY, BLOCKED, FAIL, PASS, NOT_APPLICABLE (explicit reviewed reason) are per attempt/variant scope. TEST_DEFERRED is transfer disposition, not a result; SOURCE_VERIFIED is source acceptance, not full test result. Missing, empty selection, unexpected skip, timeout, mismatched count, missing assertions or unavailable evidence cannot PASS. Expected negative error is a passing assertion only when expected error and no forbidden effect observed. An actual failure remains immutable after correction; new attempt references prior failure. A prior PASS may be cited as historical but not as current-head result; retest exact affected variants and final candidate per P9.6.

## 3. Coverage and routing
- Every planned group has at least one resolved variant or explicit reviewed BLOCKED/NOT_APPLICABLE reason; no silent default. Actual variant cardinality unknown until P1~P8 implementation. Keep original requirement and exact owner; never dedup RA labels globally.
- Compare independent expected inventory against actual registered keys, fixture selections and collected IDs. Validate route scope and original destination (P9.1 unit/contract, P9.2 integration, P9.3 hardware, P9.4 performance, P9.5 install/recovery, P9.6 final evidence); route-specific variants remain distinct. Missing route or ambiguity must be resolved by owner, not inferred PASS.
- Required minimum tests during P1~P8 are not deferred. Existing FAIL, unresolved approval/rights and NOT_RUN stay explicit. Full CPU/actual approved stages remain separate; P9.1 completes its applicable tests only.
- Use exact commit/tree and environment; prevent mixed-run result aggregation, stale identity, missing or mismatched expected assertions. Any material code/test/config/fixture change invalidates affected current evidence; impact analysis and explicit rerun. No blind retries or approval carryover.
- Scope-bound read-only manifest validation, isolated subprocess with timeout and fixed environment; no network, GPU, service, privilege, external write or model/image download. Positive and negative evidence counts distinct, bounded logs redacted. Execution of arbitrary manifest command disallowed; only reviewed allowlisted selectors/argv.

## 4. Planned verification
Strict schema, duplicate/collision, missing/extra ID, orphan variant, invalid destination, missing source, invalid expected result, stale commit/digest, mixed attempts, skip/empty/timeout, historical FAIL retention, unsafe argv/path/secret, no-effect and redaction. Validate fixtures in temporary directories with synthetic identities and deterministic expected values. Actual output and paths fixed at implementation, no test executed by P0.8.

## P0.8-7 C9-A 실행 경계 보강
unittest discover 명령만으로 case timeout/격리/수집 완전성은 보장되지 않는다. 독립 기대 ID/수집 ID/실행 ID를 비교하고 실제 per-case 120s 계획 ceiling과 전체 stage wall deadline을 reviewed supervisor 또는 동등한 강제 가능한 runner에서 적용한다. timeout 시 owned child containment 및 witness cleanup 확인; 불가 시 BLOCKED/FAIL. 단순 rc=0/skip/empty suite 금지. 실제 runner/manifest/asset 확정 전 실행 불가. [검증](../../P0.8-phase-closure/EXECUTION-VERIFICATION-P9-A.md).

## P1.2 실제 이관 입력 형태 (2026-12-19)
[인계](../../P1-core/P1.2-engine-contract/TRANSFER-AND-CONSUMER-HANDOFF.md): 신규 [EA index](../../../../../tests/manifest/p9/p1.2-ea-transfer.json)와 exact 4 group shards(01-03,04-05,06-10,11-12), CI receipt 및 RC reference-only crosslinks는 선행 실제 입력, 최종 strict schema/runner 구현 아님. P9에서 source/tree 및 index/shard group set·counts·digest, qualified key uniqueness/route, actual fixture/selector, historical attempt match, RC original rows/identity read-only 비교를 수행. 원 group 12·extension variant 동일 group 내 40, related RC key는 소유 P1.1 11/64 원장에 resolve하고 duplicate count 금지. PR merge checkout commit/tree와 head identity 및 historical run scope 분리; P9 exact integrated input 재실행. 128 minimum method와 110 semantic variant 수를 동일시하지 않는다. 모든 P9 결과 NOT_RUN.

## P1.3 실제 이관 입력 (2026-12-19)
[인계](../../P1-core/P1.3-lane-adapters/TRANSFER-AND-CONSUMER-HANDOFF.md), [LG index](../../../../../tests/manifest/p9/p1.3-lg-transfer.json) 및 5 group shards. 원 5/47(33 P9.1/14 P9.2), index 공통 필드 및 group refs 상속, 원 행/source/blob/route/historical run/fixture digest/관련 RC/EA IDs exact 검증 후 독립 variant expanded inventory 및 selector/actual argv를 확정한다. 지정 null은 미확정이지 PASS가 아님; per-case 120s 및 stage deadline 별도 구현. 234 minimum methods와 의미 47 variants 구분, LG-06/P1.4 원 소유 유지, RC/EA 원장 불변. P9 NOT_RUN.

## P1.4 실제 이관 입력 (2026-12-19)
[LG-06 원장](../../../../../tests/manifest/p9/p1.4-lg06-transfer.json) 21 semantic variants(17/4), [전체 P1 정적 추적](../../../../../tests/fixtures/p1/transfer_trace.json) 29/242(197/45). 기존 12 blob 및 original group+variant IDs/route를 고정; P9는 정확한 integrated revision, full expanded fixtures/selector and argv, per-case deadline 및 stage supervisor를 검증한다. 별도 HARNESS manifest의 2 case와 242 variant는 다른 단위, historical method PASS는 variant PASS가 아님. 전체 P9 NOT_RUN.

## P2.1 실제 이관 입력 (2026-12-20)
[RO 인덱스](../../../../../tests/manifest/p9/p2.1-ro-transfer.json) 및 8 group shards, [인계](../../P2-resources/P2.1-resource-observation/TRANSFER-AND-CONSUMER-HANDOFF.md). 원 8 group / 80 의미 변형(64 P9.1/16 P9.2), 36 blob pins, exact source/merge checkout tree 및 49 unit/7 contract representative methods 확인. P9 실행의 expanded fixture/selector/argv 및 실제 소스 revision, 환경/격리/deadline 독립 검증은 후속. 원래 기대조건/위험/권리 및 NOT_RUN 보존, P9 결과 전체 NOT_RUN.

## P2.2 실제 이관 입력 (2026-12-21)
[MP 인덱스](../../../../../tests/manifest/p9/p2.2-mp-transfer.json) 및 10 group shards, [인계](../../P2-resources/P2.2-memory-policy/CHECK-5-MP-TRANSFER.md). 원 10/63(48 P9.1/15 P9.2), 43 exact pins. 기존 17 및 합성 HOLD 13 TEST_DEFERRED, 미구현/증거 부재 33 BLOCKED, 모든 P9 NOT_RUN. BLOCKED를 단순 미실행으로 낮추지 않고 actual source/authority/approval 해결 전 selector 배정 금지. 기존 inline 예제는 exact fixture가 아님, required_fixtures=[]/argv=null; 독립 expanded inventory, fixture digest, exact integrated source, 실행 환경/timeout/argv 확인 후 실행. 실제 P9.3/4 별도 승인.

2026-12-27 [P2.3 체크 5-A](../../P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) [PS/RL 인덱스](../../../../../tests/manifest/p9/p2.3-ps-rl-transfer.json): 13/77 의미 변형(43 P9.1/34 P9.2, 29 TEST_DEFERRED/48 BLOCKED), 역사 56 blob/67 representative method refs; 정적 7+대표 67 PASS, exact CI 대기. 원 572 그룹 및 P9 자체 134 불변. 전체 P9 NOT_RUN, 실제 FS/reader 및 P2.2/P3 authority와 RL 차단 유지. P2.3 3/5, 체크 4/5 미완료.

2026-12-27 [P2.3 체크 5-B](../../P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 교차 SA 위험 7개/추가 역사 pin 5 및 순환 의존 기록, 원 77 변형의 owner/state/NOT_RUN 및 source/selector/fixture 경계 불변. 권한 미구현은 BLOCKED, P9 시험만의 보류로 승격 금지.

2026-12-27 [P2.3 source 범위 처분](../../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): index source_scope_disposition는 실제 책임/해소 조건 추가이며 original group/owner/variant/state/selector/fixture/route/NOT_RUN 불변. 정적 9/9은 이관 증거만 검증.

2026-12-27 [P2.4 RA 이관 인덱스](../../../../../tests/manifest/p9/p2.4-ra-transfer.json) 및 [인계](../../P2-resources/P2.4-resource-acceptance/CHECK-4-P9-HANDOFF.md). 기존 31/220 reference-only, RA 8/15 의미 변형, RA-08 P9.1/2 공통 요구를 각 route key로 분리(16 targets). 전체 P9 NOT_RUN, actual selector/fixture 미등록 및 실제 gate 별도 승인. 역사 source CI 52053352166 SUCCESS와 source-only 대표 5/27, local 13/13은 P9 PASS 아님.
