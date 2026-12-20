# 체크 3 — 원본 Keepalive Proxy Pool/Window 관측 경계

2026-12-20 / SOURCE_ONLY / 입력 PR #15 Draft `138a0ed34e1d091bd6d5430a8fd69dd52b6f8336`, CI 50596915420 SUCCESS, develop `3037677434886a569dd64232cde22311cc80db23`. [참조 선행 및 중간 운용 호환성 규약](../../../workflow/REFERENCE-REUSE-STANDARD.md) 적용. 공식 2/5, D1~D5 HOLD, 체크 3 CHANGE_REQUIRED. [합성 구조 분류](CHECK-3-SYNTHETIC-DISPOSITION.md).

## 1. 구현 전 참고 코드 및 선택 근거

| 원본 (고정 pin, 실제 원문 확인) | 대상과 차이/선정 |
| --- | --- |
| R-01 Alzeo 현 input servers/keepalive-proxy.py blob `bc2de50ed1c94f623475da4e550037740924ba8d`, L3185–3300 vllm_pool_facts/tensorfold_pool_facts/_vllm_facts/pool_tokens, L4220 served_window, L3070–3150 invalidate_pool/follow_engine_restarts, L1171 lane_ceiling/L1224 prompt_limit, L10118 기존 guard | KEEP/EXTEND. 실제 caller, native engine facts, token count/hold/relay 및 기존 engine별 ceiling 보호. R-01 현 dashboard/lifecycle.py::pool_tokens blob `3abc27b7c1663e84f190e40d1b1282318a728a24` L851–861의 strict positive count parser를 ADAPT. 기존 standalone proxy 내부 reported_tokens 함수로 동일 의미 사용; installer L5125–5126이 파일만 복사하므로 dashboard import/새 설치 의존성 금지. _engine_int는 요청 coercion용이므로 관측에 부적합. |
| R-02 Spark-Studio `6062680394b43e487a175c55c877350929fad2b6`, server.py blob `0c79b978202f13e216a42eb00d53d4166e4c2152` chat_proxy L2539~2611, /v1/models 및 engine_max_len 조회, prompt+output window 판단; runners.py blob `23585a37785ffaaf291061fd02d0def14c40d9b0` L511–585 | 직접 원문 비교, window 확인과 unknown 구분 참고. R-02 rough chars/media estimate/output clamp 기능을 Alzeo의 기존 실제 tokenizer/count/hold에 이식하면 동작 의미 변경. 기존 caller 충분, DESIGN_REFERENCE/외부 ADAPT 없음. R-02 tests/test_usage_proxy.py blob e1ae56e1e19a5ae8b073f8a1a496c52916fcdc50 L103–164 원문 추가 확인: stream/non-stream usage 및 thinking 경로이며 본 관측 경계 직접 시험 아님, 실행 NOT_RUN. |
| R-03 Orchestration Stack `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`, llama-swap/scripts/launch-vllm-auto.sh blob `59fc57b56de991d621ef7a046221bd71f2273620` compute_gmem L173–247, parse_metrics.py blob `30228c1c0ec90c856054b2c254882d9ec0762c23` context_size 출력, tests/test_large_model_guard.py blob `0f0d8ee9bb813353699d3679366e863e0445de59` L47–61 | 공개 원문 조회 불가, 고정 권한 내 보존본 직접 재조회. launch-time GMU/회수, benchmark 표 및 no-side-effect 시험은 runtime token pool/ceiling과 다름. 기존 source 재사용이 적합; 직접 ADAPT 없음, G7/R09/B02 차단 유지. 외부 시험 실제 실행 NOT_RUN. |

## 2. 실제 하위 결함 및 변경

