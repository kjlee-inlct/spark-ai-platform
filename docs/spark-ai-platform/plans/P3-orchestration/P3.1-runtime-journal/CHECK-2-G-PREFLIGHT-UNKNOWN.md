# P3.1 체크 2-G — preflight 실패·UNKNOWN의 실제 caller 경계

2026-12-28 KST / SOURCE_ONLY, #18 Draft 1/5. 입력 GOV-05 develop `7392e2b26fab86177f0054b290cc093ee76ecbee`, 동기화 head `5317e4b9a932b394f73c26720f9799cdf0b30915`; [체크 2-F](CHECK-2-F-MARKER-IDENTITY.md) 및 [GOV-05 인계](../../GOV-05-p1-p2-fusion-review/CHECK-5-P3-HANDOFF.md).

## 실제 source/caller 검토

- Alzeo native `lanes/engine-preflight.sh`의 `gpu_holders`는 nvidia-smi 실패/timeout 시 1, engine remnant unknown·host accounting invalid·중복 PID/overflow는 start를 거부한다. `systemd/qwen38-sglang.service.template` L20의 ExecStartPre가 실제 unit caller. 기존 `tests/test_engine_preflight.py::WhatBlocksAStart`의 실패/unknown/중복 검증 및 beside 정책 유지. 정상 확인의 출력은 특정 이전 메모리 guard의 결과이며 전역 owner/settled 자원 증거가 아니다.
- Cockpit `dashboard/cockpit.py::collect_gpu` L903~925는 nvidia-smi 무응답을 `procs=None`, 정상 빈 응답을 `[]`로 구분. `preflight_said` L4031~4042는 현재 systemd invocation의 journal 관측만 표시한다. 양쪽은 P3 durable authority가 아니며 실패를 실제 owner/proposal 확증으로 사용하지 않는다.
- **실제 결함 D-P31-07**: 독립 manual `lanes/run.sh` L120~135는 systemctl/docker/port guard 뒤 GPU process query의 stderr/rc를 `|| true`로 지워 빈 목록을 만들고 바로 `docker run`까지 진행할 수 있다. 기존 unit preflight가 이 manual entry를 보호하지 않는다. `tests/test_run_engine_bind.py::TheEngineBind`의 fake docker/smi/isolated HOME을 사용한다.

## 국소 정정 및 검증

실패/timeout 시 수동 실행을 거부하고 `docker run`에 도달하지 않도록 GPU query에 10초 + kill 2초 상한과 nonzero rc fail-closed를 적용한다. 정상 빈 목록·외부 앱 present의 기존 정책, 설치/서비스/API/port·엔진 기본값은 그대로. 새 `test_gpu_query_failure_never_starts_a_container`는 fake smi rc9에서 거부 및 fake docker argv 부재를 검증하며 기존 `TheEngineBind` 전체를 경량 CI에 추가한다. 동적 실제 엔진/GB10 시험은 NOT_RUN; 이 소스 수정/회귀는 actual ownership/strict P2 RO/MP proposal을 구현하지 않는다.

기존 preflight의 malformed 외부 row skip, Cockpit stale/failed observation 등 더 넓은 strict read-only RO/owner 의미는 [P2.5](../../P2-resources/P2.5-observation-memory-fusion/implement_plan.md)에서 native producer/consumer와 함께 설계·검증한다. 여기서 기존 외부 앱 정책을 임의 변경하지 않는다. P1/P2 융합 CHANGE_REQUIRED·부분 BLOCKED, P2 D1~D5 및 G7, P9 NOT_RUN/운영 NOT_CERTIFIED 유지. 이번 변경의 local test는 NOT_RUN(원격 파일 편집), exact #18 CI 결과는 제출 뒤 확인.

## 제출 후 정확 검증

GOV-05 develop merge `7392e2b26fab86177f0054b290cc093ee76ecbee`의 [push CI 52235839164](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52235839164) SUCCESS. #18 동기화 head `5317e4b9a932b394f73c26720f9799cdf0b30915` CI 52236092446 SUCCESS. D-P31-07 코드·시험 head `025a4be12e54b6093ec0c7a08c970d4d3795fa1d`의 [CI 52236457042](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52236457042) SUCCESS, policy 필수 37/37, 수동 Lane 테스트 step 24 SUCCESS, 선택 history/probe 2 SKIPPED. 본 검증 기록 문서 head의 CI는 새 제출 후 별도 확인. 로컬 실행/실기 NOT_RUN.
