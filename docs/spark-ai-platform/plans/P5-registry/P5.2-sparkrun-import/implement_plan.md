# P5.2 — 안전한 SparkRun Import

상태 TODO / P0.8-5.5 부분 B 계획. 입력 835ddc77d712da2e5b3f52f82f81913314963823, PR #9 Draft, platform-ci 49724523839 SUCCESS. 선행 P5.1 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p5.2-sparkrun-import, PR [P5.2] feat: 안전한 SparkRun 가져오기, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 비목표
[상위 P5](../implement_plan.md), [P5.1 계약](../P5.1-registry/IMMUTABLE-REGISTRY-CONTRACT.md), [P1 schema](../../P1-core/P1.1-recipe-schema/implement_plan.md), [RECIPE](../../../contracts/RECIPE.md), [ADR-0003](../../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [C-07](../../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md), [R-03](../../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md), [SA-07](../../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md), [SA-10](../../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md), [F01/F07](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md).
읽기 전용의 사용자 제공 recipe bytes를 strict schema/typed mapping으로 분석해 Preview 및 immutable candidate를 제안한다. vLLM/llama.cpp single GB10에 대한 명시 subset, P1 canonical identity/Adapter validator, P5.1 candidate registration 별도 승인. Dry-run 기본, no fetch/host read/exec/config write/registry write/activation, no automatic restart. P5.3 Forge/staging/activation/rollback 및 P3 execution sole authority 분리. 전체 SparkRun CLI/API/launcher/registry/include/plugin/runtime inference 호환, arbitrary YAML/shell, multi-node, auto resolve remote revision, 실제 artifact/download, 사용자 환경 migration, 외부 source 복사/패키지 채택은 범위 밖.

## 2. 고정 근거와 확인 한계
Official SparkRun source pin spark-arena/sparkrun @ 593e3920ca2f74b8aa1cd59446ccbc4eeb307307, recursive tree nontruncated. 직접 조회 6 blobs:
| path / blob | 실제 조회 근거 / P5 결정 |
|---|---|
| src/sparkrun/core/recipe.py / f65999690b65e570f563f7e9dc533011303d4cd6 | 1274–1445 Recipe constructor: recipe_version default 2, filename name, model/model_revision/runtime/runtime_version/mode/min_nodes/max_nodes/container/containers/defaults/env/command/metadata/runtime_config, unknown keys swept into runtime_config, capabilities outside upstream workload fingerprint, hooks/mods/builder/executor; our stricter explicit version, unknown rejection, capability included P1 digest, no hooks |
| src/sparkrun/core/recipe_formats.py / 9d35dca14620376ae41ec1f8818e065f1b56ae87 | 48–139 registry-specific format/plugin trust; no dynamic loader |
| src/sparkrun/core/recipe_include.py / 52c5bdc271101886766ff615f60abc2080224838 | 1–29, 108–179 include/merge/listing/resolver; reject include, no auto flatten |
| tests/test_recipe_hook_trust.py / 488df20a1ac1d5620939b1b2920555e506ac778c | 92–137, 154–209, 227–277 test declarations; upstream dry-run may report hooks rather than deny; our import never permits executable hooks |
| tests/test_recipe_mount_trust.py / 9b346db2b2c767e68f01fac913c94807eada1562 | 37–167, 193–235 test declarations, trusted mount and executor exceptions; our import excludes them |
| pyproject.toml / 25cd98082b5c33a5a8b1530d6cecf54529fd5511 | 12,29–55 Python>=3.12, pyyaml==6.0.3 declared; not dependency approval |
[R-03 audit](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C2a.md) and [test audit](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md): historical pin eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd, scripts/recipe_tool.py blob 814b1bf46c471aed36862f85a9b45036e7b7587c (159 build_block_from_sparkrun, 284 apply_stack, 315 cmd_import_sparkrun), tests/test_recipe_tool.py 9ec9e2fe57256311837cc42b827b74ea6d380ade. Prior audit observed dry-run/two config update/catchable rollback/no restart; not crash-atomic. Current re-fetch of R-03 converter returned 404; do not infer deleted/private cause or claim fresh code read. Use preserved audit and operator mirror for authorized later recheck, G7 remains. Official SparkRun source read does not verify actual external release/recipe or license of its model/assets. No copied implementation/test or external CLI execution.

## 3. 예정 파일/작업
[상세 계약](SPARKRUN-IMPORT-CONTRACT.md); actual path/signature verify at implementation.
| 예정 경로 | 책임 |
|---|---|
| integrations/__init__.py, integrations/sparkrun/__init__.py, integrations/sparkrun/importer.py, mapping.py | pure bounded parsing/mapping, versioned strict subset and safe preview |
| integrations/sparkrun/parser_port.py, policy.py | strict JSON and conditional YAML parser port; no network, exact dialect/field/flag allowlist |
| registry/import_preview.py | preview receipt, immutable candidate registration authorization via P5.1 writer, no activation |
| tests/unit/test_sparkrun_import.py, test_sparkrun_mapping.py, test_sparkrun_parser.py | positive/negative strict mappings, synthetic input, no-effect spy |
| tests/contract/test_sparkrun_import_contract.py, tests/fixtures/p5/sparkrun/ | fake artifact/rights/Adapter/provider, original format version and preview/registration conflict |
| 기존 필요 수정 | tests/test_layout.py — integrations root 실제 생성 시 ROOT_DIRS에만 추가, 기존 검사 보존. |

- [ ] P5.1 source acceptance, F01/F07 SA07/10 and source/rights delta, explicit source dialect version and allowlist, approved parser dependency decision.
- [ ] implement pure strict JSON data subset and bounded parser port. For YAML support, exact safe parser candidate pinned and rights/limits/security checks before dependency; absent/unapproved YAML returns UNSUPPORTED/BLOCKED (no homemade general YAML parser or permissive fallback).
- [ ] exact model/image/revision/manifest + typed vLLM/llama.cpp mapping, unsupported no silent drop; P1 validator canonical output only if complete.
- [ ] Preview with no writes/download/exec; separate approved register intent bound raw digest/policy/target identity/P5.1 CAS and exact current rights, no activation; reject stale preview.
- [ ] minimum related tests, CI/review/SA, P9 ledger; P5.3 staged activation handoff.

## 4. 원 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| SI-01 | explicit supported recipe version, JSON/YAML subset, unknown version/foreign format | unsupported not parsed as another version |
| SI-02 | bounded UTF-8/parser size/depth/nodes/duplicate keys/invalid types | duplicate/oversize rejected with zero effects |
| SI-03 | YAML tags/anchors/aliases/merge/multi-doc/implicit type and parser rights | deny unsupported structures, parser absent explicit blocked |
| SI-04 | source provenance/raw digest/rights, official vs third-party recipe | upstream identity separate, no implicit rights |
| SI-05 | exact model repo/revision/manifest and image digest/architecture | floating/missing/unknown remains non-executable |
| SI-06 | vLLM solo structured valid typed mapping and P1 validation | synthetic complete candidate canonical parity |
| SI-07 | llama.cpp solo GGUF/parts/tokenizer/draft/typed context/slots mapping | no vLLM flag reuse or invented default |
| SI-08 | mode/solo_only/cluster_only/min/max nodes/per-host image conflicts | only explicit single node, no cluster |
| SI-09 | command lexical subset/known flags/typed values, duplicate and conflict | shell constructs/unknown/ambiguous denied |
| SI-10 | defaults/runtime_config/metadata/override/unknown fields and missing required values | no sweep, silent drop, coercion or hidden override |
| SI-11 | env allowlist/secret reference, templates and credentials/redaction | no env expansion or secret literal |
| SI-12 | hooks/mods/includes/builders/executor/plugin/custom mounts/local path/remote code | reject before any side effects |
| SI-13 | capability/runtime version/quant/resource/PLE/draft identity, unknown estimates | exact P1 mapping or blocked, no fabricated verification |
| SI-14 | dry-run on valid/invalid/unsupported/rights-blocked input | no DB write, fetch, subprocess, config change or launch |
| SI-15 | preview deterministic mapping, raw/canonical digest separation and source change | stale preview denied, no hidden default |
| SI-16 | approved registration vs unauthorized/stale/rights-revoked, exact P5.1 port | immutable candidate only, no alias change |
| SI-17 | name/revision collisions/duplicate op/commit ambiguity | conflict/no overwrite or idempotent receipt, preserve current |
| SI-18 | source-only dependency policy, external artifact unavailable and legacy compatibility | no upstream CLI/auto install, old client/recipe retained |
| SI-19 | registration DB failure/rollback, P5.3 staged activation seam | preserve previous pointer, no config pair write/restart |
| SI-20 | trace field coverage, exact preview/approval/evidence/P9, synthetic vs actual | all semantic fields accounted for, no false V-level |
SI20 new groups; IR18 retained. P9.1/2 all synthetic/contract variants, P9.3 separately approved pinned actual recipe/artifact/client/engine (no execution authorization here), P9.4 parser/resource bounds, P9.5 registration/recovery and P9.6 evidence. YAML required for claiming YAML subset conformance: if rights/parser unavailable, mark YAML scope BLOCKED/NOT_RUN, do not claim full import support or waive mandatory required tests. Explicit narrower JSON-only interim scope requires recorded review and next-phase gate decision; no hidden scope reduction.
예정 Python 3.12 stdlib + approved parser only, deterministic fake providers/tempdir, no production DB/network/exec. PYTHONDONTWRITEBYTECODE=1, 120s per command. `python3 -m unittest discover -s tests/unit -p 'test_sparkrun*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_sparkrun_import_contract.py' -v`, affected P1 schema/adapter, P5.1 registry selectors and `python3 -m unittest discover -s dashboard/tests -p 'test_recipes.py' -v`, `python3 tests/test_lane_registry.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. Verify actual safe selector/path; exact SHA/env/command/rc/count/expected/actual/evidence; nonempty mandatory PASS, forbidden spies zero. All prospective NOT_RUN.

## 5. 권리/위험/수용
[권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [등록부](../../../audits/RISK-REGISTER.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [보존](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md). F01/F07, I01/I02 G1/G6 independent mapping, R03 G1/G3/G6, R09 G1/G7/G6 and B02 G1/G7/G8 remain blocked pending author scope, D01/D03 G2/G6 conditional, B03 G3/G8, B06/B08 G2/G8 maintained. Official Apache-2.0 source metadata not actual dependency/license closure or model rights. R-03 restore UNKNOWN. SA01-F10/SA02-F03→SI04/11/12/14/16; SA04-F04/F10/F12/F14→SI05/07/12/13; SA01-F16/F28→SI05/09/10/13; SA01-F14/15/17 and SA02-F04/10/11, SA04-F07/F08/F11/F13→SI14/16~19 (actual staging/ref/cleanup separate P5.3/P2/P3/P8). 18 original risk IDs traced fully P5.4, no closure.
[정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). Acceptance: explicit supported format/version and field coverage, no-effect dry-run, strict canonical mapping, distinct approval and immutable registration, rights/CI/minimum tests/SA/P9 trace. Owned non-force revert; actual activation/migration separate. 다음 -5.5 부분 C P5.3 Forge/activation, P5 계획 2/4(38 그룹), P0.8 8/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B2 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P5-REGISTRY.md): SparkRun pinned mapping ADAPT(외부 참조 6/6 일치), strict version/source digest/typed explicit fields, JSON preview no effect, YAML 권리/parser 전 BLOCKED. include/hook/command/env/mount/unknown 거부; P1G-02/03 및 SGLang 5C 조건. SI20 원 범위 유지, R-03 복사 금지. 실제 TODO, 선행 조건/기존 체크박스/수용 기준 불변.
