# P9.2 — 전체 CPU/Fake GB10 통합 및 회귀 검증

상태 TODO / P0.8-5.9 부분 B 계획. 입력 1891e3b99fa71bb663d2d50c529243a0273f5252, PR #9 Draft, platform-ci 49827582096 SUCCESS. 실제 선행 P9.1 VERIFIED 해당 범위/통합 CI/READY. 예약 branch test/p9.2-cpu-integration, base develop, PR [P9.2] test: CPU 및 Fake GB10 통합 시험. 실제 branch/시험 미생성·미실행. SOURCE_ONLY.

## 1. 목표 및 경계
[P1.5 실행 인계](../../P1-core/P1.5-native-fusion/EXECUTION-TRANSFER-P8-P9.md)의 Recipe/registry/Engine/Lane/alias 연쇄는 IV-05~08/16/19와 기존 원 RC/EA/LG variant의 CPU/Fake 통합 입력이다. 변경 기능의 핵심 실패 경계는 P1.5에서 먼저 검증하며 P9.2 전수는 NOT_RUN이다.

[상위](../implement_plan.md), [P9.1](../P9.1-unit-contract/implement_plan.md), [등록부 계약](../P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md), [572 그룹](../TRANSFER-GROUP-INDEX.md), [실행 격리 계약](CPU-INTEGRATION-CONTRACT.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). P1~P8 actual integrated source and test assets: full applicable L3/L4 CPU/Fake GB10, negative/security/concurrency/recovery and preserved inherited regression. P9.1 complete applicable unit/contract; P9.2 consumes exact receipts and retests impacted scope. P9.3~6 actual hardware/performance/install/release approval independent. No real GPU, model, daemon, host service, privilege, external writes or production tests. Local fixture transport only in isolated runner per contract.

