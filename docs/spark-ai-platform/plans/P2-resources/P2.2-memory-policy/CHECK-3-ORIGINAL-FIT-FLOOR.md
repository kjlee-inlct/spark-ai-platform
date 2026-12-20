# 체크 3 — Alzeo 기존 Fit/Floor 재평가

2026-12-20 / SOURCE_ONLY / PR #15 Draft / 입력 head `862f0da34a610fea03838df1f47957f5be5ca454`, CI 50591574353 SUCCESS, develop `3037677434886a569dd64232cde22311cc80db23`. 체크 3 CHANGE_REQUIRED, 공식 2/5, D1~D5 HOLD. [구조 보류](SOURCE-FIRST-ARCHITECTURE-HOLD.md), [Pool 기존 경로](CHECK-3-ORIGINAL-POOL-HISTORY.md).

## 실제 소비 및 재사용 판단

| 기존 경로 (R-01) | 판정 및 수정 |
| --- | --- |
| dashboard/cockpit.py: mem_available_gib → collect_engine_fast → lifecycle.decide_mem_floor → engine_abort_all | KEEP/EXTEND. 입력 blob d519a05a706da2751b163809e4d495b85d5458fe. 누락/음수/비정상 단위 또는 중복 MemAvailable은 UNKNOWN; 기존 중단 조건과 cooldown 유지. 실제 0 GiB는 유효. |
| dashboard/lifecycle.py: decide_mem_floor / pool_tokens | REUSE/EXTEND. 입력 blob 163471317f92aac454ac8b2ee84fc8621f51dc6a. 비정상 수치·NaN·inf·bool을 중단 근거로 쓰지 않음. 기존 pool_tokens 재사용. |
| dashboard/cockpit.py: collect_opencode → fit_verdict → maybe_autofit → start_action(fit_opencode) | KEEP/EXTEND. bool/float/음수/잘못된 문자열 pool을 fit으로 전달하지 않음. 이전 Lane의 cached served 값과 현재 ready Lane의 provider를 대조하고, 단일 ready만 허용. 기존 activation별 중복 방지 및 raise 금지, 기존 수식 유지. |
| clients/oc-fit-limits.py: LANE_MODEL / 실제 fit 수식 | REUSE, 변경 없음. 입력 blob 164c4260b2e419849735713fdc5c03bc144ab5d2. 기존 지원 5개 model/provider 매핑과 lifecycle.LANE_PROVIDER 직접 사용. 다른 엔진을 SGLang fit으로 강제하지 않음. |

## 참조 코드와 ADAPT 결정

- R-02 Spark-Studio pin `6062680394b43e487a175c55c877350929fad2b6`, runners.py blob `23585a37785ffaaf291061fd02d0def14c40d9b0`, _mem_available_gb L167–176, Runner._preflight_memory L511–585 직접 대조: 측정 누락 및 최종 fit 판단을 분리하는 참고 근거. 사전 실행 memory reclaim 목적이므로 Alzeo runtime abort/auto fit에는 직접 ADAPT하지 않음.
- R-03 pin `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`, llama-swap/scripts/launch-vllm-auto.sh compute_gmem L173–230 blob `59fc57b56de991d621ef7a046221bd71f2273620`: 기존 고정 분석 참조(이번 원문 재조회 아님). launch-time vLLM GMU 산정과 runtime token fit/floor는 다른 목적, G7/R09/B02 권리 경계 유지. 직접 ADAPT 없음.
- 신규 관리 구조보다 기존 source와 수식·매핑을 확장. 참고 소스 복사 및 새로운 engine/manager 없음. [상세 후보](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md).

## 재현 / 검증

- Linux 부분 checkout: 실제 상기 입력 blob 및 cockpit import 의존 파일 exact 확보. 기존 config suite 6/6 PASS. 새 시험 먼저 실행: 14 methods, FAIL 9 / ERROR 3(기존 invalid pool coercion, lane mismatch/multiple, invalid floor 수치, parser 부재). 최초 partial checkout import 오류는 원본 모듈 확보 후 해소.
- `python -m unittest dashboard.tests.test_lifecycle dashboard.tests.test_cockpit_opencode_config -q`: 328/328 PASS (320 Lifecycle + 8 Cockpit). 기존 JSONC/limits/launcher 및 전체 Lifecycle 회귀 포함. mock과 DRY_RUN, 임시 HOME 사용. 원본 `python tests/test_oc_fit_limits.py`: OK (offline). unittest discovery는 해당 standalone script에서 0 tests로 실행되지 않았고, 실제 script 직접 실행으로 검증. py_compile PASS.
- 경량 CI 기존 Lifecycle 선별 + 실제 cockpit config suite 포함; 구현 head CI SUCCESS (아래 원격 근거). 전체 CPU/coverage/fuzz 및 GB10/P9 NOT_RUN, 운영 NOT_CERTIFIED. 실제 서비스/엔진 호출, 배포/삭제 없음.

