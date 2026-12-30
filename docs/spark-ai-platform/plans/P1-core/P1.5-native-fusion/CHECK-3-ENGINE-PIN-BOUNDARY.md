# P1.5 체크 3 부분 — 원본 Engine pin 제품 판정 정정

2026-12-29 KST / SOURCE_ONLY / P1.5 전체 1/5. 입력 #22 head `db5ec63e4c39bee152ed1b78e68c2bac602b340a`, develop `7392e2b26fab86177f0054b290cc093ee76ecbee`; [체크 1 원본·참고 source/권리](CHECK-1-NATIVE-READER.md), [체크 2 identity 입력](CHECK-2-IDENTITY-BOUNDARY.md).

## 실제 원본 및 소비자

- R-01 Alzeo 계승 `dashboard/engines.py::runs_pin` 기존 blob `c5350b68f5d2102b1e9faa10d7126a862c3a6746`: `digest in image`의 부분 문자열만으로 `pinned=True` 판정했다. 이미지의 저장소명이 달라지거나 digest 뒤에 접미사가 붙어도 True가 되어 해당 pin의 engine version으로 표시될 수 있었다.
- `lanes/engine-inputs.py::inputs` blob `c3a6c4b6889e4ca5281122efe0bb713f2a6f9ad1`은 unit/drop-in/launcher의 이미지 참조를 문자열로 관측한다. 실제 caller `dashboard/cockpit.py::engine_table` blob `afc29cb8f03c209dfbc44027208c92a6fbcf811a`이 이 참조를 `runs_pin`에 전달하여 페이지의 `pinned`에 사용한다.
- `dashboard/tests/test_engines.py::WhetherAUnitRunsThePin` 기존 blob `834771d18807c223fa73e3805cbe9917f1d122af`의 원본 pin·moving tag·installer build tag 의미를 유지한다. [세 프로젝트 융합 판정](../../GOV-05-p1-p2-fusion-review/CHECK-2-P1-PRODUCT-CALLERS.md)과 R-02/R-03의 권리·복원 경계는 그대로다. 이번은 R-01 기존 함수를 EXTEND하는 결함 정정이며 제3자 코드 이식/NEW manager 없음.

## 최소 diff 및 회귀

`image == e["pin"]` 또는 기존 installer 소유 `unit_image/tag`와의 정확한 일치만 수용한다. 다른 저장소의 동일 digest, 접미사·접두사가 붙은 문자열을 False로 판정한다. `runs_pin`의 입력 없음과 wheel pin은 기존대로 None; 실제 container image inspect나 모델 artifact bytes 검증을 수행한 것은 아니다. 관련 시험은 기존 `WhetherAUnitRunsThePin`과 실제 `engine_table`의 잘못된 repo 참조를 검증하며 경량 CI에 추가한다.

이 변경은 native Engine pin의 표시 정확도에 한정한다. P1.2 typed adapter의 health/metrics/launcher 실제 소비, P1.3 provider·관측 producer, P1.1 전체 identity는 미완료다. 체크 3 [ ] 및 전체 1/5 유지. 새 head CI/검토 별도 확인, 실제 GB10·운영 NOT_RUN.

## 제출 실패 및 정정

초기 head `d7c2d90fa1214b531be40d8dd2c07bc1e15daf87` [CI 52437529020](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52437529020) FAIL: 신규 Cockpit caller 시험의 `with` 줄에 백슬래시가 중복돼 SyntaxError. `runs_pin`의 검증 PASS가 아님. Python 3.12의 괄호 context-manager 구문으로 정정하고 신규 CI 확인 전 체크 3 [ ] 유지.

정정 head `0cb858218e786af6232429b0957fa547de772246` [CI 52437752974](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52437752974) 필수 policy 37/37 SUCCESS(신규 Engine/Cockpit 회귀 포함), 선택 2 SKIPPED. 부분 기능의 source 검증만, 실제 Engine/GPU/운영 NOT_RUN. 체크 3 [ ] 유지.

## 원본 Cockpit Engine 입력 reader 실패 경계 (2026-12-29 KST)

