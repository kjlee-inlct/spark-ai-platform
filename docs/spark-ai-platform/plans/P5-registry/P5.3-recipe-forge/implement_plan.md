# P5.3 — Recipe Forge 및 Atomic Activation

상태 TODO / P0.8-5.5 부분 C 계획. 입력 cefefa1427fe26072c00343efb5fdb7e95570458, PR #9 Draft, platform-ci 49728320164 SUCCESS. 선행 P5.2 SOURCE_VERIFIED/통합 CI/READY 및 P5.1 Registry 수용. 예약 branch feat/p5.3-recipe-forge, PR [P5.3] feat: Forge 및 활성화, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 비목표
[상위 P5](../implement_plan.md), [P5.1 계약](../P5.1-registry/IMMUTABLE-REGISTRY-CONTRACT.md), [P5.2 계약](../P5.2-sparkrun-import/SPARKRUN-IMPORT-CONTRACT.md), [P1 schema](../../P1-core/P1.1-recipe-schema/implement_plan.md), [P2 예약/반환](../../P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md), [P3 lifecycle](../../P3-orchestration/P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md), [P4 수용](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [RECIPE](../../../contracts/RECIPE.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [C-07](../../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md), [R-02](../../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [SA-07](../../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md), [SA-10](../../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md).
목표: deterministic proposal-only Forge, exact/adapted/heuristic provenance, typed field-level diff, immutable revision, identity-bound validation/rights/evidence, authorized stage/manifest/snapshot, atomic catalog pointer activation and rollback/reconcile. P3 sole runtime authority remains; catalog selected ≠ desired/installed/serving/READY. P5 owns artifact staging workflow contract, P3 approves and fences actual lifecycle/prepare effect with P2 resource assessment/reservation; P5.3 CPU/fake implementation no live download/build/patch/install/launch. P6 proposal-only optimizer consumes same Forge contract, P7 operator routes later. No arbitrary source sync, raw shell, runtime migration, cleanup/GC, auto deployment, external package or code adoption.

## 2. 고정 소스 근거
R-02 TheAwaken1/Spark-Studio @ 6062680394b43e487a175c55c877350929fad2b6, 6 fixed blobs directly retrieved; prior [root/license audit](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md), [dependency audit](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md). New review is static, not full-file rights audit or executed tests.
| path / blob | 관측 및 설계 차이 |
|---|---|
| forge.py / ef4442817c5f14d0ded166f18f68f28bec253fd9 | 37–192 candidate source/fit/adaptation declarations; 370–427 finalization and exact/registry/similar/heuristic order, upstream exception swallowed; no silent fallback/auto defaults, explicit evidence and unavailable status |
| recipe_brain.py / 67b24c4ad87d55996b5886a3431d6d456ef7d800 | 371–450 quant/family sizing, image/flags, host/memory defaults, remote code option; our typed proposals, no guessed runtime defaults or remote code, actual P1/P2 validation |
| recipe_guard.py / 9c456d049c6d5433087a1841afff50ec49357f18 | 121–203 file snapshot, retention unlink, restore overwrites live YAML; independent immutable snapshot and no auto prune, atomic CAS history instead |
| registry.py / d6e0dc1bca4713b75500d49dd56be5209b88527a | 297–369 reindex and sync clone/pull, in-memory lists and source status; no Forge source refresh/network or mutable registry publication |
| recommend.py / fbc83c7cb3d13a387151535fa3a5b7673390cd5e | 47–100,184–278 size/quant/benchmark and recommendation declarations; heuristic score not measurement or admission |
| docker_recipe.py / 4dd7e5a602ca44b32bba41fc9f481e631a9e5d48 | 88–195 raw model substitution, derived YAML file path, shell runner payload and setup; no text replacement, raw command, build/download or direct launch |
Historical snapshot count/heuristic/default values are not copied as requirements. Root MIT and exact file source not equivalent to external dependency/model rights. R05 remains conditional G1/G2/G6. R-03 converter 404 from P5.2, prior audit retained. No upstream code/test copied or executed.

## 3. 예정 파일 및 순서
[상세 계약](FORGE-ACTIVATION-CONTRACT.md), actual paths/ports verified against predecessor source.
| 예정 경로 | 책임 |
|---|---|
| registry/forge.py, registry/proposals.py | pure candidate generation, lineage and typed diff, P1 validator |
| registry/staging.py, registry/activation.py | durable stage manifest, intent/approval/prepare port, pointer publication/reconcile |
| registry/snapshots.py, registry/activation_journal.py | immutable snapshot/operation receipts using P5.1 store transaction, no second DB writer |
| tests/unit/test_forge.py, test_registry_staging.py, test_registry_activation.py, test_registry_rollback.py | identity, rights, fault, CAS and recovery |
| tests/contract/test_forge_activation_contract.py, tests/fixtures/p5/forge/ | synthetic inputs, fake approved PreparePort/P2/P3, adversarial variants |
- [ ] P5.1/2 source evidence and P1/P2/P3/P4 actual port check; F01/F07, SA07/10 and source/rights delta, YAML blocked scope not waived.
- [ ] pure Forge proposal generation, bounded exact/adapted/heuristic lineage and typed diff; no arbitrary mutation or automatic choice.
- [ ] authorized staging plan, immutable manifest/reference protection, durable step intent/effect receipt and fault reconcile; prepare only through P3 fenced authority with P2 storage.
- [ ] explicit activation approval and atomic P5.1 pointer/history/operation receipt transaction, expected epoch CAS; distinct runtime intent; rollback via new authorized CAS.
- [ ] mandatory tests, CI/review/SA/P9 ledger; P5.4 integration and P6 proposal handoff.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| FA-01 | exact pinned source/recipe and model revision; proven claim vs local evidence | upstream claim never actual PASS |
| FA-02 | adaptation across repo/revision/family/quant/draft/tokenizer/PLE | explicit typed changes, no unsafe substitution |
| FA-03 | heuristic proposal on unknown/missing metadata and resource estimate | incomplete/blocked, no invented values |
| FA-04 | typed diff and parent digest, schema/engine extension and immutable revision | new digest, original unchanged |
| FA-05 | deterministic bounded generation and source/policy version, stale proposal | exact proposal identity, no hidden defaults |
| FA-06 | invalid shell/hooks/remote code/mount/env/unknown fields or untrusted source | rejected without effects |
| FA-07 | rights/license/source/actual artifact/model/third-party gates | blocked rights never stage/activate |
| FA-08 | V0~V8 identity-bound evidence, stale/missing/FAIL and trust | no automatic promotion or erased failure |
| FA-09 | approval scope, expiry, replay, wrong actor/digest/epoch or policy | no mutation on stale/unauthorized intent |
| FA-10 | stage plan and manifest, approved owned root/symlink/TOCTOU and exact hash | reject wrong owner/revision/same-size corruption |
| FA-11 | P2 storage/unknown size/reservation and P3 scoped prepare lease | no effect without exact authorization and reservation |
| FA-12 | partial stage/patch/view/ref failure, external readers/shared artifact | old manifest/ref preserved, uncertain held |
| FA-13 | immutable generation publication, file sync/rename and manifest recheck | no partially published stage; no cross-FS atomic claim |
| FA-14 | activation pointer CAS and history/receipt same transaction, concurrent/ABA | one winner, old or new exact state |
| FA-15 | crash before/after durable intent/effect/commit, unknown acknowledgement | reconcile by operation and exact evidence, no blind repeat |
| FA-16 | catalog activation while source serving/request pinned, P3 admission race | old lease unchanged, no automatic launch/stop |
| FA-17 | rights/revocation or source change between stage and commit | current gate recheck and stale rejection |
| FA-18 | rollback snapshot exact prior digest/manifest/epoch, stale base | new CAS history, no reset/delete |
| FA-19 | rollback candidate unavailable/corrupt/rights revoked, actual runtime failure | report BLOCKED/FAILED, no fabricated recovery |
| FA-20 | snapshot provenance/retention and unauthorized prune/deletion | no automatic delete, preserve references |
| FA-21 | P6 optimizer proposal-only and P7 control boundary, direct write bypass | no writer or executor from proposer |
| FA-22 | evidence/operation manifest, P5.4/P6 handoff and P9 coverage | preserve IDs/results/approval, no false certification |
FA22 groups; IR18/SI20 retained. P9.1/2 full variants, P9.3 separately approved actual engine/artifact/activation lifecycle, P9.4 resource/benchmark stability, P9.5 persistence/restore/migration/partial failure, P9.6 final evidence. Mandatory minimum related tests during implementation incl stage/commit/crash/ownership/authorization representative.
예정 Python 3.12 stdlib SQLite/tempdir and deterministic fake P2/P3/clock/fault injection, own child crash test only, no production DB/host/GPU/network. PYTHONDONTWRITEBYTECODE=1, 120s/command. `python3 -m unittest discover -s tests/unit -p 'test_forge.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_registry*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_forge_activation_contract.py' -v`, related P5.2/P1/P2/P3/P4 selectors, legacy `python3 -m unittest discover -s dashboard/tests -p 'test_recipes.py' -v`, `python3 tests/test_lane_registry.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. FA-12~15/18~19 해당 case에서 owned temp filesystem same-FS rename/fsync 및 독립 SQLite connection/process/barrier, stage publication 전후·DB commit 전후 fault/reopen을 검증; old/new/held 상태와 refs 보존 확인, cross-store atomic PASS 금지. 실제 운영 FS/DB 접근 금지. Verify actual safe selector/path; exact SHA/env/command/rc/count/expected/actual/evidence; mandatory nonempty PASS and forbidden-effect spies zero. All prospective NOT_RUN.

## 5. 위험/권리/수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [등록부](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [보존](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md). F07/F01 interface; R05 G1/G2/G6 conditional, R03 G1/G3/G6, I01/I02 G1/G6, D03 G2/G6; R09/G7/B02 blocked and R-03 restore UNKNOWN, B03 G3/G8 and B06/B08 G2/G8 retained. Actual reuse/third-party model/artifact/remote code not approved. SA01-F10/28→FA07/09~11/17; SA02-F03/F04/10/11 and SA04-F07/F08/F13→FA09~16/18~20; SA01-F14/15/16/17→FA04/10~15/18/19; SA04-F04/F10/F11/F12/F14→FA03/10~13/17/19. 18 original IDs and responsibility/status to be matched P5.4, no closure.
[정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md), [migration](../../P0.6-lane-mapping/MIGRATION-ROLLBACK.md). Acceptance: immutable proposal and exact approval, stage/pointer/receipt failure safety, no second authority or automatic execution, prior evidence/rights/CI/P9 transfer. Owned non-force Git revert distinct from runtime/data recovery. P5.4 next, P5 plan 3/4(60 groups), P0.8 8/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B2 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P5-REGISTRY.md): Spark Studio exact/registry/similar/heuristic 후보·snapshot ADAPT(6/6 외부 참조 일치), no raw command/env/live overwrite/auto prune. deterministic provenance/diff→P1→P2 proposal→P3 fenced prepare receipt→P5 alias CAS, runtime READY 별도. FA22 및 partial/crash/rollback 회귀 유지. 실제 TODO, 선행 조건/기존 체크박스/수용 기준 불변.
