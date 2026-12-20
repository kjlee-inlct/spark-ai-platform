# P1 Alzeo 누적 패치 기준 재점검

2026-12-20 / SOURCE_ONLY / 사용자 지시: P1부터 재점검. 완성된 Alzeo에 누적 패치를 적용하는 것이 목표이며 새 제품이나 새 런타임의 구축이 아니다. 기존 [P1 수용 기록](P1-CLOSURE.md), [P1~P2.2 재평가](P1-P2.2-SOURCE-REUSE-REASSESSMENT.md), [모듈별 분류·참고 출처](P1-P2.2-SOURCE-REUSE-P1.md)를 보완한다. 과거 DONE/SOURCE_VERIFIED/TEST_DEFERRED를 취소하거나 신규 운영 PASS로 승격하지 않는다.

## 1. 고정 입력 및 변경 전수 판정

- Alzeo 기준선 `d4d82c196e378133670f1c8825537845974c0ce5`; P0.8 통합 `c2dec65c7f8aafb47badaa0d9eb4407be21effdd`; develop `3037677434886a569dd64232cde22311cc80db23`; PR #15 Draft 입력 `6cbb2580a83c5be990fcec81c6113d098e4518fe`/tree `959082a7266d03c4259f066dd679724092f2c017`, [CI 50632715602](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50632715602) SUCCESS. 각 merge의 전체 recursive tree(비잘림)와 직전 통합 tree 비교; 경로 수는 add/mod/delete, 문서 포함.

| Task / merged PR | 통합 SHA | add/mod/del | 실제 신규 Python |
|---|---|---|---|
| P1.1 #10 | 7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c | 34/17/0 | core 7 |
| P1.2 #11 | 103a56670a436a339d0247bfe6af5f758fbdd4b0 | 86/96/0 | 19 |
| P1.3 #12 | e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5 | 37/24/0 | 5 |
| P1.4 #13 | 63c20c902e263d1190c127bb3590768b971745fa | 18/29/0 | 0 (시험 자산만) |

**확인 결과:** P0.8→P1.4 기존 Alzeo 제품 실행 소스 변경 0, 기존 비문서 변경은 platform-ci.yml 및 tests/test_layout.py 두 파일(이전 신규 P1 계약 수정 제외). P1 신규 core/engines Python 31개(package init 포함), 4,777줄(trimEnd 후 line count), 현 PR에서도 31/31 동일 Git blob. 기존 product lane/installer/Cockpit 경로 그대로인 것은 보존의 근거이지 신규 기능 연결의 근거가 아니다. 기존 원본 multi-engine 실행은 P1 도입 이전부터 존재한다. P1.4 최종 head `3dabd44f1915f3802c4427c09845b5f2086f40b9` PR CI 50480457305 및 통합 push 50480555464 SUCCESS.

현재 PR에서 변경된 원본 제품 파일 clients/oc-fit-limits.py, dashboard/cockpit.py, dashboard/lifecycle.py, lanes/engine-preflight.sh, servers/keepalive-proxy.py의 현재 원문도 확인. 신규 P1 core/engines 참조 없음(단 cockpit.py L53 import engines as en은 기존 dashboard/engines.py, 실제 엔진 UI registry이지 신규 engines package가 아님). P2 합성 계층에서 신규 P1 계약을 사용하는 것과 원본 제품 caller 사용을 구분한다. 대표 정적 참조 검사이며 전체 동적 import/call graph나 설치/서비스 운용 인증은 아님.

## 2. Task별 원본 기능과 재사용·중복·처분