`dashboard/cockpit.py::engine_table`의 `_engine_inputs()` 로드가 예외를 내면 원본은 `en.page_table()`을 즉시 반환해 모든 행에서 `pinned/window` 키가 누락됐다. 반면 정상 경로의 미설치·읽기 실패는 두 필드를 `None`으로 반환하고 `collect_engine_table`이 이를 제품 응답으로 보낸다. R-01 원본 `engine_table`을 EXTEND하여 reader 실패 시 각 행에 `pinned=None`, `window=None`을 넣는다. 기존 engine label/pin과 정상 읽기 경로를 유지하며 새 권한/관리자/실행기를 만들지 않는다. 관련 실제 `collect_engine_table` 예외 회귀를 기존 Engine/Cockpit 경량 CI 단계에 추가했다. 로컬 해당 5 methods PASS; 새 head CI 별도 확인, 전체 CPU/실기 NOT_RUN. 이는 UNKNOWN 응답 형식 정정이며 typed health/metrics adapter를 구현한 것이 아니다. 체크 3 [ ], 전체 1/5 유지.

제품 패치 head `3df35d59326c6e969af2f989d0da08c18e35e1d2` [CI 52443532900](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52443532900) 필수 policy 37/37 SUCCESS, 선택 2 SKIPPED. 원본 Cockpit 응답 형식과 실제 collector 예외 회귀 필수 단계 성공. GB10/운영 NOT_RUN, 체크 3 [ ] 유지.

## vLLM metrics 입력 실패 경계 (2026-12-30 KST)

R-01 `dashboard/cockpit.py::vllm_metrics_facts/kolibri_load/nemotron_load`의 현재 제품 경로를 EXTEND한다. `1e309`는 `_VLLM_GAUGE`를 통과한 뒤 `float` 무한대가 되며, 요청 수의 `int` 변환 또는 KV 사용량·pool 계산에서 실패할 수 있었다. 원본의 llama.cpp/TensorFold parser는 이미 비유한 수를 제외하지만 vLLM 경로에는 해당 처리가 없었다. 관측된 R-02/R-03 코드의 관련 안전한 대체 parser를 채택한 것은 아니며, R-03 G7/원문 복원 차단을 유지한다. 현재 원본 함수/실제 HTTP 소비를 최소 변경한다.

인식하는 vLLM load/counter 표본에 한해 비유한 수·음수, 분수 요청 수 및 1 초과 KV 사용률을 오류로 거부하고, 합산 counter가 overflow하면 오류를 반환한다. 알 수 없는 metric의 음수값은 기존처럼 무시한다. 제품 `collect_engine_fast`의 기존 실패 경계가 잘못된 load를 `None`으로 취급하므로 0 요청·KV 여유라는 합성 정상값을 만들지 않는다. 정상 fixture의 float gauge와 로컬 HTTP 조회 경로는 유지한다. 관련 Engine/Cockpit 필수 단계에 부정 시험 2개 추가, 로컬 해당 7/7 및 Kolibri/Nemotron 29/29 PASS; 새 제품 head CI 별도 확인. 이는 typed adapter/identity·실제 health/metrics producer의 P1.2 전체 연결이 아니다. 체크 3 [ ], P1.5 1/5, GPU/운영 NOT_RUN.

첫 제품 head `ebf020f26b0562f8277c9a80b30514b23c51dce8` [CI 52626871768](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52626871768) policy 필수 37/37 SUCCESS(신규 Engine/Cockpit 단계 포함), 선택 2 SKIPPED. 원본 parser가 부분 fixture를 읽는 용도는 그대로 유지하되 실제 `kolibri_load/nemotron_load`에서 필수 `running/waiting/usage/pool` gauge가 빠진 성공 HTTP 응답을 0으로 승격하는 추가 경로를 발견했다. 각 실제 load 호출에만 `require_load`를 적용해 누락/무효 label을 오류로 반환하고 `collect_engine_fast`의 기존 `load=None` 경계로 보낸다. 실제 HTTP fixture 및 두 family load 부정 회귀, 로컬 필수 Engine/Cockpit 8/8·Kolibri/Nemotron 30/30 PASS; 새 제품 head CI 별도. 전체 identity/typed adapter/provider 미완료, 체크 3 [ ]·1/5.

