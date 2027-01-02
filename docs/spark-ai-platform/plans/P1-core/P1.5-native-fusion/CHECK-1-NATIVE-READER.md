# P1.5 체크 1 — 기존 Recipe reader와 신규 계약의 안전한 접점

2026-12-28 KST / SOURCE_ONLY. 입력 develop `7392e2b26fab86177f0054b290cc093ee76ecbee`, Alzeo R-01 baseline `d4d82c196e378133670f1c8825537845974c0ce5`, R-02 `6062680394b43e487a175c55c877350929fad2b6`, R-03 `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`. [GOV-05 P1 판정](../../GOV-05-p1-p2-fusion-review/CHECK-2-P1-PRODUCT-CALLERS.md)의 RC/EA/LG 원 요구 유지. R-02 guard/normalize 후보는 실제 제품 채택 전 G1/G2/G6 및 호환 시험, R-03 원문 404·권리 G7 BLOCKED. 이번 외부 코드 포팅 없음.

## 실제 제품 경로와 차이

`dashboard/recipes.py::builtin/validate/load_custom`는 install.sh assignment, Lane template 및 실제 custom JSON을 읽는다. `dashboard/tests/test_recipes.py::LoadCustom`은 원본 경로를 대상으로 한다. 신규 `core/contracts/recipe.py::parse_strict_json/ValidationPolicy`와 `core/contracts/identity.py::parse_recipe`는 별도 envelope/manifest 및 기본 synthetic trust를 요구하고 JSON 실수 값을 거부한다. 기존 native `serve.mem_fraction`은 0.50/0.85 같은 실수를 정상 사용한다. 기존 reader에 새 parser를 무조건 적용하면 정상 레시피가 거부되고, 새 envelope의 digest를 native recipe의 실제 identity로 표시할 근거도 없다. 새로운 병렬 reader/권한을 만들지 않고 native 입력 경계에 호환 가능한 엄격성을 추가한다.

## 이번 작은 제품 패치

실제 `load_custom`의 `json.loads`가 중복 키의 마지막 값과 NaN/Infinity를 받는 모호성을 확인했다. 모든 JSON 객체 깊이의 중복 키와 비유한 수를 거부해 기존 `unreadable JSON` 반환 형태를 유지하고, 정상 native 실수·기본값·builtin은 보존한다. R-01 native reader EXTEND, 신규 P1 계약 KEEP/미연결 유지. `LoadCustom` 회귀는 최상위/중첩 중복, NaN/Infinity 거부와 0.85 수용을 확인한다. 경량 CI 기존 native recipe step에 이 class를 추가. 이 변경은 RC-01~11 전체 identity/digest/receipt 제품 연결이 아니며 P1.5 전체 첫 체크/Phase 융합 PASS는 이 증거만으로 선언하지 않는다.

다음은 native builtins/custom의 형식/값·출처·manifest 경계를 원 계약에 대응시키는 read-only 변환 가능성 및 실제 호출자에 미치는 영향을 검증한다. canonical digest가 현재 표현(실수 포함)을 보존하지 못하면 명시적 BLOCKED/설계 정정으로 관리하고 형식 강제 변환을 하지 않는다. 이번 local 시험/실기 NOT_RUN, PR exact CI 제출 후 확인. P3 #18은 독립 source review만 허용, 영향 제품 READY 보류.

## CI 정정 기록

첫 head 93c2793b741f84b716ca8114e43708c4d92bab5c CI 52237984386은 Task 상태 형식 FAIL. 다음 head afb2cc20a1815a0f3c732ee323c3f176fe89063a CI 52238107203은 현재 dashboard/recipes.py blob 예상값 불일치로 Legacy 선언 시험 FAIL. 원 baseline 8b76892e26c1f36a56c33ddb992df54b184cc5cb를 이력에 보존하고, 현재 reader blob 9648bbbd4df1e2070b6a5506820b2f0a74b58167의 시험 기대값만 갱신. 새 head CI 재검증 전 PASS 금지.

## 정확 head 검증

