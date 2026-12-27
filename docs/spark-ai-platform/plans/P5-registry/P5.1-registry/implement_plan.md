# P5.1 — Immutable Registry

상태 TODO / P0.8-5.5 부분 A 계획. 입력 5583c3078beb987e379c22caacf4028c437a12f6, PR #9 Draft, platform-ci 49723759753 SUCCESS. 선행 P4 전체 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p5.1-registry, PR [P5.1] feat: 불변 Registry, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 비목표
[상위 P5](../implement_plan.md), [P1.1](../../P1-core/P1.1-recipe-schema/implement_plan.md), [P3 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P4 수용](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [RECIPE](../../../contracts/RECIPE.md), [ADR-0003](../../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [C-07](../../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md), [SA-07](../../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md), [SA-10](../../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md), [F01/F07](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md).
P1 canonical identity와 read-only RecipeProvider를 그대로 소비하고 durable immutable body/revision/digest/provenance/receipt와 alias snapshot을 제공한다. 모델/엔진 artifact descriptor는 실제 존재/권리/readiness와 분리. SQLite 표준 라이브러리 기반 후보, transaction/CAS/idempotency/immutable history 및 최소 read-reference port. P5.2 SparkRun untrusted import, P5.3 Forge/staged activation/rollback workflow, P5.4 수용. P5.1은 CAS pointer의 저장 원시 연산/계약만 정의; 실제 activation 권한 및 workflow는 P5.3, launch/stop/reservation/request lease는 P3. 외부 fetch, 모델/이미지 삭제, 실제 import/Forge, 운영 DB migration, 서비스 전환, GC, UI/control API, 외부 패키지 채택은 제외.

## 2. 고정 소스 근거
| source/test blob | 확인 구간 및 의미 |
|---|---|
| dashboard/recipes.py / 8b76892e26c1f36a56c33ddb992df54b184cc5cb | 156–350 legacy shell literal/template projection, 358–445 validate, 446–515 drift/presence, 517–536 load_custom; 기존 관측과 strict P1 identity 분리 |
| dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | 113–174 pin/image inventory, 179–364 completeness/cache, 368–625 deletion (기존 보호 경계만), 637–716 upstream verdict/classify; existence/size ≠ verified digest/owner |
| lanes/lane_registry.py / 2359d5456e19f589bab3fd5ccf46c2060ee0772a | 1–213 legacy lane/target declarations and lanes()/targets(); 22 lane/29 target 및 별도 9 installer choices 기존 P1 검증 유지 |
| dashboard/tests/test_recipes.py / 0aa34d59b41cbefd7c30a6feb039528c4d21ee89 | 35–284 parser/builtins/validate, 288–340 drift |
| dashboard/tests/test_registry.py / a4d582806ea34cd011719d9a73b64894a1f6e0f7 | 33–158 image/presence/pin, 181–366 completeness/shared blob/deletion refusal, 372–431 lane pin coverage |
| tests/test_lane_registry.py / 875251e11333786589b94d1f236deafc9a4a88c6 | 42–169 legacy registry loaders/targets/drift helper, static parity suite |
현재 고정 blob 6개 조회 및 함수/시험 위치, SA-07 이전 본문 분석 대조. 신규 전체 source audit/실제 시험 아님. legacy inventory/recipe files 유지, strict registry는 별도 namespace. 기존 레거시 존재 판정·validation·upstream verdict를 새 V-level/권리/ready 증거로 승격 금지. C-07 외부 Studio/Orchestration 관측은 역사적 후보, 신규 복사 없음.

## 3. 예정 파일/작업
[상세 계약](IMMUTABLE-REGISTRY-CONTRACT.md). 실제 경로/port signature는 P1~4 구현 결과 대조.
| 예정 경로 | 책임 |
|---|---|
| registry/__init__.py, registry/recipes.py, registry/models.py, registry/engines.py | immutable descriptors/body and read snapshot, no fetch |
| registry/store.py, registry/schema.py | local versioned SQLite store, exact schema, CAS and append-only event/receipt |
| registry/provider.py, registry/ports.py | P1 RecipeProvider implementation and explicit authorized read view, writer/approval/ref ports separate |
| registry/provenance.py | typed source/rights/evidence references, no raw credentials |
| tests/unit/test_registry_store.py, test_registry_identity.py, test_registry_provider.py | independent transaction/identity/read visibility |
| tests/contract/test_registry_contract.py, tests/fixtures/p5/registry/ | synthetic immutable recipes, aliases, stale/unknown/conflict/corrupt cases |
| 기존 필요 수정 | tests/test_layout.py — registry root 실제 생성 시 ROOT_DIRS에만 추가하고 ROLE/기존 exact 검사를 보존. |

- [ ] P4 acceptance/READY, P1 exact canonical schema and provider, P2 storage/P3 journal and lease interface, F01/F07 and SA07/10 source delta.
- [ ] bounded local schema/transactions, identity, provenance/receipt and idempotent insert/conflict; no auto migration on unknown.
- [ ] immutable snapshots/authorized visibility, alias CAS primitive internal only, read refs and P3 exact lease handoff; no reverse dependency or actual activation.
- [ ] explicit failure/recovery/rollback contracts, no GC/unsafe cleanup, strict legacy parity projection.
- [ ] mandatory checks/CI/review/SA/P9 trace and P5.2 untrusted candidate handoff.

## 4. 원 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| IR-01 | P1 canonical bytes/digest/version, exact immutable identity and reserved namespace | same validated body same digest, no second canonicalizer |
| IR-02 | same recipe_id/revision different digest or digest mismatch/collision | conflict/integrity error, existing body unchanged |
| IR-03 | append-only revision/model/engine descriptor, source provenance and trust | no in-place mutation, unverified stays candidate |
| IR-04 | idempotent operation ID/payload, duplicate replay and conflicting replay | one committed mutation, conflict on changed payload |
| IR-05 | local schema/foreign keys/version/newer/unknown DB and path containment | fail closed, no auto downgrade/create over corrupt DB |
| IR-06 | transaction failure before/after commit, disk-full/IO/lock/uncertain ack | old snapshot or exact committed receipt; no partial publication |
| IR-07 | concurrent writers, CAS alias revision, ABA, stale base | one winner, monotonically increasing pointer epoch |
| IR-08 | coherent read snapshot/list/resolve/get_by_digest, revision switch race | one transaction snapshot, no mixed row |
| IR-09 | principal visibility/reserved alias/namespace, unknown/missing/ambiguous | unauthorized no body/digest leak, unavailable explicit |
| IR-10 | active catalog alias vs desired/installed/serving and P3 generation | no launch or READY from catalog, existing lease unchanged |
| IR-11 | read reference handoff, shared artifact/old revision protection and cross-store uncertainty | no GC/delete; unknown holds references |
| IR-12 | artifact root/path/symlink/manifest/ownership, same-size corrupt and wrong revision | no actual fetch, invalid vs UNKNOWN distinct |
| IR-13 | image/model/tag/provenance/rights receipts, B blocks | unknown rights not activation-eligible, no fake PASS |
| IR-14 | V0~V8 receipt scope/identity, changed plan/environment/generation | stale evidence cannot certify, recipe digest unaffected |
| IR-15 | bounded input/list/query/storage errors and secret references/redaction | no raw secret or arbitrary path/SQL injection |
| IR-16 | legacy 22 Lane/29 target and 9 installer choices, custom invalid/ambiguous import projection | legacy unchanged, no implicit strict adoption |
| IR-17 | recovery/reconcile/backup schema boundary, foreign owner and corrupted DB | read unavailable/blocked, preserve data, no auto reset |
| IR-18 | P5.2 candidate dry-run interface and P5.3 internal CAS/approval boundary | no writes from reader/import dry-run; no external authority |
IR18 planned groups. P9.1/2 full variants; P9.3 approved actual artifact/identity, P9.4 concurrency/load, P9.5 recovery/migration and P9.6 final evidence. Minimum related normal/negative/transaction/ownership/rights tests during implementation mandatory.
예정 Python 3.12 stdlib sqlite3, isolated tempfile DB, deterministic barriers/clock/fault injection and owned subprocess for crash only, no production DB/host/GPU/network. PYTHONDONTWRITEBYTECODE=1, 120s per command. `python3 -m unittest discover -s tests/unit -p 'test_registry*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_registry_contract.py' -v`, affected P1 schema/provider and P3/P4 read contract selectors, `python3 -m unittest discover -s dashboard/tests -p 'test_recipes.py' -v`, `python3 -m unittest discover -s dashboard/tests -p 'test_registry.py' -v`, `python3 tests/test_lane_registry.py` (actual safe path/selector 확인). `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. IR-06/07/17의 해당 case는 별도 SQLite connection/owned process, bounded barrier/join/crash/reopen으로 검증. legacy dashboard/registry.py와 신규 registry package는 별도 process/import scope 및 실제 module.__file__ 확인, 잘못된 import PASS 금지. Exact command/env/SHA/rc/count/expected/actual/evidence, nonempty PASS and zero forbidden effects. All prospective NOT_RUN.

## 5. 위험/권리/수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [등록부](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md). F01/F07; I01/I02 G1/G6, R03 G1/G3/G6, D03 G2/G6 conditional; R05 P5.3, R09/D01 P5.2, R09/G7/B02 blocked, B03 G3/G8, B06/B08 G2/G8 maintained. F01/F07 full candidate union retained at P5.4. SA02-F03/F04/10/11, SA04-F07/F08/F13→IR-06~11/17/18; SA04-F04/F10/F12/F14→IR-12~14; SA01-F14/15/16/17/28→IR-02/06/07/12/13/17; SA04-F11→IR-12/15/17 (P2 reservation separate); SA01-F10→IR-13/15/18, actual download P5.2/3/P8. All 18 original risk IDs and owner/status rechecked P5.4, no actual closure. R-03 restore UNKNOWN maintained.
수용: P1 canonical parity, immutable/transaction/CAS/reader/rights boundary, no actual effects, mandatory minimum/CI/review/SA/P9 ledger. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). Non-force owned revert; actual data migration/rollback separately approved P8, P5.3 staged activation and rollback. 다음 -5.5 부분 B P5.2 SparkRun import. P5 계획 1/4(18 그룹), P0.8 8/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B2 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P5-REGISTRY.md): legacy recipes/lane registry/cache inventory KEEP; P1 provider exact resolve/get_by_digest·guard_revision 직접 재사용, durable immutable revision/alias CAS/provenance만 최소 추가. 22/29+9 유지, cache presence≠strict identity/READY. 원 IR18 및 회귀 유지. 실제 TODO, 선행 조건/기존 체크박스/수용 기준 불변.

2026-12-27 [P2.3 소스 범위 처분/48 BLOCKED 원장](../../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): PS-03/04/07 및 PS/RL 협력. exact artifact/ref/reader/root, 실제 writer/cleanup 권한·retained allocation과 별개. 원본·참고 실제 caller 우선, 실제 기능/fixture/시험 아직 BLOCKED 또는 NOT_RUN, 권한/안전/기존 선행 착수 조건 불변.