후속 제품 head `fddcff21685eae9ebf49cf169538b24047ea67ee` [CI 52627828080](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52627828080) policy 필수 37/37 SUCCESS(새 필수 gauge 시험 포함), 선택 2 SKIPPED. 관련 로컬 8/8·30/30 PASS, 전체 CPU/GB10/운영 NOT_RUN. 이 증거 기록 head CI 별도. 체크 3 [ ], P1.5 1/5.

## 빈 Engine load 응답의 건강 상태 격리 (2026-12-30 KST)

R-01 `dashboard/cockpit.py::engine_load/collect_engine_fast`의 실제 제품 caller는 HTTP가 성공해도 `/v1/loads`의 `loads=[]`를 빈 목록으로 받을 수 있다. 기존 collector는 `load is not None`인 빈 목록을 건강한 유휴 Engine의 후보로 취급해 최근 `HEALTH.ok=True`를 30초 동안 유지하거나 `/health`를 조회할 수 있었다. 이전 P1.5의 vLLM gauge 누락 처리와 동일한 관측 경계에서 원본 collector를 EXTEND한다. 첫 load 행이 없는 경우, dict가 아닌 경우, 요청 수·대기 수가 정확한 비음수 int가 아닌 경우는 `load=None`, `healthy=False`로 처리한다. 정상 SGLang/vLLM/llama.cpp/TensorFold 목록과 부하/카나리 기존 동작은 유지한다. 새로운 Engine adapter 또는 실행 권한은 만들지 않는다. R-02/R-03 포팅 없음, G7 차단 유지.

실제 Cockpit collector 132/132, Kolibri/Nemotron family 69/69 및 정책 10/10·경로 8/8 로컬 PASS; 빈·누락·문자열·음수 행의 직전 healthy 상태 격리 시험을 원본 Engine 필수 CI 단계에 추가했다. 신규 head CI 별도. 이는 typed health/metrics 계약·generation/owner 증거가 아니므로 체크 3 [ ], P1.5 1/5, 실제 GB10·운영 NOT_RUN.

제품 head `fcf0674f1a962c0c6fef6efda1176281f6c5e869` [CI 52690390305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52690390305) policy 필수 37/37 SUCCESS·선택 2 SKIPPED. 실제 Cockpit caller 시험이 필수 Engine 단계에 포함됐다. 본 증거 head CI 별도 확인.

## llama.cpp·TensorFold 실제 load의 필수 gauge 경계 (2026-12-30 KST)

R-01 원본 `dashboard/cockpit.py::llamacpp_metrics_facts/llamacpp_load`와 `tensorfold_metrics_facts/tensorfold_load`는 `/metrics`가 비어 있거나 한 요청 수 gauge가 없을 때도 0 요청 load 행을 생성했다. 실제 `collect_engine_fast`의 최근 HEALTH와 결합되면 관측 실패가 정상 유휴 상태처럼 보일 수 있다. 기존 vLLM `require_load`와 같은 방식으로 **실제 load 호출에만** running/waiting gauge 양쪽의 존재, 유한·비음수·정수 값을 요구한다. 기존 부분 metrics parser와 transcribe·engine panel의 표시 용도는 보존하고, 정상 llama.cpp/TensorFold fixture도 유지한다. R-02/R-03 코드 이식 없이 원본 caller를 EXTEND하며 실제 Engine 실행·새 manager·권한 변화 없음.

실제 HTTP fixture의 부정 경로 2건을 필수 Engine CI 단계에 추가했다. llama.cpp/TensorFold/transcribe 통합 53/53 PASS, Engine metrics/Cockpit collector 185/185 PASS, 정책·문서·경로·인벤토리 검사 PASS. 첫 묶음 실행은 53/53 PASS였으나 백그라운드 job의 `release unlocked lock` 예외가 별도로 출력됐다. `dashboard/tests/test_transcribe_cockpit.py::ATextActionIsRefusedWhileItServes`의 teardown이 실행 중인 자기 job의 lock을 선해제하던 시험 결함이었다. 해당 시험에서 job 종료를 기다리고 lock 소유를 검사하도록 수정, 같은 53건 묶음 2회 연속 PASS·예외 없음. 전체 CPU/실기 NOT_RUN, 새 head CI 별도; typed adapter·owner/identity 및 체크 2/3/4 미완료, P1.5 1/5 유지.

