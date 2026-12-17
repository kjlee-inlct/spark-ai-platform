# P0.8-7 C1 — P1 실행 가능성 검증

상태 REVIEWED_WITH_LIMITATIONS (계획 정적 검토 4/41 child). 입력 75d791b1a496568e273141cb15cf78c2adb348d3, PR #9 Draft, platform-ci 49971568273 SUCCESS (exact head). develop 4c59987b62eb156a2bba320f8767c4088ffc1c35, compare ahead 89/behind 0. [전수 인덱스](PLAN-VERIFICATION-INDEX.md), [완료 기준](CHECKPOINT-ACCEPTANCE.md), [P1 수용](../P1-core/P1-PLAN-ACCEPTANCE.md), [B1 원본](SOURCE-VERIFICATION-P1.md). GitHub recursive tree truncated=false 및 고정 계획 4개, 기존 진입점 소스와 이관 등록부 확인. 실제 제품/fixture/시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 경로와 순서
| Child / 선행 | 신규 예정 경로 수 / 현재 존재 | 책임 |
|---|---:|---|
| [P1.1](../P1-core/P1.1-recipe-schema/implement_plan.md) / P0.8 | 11 / 0 | Recipe, identity, evidence |
| [P1.2](../P1-core/P1.2-engine-contract/implement_plan.md) / P1.1 | 15 / 0 | Engine port, 두 독립 family |
| [P1.3](../P1-core/P1.3-lane-adapters/implement_plan.md) / P1.2 | 11 / 0 | Legacy provider/관측 |
| [P1.4](../P1-core/P1.4-core-acceptance/implement_plan.md) / P1.3 | 5 / 0 | integration, manifest/runner, 종료 문서 |

42개 예정 경로(39 파일/3 fixture 디렉터리) 모두 부재. P1.4 선행 시험은 P1.1~3 소유 예정. core/engines root는 실제 생성 시 layout에 해당 root 추가, 기존 exact 검사 보존.

- P1.1: `core/__init__.py`, `core/contracts/__init__.py`, `core/contracts/recipe.py`, `core/contracts/identity.py`, `core/contracts/recipe_provider.py`, `core/verification/__init__.py`, `core/verification/evidence.py`, `tests/unit/test_recipe_schema.py`, `tests/unit/test_recipe_identity.py`, `tests/unit/test_recipe_evidence.py`, `tests/fixtures/p1/recipe`
- P1.2: `core/contracts/engine.py`, `core/contracts/engine_ports.py`, `engines/__init__.py`, `engines/base.py`, `engines/vllm/__init__.py`, `engines/vllm/adapter.py`, `engines/vllm/extension.py`, `engines/llama_cpp/__init__.py`, `engines/llama_cpp/adapter.py`, `engines/llama_cpp/extension.py`, `tests/fixtures/p1/engines`, `tests/unit/test_engine_contract.py`, `tests/unit/test_engine_vllm.py`, `tests/unit/test_engine_llama_cpp.py`, `tests/contract/test_engine_fixture_contract.py`
- P1.3: `core/compatibility/__init__.py`, `core/compatibility/legacy_catalog.py`, `core/compatibility/legacy_profiles.py`, `core/compatibility/legacy_provider.py`, `core/compatibility/legacy_observation.py`, `tests/fixtures/p1/legacy`, `tests/unit/test_legacy_catalog.py`, `tests/unit/test_legacy_profiles.py`, `tests/unit/test_legacy_observation.py`, `tests/contract/test_legacy_provider_contract.py`, `tests/contract/test_legacy_compatibility.py`
- P1.4: `tests/integration/test_p1_core_acceptance.py`, `tests/integration/test_p1_evidence_acceptance.py`, `tests/fixtures/p1/acceptance_manifest.json`, `tests/p1_acceptance.py`, `docs/spark-ai-platform/audits/P1-CLOSURE.md`

기존 경로 16/16 확인:
- `lanes/lane_registry.py` — blob 2359d5456e19f589bab3fd5ccf46c2060ee0772a
- `lanes/boxmem.py` — blob 510af274be3da0048c212d9b0c6d81d41d958f26
- `switch-model.sh` — blob 2bc44c0102b505e117d60dc056b3b7416575848f
- `install.sh` — blob 392533e641cc49e04a7970b43ee2d03f89946a2a
- `dashboard/recipes.py` — blob 8b76892e26c1f36a56c33ddb992df54b184cc5cb
- `dashboard/cockpit.py` — blob 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4
- `dashboard/lifecycle.py` — blob 39671d1ecb574593fca4513692d44f77fc282439
- `tests/test_layout.py` — blob bfa3409f34da9f6624ca4d23babb0ca2863c7728
- `tests/test_platform_ci.py` — blob 365c0fbe91c0a57d949a531ea37d475f731a5af8
- `tests/test_patch_yarn.py` — blob 746a507bf7d39e11fb73110a0ce5144a23a845b1
- `tests/test_patch_kv.py` — blob e380b58e29ec22dfcdc5303c6e2dbff569836d14
- `tests/test_lane_registry.py` — blob 875251e11333786589b94d1f236deafc9a4a88c6
- `tests/test_boxmem.py` — blob 30e983112362a83ecba16fbd06410c4d9ffa145c
- `tests/test_source_inventory.py` — blob f1ac460f9adea49f03af088c85996491cbdd57fe
- `tools/platform_ci.py` — blob a74bd42c07d7979cc1b7d9d1ffc0a096ee514002
- `tools/source_inventory.py` — blob ce96134c549f0df6df6bac3024e7df247a81b761