## 미완료 / 다음

- 같은 served/lane 내 stale generation 및 collector/job 간 switch race, manual oc-fit-limits.py 입력 coercion, 기타 context/window/ceiling 관측 유효성은 별도 검토 대상. 이번 수정은 model/provider 불일치 차단으로 한정. 실제 Memory Floor 동작 및 보호 효과는 실기 미검증. SA04-F02/F09 REVIEW 유지.
- 신규 independent synthetic memory types/estimate 및 profile/mode 각각 실제 caller 필요성 검토 후 KEEP/축소/이관; 기존 source 전체를 우선하고 D1~D5 자동 구현 금지. 체크 3~5 미완료.

## 원격 검증 결과

2026-12-20 원격 검증: 구현 head `90ad6e7f06ce2b6a2382166b94d5e83d47d63558`, tree `b1f7e51ebe367278839be9eb671d11f50b07d8ff`, [CI 50593539794](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50593539794) SUCCESS, policy job 156112463827 모든 필수 step SUCCESS(추가 Cockpit config 포함), 선택 2 SKIPPED. 직전 head 대비 ahead 1/behind 0, 변경 15/15 원격 blob SHA exact, PR #15 head exact·Draft 유지. 이 기록 commit 자체 CI 별도 확인. 체크 3 CHANGE_REQUIRED/2/5, D1~D5 HOLD, 다음 합성 구조별 판단. P9/GB10 NOT_RUN.


## 후속 AutoFit 동일 Lane 활성화 경계

2026-12-20 / SOURCE_ONLY / 입력 PR #15 `c2273174214d22386519e86a8f599372502d2871`, CI 50613872078 SUCCESS; develop `3037677434886a569dd64232cde22311cc80db23`. 2/5, D1~D5 HOLD, 체크 3 CHANGE_REQUIRED.

| 참조 코드 (고정 원문 직접 조회) | 선정 |
| --- | --- |
| R-01 Alzeo `d4d82c196e378133670f1c8825537845974c0ce5` dashboard/cockpit.py blob `5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4` L2990–3060 maybe_autofit; 현 cockpit blob `fc4cfae1b6bdd7aabf9ba2cdc3e97009ff76c132` L2291 collect_engine_info, L2999 maybe_autofit, L3100 collect_opencode, L4268/4617 collect_lifecycle, L9096 start_action; 현 clients/oc-fit-limits.py blob `50ea12d7673e52998dca1f167d2ef5ac9ee8716b` L434 main, 기존 dashboard/tests/test_cockpit_opencode_config.py blob `493a8d38745c06981b915aae3f927870f0e7a52c` 및 tests/test_oc_fit_limits.py blob `afa92e7430089b11716ffcd0d6fe5f494f3c73b7` | REUSE 기존 LIFE.enter=systemd ActiveEnterTimestampMonotonic, LIFE_LOCK, JOB_LOCK, Job/argv, LANE_MODEL/LANE_PROVIDER, fit 수식 및 writer. EXTEND 기존 collector→job→CLI 경계만. ADAPT는 기존 collect_lifecycle의 systemctl show ActiveState/ActiveEnterTimestampMonotonic 읽기를 기존 CLI에 좁게 적용(기존 lifecycle provider/validator 직접 소비; 추가 서비스/의존성 없음). |
| R-02 `6062680394b43e487a175c55c877350929fad2b6` runners.py blob `23585a37785ffaaf291061fd02d0def14c40d9b0` L489–494 endpoint ownership RLock; tests/test_external_adoption.py blob `399e8b0448c76653e30a8dd8972ef4384947cb4a` L577–610 | DESIGN_REFERENCE: 기존 check/claim 직렬화 및 교차 실행 검증을 참조. 외부 endpoint 등록/DB/Runner를 이식하면 원본 Job 권한 중복. 외부 시험 실행 NOT_RUN. |
| R-03 `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd` llama-swap/scripts/guard-large-model.sh blob `531d51f4b07d970850c44b638f91d9332a16d0e0` L11–23, tests/test_large_model_guard.py blob `0f0d8ee9bb813353699d3679366e863e0445de59` L47–59 | 보존본 직접 검토. shared launch lock 및 pre-action 측정 실패/부작용 방지 참고. runtime config fit에는 별도 launch lock 불필요. DESIGN_REFERENCE, 외부 코드 복사 없음, 권리 G7/R09/B02 차단 유지. 외부 시험 NOT_RUN. |