- 만료된 _POOL이 존재할 때 성공적 /server_info 응답에 n=0/누락/음수가 있으면 이전 n 그대로 반환. bool/float/소수 문자열이 int coercion되는 문제. 현 lifecycle의 strict 검증 로직을 standalone proxy 내부로 좁게 ADAPT. 비측정 응답은 _POOL만 비우며 새로 읽은 이름·지원 route를 보존; 읽기 실패 시 기존 invalidate_pool 경로 유지. valid decimal string 및 positive int 유지. 
- vLLM 직접 kv_cache_size_tokens가 있을 때 invalid/0이면 blocks×size로 대체하여 hybrid pool 과대계산 가능. 원본 주석의 'label missing'에 맞춰 **직접 label 부재일 때만** 기존 blocks×size fallback; 양쪽 양수 검증. 없는/잘못된 측정은 0 sentinel, 최종 _POOL None. 유효 direct/fallback 공식 변경 없음.
- SGLang max_req_input_len invalid 관측을 Window로 사용하지 않음. 없음/기존 zero sentinel이면 context_length의 기존 fallback 유지, 신뢰할 수 없는 명시값이면 window unknown. /v1/models의 served_window는 원본 strict int 계약(문자열 제외)을 유지하고 bool/zero/음수는 건너뛰어 다음 유효 row 사용. llama.cpp meta.n_ctx도 동일.
- 실제 installer, systemd, Proxy API/relay/tokenize, 기존 warmup_hold 소형 요청 허용·대형 요청 503, lane ceiling/YaRN, SGLang/vLLM/llama.cpp/TensorFold 계열 처리, 기존 Pool TTL 및 실행권한 변경 없음. 신규 manager, 독립 collector, 새 의존성 없음. 실제 운영 파일 복사/서비스 재기동 없음. 본 수정은 관측 입력과 만료 응답 경계에만 한정하며 기존 소스 사용 가능성 관련 회귀로 확인, 운영 인증 아님.

## 3. 실측 전 격리 검증

- 입력 4 제품/관련 모듈 및 8 기존 시험 exact blob 확인. 원본 ceiling 11/11, vLLM 29/29 PASS baseline.
- 새 시험 4 methods 추가(여러 subcase). RED: 관련 선택 20 methods, 19 subcase FAIL; GREEN: 20/20 PASS. 신규 시험에서 실제 pool_tokens, vllm_pool_facts, served_window 호출, fake 응답만 사용.
- `PYTHONPATH=tests PYTHONDONTWRITEBYTECODE=1 python -m unittest test_proxy_guard.PoolCacheInvalidation test_proxy_guard.HardeningV615.test_monster_with_unknown_pool_is_503_not_relayed test_proxy_guard.HardeningV615.test_small_body_with_unknown_pool_is_relayed test_proxy_guard.WedgePossibleUnits test_proxy_vllm_lane test_proxy_llamacpp_guard test_proxy_tensorfold test_proxy_follows_engine_restarts test_proxy_clock test_proxy_ceiling_follows_the_lane -q`: 98/98 PASS (55.399s), isolated CPU/fake local HTTP/systemctl/temp HOME. 기존 네 계열·시각변경·전환·guard 회귀 포함. 
- 신규 경량 CI selector와 동일한 `PYTHONPATH=tests PYTHONDONTWRITEBYTECODE=1 python -m unittest test_proxy_guard.PoolCacheInvalidation test_proxy_guard.WedgePossibleUnits test_proxy_vllm_lane.PureParts test_proxy_tensorfold.ThePureParts test_proxy_ceiling_follows_the_lane.TheProxyReadsTheServedLane -q` 39/39 PASS, py_compile 4 files PASS. 원본 전체 CPU/coverage/fuzz/GB10/P9 NOT_RUN, 운영 NOT_CERTIFIED. 구현 exact CI SUCCESS (아래 원격 근거).

## 4. 잔여

- 같은 Lane 재시작/전환 중 in-flight 조회가 나중에 cache를 덮는 race와 AutoFit job 사이의 stale generation, TensorFold metric 형식 및 malformed 기타 ceiling/window 입력은 추가 검토. 기존 TTL·systemd invocation 감지 및 기본 guard를 성급히 교체하지 않음. 실제 GB10/권리 상태 및 SA04-F02/F09 REVIEW 유지.
- 다음 실제 source/caller 및 참조 비교 선행 후 stale generation/race 및 window/ceiling을 최소 보강, P2.3/P3 계약 정합화. D1~D5 HOLD 및 2/5 유지. 합성 freeze 불변.

