# P5.4 — Registry 통합 수용 및 P6 인계

상태 TODO / P0.8-5.5 부분 D 계획. 입력 cfaf676ad2dfe5acb41436617862b6a13a2e71e9, PR #9 Draft, platform-ci 49730763046 SUCCESS. 선행 P5.1~5.3 SOURCE_VERIFIED/통합 CI/READY. 예약 branch test/p5.4-registry-acceptance, PR [P5.4] test: Registry 수용 시험, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 경계
[상위](../implement_plan.md), [전체 계획 수용](../P5-PLAN-ACCEPTANCE.md), [위험 추적](../P5-RISK-TRACE.md), [P5.1 Registry](../P5.1-registry/IMMUTABLE-REGISTRY-CONTRACT.md), [P5.2 Import](../P5.2-sparkrun-import/SPARKRUN-IMPORT-CONTRACT.md), [P5.3 Forge](../P5.3-recipe-forge/FORGE-ACTIVATION-CONTRACT.md), [P1 수용](../../P1-core/P1-PLAN-ACCEPTANCE.md), [P2 수용](../../P2-resources/P2-PLAN-ACCEPTANCE.md), [P3 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P4 수용](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [RECIPE](../../../contracts/RECIPE.md), [ADR-0003](../../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [migration](../../P0.6-lane-mapping/MIGRATION-ROLLBACK.md).
통합 시험 자산 및 manifest를 작성하고 IR18+SI20+FA22 원 조건을 유지, RA14 횡단 그룹을 추가. P5.1 legacy 6, P5.2 official SparkRun 6, P5.3 Studio 6 고정 source/test blob 및 R-03 보존 감사/재조회 404 제한 재사용. 이번 신규 제품 소스 실행/전수 감사 아님. 실제 착수 전 변경 source/legacy delta/SA07/10, F01/F07 권리 재검토. No real engine/GPU, download/build/patch/cleanup, production DB/config/alias/service mutation, parser install or external source adoption without gates. P5.2 YAML required scope cannot be silently waived, P5.4 integrates blocked disposition and gate decision, not blanket PASS.

## 2. 예정 파일 및 격리 harness
| 예정 경로 | 책임 |
|---|---|
| tests/p5_acceptance.py | 74 group ID/variant/selector/expected/scope/rights/evidence manifest |
| tests/fixtures/p5/acceptance/ | synthetic recipes/manifests/rights/approval/op/epoch and fault scripts |
| tests/integration/test_p5_registry_acceptance.py | RA01~04, RA08/09/12/14 identity, rights, import, DB |
| tests/integration/test_p5_activation_acceptance.py | RA05~07/10/11 staging, CAS, rollback, cross-store |
| tests/integration/test_p5_lab_handoff.py | RA12~14 measurement identity, proposal-only, read views |
| 기존/선행 | P5.1~3 unit/contract; P1 canonical/Adapter, P2 resource, P3 lifecycle/lease, P4 Gateway read port, legacy dashboard/Lane tests |
Use actual P5 source with isolated temp DB/owned tempdir; narrow actual P1 provider/validator and P3 journal port if available, deterministic fake P2/P3 effect executor, clock/barriers/faults, no production DB or actual credentials/network/Docker/systemd/GPU. Crash test only owned test child. SQLite + filesystem separate transaction and unknown-held path; fake proof not production durability. Mandatory nonempty checks, forbidden-effect spies zero. Actual safe paths/selectors verified against source.

## 3. 횡단 시험 명세 (NOT_RUN)
| ID | 원 조건 / 합격 | 개발 중 최소 대표 |
|---|---|---|
| RA-01 | canonical recipe/model/engine/provenance immutable identity across provider/import/Forge, alias separate | same body same digest, changed semantic field new revision, no overwrite |
| RA-02 | legacy 22 Lane/29 target/9 installer choices, read-only projection and exact namespace | preserved parity, no silent adoption |
| RA-03 | strict SparkRun version/field/engine/JSON/YAML and parser bounds, unsupported/hook/secret/path denial | duplicate/unknown/malformed rejected, YAML blocked explicit |
| RA-04 | dry-run/preview deterministic, stale approval/raw/canonical digest and registration idempotency | zero write/effect on preview; authorized registration only |
| RA-05 | Forge exact/adapted/heuristic, typed lineage/diff, V0~8 evidence and affected stale | no automatic promotion/activation |
| RA-06 | approved stage manifest + P2 reservation + P3 fenced prepare, artifact root/hash/owner and partial fail | no side effect before approval; old ref preserved |
| RA-07 | atomic catalog CAS/epoch/history/receipt, concurrent writers/ABA, immutable stage publication | one winner; old/new exact state; no partial pointer |
| RA-08 | rights/source/credential scope, revoked/UNKNOWN, G7/B blocks and conditional dependencies | no stage/activate blocked input, no hidden fallback |
| RA-09 | scoped reader/visibility, coherent snapshot and unknown vs absent, Gateway no direct writer | no leaks or mixed identity; installed ≠ resident |
| RA-10 | cross-store handoff and active lease on alias change, unknown holds, no second authority | existing lease/serving unchanged, no unsafe cleanup |
| RA-11 | crash/IO/disk-full/lock/commit uncertainty, rollback exact snapshot/new epoch and unavailable prior | reconcile receipt, no blind retry/reset/delete |
| RA-12 | P6 pinned measurement/evidence identity and P7 typed controls, proposal-only optimizer | no direct activation/execution, stale metrics not PASS |
| RA-13 | approved recovery/migration plan, legacy/config regression, retained history/ref | synthetic restore proof only; no production migration |
| RA-14 | manifest ID/variant/selector/evidence and 18 risk/rights/F01/F07/P9/P6 transfer | reject missing/stale/empty, no false certification |
RA14 added, original 60 retained. P9.1/2 all variants, P9.3 separately approved actual pinned artifacts/recipe/parser/engine lifecycle, P9.4 parser/concurrency/pressure, P9.5 migration/restore/rollback, P9.6 final evidence. Existing mandatory safety/negative/contract/regression representatives and RA14 minimum retained; no optional rights waiver.

## 4. Actual checklist and commands
- [ ] P5.1~3 exact integrated source/CI/evidence, SA07/10, F01/F07 and 18 risks/rights, blocked YAML/R-03 disposition.
- [ ] implement 74-group manifest and fixtures, cross-store identity/approval/atomicity/rollback/no-effect boundaries.
- [ ] run RA01~14 representatives and affected mandatory tests; stale/missing/failed evidence rerun, no unapproved artifact.
- [ ] record exact SHA/command/env/selector/count/rc/expected/actual/scope/approval/rights/remaining reason, P9 ID+variant+destination ledger, SA analysis/index, P6 handoff.
- [ ] P5 SOURCE_VERIFIED; evaluate P6 READY/CHANGE_REQUIRED/BLOCKED, same-PR merge basis before merge, required CI/review/conflict check, post-merge develop SHA/CI/delta and P6 READY before actual P6.1.
예정 Python 3.12 stdlib, tempdir/fake ports/clock/faults, PYTHONDONTWRITEBYTECODE=1, 120s/command. `python3 -m unittest discover -s tests/integration -p 'test_p5*acceptance.py' -v`, `python3 -m unittest discover -s tests/integration -p 'test_p5_lab_handoff.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_registry*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_sparkrun*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_forge.py' -v`, affected P1~P4 contract and P5 contract selectors, `python3 -m unittest discover -s dashboard/tests -p 'test_recipes.py' -v`, `python3 -m unittest discover -s dashboard/tests -p 'test_registry.py' -v`, `python3 tests/test_lane_registry.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. RA-07/11은 P5.1/3의 격리 SQLite/파일 publication fault/reopen 조건을 재사용. Integration에서 tests/p5_acceptance.py manifest/receipt/집계 경로를 호출하여 RA-14 empty/missing/duplicate/FAIL/skip/stale/rights mismatch를 검증한다. P2 RA와 P5 RA는 owner+ID로 구별한다. test_p5_lab_handoff.py는 acceptance glob에 포함되지 않으므로 RA12~14 별도 selector 유지. 임시 manifest/report 경로, 실제 entry/count/120s bound 명시; 별도 CLI 강제 아님. All prospective NOT_RUN. Verify actual safe path/selector. No product or operational PASS from static checks.

## 5. 수용/rollback/인계
[정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md), [시험](../../../workflow/TESTING-STANDARD.md), [Git](../../../workflow/GIT-WORKFLOW.md), [자율 전환](../../../workflow/AUTONOMOUS-DEVELOPMENT.md), [위험](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md). 18 risks retain original REVIEW/NOT_RUN; no actual closure. F01/F07 all original candidate/gates remain; R09/G7/B02 and R-03 restore UNKNOWN; YAML dependency and supported subset conditional. P6 consumes pinned recipe/engine/model/artifact/plan and workload identity, immutable receipts, read-only catalog and proposal-only Forge; no direct writer/activation/runtime bypass. P3 only execution/admission; P2 resource evidence; P6 isolated authorized trial and quality/performance regression, no actual execution here. Git owned non-force revert only; operational restore separate P8/P9. Plan acceptance P0.8-5.5 only; actual P5 TODO.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B2 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P5-REGISTRY.md): IR18+SI20+FA22+RA14=74 및 모든 variant 유지. 기존 harness/temp DB·exact identity/rights/CAS/cross-store fault/legacy parity, P6 read-only receipt/proposal, no effect/activation. YAML 미실행/권리 차단은 수용 면제 아님. 실제 TODO, 선행 조건/기존 체크박스/수용 기준 불변.

## Phase 융합 수용 직접 연결 (GOV-04)
기존 마지막 종료 평가 체크에 [필수 융합 수용](../../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