- 기존 lifecycle은 Pool 이력 기록 시 engine_info 캐시가 이전 부팅일 수 있음을 이미 인지하여 live read한다. AutoFit은 동일 served/model/provider라도 이전 부팅 Pool을 현재 enter에 적용하고 DONE으로 기록했으며, 실행 CLI는 별도 실측으로 다른 모델/Pool에 쓰기 가능했다. 실제 동일 Lane 전환 및 계산 중 전환, CLI 측정 변경을 fake I/O로 재현.
- 기존 collector 데이터에 관측 시작/종료의 동일 ready activation만 부가 기록, collect_opencode에서 info·ceiling·activation 동일 snapshot 소비. maybe_autofit은 계산 전후, start_action은 기존 JOB_LOCK 확보 후 활성화 일치 확인. 일반 HTTP action params는 그대로 유지. 자동 job만 내부 argv --autofit-observation(unit,enter,served,pool,window,ceiling)을 전달. CLI는 기존 systemctl read-only 활성화 확인을 조회 전/쓰기 직전 수행하고 실제 관측값을 비교. 변경/미확인은 경계에 따라 skip(75)/기존 실패(1)로 처리하며 75면 다음 표본 재시도; 현재 job running/완료 및 기존 다른 실패의 activation당 처리 의미 유지. 자동 요청 이벤트는 실제로 쓰기 전 “proposed”로 표현.
- 기존 수동 Fit, installer/switch 호출, --restart-agent, --restart-agent-if-lowered, fit 수식/고지/OS 권한, 기본 22 Lane/29 Target 유지. 신규 manager 없음. 변경 3개 기존 제품/시험 파일, 비활성 자동 기능 및 수동 argv 호환 유지. 일반 non-force revert 가능; 실제 서비스/파일 변경/배포 없음.
- RED: 기존 cockpit 시험 11 methods, 신규 5 failure(2 tests + CLI 3 subcase); GREEN: 기존+신규 Cockpit 14/14, Lifecycle 320/320 PASS (`PYTHONDONTWRITEBYTECODE=1 python -m unittest dashboard.tests.test_lifecycle dashboard.tests.test_cockpit_opencode_config -q`, 합계 334/334). 기존 standalone `python tests/test_oc_fit_limits.py` OK, 기존 `PYTHONPATH=tests python -m unittest test_proxy_ceiling_follows_the_lane.TheFitToolAndTheCockpitAgree -q` 2/2 PASS, py_compile 3 files PASS. 가짜 systemctl/HTTP/Job/DRY_RUN/temp HOME만 사용; actual GB10/P9/전체 CPU/coverage/fuzz NOT_RUN, 운영 NOT_CERTIFIED.
- 한계: 마지막 활성화 확인 이후 외부 systemctl/수동 config 변경과 여러 파일 쓰기 사이의 원자성은 보증하지 않는다. 동일 활성화 안의 외부 config 변경 및 lifecycle sample 지연도 잔여. 기존 단일 Cockpit Job lock 범위 유지; 별도 Runtime lease를 도입하지 않음. SA04-F02/F09 REVIEW. 다음 TensorFold metric/ceiling 실제 caller 검토 및 P2.3/P3 계약 정합화 후 HOLD 해소 판단. 구현 exact CI SUCCESS (아래 근거).

2026-12-20 원격 검증: 구현 head `53e591e5c1ed3c63f99ff784629924057a702ffd`, tree `09d3c3584246b24fccc0ddd41bd7f663ec7d3bc1`, [CI 50627047465](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50627047465) SUCCESS, policy job 156217211130 전체 필수 검사 성공(기존 클라이언트 Context 자동 조정 회귀 포함), 선택 2 SKIPPED. 입력 대비 ahead 1/behind 0, 변경 12/12 원격 blob exact, PR #15 head exact/Draft. 기록 Commit 자체 CI 별도 확인. 2/5, D1~D5 HOLD, 다음 TensorFold metric/ceiling 및 계약 정합화. GB10/P9 NOT_RUN.