## 5. 원격 검증

2026-12-20 원격 검증: 구현 head `33206ad8925b9da2ef27c1f3dbb614aa6e40a8c3`, tree `ec397b96cefdac86c0f609df917dd3d665f006f6`, [CI 50597774621](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50597774621) SUCCESS, policy job 156125618905 전체 필수 검사 성공(신규 Proxy Pool/Window selector 포함), 선택 2 SKIPPED. 입력 대비 ahead 1/behind 0, 변경 15/15 원격 blob exact, PR #15 head exact/Draft. 기록 Commit 자체 CI 별도 확인. 2/5, D1~D5 HOLD, 다음 stale generation/fit 및 계약 정합화. P9/GB10 NOT_RUN.


## 6. 후속 in-flight 세대 경계

2026-12-20 / SOURCE_ONLY / 입력 `1450ced9cbb231b1b5b850dd4660d7a64e2baf03`, CI 50597938682 SUCCESS. 공식 2/5, D1~D5 HOLD. 실제 제품 caller의 하위 결함 수정, 별도 관리 구조 없음.

| 고정 원문 및 시험 | 비교·선정 |
| --- | --- |
| R-01 Alzeo `d4d82c196e378133670f1c8825537845974c0ce5` servers/keepalive-proxy.py blob `bc2de50ed1c94f623475da4e550037740924ba8d` L3070–3150; 현재 입력 blob `b8840e7f3abfb5af497b8eb4866ba043c187d3c1` invalidate_pool/follow_engine_restarts, _server_info/_vllm_facts/pool_tokens, served_models, note_engine. 기존 tests/test_proxy_follows_engine_restarts.py 및 test_proxy_guard.py PoolCacheInvalidation | KEEP/REUSE 기존 InvocationID/TTL/무효화/엔진별 facts/guard. EXTEND 실제 무효화와 공개 사이만 epoch 검증. 원본의 기존 lock과 invalidate_pool 단일 책임 유지. |
| R-02 `6062680394b43e487a175c55c877350929fad2b6` runners.py blob `23585a37785ffaaf291061fd02d0def14c40d9b0` L489–494, L1105–1131 endpoint ownership RLock; tests/test_external_adoption.py blob `399e8b0448c76653e30a8dd8972ef4384947cb4a` L577–610 concurrent adoption test | 실제 원문 비교: atomic check/publication 및 Event로 interleaving 검증 참고(DESIGN_REFERENCE). Runner의 endpoint registration/DB/사용권·전체 ownership lock 이식은 불필요. HTTP 응답 동안 lock 유지하면 기존 proxy 지연 및 invalidation 차단. 외부 코드 ADAPT 없음; 외부 시험 실행 NOT_RUN. |
| R-03 `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd` llama-swap/scripts/guard-large-model.sh blob `531d51f4b07d970850c44b638f91d9332a16d0e0` L11–12 flock; tests/test_large_model_guard.py blob `0f0d8ee9bb813353699d3679366e863e0445de59` L54–59 shared lock | 고정 보존본 직접 비교. 별도 process launch admission lock이며 proxy cache publication과 다른 책임. DESIGN_REFERENCE/외부 복사 없음, G7/R09/B02 차단 유지, 외부 시험 NOT_RUN. |

