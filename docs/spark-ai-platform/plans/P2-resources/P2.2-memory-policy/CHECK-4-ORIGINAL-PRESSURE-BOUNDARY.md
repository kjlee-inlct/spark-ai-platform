# P2.2 체크 4 — 기존 pressure 및 GPU pool 관측 경계 (SR-04-D/E)

2026-12-21 KST / SOURCE_ONLY / PR #15 Draft / 입력 `1f78a20cc29f60aa85d63d4a8de9f8090894126e`, tree `1b05913aa408b3a94b29897f81d58f49c3884ca0`, [CI 50647153120](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50647153120) SUCCESS(policy 156280253172, 필수 전체 성공, 선택 2 SKIPPED). develop 3037677434886a569dd64232cde22311cc80db23, baseline d4d82c196e378133670f1c8825537845974c0ce5. [SR-04-A/B/C](CHECK-4-ORIGINAL-GPU-OBSERVATION.md), [체크 3 한정 처분](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md), [계획](implement_plan.md). 기존 3/5/D1~D5 DEFER/HOLD 유지, 새 독립 관리자/합성 API 도입 없음.

## 1. 실제 caller 및 원문 비교

| 기존 실제 경로 / 고정 입력 blob | 판단 |
|---|---|
| R-01 baseline servers/keepalive-proxy.py bc2de50ed1c94f623475da4e550037740924ba8d::mem_available_gib/floor_refusal → 현재 6d61a5e7bda0fb28762da14b868d5c6d85edc44d 및 기존 tests/test_proxy_floor_stop.py bcd037d504d13640d526614705c322f8142a3ea7 | EXTEND 기존 read/episode 경계. 기존 단독 proxy 설치, generation refusal/stop/timeout/운영 기본값 유지. 숫자 첫 필드만 읽어 잘못된 단위나 duplicate을 회복량으로 인정하는 결함. |
| 현재 dashboard/lifecycle.py 3abc27b7c1663e84f190e40d1b1282318a728a24::parse_mem_available_gib/decide_mem_floor 및 test_lifecycle.py 4fa99a115f1f9f6dfe8513058bf9bb8adc323a42; cockpit mem_available_gib → floor 및 follow_start | ADAPT 기존 lifecycle 단일 정수 kB 검증을 standalone proxy에 적용하고 양쪽에 동일 bound/total 검증. 신규 공용 runtime 설치 모듈 및 import 의존성 배제. |
| P2.1 core/resources/parsers.py b0180eb3b892373aa3aeb8535dfbf66c9cea293e::parse_meminfo; gpu_parsers.py 44cd92db92e3b2deaee34cca4f6e6d4ffeb4a510::parse_gpu_processes | ADAPT(검증 로직): signed 64-bit bytes 상한, ASCII 십진수, duplicate/total 불일치 및 duplicate PID 무효. 기존 합성 포트·새 collector는 사용하지 않음. |
| 현재 dashboard/cockpit.py 5589a54b6512e277510f6ca0b416aebcd5aff9c3::gpu_process_bytes → follow_start → lifecycle.boot_still, dashboard/tests/test_cockpit_boot_watch.py 7f33119f776345e7acd3201d0f424843d55edc15 | EXTEND 같은 단일 GPU pool PID 중복/비정상 identity를 UNKNOWN으로 보존. 기존 GPU panel raw rows, 진단 threshold 및 외부 프로그램 정책 변경 없음. |

R-02 Spark-Studio @6062680394b43e487a175c55c877350929fad2b6 runners.py::_mem_available_gb L167~176 blob 23585a37785ffaaf291061fd02d0def14c40d9b0 및 tests/test_recovery.py L1~100 d252768cb97da538e76ca41259e8b007426cdd82 원문 재조회: 미확인 읽기 None 및 별도 재측정/보호 mock 개념 DESIGN_REFERENCE. psutil 의존성, 전역 cleanup/자동 teardown 미채택. R-03 @eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd 공개 원문 조회 404, 고정 보존본에서 llama-swap/scripts/lib-wait-mem-stable.sh::wait_for_stable_memory/wait_for_gmem_release b3e44071bfb213f6de0a57686b25654d89101c35 및 tests/test_gpu_admission.py L1~100 427a02ba4e6ad09a42d7c919e3f756ca3a00ec52 실제 원문 재확인. bounded reread/queue timeout 참조만, 빈/비정상 측정의 수치화·timeout proceed·Redis lease 도입 미채택. 외부 코드/시험 복사 없음, G7/R09/B02 및 실제 권리/운영 수용 차단 유지.

## 2. 재현 및 최소 패치

