# P9.1 — 전체 단위·계약·부정 시험 및 이관 등록부

상태 TODO / P0.8-5.9 부분 A 계획. 입력 3380872de5c15f4be0611cddb0cd985334831d86, platform-ci 49826539192 SUCCESS(policy SUCCESS; 선택 job 2개 SKIPPED). PR #9 Draft. 실제 선행 P8 SOURCE_VERIFIED/통합 CI/READY. 예약 branch test/p9.1-unit-contract, base develop, PR [P9.1] test: 전체 단위 및 계약 시험. 실제 branch/시험 미생성·미실행. SOURCE_ONLY.

## 1. 범위
[P1.5 실행 인계](../../P1-core/P1.5-native-fusion/EXECUTION-TRANSFER-P8-P9.md)의 RC-01~11/EA-01~12/LG-01~06 해당 전체 단위·계약 variant를 기존 owner-qualified 원장과 결합한다. P1.5의 제품 구현/필수 최소 시험을 대신하지 않으며, 이 문서 시점 전체 P9.1 실행은 NOT_RUN이다.

[상위](../implement_plan.md), [등록부 인벤토리](../TRANSFER-GROUP-INDEX.md), [등록부 계약](TRANSFER-LEDGER-CONTRACT.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험 규약](../../../workflow/TESTING-STANDARD.md), [검증 게이트](../../../workflow/VERIFICATION-GATES.md). P1~P8 572 원 그룹/35 child inventory, preserve original variants and routes; run applicable full unit/contract/negative on exact P9.1 input. P9.2 integration/CPU and P9.3~6 real stages separate. No actual GB10, model, install, network, privilege or release. P0.8 planning does not execute tests or create fixture.

