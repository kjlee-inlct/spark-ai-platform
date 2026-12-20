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
