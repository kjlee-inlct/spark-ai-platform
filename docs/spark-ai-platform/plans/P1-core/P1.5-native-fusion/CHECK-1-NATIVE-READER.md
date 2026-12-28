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