## 2. 고정 project source 및 분석
12 distinct source/test/workflow blobs inspected at input (selected lines); original upstream equivalence not established by project path.
| 고정 경로 / blob | 관측 및 적용 |
|---|---|
| [tests/run_suite.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tests/run_suite.py#L1-L115) / 6a4b9a1947e81d08d9edd32ae18302477f7af9c8 | Per-file direct execution, top-level root/dashboard glob, environment/serving contact observation; separate expected inventory and stronger isolation |
| [tests/run_single.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tests/run_single.py#L1-L150) / eefed176b358ef3887cef5338726bf2de5dbb623 | Grouped and one-process modes, expected counts and permitted skips; inter-group leak requires one-process run |
| [tests/suite_reaper.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tests/suite_reaper.py#L1-L85) / 62d09a1effc85ce7241e6b2ac16b249388c0e641 | Subreaper and owned descendant reporting, not general process cleanup authority |
| [tests/declared.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tests/declared.py#L1-L48) / 39dfa6b8d78b92831065dc8a6eb6b0ba183477d5 | Inherited test counts; independent selector coverage required |
| [tests/test_suite_isolation.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tests/test_suite_isolation.py#L1-L80) / 3d3d553263276cc6606e19c52d3a92c3be576d36 | Import-time HOME and fixture leakage, interrupted setup |
| [tests/test_engine_preflight.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tests/test_engine_preflight.py#L1-L85) / 48ed04f2f1f38b72fa238d58294a668814686121 | Fake proc/SMI and owned/foreign process identity |
| [tests/test_ple_table.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tests/test_ple_table.py#L1-L90) / 1dbbae2bf107247537b6fbe05c1847a867c4cb8b | Tiny fake cache, hashes and symlinks; no actual model |
| [tests/test_proxy_abort.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tests/test_proxy_abort.py#L1-L105) / def241ffedf1e0b482a138bf0f30ca4fd887f327 | Fake engine abort before socket close, test-owned transport |
| [tests/test_fresh_machine.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tests/test_fresh_machine.py#L1-L70) / 03caefeeb77339fa88b52dfac40f1895b8692f33 | Fake docker/id/sudo and installer wall; real execution blocked |
| [tools/ci-local.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/tools/ci-local.sh#L1-L125) / 2b77ea76e0a8f430a7c534b090dde30b3fb41741 | Full and filtered modes; skipped tools and dependencies; not a security sandbox |
| [.github/workflows/ci.yml](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/.github/workflows/ci.yml#L1454-L1595) / 701f0e3880ba5246bbf01657e9c7ecb6eaaf86f3 | Manual suite and single jobs, witness HOME, process reaper, pin/dependency setup outside offline execution |
| [.github/workflows/nightly.yml](https://github.com/kjlee-inlct/spark-ai-platform/blob/1891e3b99fa71bb663d2d50c529243a0273f5252/.github/workflows/nightly.yml#L1-L33) / 5a80a03e9c82d0dd4a05d4703ac0cd268a378875 | Manual one-process pass; no automatic dispatch |
[SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA-01](../../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [위험](../../../audits/RISK-REGISTER.md), [원본 연결 요구](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). -6/-7 exact original repo/ref/path/blob/lines and semantic review. No copying/adoption or execution.

## 3. 실행 자산 및 순서
- [ ] Confirm P9.1 integrated SHA, original qualified IDs and P9.2 applicable variants, actual tests/fixtures/contracts and prior results. Cross-check 35 owner tasks, independent collection, original risk/rights.
- [ ] Build/complete reviewed isolated CPU/Fake runner and deterministic cross-phase integration tests; reuse P2.4/P3.5 and other owner harnesses; do not replace real product boundaries with mocks when CPU implementation is available. Planned logical tests/integration/test_p9_cpu_acceptance.py and tests/contract/test_cpu_runner.py; confirm actual paths at start.
- [ ] Execute applicable cross-phase integration and legacy direct/grouped/single-process suites, script-style and dashboard/browser tests, coverage/fuzz/property/mutation per existing spec. Full CPU regression here, not a general merge gate for unrelated Tasks. Externally dependent steps handled separately per [contract](CPU-INTEGRATION-CONTRACT.md); no unaudited all-workflow execution.
- [ ] Fault injection in owned temporary state only; exact input/expected outcomes, reproducible seeds and interleavings, per-attempt receipts; fix actual defects, retain FAIL, rerun affected and required suite after corrections.
- [ ] Evidence and acceptance: exact candidate SHA/tree, fixture/test/runner hashes, environment, case selection/count/rc/timeout/actual/effect, old failures and open approvals. P9.3 READY/CHANGE_REQUIRED/BLOCKED after integration CI, no actual device authorization.

## 4. IV22 통합 검증 그룹 (NOT_RUN)
| ID | 조건 | 부정/차단 |
|---|---|---|
| IV-01 | exact P9.1 integrated SHA and original group/variant route | missing/stale ledger or unresolved P9.1 required variant blocks |
| IV-02 | independent inventory of root/dashboard/new subfolders and script/browser runners | orphan or shadowed module fails; filename counts not test counts |
| IV-03 | sandbox and witness preflight | no isolated environment/foreign mount/socket/credentials => BLOCKED |
| IV-04 | fixture identity and deterministic clock/events | real proc/SMI/model fallback denied |
| IV-05 | Recipe/registry identity and immutable revision through runtime/gateway | wrong revision/unsupported lane rejected |
| IV-06 | single runtime owner/lease and queue/admission races | double start/mutation or bypass fails |
| IV-07 | UMA/PLE/ATS storage reservation/release accounting | unknown or driver-held memory blocks new admission |
| IV-08 | engine switch/stop/drain/cancel/terminal proof | fake stop timeout never releases or starts another |
| IV-09 | durable journal crash/restart/reconciliation | partial write/unknown receipt not success |
| IV-10 | pin/priority/TTL and duplicate/late requests | bounded deterministic schedules preserve invariant |
| IV-11 | protocol streaming/cancel/error/auth and request identity | early close/foreign key/lease leak fails |
| IV-12 | registry/import/Forge CAS and rights | invalid/blocked artifact or concurrent publication denied |
| IV-13 | benchmark/eval/optimizer proposal-only integration | no direct activate/real provider or metric fabrication |
| IV-14 | UI/CLI/profile/role/session/CSRF and typed receipts | partial/unknown or wrong owner not READY |
| IV-15 | install/migration/backup/restore/cleanup in temp tree | foreign/shared/unknown protected; no real service or delete |
| IV-16 | legacy direct run and grouped/one-process isolation | missing tests, unexpected skip, global env/module leak fails |
| IV-17 | bounded fault injection, contention, negative security regression | no actual OOM, no uncontrolled scheduler |
| IV-18 | owned child reaping, witness hash and effect logs | timeout/leak/contact/unexpected file changes fail |
| IV-19 | coverage/property/fuzz/mutation original applicable floors | no weakened threshold or invented coverage pass |
| IV-20 | result ledger and affected reruns | wrong SHA, count, missing artifact or mixed attempts fail |
| IV-21 | manual CI scope separation and external-step routing | no blanket dispatch; approval/dependency gaps explicit |
| IV-22 | P9.3 handoff with actual device approval still separate | CPU/Fake PASS cannot certify hardware |
IV22 new validation infrastructure groups, separate from original 572 and VL16. Original phase-specific criteria remain owner plans, including resource memory units/ownership, release proof, old lane/contract compatibility and actual external test routes. Planned commands and safety constraints in [실행 격리 계약](CPU-INTEGRATION-CONTRACT.md). No test invocation in P0.8.

## 5. 수용
Every applicable original P9.2 variant and IV group has accepted exact result (or reviewed nonapplicability with proof); no unresolved required failure/missing coverage or unexpected effect. Existing L4 floors and historical failure preservation mandatory where applicable. Offline limitation/unsupported environment remains BLOCKED, not PASS. All 88 original risks and 24 rights candidates retained; no blanket closure, G1~8/R-03 restore UNKNOWN, no external adoption. Owned Git correction/revert only, runtime cleanup limited to test-owned sandbox. P9.2 actual TODO, P9.3 actual approval separate, next P9.3 plan. P0.8-5.9 unchecked.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md): run_suite/run_single/declared/suite_reaper existing direct and grouped/one-process helpers 유지, 294/93/10 direct files + 11 nested actual tree inventory; explicit selector/count/witness and fixture isolation. Manual CPU/Fake GB10 approved safe runner, no prod ci-local/full dispatch/network; IV22 and original variants. 실제 TODO, 선행·원 체크박스·수용 조건 불변.

## 2026-12-19 actual P1.2 이관 입력
[인계](../../P1-core/P1.2-engine-contract/TRANSFER-AND-CONSUMER-HANDOFF.md): EA12/110 중 P9.2 17 integration/regression variants, P9.1 93 별도. RC references do not replace P1.1 original routes. Exact P1.3/P2/P3/P4/P5/P6/P7/P8 consumer and trusted catalog/format/profile/receipt, no-effect scoped witness, SA08-F05+patch_kv prior minimum receipt recheck. 14 nested files static inventory, preserve direct/grouped/one-process and script selectors; actual collection and isolation/timeout/approval mandatory, P9.2 TODO/NOT_RUN.