- SR-04-D: 기존 proxy가 `MemAvailable: 4194304 MB`를 4 GiB로 읽어 진행 중 floor episode를 종료했다. 잘못된 단위/부호/중복/초과 및 불가능한 총량은 UNKNOWN이어야 한다. lifecycle과 proxy의 기존 reader에서 정수 kB single record, signed byte 범위, 제공된 MemTotal의 유효성/양수 및 available≤total을 검사한다. 기존 MemAvailable 단독 legacy diagnostic 허용(신규 admission 증거 아님), valid 0 값과 None 구분. Proxy ASCII 읽기 실패는 None. **기존 unread 정책은 그대로**: active episode 동안 UNKNOWN은 해당 요청을 차단하지 않지만 회복으로 episode를 끝내지 않는다. 이후 낮은 정상 측정은 기존 529/503 refusal, 실제 정상 회복 및 bounded expiry는 기존 종료. 새 pressure threshold, stop/abort, cooldown, UI/API 변경 없음.
- SR-04-E: GPU boot-watch 합계가 한 PID의 12+8 MiB 중복 입력을 20 MiB로 취급했다. 기존 single pool 가정에서 unique positive int PID만 합산(중복·0·음수/amount unknown→None). 원본 테스트의 비실제 음수 sentinel을 존재할 수 없는 양수 PID로 교체하여 기존 의미와 기대값을 유지하고, duplicate 및 부정 PID 사례 추가. 기존 collect_gpu, 공개 raw telemetry 및 side/external 진단/권한은 불변; 정확한 generation/UUID/ownership이나 stable release를 이 합계로 증명하지 않는다.

## 3. 관련 실제 검증

환경 Python 3.12.16, Linux, 격리 임시 HOME, PYTHONPATH=tests, PYTHONDONTWRITEBYTECODE=1, TZ=UTC, fake loopback HTTP 및 boot-watch fake cgroup/clock/SMI. 실제 엔진/GPU/외부 서비스 작업 없음.
- RED SR-04-D: 신규 2 methods 및 기존 MemFloor 확장, 13 subcase/검사 FAIL(rc1). SR-04-E: 첫 selector가 잘못된 class로 ERROR(제품 결과 아님), 올바른 `-k test_duplicate_gpu_processes` 재실행에서 duplicate 1 FAIL(rc1).
- GREEN: `python3 -m unittest test_proxy_floor_stop.FloorStop.test_meminfo_requires_a_single_bounded_kb_reading test_proxy_floor_stop.FloorStop.test_invalid_memory_cannot_end_the_existing_floor_episode test_proxy_floor_stop.FloorStop.test_memory_alone_refuses_nothing test_proxy_floor_stop.FloorStop.test_after_a_floor_stop_memory_under_the_floor_refuses_until_it_is_back test_proxy_floor_stop.FloorStop.test_a_floor_the_box_never_gets_back_over_ends_with_its_episode test_proxy_floor_stop.FloorStop.test_a_stop_meanwhile_keeps_its_episode -q` 6/6 PASS(rc0, 14.359s). 기존 unknown/equality/expiry/새 episode 경합 및 정상 응답 보존.
- `python3 -m unittest dashboard.tests.test_lifecycle dashboard.tests.test_cockpit_boot_watch dashboard.tests.test_cockpit_gpu_clock.TheClockIsReadWithThePowerAndTheTemperature -q` 361/361 PASS(rc0, 3.314s). 기존 GPU 단일 pool 및 부팅 감시 회귀 포함. 수정 6 Python 파일 py_compile PASS, `python3 tests/test_platform_ci.py` 9/9 PASS, git diff --check PASS. 경량 CI에 6개 Proxy selector 추가, 기존 lifecycle/boot-watch selector 유지. 신규 exact CI PENDING. 전체 CPU/P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 4. 체크 4 잔여 책임 및 수용 경계