- 기존 invalidate_pool이 모든 관련 cache를 비운 뒤 이미 진행 중인 이전 요청이 _POOL/_SERVED/_INFO_ROUTE를 복원하거나 늦은 실패로 새로운 값을 지움. _vllm_facts의 metrics/models 사이에도 재현. 기존 invalidate_pool에 내부 _CACHE_EPOCH + RLock으로 atomic clearing/publication을 추가(새 모듈 없음). _server_info의 route 성공/404, _vllm_facts의 names/window, pool_tokens의 성공/실패 및 served_models를 해당 조회 시작 epoch와 비교한다. 늦은 결과는 현재 값 또는 UNKNOWN만 반환. 기존 fallback이 자신의 cache를 리셋한 경우 epoch를 갱신하고 기존 동작 유지. 네트워크/실제 systemctl I/O는 cache lock 밖, STARTS_LOCK→CACHE_LOCK 순서(역방향 없음). 
- 이는 **이미 감지된 무효화 이후**의 늦은 결과를 차단하는 부분 경계다. InvocationID 확인 전의 변화, 동일 세대 내 최신성/일관된 다중 endpoint snapshot, vocabulary/기타 cache 및 AutoFit job generation 전체를 보증하지 않음. 기존 TTL/engine owner, API/installer/설정/데이터/hold/relay 및 단독 파일 설치 유지, 신규 서비스/권한/의존성 없음. 일반 non-force revert로 기존 경로 복귀 가능; 실제 배포/재기동 없음.
- 기존 PoolCacheInvalidation에 6개 방법 추가(5개 deterministic fake I/O callback 및 1개 Event/thread: old read 정지 중 새 read 완료 후 이전 응답 release). RED 10 methods 중 5 FAIL, GREEN 11/11. 기존 CI selector 45/45 PASS, py_compile 2 파일 PASS. 위 §3과 동일한 관련 회귀 명령 104/104 PASS (53.952s). 격리 CPU/fake HTTP/systemctl/temp HOME, 실제 GB10/P9/전체 CPU/coverage/fuzz NOT_RUN, 운영 NOT_CERTIFIED.
- 다음: AutoFit 동일 Lane job stale generation 및 TensorFold metric/ceiling 실제 caller 검토, P2.3/P3 계약 정합화 후 HOLD 해소 근거 판단. SA04-F02/F09 REVIEW 유지. 이번 구현 exact CI SUCCESS (아래 근거).

2026-12-20 원격 검증: 구현 head `49c49ea7d82295ab542cbfd3832f02893397ad99`, tree `407347ba2a488c2ff9816cf2d0ce5e05deaf4e4a`, [CI 50613690499](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50613690499) SUCCESS, policy job 156175557570 전체 필수 검사 성공(기존 Proxy Pool/Window selector 포함), 선택 2 SKIPPED. 입력 대비 ahead 1/behind 0, 변경 10/10 원격 blob exact, PR #15 head exact/Draft. 기록 Commit 자체 CI 별도 확인. 2/5, D1~D5 HOLD, 다음 AutoFit job/ceiling 및 계약 정합화. P9/GB10 NOT_RUN.

