# P3.1 체크 2-F — 기존 설치 marker 관측 경계

2026-12-28 KST / SOURCE_ONLY. 입력 `4f8110aa208db6045b5bb9cf7d291614b16f983d`, PR #18 Draft. [체크 2-E](CHECK-2-E-ACTION-IDENTITY.md). P3.1 1/5, 실제 P2 reservation 및 durable authority HOLD.

## 1. 기존 소스와 비교 (구현 전)

- R01 A Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5`의 cockpit.py L228–244 및 lanes.sh L1310–1344 git show 직접 확인. 현재 marker producer `lanes/lanes.sh` blob `419b14aa4a039cf9966b7c3f5d6a894e39ea7cb5` L1360–1410: shell PID 파일명, JSON integer pid, proc stat start 문자열, integer started, to 문자열 또는 null, atomic rename. EXIT cleanup 및 stale 제거. 시스템 장애/권한/marker 기록 실패는 실행을 막지 않는 원래 정책. `runs_beside` L1415–1460는 파일명 PID/start로 보수적 충돌 검사, /proc UID/HOME/argv 탐색. 실제 설치 시작 전 `install.sh`의 BESIDE 검사; process-local marker 자체는 lease/lock 아님.
- 실제 현재 reader `dashboard/cockpit.py::install_running` L228–244, `collect_update` L3654 → `dashboard/static/js/base.js`, ops.js update banner. 기존 reader는 파일명과 본문 pid가 달라도 본문 PID를 믿으며 `int` 변환에 float/bool/숫자문자열을 허용; 유효한 marker 앞/뒤 손상 row의 Infinity started는 OverflowError가 reader를 중단. 기존 `tests/test_install_run_mark.py` exact blob `a80dbade5789f0f046ffea5c3820422691a4cc92` TheCockpit는 정상, PID reuse 및 일부 손상, 최초 started 선택만 검사. `tests/test_install_robust.py` blob `b6fbc4eb774b3df85d79ef7632068f5373c86b39` AnInstallBesideAnotherOrALoad는 filename PID/start 및 실제 계정/명령 관측 시험.
- R01 B `56c3b64d7d5c8728bbc2ee8361f7553fef3658d4`, R02 `6062680394b43e487a175c55c877350929fad2b6`, R03 `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`: [체크 1](CHECK-1-INPUT-REVIEW.md), [2-D](CHECK-2-D-REFERENCE-READINESS.md)에 기록한 actual 원문/시험 비교 재사용. R02 runners.py/recovery.py 및 test_recovery의 process/container identity·외부/absence 경계; R03 guard-large-model.sh cidfile 및 test_large_model_guard, gpu_admission.py ticket UUID/conditional owner. 기존 producer/reader의 동일 PID/start 일치를 국소 보완하는 REPAIR/REUSE; 별도 lock/Runner/Redis/DB/외부 코드 채택 없음.
- `lanes/run.sh` L120–150 service/name/port/GPU 선검사 및 foreground exec, nvidia-smi 실패 → 빈 문자열; systemd/engine-preflight 별도 경로, 관측/실제 mutation 원자성/권한 동기화 없음(체크 1). 현재 marker가 install/prepare를 안전하게 모두 봉쇄/owner 증명하지 못한다. 실제 service/CLI 경계 변경 또는 신규 lock/manager 불가.

## 2. D-P31-06 후보

실제 marker reader의 잘못된 positive install-running과 손상 started/pid에 의한 정상 marker 조회 실패를 기존 TheCockpit의 temporary config fixture에서 재현한다. producer의 파일명/JSON exact 일치, strict PID/start/time 및 UTF-8/object 오류 격리. **보수적 installer 차단**인 runs_beside는 오류/손상 때 덜 차단하도록 바꾸지 않는다. update UI 진단만 국소 보완하며 None을 READY/자원 반환/launch 허가로 해석하지 않는다.

## 3. D-P31-06 구현 및 검증

- 2-E exact head `4f8110aa208db6045b5bb9cf7d291614b16f983d` / [CI 52182556826](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52182556826) policy job 161363231379 SUCCESS 36/36, history/probe SKIPPED.
- 기존 reader 재현: TheCockpit 9 methods(기존 6, 신규 3) 중 신규 methods/하위 사례 6 FAIL + 2 ERROR. filename/body 불일치, string/float PID, bool/negative timestamp, 비문자열 버전은 잘못 positive; Infinity로 정상 marker 조회도 OverflowError. utf8/object 손상 및 mixed marker 회귀.
- `install_running`에 producer의 exact filename/body PID 및 strict positive int PID/started, proc start string 비교, to nullable string 검사. malformed UTF-8/JSON 및 deep nesting 격리, coercion 제거. 정상 두 marker의 최초 시작 우선 및 update API 기존 shape 유지. 실제 PID/namespace/boot identity/authority 증명 아님. 기존 shell producer/cleanup/보수적 install conflict gate 및 실제 시스템 실행은 변경하지 않음. 수정 blob `36a68c1de9575ffa3109ae9a6cfab85240724488`, fixture blob `e338ef1a88f9687145128a06939a7426490fd48b`.
- `TZ=UTC PYTHONDONTWRITEBYTECODE=1 python3 tests/test_install_run_mark.py TheCockpit` 9/9 rc0. `TZ=UTC PYTHONDONTWRITEBYTECODE=1 timeout 120s python3 tests/test_install_run_mark.py TheRunMark` 4/4 rc0. `TZ=UTC PYTHONDONTWRITEBYTECODE=1 timeout 120s python3 tests/test_install_robust.py AnInstallBesideAnotherOrALoad` 10/10 rc0. 기존 temp config/proc self/owned sleeper 및 shell fixture만 사용, 실제 installer/GPU/model/운영 변경 없음. 경량 CI 기존 Cockpit step에 TheCockpit 9 methods 추가.
- RJ05/RJ11 진단 경계 부분만 SOURCE_VERIFIED, actual RJ03/05/06/09/11/12 및 P2 48 BLOCKED, 전체 P9 NOT_RUN. 신규 런타임/권리/운영 수용 아님.

## 4. 실제 ownership 판정 / 다음

현재 PID/start marker는 같은 local /proc process의 진단 호환 경계(REUSE)이며 namespace/boot_id/container_id/cgroup/actual recipe+owner+generation을 제공하지 않는다. `runs_beside`는 기존 source guard이며 marker 관측 실패/전체 scan 오류를 보수적 unknown으로 구조화하는 contract는 없다. 본 변경으로 설치 경로가 실제 단일 writer라는 보장이나 negative marker를 admission/release credit으로 삼지 않는다. P2 최소 소비 계약 및 R03 restore/G7 HOLD, 신규 manager/queue/ledger 선작성 금지. **체크 2–5 미완료, 전체 1/5**, PR Draft. 다음 체크 2-G: 기존 preflight actual query/holder/port 결과의 실패·UNKNOWN 및 mutation caller 결합 상세; command rc/관측 누락을 안전 READY/settled 판정으로 바꾸지 않는 기존 경계 보완 가능성, P2 exact observation requirement 대조. 상세 결과/제출 exact CI 대기.

추가 변경 관련 회귀: TZ=UTC PYTHONDONTWRITEBYTECODE=1 python3 -m unittest dashboard.tests.test_cockpit_collectors.ABootLandsUnderTheCheckpointItBooted dashboard.tests.test_cockpit_one_engine_gate dashboard.tests.test_cockpit_jobs.ItsTwoJournalsAreBounded -q: 21/21 rc0. 문서/Task/경로 1542개, layout 8/8, policy 10/10, develop 기준 문법 검사 38개 rc0, staged diff-check PASS.