| Task | Alzeo 기존 실제 경로 / 기능 | P1 구현 검토 / 처분 |
|---|---|---|
| P1.1 Recipe/schema/identity | dashboard/recipes.py::builtin, validate, drift, load_custom; dashboard/registry.py::parse_pins 및 snapshot/gguf; install.sh, 실제 templates; lanes/engine-inputs.py::inputs/fingerprint/running | core/contracts/recipe.py::parse_strict_json/validate_recipe_schema 및 identity.py::parse_recipe/verify_artifacts, core/verification/evidence.py. 불변 digest/receipt, artifact 완전성·출처/증거 분리는 **KEEP_AS_CONTRACT**. 현재 원본 Recipe 소비자 연결 없음. 기존 mem_fraction float 0.30~0.95와 strict JSON noninteger 거절은 직접 교체 불가 근거. 원본 fingerprint의 실행 입력 동일성은 SHA256 artifact 완전성 증명과 별개. 원본 parser/validator/registry를 authoritative로 유지; 필요한 gap만 read-only 검사/작은 패치로 확장. 전체 recipe 재포맷, 이중 DB, 강제 schema migration DEFER. |
| P1.2 Engine/Adapter | lanes/lane_registry.py 원본 22 Lane/29 Target; dashboard/engines.py::label/page_table/runs_pin, lanes/vllm-lane.sh::vlane_prove/restore, lanes/llamacpp-lane.sh, lanes/sglang-lane.sh, lanes/tensorfold-lane.sh, dashboard/engine_metrics.py::parse/parse_gauges/delta | core/contracts/engine.py, engine_ports.py, artifact_formats.py와 engines/{vllm,llama_cpp,sglang_synthetic}는 injected ports/합성 계획 기반. 실제 engine 지원 추가가 아님; **TEST_ONLY/KEEP contract**, artifact family/identity·실행 권한 분리는 유지. engines/base.py::AdapterRegistry와 engines/registry.py::PluginCatalog의 family/version lookup 중복, 후자는 lifecycle/validator 검증도 수행. 필요 시 단일 논리 책임으로 정리하되 기존 원본 registry 교체/새 dispatcher/3개 Adapter 운영 승격 DEFER. 엔진별 native renderer, runtime/health, metrics·lifecycle 직접 REUSE. 새로운 엔진은 기존 lane 등록·호출 구조 내 확장, 전체 기존 엔진을 새 adapter로 재작성하지 않음. |
| P1.3 Legacy 호환 | lanes/lane_registry.py, install.sh와 pinned template, dashboard/recipes.py, dashboard/lifecycle.py, engine-inputs.py | core/compatibility/legacy_catalog.py는 기존 선언 AST를 읽는 read-only source-backed 검사로 **REUSE_AUDIT**. legacy_profiles.py::load_profile_rules/resolve_profile은 별도 정규식·frozen projection: 실제 native recipe/parser 우선, 중복 파싱은 축소 후보. legacy_provider.py::resolve/select는 실제 Recipe ACTUAL_RECIPE_UNVERIFIED/BLOCKED, FixtureBinding만 합성 lookup; 제품 provider로 간주 금지. legacy_observation.py::read_snapshot은 injected raw sample typed 검증; 원본 관측을 재사용할 때만 EXTEND, 독립 collector/second registry DEFER. 22/29 catalog coverage와 실제 제품 연결/투영 범위는 별개. |
| P1.4 수용 | 기존 tests/test_engine_inputs.py, dashboard/tests/test_recipes.py, dashboard/tests/test_engine_metrics.py, legacy lane/boxmem 등 자체 검증 자산 | tests/p1_acceptance.py, p1_acceptance_runner.py 및 manifest는 **KEEP_TEST_ONLY**, 제품 런타임 아님. 기존 P9 이관 원장·과거 test 결과 보존. 새 harness를 더 만들지 않고 각 실제 패치 경계에서 원본 시험과 변경 회귀 실행; 합성 PASS만으로 실제 native 지원/운용 승격 금지. |

모듈별 기존 31개 분류/경로 및 blob은 기존 [인벤토리](P1-P2.2-SOURCE-REUSE-INVENTORY.md)·[P1 세부](P1-P2.2-SOURCE-REUSE-P1.md)와 함께 읽는다. 원본을 무조건 남겨야 하거나 합성 코드를 즉시 삭제해야 한다는 판정이 아니다. 요구사항/실제 caller가 없는 독립 구조는 제품화하지 않는다. 중복 제거는 기존 소비자, 검증/이력 보존 및 통합 영향 검토 후 별도 좁은 변경으로만 진행한다.

## 3. 참고 코드 선행 확인 — ADAPT는 구체적 원문에서 출발

R-01 Alzeo 위 표의 고정 기준선과 현재 파일 우선 REUSE; R-02/R-03 고정 원문을 아래 다시 직접 조회. 기존 권리 gate 적용. 이 감사에서 외부 코드 복사/실행 없음.

| 적용 후보(필요 시) | 실제 참고 소스·고정 blob | 변경 범위/제외/검증 |
|---|---|---|
| P1.1/P5 외부 recipe normalizer | R-02 Spark-Studio @6062680394b43e487a175c55c877350929fad2b6, docker_recipe.py::_normalize_for_runner L42–87, 4dd7e5a602ca44b32bba41fc9f481e631a9e5d48 | native에 없는 외부 recipe 변환 요청이 있을 때만 기존 import 경계 후보(ADAPT_CANDIDATE); name/model/defaults/metadata normalization 비교. 버전 강제 downgrade 및 기존 native schema 교체 제외. 실제 외부 입력 요구 및 권리 확인 후 원본 tests/test_recipes + 외부 변환 시험. |
| P1.1/P5 경고 검사 | 동일 R-02 pin recipe_guard.py::lint L58–102, 9c456d049c6d5433087a1841afff50ec49357f18 | 명시적인 사용자 경고 gap에만 ADAPT_CANDIDATE; Hermes 특정 threshold 및 원본 lane context/port 정책 대체 제외. 기존 validator와 비교, regression. |
| P1.2/P5 vLLM/llama.cpp 외부 recipe argv | R-03 보존 미러 @eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd, scripts/recipe_tool.py::build_block_from_sparkrun L159–283, 814b1bf46c471aed36862f85a9b45036e7b7587c | 단일노드 입력·허용 필드/argv·shell 문법 차단 참고; 별도 orchestration/llama-swap으로 Alzeo 대체하지 않음. G7/R-09/B02 권리 gate 해당 코드 재사용 BLOCKED, 직접 포팅 없음. 관련 양성/음성 입력과 native route 보호 검증. |