2026-12-20 후속 [AutoFit 세대 경계](CHECK-3-ORIGINAL-FIT-FLOOR.md#후속-autofit-동일-lane-활성화-경계) 부분 보강. 감지된 활성화 및 CLI 사전 비교, 외부 변경과 최종 쓰기의 원자성 미보장. TensorFold metric/ceiling 잔여, 체크 3 CHANGE_REQUIRED.

## 7. 후속 TensorFold 관측 경계

2026-12-20 / SOURCE_ONLY / 입력 head `80c4b72d5a6996bb78ed862f0776d5f878fd1bd2`, CI 50627235247 SUCCESS. PR #15 Draft, 공식 2/5, D1~D5 HOLD.

### 구현 전 참조 코드 확인 및 채택
- R-01 Alzeo 고정 `d4d82c196e378133670f1c8825537845974c0ce5`: `servers/keepalive-proxy.py::tensorfold_pool_facts` L3200~3240(blob bc2de50ed1c94f623475da4e550037740924ba8d), `dashboard/cockpit.py::tensorfold_metrics_facts/tensorfold_engine_info/tensorfold_window` L1600~1720(blob 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4), `docs/tensorfold-lanes.md` L35~100(blob 4ab50aff91b98a4eac75c597d4e6b70dbe808d47). 기존 native /metrics main pool 및 /v1/models max_model_len, 524288 window/16 lanes 예시, pool 부재 시 window×lanes, AutoFit 제외 경로 REUSE. 고정 recipe MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark `9d5ad0d9143afea23876a37e557eddc2b4670fc4`는 Alzeo 문서로 확인; 외부 recipe 원문 직접 조회는 불가, native 엔진 실기/원문 직접 검증 아님.
- R-01 현행 `dashboard/lifecycle.py::pool_tokens` L851~861 및 proxy 기존 `reported_tokens` strict positive integer ADAPT, 해당 원본 parser/표시 경로만 EXTEND. 현행 입력 blob proxy 2bfac4e82b919cef10ab1f4d050763705ed3ac05, cockpit 6661e3f7bf7d1c84a851516f4ee5f4902ca26d31.
- R-02 Spark Studio `6062680394b43e487a175c55c877350929fad2b6` `server.py::chat_proxy` L2539~2611(blob 0c79b978202f13e216a42eb00d53d4166e4c2152), `tests/test_usage_proxy.py` L103~164(blob e1ae56e1e19a5ae8b073f8a1a496c52916fcdc50): 모델 context/추정 prompt 및 streaming 관측 비교 DESIGN_REFERENCE; TensorFold parser 대체 근거 없음.
- R-03 Orchestration Stack `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd` `parse_metrics.py` (blob 30228c1c0ec90c856054b2c254882d9ec0762c23) 및 `tests/test_large_model_guard.py` L46~65(blob 0f0d8ee9bb813353699d3679366e863e0445de59): 누락 context N/A, unknown/refusal 시 Docker 미호출 DESIGN_REFERENCE. 외부 코드 복사 없음, 권리 G7/R09/B02 차단 유지.

### 실제 결함 및 최소 변경
- 기존 proxy는 명시적으로 잘못된/중복 main pool 표본을 부재로 해석해 window×lanes로 과대 산정 가능. 원본의 유효 단일 native count 및 max(pool,window) 수식 유지. 진짜 부재일 때만 유효 lanes(1~4096)로 추정; 비정상 pool/lanes는 알려진 단일 window만(미확인 시 0). 별도 pool manager 없음.
- Cockpit은 float→int truncation, 중복, 잘못된 context 설정/live JSON을 정상 count로 오인 가능. 단일 native 정수 표본 strict validator 재사용, invalid/duplicate main pool은 UNKNOWN(None); live max_model_len은 양의 정수, 누락/정수 0의 기존 configured fallback 유지, 명시적 malformed는 UNKNOWN. 설정 context/parallel도 전체 값 검증. 정상 lane/target/installer/API 및 엔진 설정 유지. 임의 Prometheus 표현 전체를 지원하는 새 파서 아님.
- 기존 `tests/test_proxy_tensorfold.py` 및 `dashboard/tests/test_tensorfold_cockpit.py`에 5 methods 추가, 기존 fixture 사용. RED 선택 29 methods에서 19 FAIL/2 ERROR subcase 재현, GREEN 29/29, baseline Cockpit 9/9, 변경 4 Python py_compile PASS. 관련 Proxy/guard/vLLM/llama.cpp/TensorFold/clock/restart/ceiling/Cockpit/Lifecycle 452/452 PASS, 격리 HOME 및 기존 테스트 fixture 기반. 기존 경량 Proxy selector에 Cockpit TensorFold 회귀 포함, 로컬 동일 selector 59/59 PASS. CI 50629052273 SUCCESS.
- 다음은 P2.3/P3 계약의 제품 권한/관측 의미 정합화 및 HOLD 해소 체크리스트 재평가. SA04-F02/F09 REVIEW 유지. 실측 bytes/GB10/원본 운영 인증 NOT_RUN/NOT_CERTIFIED, 전체 CPU/P9 NOT_RUN. 체크 3 CHANGE_REQUIRED, 합성 구조 동결 유지.

2026-12-20 원격 검증: 구현 head `f5452b9961b3cb9b05b6979fb22bc03172022801`, tree `cb5139f73b5c0fa14483a417786aae7e851e9153`, [CI 50629052273](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50629052273) SUCCESS, policy job 156223451084 전체 필수 검사 SUCCESS(원본 Proxy 및 Cockpit TensorFold selector 포함), 선택 2 SKIPPED. 입력 대비 ahead 1/behind 0, 변경 12/12 원격 blob exact, PR #15 head exact/Draft. 기록 Commit 자체 CI 별도 확인. 공식 2/5/D1~D5 HOLD; 다음 P2.3/P3 계약 정합화 및 HOLD 해소 판단. GB10/P9 NOT_RUN.