## 2. 명령·환경·수용
공통 repo root 실제 git checkout, Python 3.12/stdlib, PYTHONDONTWRITEBYTECODE=1, 격리 CPU, synthetic/temp 및 주입 port/spy. 파일 생성·선행 수용 후 실행. 각 120s, P1.4 harness 600s/각 suite 120s. 원 명령 및 모든 variant 기준 유지.

| Child | 예정 선택 실행 | 최소 검사 |
|---|---|---|
| P1.1 | unittest discover tests/unit, test_recipe*.py; layout/platform-ci/yarn/kv; syntax --base | RC01/02 golden, RC05/06 strict, RC07 pin, RC08/09 무결성·부작용, RC11 mismatch |
| P1.2 | unittest discover tests/unit 및 tests/contract, test_engine*.py; recipe 및 기존 회귀 | EA03/05 두 family, EA11 wrong family, EA06~09 identity/health/generation/owner, EA12 side-effect; fake clock/transport 1s~5s 후보 |
| P1.3 | unittest discover tests/unit 및 tests/contract, test_legacy*.py; recipe/engine 및 lane_registry/boxmem 회귀 | LG01 22/29/8, LG03/04 native/pin, LG05 fallback/ownership, RC07/10 EA05/12 |
| P1.4 | 위 suite + tests/integration, test_p1*.py; tests/p1_acceptance.py --manifest/--base/--report; source_inventory 및 기존 회귀 | LG06 identity, 빈/중복/누락/실패/skip 집계, 두 family smoke, 29 그룹 manifest; 원 10연산×2/29그룹 상세 P9 |

기존 platform_ci.py의 --syntax/--base CLI, git diff, AST/bash -n/JSON 검사 및 exit 경로 확인. source_inventory.py는 인벤토리의 input_commit/baseline_commit 사용, 현재 HEAD 전체 검증이 아님. test_layout.py git ls-files/exact ROOT_DIRS 비교. 기존 yarn/kv 시험 temp fixture 및 Python subprocess, boxmem temp/env 주입/Python -I와 자체 temp 정리, source_inventory 임시 git repo, platform_ci 임시 디렉터리, lane_registry 선언/정규식 및 mock 확인. 실제 호출 안전 및 exit는 child 실행 전 재확인; 이번 실행 없음.

## 3. 발견 및 조치
- C1-01: unittest discover는 빈 suite에서도 exit 0 가능. P1.4의 empty/missing 차단을 P1.1~3 단독 수용에도 적용: 필수 최소 group/variant 및 nonzero count 대조, 0/누락/필수 skip/timeout 차단. exit 0 단독 PASS 금지. P1 상위 계획 연결.
- C1-02: 신규 제품 외부 부작용 spy와 기존 격리 git/bash/Python subprocess는 범위 구분. 검토된 자체 temp/checkout 명령만 허용, 위험한 호출 BLOCKED. 실제 GPU/모델/다운로드/사용자 데이터·서비스 변경/삭제 금지 유지. P1.3 축약 boxmem 경로 lanes/boxmem.py 명시.
- C1-03: --base placeholder는 검증 실제 40자리 SHA, 객체 존재/ancestry 및 선택 검사 목적 확인. source_inventory의 고정 입력 객체 필요. 누락 객체 BLOCKED. P1.4 report 자체 임시 경로 및 기존 증거 보존.

## 4. SA·이관·복구
[SA 인덱스](../../audits/source-analysis/README.md), [원본 연결](SOURCE-TRACE-INDEX.md), [권리/위험](../P0.7-p1-scope/P1-GATES-AND-RISKS.md), [이관 원표](../P9-validation/TRANSFER-GROUPS-P1-P4.md), [정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). SA-03/07/11 사전/마감 4 child 확인, P1.3 추가 SA-01/02/05/09 기존 근거. R01/R05/I01/I02/D02/D05/B01/B03/B08, R09/B02 G7 등 기존 권리 및 FAIL 보존. R-03 접근/복원 UNKNOWN, 권리 미해결 채택 금지.

| 원 owner | 원 그룹 | 목적지 | 수 |
|---|---|---|---:|
| P1.1 | RC-01, RC-02, RC-03, RC-04, RC-05, RC-06, RC-07, RC-08, RC-09, RC-10, RC-11 | P9.1/2 | 11 |
| P1.2 | EA-01, EA-02, EA-03, EA-04, EA-05, EA-06, EA-07, EA-08, EA-09, EA-10, EA-11, EA-12 | P9.1/2 | 12 |
| P1.3 | LG-01, LG-02, LG-03, LG-04, LG-05 | P9.1/2 | 5 |
| P1.4 | LG-06 | P9.1/2 | 1 |

원 29 그룹/4 owner 중복 없이 확인. P1.4는 전체 manifest·관련 최소 검사/이관 확인 책임, LG06만 자체 owner. 실제 variant/asset/receipt 미생성. 실패 시 fail-closed/no activation, 기존 legacy/identity/데이터/실패 증거 보존, owned 소스만 non-force revert. 운영 복구 별도 승인. P1.1은 P0.8 16/16·통합·CI·READY 이후.

C1 계획 정적 검토 제한 명시 완료, 4/41. 다음 C2 P2.1~2.4의 실제/예정 파일·명령/환경/fixture/expected/timeout/rollback·승인/SA·원 39 그룹 이관 검증. -7 미체크, C2~C9/D/E 미완료.