## 2. 고정 기존 코드 및 분석
| project baseline / blob | 관측 및 활용 |
|---|---|
| [platform_ci.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/3380872de5c15f4be0611cddb0cd985334831d86/tools/platform_ci.py#L13-L113) / a74bd42c07d7979cc1b7d9d1ffc0a096ee514002 | canonical task/path validation, syntax and DAG; preserve mandatory CI, not a product test |
| [test_platform_ci.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/3380872de5c15f4be0611cddb0cd985334831d86/tests/test_platform_ci.py#L12-L53) / 365c0fbe91c0a57d949a531ea37d475f731a5af8 | isolated tempdir and invalid task/dependency tests; pattern for manifest negative validation |
| [test_layout.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/3380872de5c15f4be0611cddb0cd985334831d86/tests/test_layout.py#L98-L186) / bfa3409f34da9f6624ca4d23babb0ca2863c7728 | layout, case collision and links; maintain existing rules |
원본 분석: [SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA 인덱스](../../../audits/source-analysis/README.md), [위험](../../../audits/RISK-REGISTER.md), [P0.8 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [원본 추적 요구](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). P1~P8 exact acceptance blobs and child plan links in [등록부](../TRANSFER-GROUP-INDEX.md); project source evidence not upstream equivalence. -6/-7 verify original repo/commit/path/blob/range and semantic coverage. No new third-party reuse.

## 3. 예정 구현/실행 순서
- [ ] Confirm P8 integrated exact HEAD, all 35 child acceptance evidence, source/fixture/test versions, rights/approval. Validate complete transfer manifest vs original inventory; if incomplete owner resolution before acceptance.
- [ ] Implement/validate shared ledger and safe selector per contract; actual paths/commands reconciled with P1~P8 assets. Use original expected assertions and explicit variants, no renumbering. Record required minimum historical receipts and original FAIL.
- [ ] Inventory and collect unit/contract/negative tests for every applicable group variant; independent expected vs collected set. Execute isolated reviewed selectors, deterministic fixture inputs, fixed seed where relevant, timeout and no production effect.
- [ ] Fix actual source/test defects in scoped branch, track risk/requirement and change impact, rerun affected and required regressions; preserve failed attempts. CI exact head.
- [ ] Record actual result ledger (counts, rc, exact SHA, env, command, expected/actual, evidence digest, exceptions); no false PASS. P9.2 handoff integration variant map, dependencies, unresolved non-P9.1 scope and readiness assessment.

## 4. P9.1 자체 검증 그룹 (NOT_RUN)
| ID | 검증 조건 | 부정 조건 |
|---|---|---|
| VL-01 | qualified group identity and RA collision | raw ID merge rejected |
| VL-02 | original inventory completeness 572 groups and 35 owners | missing/extra/orphan rejected |
| VL-03 | strict schema/version/canonical digest | unknown enum/duplicate field rejected |
| VL-04 | source/contract/risk/rights links | missing source or approval cannot pass |
| VL-05 | variant coverage and stable keys | empty variant or duplicate rejected |
| VL-06 | route and level separation | real-only variant not dispatched |
| VL-07 | mandatory vs deferred | required minimum cannot be deferred |
| VL-08 | exact test command/fixture identity | unreviewed argv or changed fixture denied |
| VL-09 | isolation and timeout | network/GPU/service/write denied |
| VL-10 | expected vs actual counts and selectors | zero/skip/timeout/error not pass |
| VL-11 | normal/negative assertions and no effect | wrong error or hidden mutation fails |
| VL-12 | prior FAIL / new attempt linkage | history rewrite rejected |
| VL-13 | commit/tree/environment binding | stale/mixed evidence denied |
| VL-14 | change impact and rerun | old pass not new proof |
| VL-15 | redaction and protected evidence | secret/private locator absent |
| VL-16 | result decision and P9.2 handoff | unresolved mandatory variant blocks |
VL16 are new validation infrastructure groups, not a change to original 572 groups. Proposed commands after implementation: `python3 -m unittest discover -s tests/contract -p 'test_validation_ledger.py' -v`; `python3 -m unittest discover -s tests/unit -p 'test_*.py' -v`; `python3 -m unittest discover -s tests/contract -p 'test_*.py' -v` only when actual directories/selectors and manifest agree. Python 3.12 compatible isolated CPU runner, reviewed env/fixture, per unit/contract case default 120s ceiling subject to actual spec, suite budgets explicitly set after inventory; no network/GPU/service. Collect count independently; nonzero exit/timeout/unexpected skip/zero collection fails required stage. Existing tests using other runners executed through exact original commands, not silently omitted. Mandatory `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py` and platform-ci. Proposed command paths not verified as future assets; actual execution manifest required. Full L4 integration deferred to P9.2, not P9.1 pass criteria.

## 5. 수용 및 복구
Every applicable P9.1 variant executed and accepted on exact source with complete evidence, no unresolved mandatory defect or missing coverage; all remaining destinations and approvals explicitly routed. P9.1 source/verification scope distinct from actual runtime/operational certification; P9.2 plan evaluation READY/CHANGE_REQUIRED/BLOCKED after integrated CI. Preserve risks 88 (existing 87 REVIEW/NOT_RUN and historical closed SA08-F05), candidate rights 24 and G1~8; original condition and scope per owner, no blanket closure. R-03 G7/restore UNKNOWN, protected source archive and actual approval boundaries unchanged. Owned non-force Git correction/revert, no live recovery. Current actual TODO/NOT_RUN, next P9.2 plan; -5.9 unchecked.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md): 원 572/35 child qualified IDs, P1.1 RC11/64, P1.2 EA12+5D 추가 variant 계획은 actual ledger 별도. current layout delta(core/engines) 및 11 nested test files explicit selector/collection; existing mandatory CI and FAIL retain. VL16, unit/contract exact integrated SHA only. 실제 TODO, 선행·원 체크박스·수용 조건 불변.

## 2026-12-19 actual P1.2 이관 입력
[인계](../../P1-core/P1.2-engine-contract/TRANSFER-AND-CONSUMER-HANDOFF.md), [인덱스](../../../../../tests/manifest/p9/p1.2-ea-transfer.json): owner-qualified EA12/110 중 P9.1 93; P9.2 17 별도. index + 4 shards 결합 및 RC11/64 참조·dedup 검증, [CI history](../../../../../tests/manifest/p9/p1.2-ea-minimum-receipts.json) 증거 128 method 및 FAIL 2 보존. Static 14 nested files(12 unit, 2 contract), actual runtime collection/expanded variant selectors, watchdog/isolated evidence required. 원 VL16 및 원 그룹·P1.1 원장 불변, P9.1 TODO/NOT_RUN.