| 요구 / 기존 실제 경계 | 처분 |
|---|---|
| 단일 pool / pressure | 기존 preflight host 계상·remnant, native engine KV pool·floor, Cockpit의 단일 GPU 관측을 SR-04-A~E로 최소 보강. 별도 GPU free를 MemAvailable에 더하지 않음; active episode를 검증된 신규 자동 admission으로 간주하지 않음. |
| external/ownership | 현재 core/resources/collection.py::select_current_sources/classify_snapshot_ownership 6c45bd1db65a0104d78816aa864387537d0eed54 및 ownership.py::classify_ownership 772b8f2fa699d20f8ff64f3930959c982593c224 기존 typed source/identity를 재사용 후보로 유지. proc/cgroup/marker/legacy remnant는 관측·보호 guard일 뿐 권한 증명 아님. 실제 exact authority P3.1. |
| pending liability/release | 기존 body/token/in-flight 제한 및 cockpit Job/전환은 durable reservation이 아니다. 새로운 automated proposal에 빈 ledger·release credit·unknown bounds 가정 금지. P2.3 storage/release evidence, P3.1/2 durable authority 및 P3.3 actual admission/deadline identity. 기존 수동 사용과 원본 engine sizing 기본값 유지. |
| Fixed/Adaptive/Profiled 및 신규 account/evaluate | D1~D5 DEFER/HOLD 및 4개 보호 pin 불변. 실제 소비자/physical bound/권한이 확인되기 전 제품 호출 금지. MP-01~10 원 명세·P9 이관 요구 보존; actual upper bound/pressure/owner/expiry 미확인 시 새 high-risk 자동 기능 BLOCKED. |

[기존 계약](MEMORY-POLICY-CONTRACT.md), [계승 및 후속 계약](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md), [P2.3](../P2.3-ple-storage/implement_plan.md) 및 [P3.3](../../P3-orchestration/P3.3-admission-queue/implement_plan.md) 범위 유지. **체크 4 최종 수용 후보**: 이번 실제 최소 patch exact CI 및 관련 코드 검토 확인 후 원본 패치 범위 수용 여부 결정. 합성 또는 수동 guard로 신규 자동 admission/ledger/실물 bound를 완료했다고 표시하지 않는다. 공식 3/5, P2.3 미착수. 복귀는 해당 patch non-force revert 및 동일 회귀.

문서 검증: 신규 상세 파일 stage 전 tracked link 검사 6개 FAIL(신규 파일 미등록), stage 후 platform_ci 1463 추적 경로 PASS, test_layout 8/8 PASS, syntax 검사 PASS. 대표 계획/task.md 기존 16 KiB 초과 REVIEW 유지(추가 상세 분리, 32 KiB 초과 신규 없음).

## 5. 체크 4 최종 한정 수용 (SOURCE_ONLY)

구현 head `88a0c2ed25a0e1708cd6bcaef7a3a618890b320c`, tree `6829ac9ad23dc1536fb84d99688b8f54de7a20ee`, [CI 50680729275](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50680729275) SUCCESS, policy job 156385474754 30/30 steps SUCCESS, 선택 2 SKIPPED. 새 Proxy selector 및 기존 GPU/preflight/Pool/Window/문법 성공. 로컬 Git push 인증 부재로 GitHub API의 non-force ref 갱신 사용; 생성 18/18 blob·tree exact, 이후 독립 git fetch로 전체 tree와 diff 일치 및 PR #15 head/base 확인. develop 대비 0 behind/48 ahead, baseline 보존. PR review 0/thread 0, 자체 diff 검토는 독립 승인 아님. 제품 변경 3 파일 기존 함수 한정, 새 모듈/설치 의존성/실행 경로 없음. 기존 freeze 보호 및 정책 검사 통과; 운영 미실행.

**판정: 체크 4 원본 누적 패치 범위 DONE, 공식 4/5 제출.** 기존 3/5 구현/검증 상태는 역사. 원본 관측/pressure/계상 결함 처리 및 실제 caller/권한 대조 완료. 새 독립 reservation writer/admission proposal은 실측 upper bound/full authority와 소비자가 없어 DEFER/BLOCKED_NEW_AUTOMATION; 실제 P2.3/P3 소비 조건 확인 전 구현/사용 금지, D1~D5 HOLD 유지. 실제 proof를 확인하지 않은 신규 자동 경로를 기존 수동 방식과 섞거나 안전 게이트를 통과시킨다는 판정 아님. 기존 원 요구와 안전 조건·SA04/05 위험·R03 권리 상태 보존. 소스 수용은 patch scope에 한정, 실기/전체 검증 수용 아님.

다음 체크 5: 원 MP-01~10 그룹/합격 조건을 [원 그룹](../../P9-validation/TRANSFER-GROUPS-P1-P4.md)과 대조하여 P9.1/2 semantic variant 원장 작성(실제 physical proof P9.3/4 별도), 합성 TEST_DEFERRED와 제품에 아직 없는 자동 기능 BLOCKED를 명명해 분리. 구현/시험/fixture blob·representative receipt 고정, actual selector/argv 미확정은 NOT_RUN. SA04/05 최종 범위 검토 및 P2.3 실제 caller 기반 착수 재평가, 동일 PR 최종 수용/정합성/CI/통합 확인 후에만 착수. 체크 5 미완료; PR Draft 유지. 이 문서 갱신 head 자체 CI 별도 확인.
