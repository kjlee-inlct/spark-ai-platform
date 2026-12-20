# P2.2 체크 3 — Alzeo 원본 KV Pool 이력 검증

2026-12-20 / SOURCE_ONLY / PR #15 Draft / 입력 head `65b782db9bebe8b712a0b1457320606d9d34dccf`, develop `3037677434886a569dd64232cde22311cc80db23`, [입력 CI 50590038096](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50590038096) SUCCESS. [구조 보류](SOURCE-FIRST-ARCHITECTURE-HOLD.md) 우선, D1~D5 HOLD, 2/5 및 체크 3 CHANGE_REQUIRED 유지.

## 실제 기능 및 권한

| R-01 현재 파일/함수 | 실제 소비 및 판단 |
|---|---|
| `dashboard/lifecycle.py` blob `39671d1ecb574593fca4513692d44f77fc282439` L840–884: pool_key/record_pool/pool_spread/pool_shortfall | Lane/Target별 실제 KV token 이력(최근 12개), 편차와 pin 미달 진단. KEEP/REUSE, 새 DB/이력 관리자 불필요. |
| `dashboard/cockpit.py` blob `5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4` L454–468/load_history/save_history, L4254–4335/collect_lifecycle, L4677–4709 | 기존 2초 collector가 실제 witnessed boot ready 전환 시 fresh engine_server_info의 max_total_num_tokens를 읽고 저장하며 pools/UI 및 pin 진단에 전달. 부팅 시 실제 관측이며 prelaunch byte upper bound 또는 admission 권한이 아님. own_facts lane들은 기존 분기에서 생략. |
| `dashboard/tests/test_lifecycle.py` blob `7e4e2aac846c6e3f840e41a4d4afa75cc58703e7` PoolHistory/PoolShortfall 및 기존 Lifecycle 시험 | 원본 시험 보존, 관련 반례만 증분. |

## 실제 결함 및 최소 EXTEND

원본 `pool_spread`는 persisted JSON list의 모든 truthy 값을 int로 변환하며 invalid string/object에서 예외, bool/float/음수에서 허위 표본을 만든다. list가 아닌 series도 예외 또는 문자열의 문자별 표본이 된다. `record_pool`도 잘못된 series를 그대로 복사, 잘못된 새 값에서 예외 또는 허위 정수 기록. 실제 collector의 int coercion은 bool/float도 토큰 수로 변환한다. 기존 함수에 `pool_tokens`와 `_pool_samples`를 추가하여 양의 정확한 int 또는 ASCII decimal 문자열만 허용, 잘못된 기존 series/표본은 조회 시 건너뛰고 실제 새 유효 표본 기록 시 해당 series만 정리. 다른 Lane/Target과 읽기 시 원래 이력은 변경하지 않음. collector의 기존 fresh 응답에서 동일 helper 사용, invalid는 None, shortfall도 잘못된 값에 진단하지 않음. 기존 12개 이력/Key/JSON 구조/128 token page allowance 유지, 분산 계산은 정수 곱셈 후 비율로 변환하여 불필요한 큰 정수→float overflow 회피. 신규 독립 관리 구조/외부 코드/admission 연결 없음.

별도 미확인 및 제약: 전체 JSON root 비객체 및 다른 history schema 오류, booted fallback/실제 model revision·generation 식별, 실행 중 변경된 pin, sample freshness, vLLM/llama.cpp native pool coverage, Profiled byte upper bound는 이번 수정 범위 밖. 기존 history를 실제 운영 승인 자료로 승격하지 않음. 기존 `unknown` key semantics 유지하되 UNKNOWN target series를 특정 model의 fit 근거로 간주 금지.

## 참고 코드 비교

- R-02 Spark-Studio @ `6062680394b43e487a175c55c877350929fad2b6`, [runners.py::Run.persisted_meta](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/runners.py#L309-L323), blob `23585a37785ffaaf291061fd02d0def14c40d9b0`, 직접 재조회. 재시작 시 run 재채택 metadata를 유지하는 구현이며 KV token 이력/입력 검증과는 목적 다름. DESIGN_REFERENCE/미채택, 관련 직접 원본 시험 미확인.
- R-03 @ `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`, `llama-swap/scripts/launch-vllm-auto.sh::compute_gmem` L173–230 blob `59fc57b56de991d621ef7a046221bd71f2273620`. [고정 원문 검토](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md) 재사용(이번 직접 재조회 아님). prelaunch budget과 postboot KV 이력 의미 불일치, 기존 R-01으로 충분. DEFER/G7/R09/B02 유지, 코드 복사/외부 시험 실행 없음.

## 검증

Linux Python 3.12.16 부분 checkout. 입력 제품/시험 3 blob exact 확인.
- RED: 신규 5 methods 포함 PoolHistory/PoolShortfall 14 methods, failures=7 및 errors=9(서브케이스 포함). 기존 malformed history 및 invalid count에서 재현.
- GREEN: PoolHistory/PoolShortfall 14/14 PASS; 기존 경량 selector의 11 class 65/65 PASS; 전체 변경 관련 `python -m unittest dashboard.tests.test_lifecycle` **318/318 PASS**(0.598s). 최초 전체 실행 298 methods/5 ERROR(부분 checkout의 원본 `servers/keepalive-proxy.py` 및 `dashboard/tests/fixtures/ornith-prompt-494k.csv` 누락); 입력 head의 원본 blob `bc2de50ed1c94f623475da4e550037740924ba8d` 및 `40363ba646b062f6929652c1a56426ad950d9b63` 보충 후 성공. fixture/servers 원격 변경 없음.
- `python -m py_compile dashboard/cockpit.py dashboard/lifecycle.py dashboard/tests/test_lifecycle.py` PASS. 실제 cockpit 서비스/engine 호출 없이 검증; collector 변경 경로는 정적 diff 검토, helper의 실제 입력 처리 회귀. 경량 CI 기존 selector 유지, 신규 head 확인 전.
- 실제 GB10/전체 CPU/Coverage/Fuzz/P9 NOT_RUN, 운영 NOT_CERTIFIED. SA04-F02/F09 관측 위험 REVIEW 유지(부분 개선). 다음 기존 Memory Fit/Floor의 책임과 실제 호출 검토 및 합성 구조별 유지·축소·이관 결정. 전체 보류 해제 아님.

2026-12-20 원격 검증: 구현 head `e18d18160afa04e0a61b297d7c2e1ec309029a11`, tree `247e80e61034796cbaa22e350c6930e505a60d9f`, [CI 50591398571](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50591398571) SUCCESS; policy job 156105937837 checkout 17a71e5b (해당 head → develop 3037677434886a569dd64232cde22311cc80db23), 모든 필수 step SUCCESS, 기존 Lifecycle 선별 65/65 PASS(0.189s), preflight 34/34 PASS(52.285s), 선택 2 SKIPPED. 변경 파일 13/13 원격 exact. D1~D5 HOLD/2/5/체크 3 CHANGE_REQUIRED 유지. 이 기록 Commit 자체 CI 별도 확인.