제품 head `54dd842aa18ad2d9a6293c2d62b3b77d2fd58b29` [CI 52723577733](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52723577733) 필수 37/37 SUCCESS(Engine 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; P1.5 체크 2/3/4 [ ]·1/5 유지.

## SGLang 현재 load route 요청 수의 변환 금지 (2026-12-30 KST)

R-01 원본 `dashboard/cockpit.py` blob `92fd7bad1c340ef8f7dc9b9e9d88f93c8d4daff4`의 `engine_load`는 `/v1/loads?include=core`의 요청 수를 `int(value or 0)`으로 변환했다. `collect_engine_fast`의 정수 검사는 이미 변환된 행을 받으므로 누락·`null`·문자열·소수·boolean이 실제 관측의 정상 유휴 상태로 오인될 수 있다. 원본 SGLang shim/route 및 `/get_load` 404 fallback은 유지하고, 현재 route의 running/waiting 두 요청 수에만 정확한 비음수 정수를 요구한다. 실패는 기존 collector의 `load=None`, `healthy=False`로 전파한다. 기존 27B/Flash 정상 shape, token 필드의 호환 기본값, 다른 family는 보존한다. R-02/R-03의 이 경로 구현·시험은 이 패치의 입력이 아니며 G7 권리 차단 유지; R-01 실제 caller EXTEND, 중복 manager·실행 권한 없음.

실제 loopback HTTP fixture로 누락·`null`·문자열·소수·음수·boolean 응답 및 직전 healthy 잔존 거부를 시험했다. Engine route 5/5, Cockpit collector/metrics 186/186, 타 native family/transcribe 53/53, 문서·정책 18/18·인벤토리·diff 로컬 PASS. 원본 Engine 필수 CI 단계에 해당 부정 시험을 추가했다. 신규 head CI 별도, 전체 CPU·GB10·운영 NOT_RUN. 요청 수 타입 정정은 typed adapter/health/metrics의 세대·owner 증거가 아니며 byte manifest와 실제 provider/producer 미완료; 체크 2/3/4 [ ], P1.5 1/5 유지. 직전 증거 head `a91b87a94b097bc5c2df2b3ae5e8999af49121f3` [CI 52724246567](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52724246567) 필수 37/37 SUCCESS·선택 2 SKIPPED.

제품 head `ffc55a028f6ce28a4ee0a22db7b9f1686dcef826` [CI 52757359326](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52757359326) 필수 37/37 SUCCESS(원본 Engine/Cockpit 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ], P1.5 1/5 유지.

## SGLang 현재 load route의 토큰 수 관측 경계 (2026-12-30 KST)

R-01 원본 `dashboard/cockpit.py::engine_load`의 현재 `/v1/loads?include=core` route는 요청 수를 검증한 뒤에도 `num_total_tokens`·`num_used_tokens`를 `int(value or 0)`으로 변환했다. 실제 `collect_engine_fast`/Cockpit UI는 이 행의 `num_pending_tokens=total-used`를 소비한다. 누락·null·문자열·소수·boolean·음수 또는 used>total을 정상 pool로 만들지 않도록 현재 route의 두 토큰 수를 정확한 비음수 정수로 요구하고 사용량 상한을 확인한다. 정상 27B/Flash shape와 404 시 원본 `/get_load` fallback은 그대로 둔다. 실패는 기존 UNKNOWN/healthy false로 격리. R-02/R-03 코드 포팅 없음, G7 차단 유지. R-01 실제 caller EXTEND이며 새로운 실행 권한 없음.

Loopback HTTP의 부정 응답 7종 및 정상 route 회귀 6/6, Cockpit/metrics 187/187, 기타 native family 53/53, 정책/경로 18/18·인벤토리·diff 로컬 PASS. 부정 경로를 필수 Engine CI 단계에 추가. 신규 head CI 별도, 전체 CPU·GB10·운영 NOT_RUN. byte owner/manifest, typed adapter 및 실제 provider/producer가 없으므로 체크 2/3/4 [ ]·P1.5 1/5 유지. 직전 증거 head `e7bcd5d135d61eee52d736f861f12245347984fb` [CI 52758033976](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52758033976) 필수 37/37 SUCCESS·선택 2 SKIPPED.

제품 head `501a40cc9b2d8c1c207779b1b4da3e3f3ff71063` [CI 52768805218](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52768805218) 필수 37/37 SUCCESS(Engine 소비 경계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.