P1.2 actual-engine·P1.3 ownership 후보별 R-02 runners/registry 및 R-03 launcher 분석은 [기존 ADAPT 표](P1-P2.2-SOURCE-REUSE-P1.md)와 [5R1C](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1C-REFERENCE-ADOPTION.md) 유지. 이번 P1에서 독립 신규 기능을 정당화할 실제 수요는 확인되지 않았으므로 신규 ADAPT 구현은 없음. 외부 시험 실행 NOT_RUN.

## 4. 이번 확인 시험

현재 PR에서 직접 받은 로컬 부분 트리 소스/시험/fixture 130개 Git blob 130/130 일치(전체 checkout 아님). 격리 임시 HOME, PYTHONPATH=tests, PYTHONDONTWRITEBYTECODE=1. 시험 내 기존 fake Docker/systemctl/sudo 및 임시 파일만 사용. 명령은 python -m unittest discover -s 아래 디렉터리 -p 패턴 -q.

| 디렉터리/패턴 | methods | 결과 |
|---|---:|---|
| tests/unit test_recipe* / test_engine* / test_legacy* | 58+56+44 | PASS |
| tests/contract test_engine* / test_legacy* | 14+12 | PASS |
| tests/integration test_p1* | 31 | PASS |
| dashboard/tests test_recipes.py | 80 | PASS |
| dashboard/tests test_engine_metrics.py | 53 | PASS |
| tests test_engine_inputs.py | 41 | PASS |
| tests test_boxmem.py | 15 | PASS |
| 합계 | 404 | PASS |

부분 checkout에서 metrics fixture 부족 4 ERROR, engine-inputs 원본 파일 부족 5 FAIL/3 ERROR가 최초 발생. 동일 고정 SHA에서 누락 자산 확보, Git blob exact 확인 후 재실행 53/53·41/41 PASS. 최초 실패는 시험 환경 불완전으로 분리 보존, 제품 해결로 포장하지 않음. 이번 변경은 문서만; 전체 CPU/P9 coverage/fuzz/실제 GB10/GPU/서비스/배포/릴리스 및 운영 인증 NOT_RUN/NOT_CERTIFIED. 404는 test methods이며 variant 전체 수가 아니다.

## 5. 재점검 체크리스트 및 다음 작업

- [x] P1.1: 원본 schema/identity/실제 caller와 신규 계약 비교, 격리 시험 및 처분.
- [x] P1.2: 실제 다중 engine의 native lane/registry와 합성 adapter 분리 검토, 중복 및 참고 경로 처분.
- [x] P1.3: 원본 선언과 source-backed audit/합성 관측·provider 분리 검토.
- [x] P1.4: test-only 수용 자산/현재 회귀시험 및 P9 제한 확인.
- [ ] 후속 SR-01/02/03/06: P2.1부터 이어서 실제 원본 관측/메모리 소비 경계를 재평가하고 P1 contract 필요성·caller가 확인된 구체적 gap만 고친다. P1 제품 결함이 확인된 경우, Git 정책에 따라 develop 기반 좁은 보완 PR로 작성하고 현재 PR에 통합한다. 현 단계에서는 입증된 P1 제품 결함으로 신규 코드나 삭제를 강행하지 않는다.
- [ ] P2.2 체크 4는 위 P2.1 및 2.2 원본 경계 재점검 후 실제 차이만 착수. 3/5 및 D1~D5 DEFER/HOLD 그대로, Draft 유지.

이 감사의 완료는 P1 정적/관련 회귀 재점검 4/4이지 제품 신규 기능 통합 완료가 아니다. P1 역사상 DONE 4/4 유지. 원본 경로 중간 운용 가능성은 정적 보존 및 관련 회귀 근거까지만 확인; 실제 운용은 별도 승인 후 검증. 다음 재개: P2.1 원본 관측 및 실제 consumer 재점검부터(P1 추가 실제 gap 확인 시 좁은 정정). 제품/시험 소스 변경 0. 