현재 코드·시험 head `afbf50ad75a45a71f0cfa80e2b597b9af571d719` [CI 52238364335](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52238364335) policy 필수 36/36 SUCCESS(선택 2 SKIPPED). Native Recipe 회귀 및 Legacy 선언/Provider 단계 성공. 이는 native JSON 모호성만 검증하며 RC/EA/LG 제품 identity·adapter 연결 및 Phase 융합 PASS가 아니다. 본 검증 기록 문서 head의 CI는 별도 확인.

## 체크 1 제품 caller·계약 대조 (추가 확인)

| 원 요구 | 원본/native 제품 소비 및 현재 소스 | 신규 계약과 비중복 연결 판단 |
|---|---|---|
| P1.1 RC-01~11 | `dashboard/cockpit.py` blob `73e9a8d5d3e069337ce0866b845849925b88f82b` L9557~9597: `recipes_snapshot`이 실제 `rp.builtins`와 `rp.load_custom`을 읽고 `presence/drift` 결과를 만든다. UI GET 소비는 L10309. `dashboard/recipes.py`의 이 PR 변경 후 blob `9648bbbd4df1e2070b6a5506820b2f0a74b58167`. | custom JSON 모호성 정정은 실제 caller에 도달한다. 다만 `core/contracts/recipe.py::_body/_model/_settings`의 1형식 envelope, immutable artifact manifest, option allowlist와 native float/default/템플릿 변환은 대응하지 않는다. source pin·artifact bytes·provenance 없이 canonical digest/receipt 생성 금지. |
| P1.2 EA-01~12 | `lanes/lane_registry.py` blob `2359d5456e19f589bab3fd5ccf46c2060ee0772a` L206~214의 `lanes/targets`와 실제 Lane shell/unit, `dashboard/engines.py` blob `c5350b68f5d2102b1e9faa10d7126a862c3a6746` L146~175의 `page_table/runs_pin`; `cockpit.py` L5422/5444에서 `en.page_table/runs_pin` 실제 소비. | `engines/base.py::AdapterRegistry`와 `engines/registry.py::PluginCatalog`는 별도 pure registry. native `dashboard/engines.py`를 바꾸거나 실제 launch/health/metrics 권한을 부여하지 않는다. 실제 family/flag/기본값별 검증 후 기존 read-only UI 경계로 최소 연결. |
| P1.3 LG-01~05 | `core/compatibility/legacy_catalog.py` blob `09497142ea698ca875b5bcb3757e5c20bf42d66c`의 원문 AST 투영과 `legacy_profiles.py` blob `c584f1058d23a383c7b4bff3a4e8a9e7e6ca5251`의 pin read; native `lane_registry` 22/29/8 선언. | `legacy_provider.py` blob `ff951d1872ca77e14ec204f26084515095b1963b` L81~124: 실제 alias는 ACTUAL_RECIPE_UNVERIFIED BLOCKED, `select(synthetic=False)`도 BLOCKED. source pin/read-only 관측과 제품 provider를 동일시하지 않는다. |

R-01 Alzeo `d4d82c196e378133670f1c8825537845974c0ce5` 원본 제품 경로는 유지. R-02 `6062680394b43e487a175c55c877350929fad2b6`의 recipe_guard lint 및 runners 단축 옵션은 [GOV-05 원 source 대조](../../GOV-05-p1-p2-fusion-review/CHECK-2-P1-PRODUCT-CALLERS.md)의 실제 함수/시험 pin에 고정된 후보이며 direct import/Runner 대체는 이번 미채택. G1/G2/G6 파일별/전이 조건 확인 전 복사 금지. R-03 `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`의 공개 exact 원문 404와 G7/복원 UNKNOWN은 그대로; NEW로 우회하지 않는다. 이번 설계는 R-01 native REUSE/EXTEND, P1 pure contract KEEP, R-02 ADAPT_CANDIDATE, R-03 BLOCKED. 첫 체크의 최소 diff/비중복 방향은 고정했으나 후속 세 기능의 실제 연결은 미완료다.

#18 Draft의 현재 base는 GOV-05 develop이고 `tests/unit/test_legacy_catalog.py`를 자체 변경한 이력이 있다. #22 제품 통합 뒤 #18 동기화 시 native reader 현 blob pin·문서 상태 충돌을 보존하며 재검증한다. #18을 P1.5 완료 전 종속 구현에 사용하지 않는다.
