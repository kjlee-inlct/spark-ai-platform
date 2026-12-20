# P2.2 체크 4 — Alzeo 원본 GPU 관측 freshness 및 UNKNOWN 패치 (SR-04-A/B)

2026-12-21 KST / SOURCE_ONLY / PR #15 Draft / 입력 `9d4a6f5232b6a1b1f45219641da0e8ea28da00a1`, [CI 50642122579](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50642122579) SUCCESS(policy 156264438484 필수 전체 성공, 선택 2 SKIPPED). develop 3037677434886a569dd64232cde22311cc80db23, R-01 baseline d4d82c196e378133670f1c8825537845974c0ce5. [P1](../../../audits/P1-PATCH-REASSESSMENT.md), [P2.1 SR-04-A/B 재현](../../../audits/P2.1-PATCH-REASSESSMENT.md), [구조 보류](SOURCE-FIRST-ARCHITECTURE-HOLD.md), [체크 3 최종 처분](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md), [규약](../../../workflow/REFERENCE-REUSE-STANDARD.md). 공식 3/5 유지. P2.2 체크 4 실제 관측 결함 두 항목만 진행.

## 1. P2.2 원본 대비 재점검
현재 head/develop recursive tree 비잘림. 비문서 변경 21경로(5 기존 제품, 2 신규 합성 모듈, 나머지 시험/CI/검사기). 신규 memory_types.py 261줄(5f417b497580dd6dd1db92a1efa123048f3529f4), memory_estimate.py 278줄(3059c9ad2c9148fca0e801b4886b760367b628ac), 합계 539줄 trimEnd 기준. 기존 처분 문서와 현재 원문 직접 확인. 다음 실제 원본 책임 및 합성 범위를 유지한다.

| 실제 제품 기능/경로 | 처분 |
|---|---|
| 기종/기동 설정 boxmem/installer/native Lane, 22 Lane/29 Target | KEEP; P1.3/resolve_legacy_memory_input은 고정 선언 검증(일부 실제 recipe 재사용)이지 추가 엔진 설정 권한 아님. 전 target 재투영 금지. |
| engine-preflight.sh 902452774f875f8e3938533b81c86319c987c3f4 | 기존 ExecStartPre/driver, remnant/orphan/UNKNOWN 회계 수정 유지. 신규 collector/전면 preflight 교체 금지. |
| keepalive-proxy.py 6d61a5e7bda0fb28762da14b868d5c6d85edc44d::vllm_pool_facts L3215/tensorfold_pool_facts L3238/pool_tokens L3299/prompt_limit L1224/floor_refusal L5860 | 기존 engine native token capacity, client window/oversize 및 floor episode 보호 유지. 기존 pool/generation/TensorFold 패치 유지. Byte upper bound와 혼동 금지. |
| lifecycle.py 3abc27b7c1663e84f190e40d1b1282318a728a24::pool_tokens L851/record_pool L872/decide_mem_floor L1297 및 oc-fit-limits.py d1e52e4dcf898527db65e6827dcdce6759f4664d::v2_fit L176/fit L371 | 기존 history/autofit/floor 및 활성화 세대 경계 보강 유지. 별도 history DB/pressure manager 금지. |
| cockpit.py ea4836f593399ac974f52cea0301f9726b94801d::gpu_now/proc_mib/follow_start | 실제 제품 소비 경로에 남은 SR-04-A/B 두 결함을 최소 EXTEND. 아래 검증. |
| memory_types/estimate의 MemoryPolicy, MemoryProfileKey, summarize_demand 등 | KEEP_TEST_ONLY/DEFER, D1~D5 보호 pin 유지. 실제 기존 제품 caller의 대체/강제 연결 없음. 미확인 physical bound/authority/ledger는 UNKNOWN/BLOCKED, 기존 수동 운용 유지. |

P1/P2.1과 달리 P2.2에서 실제 원본 제품 패치가 이미 수행됨. 기존 패치 재작성 없음. P2.2 재점검 완료는 체크 4 전체 완료와 별개이며 single pool/pressure/ownership/pending liability 및 새 자동 admission의 남는 차이는 다음에 검토한다.

## 2. 참조 코드 선행 및 패치 결정
- R-01 baseline cockpit.py 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 L4142~4164와 현재 원문 L4195~4218 동일 결함. 기존 mono(), STATE_LOCK, sampler(), gpu 수동 clock 갱신, follow_start(), lifecycle.boot_watch/boot_still의 None 보호 직접 REUSE. preflight gpu_holders의 remnant UNKNOWN 처리 유지; 새 실행/polling/registry 없음.
- 내부 기존 P2.1 freshness.py::evaluate_freshness L69~94 blob 9d1694b575d123bcbb02eda5deeacc11c1946031(시작 시점 age/future 불허) 및 gpu_parsers.py::parse_gpu_processes L111~130 blob 44cd92db92e3b2deaee34cca4f6e6d4ffeb4a510(known vs partial) 직접 대조. 의미 REUSE/EXTEND, UUID CSV 및 합성 포트 신규 채택 없음. 단일 프로세스 mono clock, 기존 state wrapper identity 결합으로 실제 UI data의 source/age를 유지.
- R-02 Spark-Studio @6062680394b43e487a175c55c877350929fad2b6 runners.py::_mem_available_gb L167~176 blob 23585a37785ffaaf291061fd02d0def14c40d9b0: 읽기 실패 None, 참고; [P2.1 재점검](../../../audits/P2.1-PATCH-REASSESSMENT.md)에서 실제 preflight/reclaim 원문 대조. psutil/new wait/stop/drop cache 이식 불필요.
- R-03 @eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd llama-swap/scripts/lib-wait-mem-stable.sh::wait_for_stable_memory/wait_for_gmem_release L15~EOF blob b3e44071bfb213f6de0a57686b25654d89101c35 직접 확인. 재측정 개념 참고, timeout proceed·missing→0·별도 polling 및 권리 G7/R09/B02 차단으로 직접 ADAPT 없음. 기존 R-02/R-03 시험 및 권리 추적은 P2.1/체크 3 문서 유지. 외부 복사 및 실제 외부 시험 NOT_RUN.

## 3. 구현
- SR-04-A: GPU_SAMPLE은 STATE의 GPU wrapper 자체와 monotonic 수집 시작 시간의 private pair, 기존 STATE_LOCK 원자 갱신. sampler/clock job의 기존 collect_gpu 한 번 호출을 그대로 사용. gpu_now는 동일 wrapper와 0<=age<=max_age만 수용, 불일치/미관측/future/stale {}. 느린 읽기도 시작 기준 만료. 공개 STATE에는 기존 data/ts만 유지(시각표시는 wall time), 실제 cache/polling 복제 없음.
- SR-04-B: proc_mib가 완전한 ASCII 정수 MiB 및 signed 64-bit byte 범위만 수용, 그 외 None. gpu_process_bytes가 complete empty=0, 정상 0=0, partial/malformed/N/A/합산 overflow=None 구분. 기존 follow_start 및 lifecycle.boot_still의 None 거절을 사용하며 foreign_procs는 known >=1 GiB만 표시(기존 진단 threshold, 권한 판정 아님). GPU clock/driver/전력이나 memory admission 의미 변경 없음.
- 제품 변경 dashboard/cockpit.py 한 파일, 기존 boot-watch 및 GPU-clock 시험 두 파일, platform-ci 경량 selector 하나 추가(UTC 명시). 새 제품 모듈/서비스/config/registry/ledger 없음. 현재 기존 메모리 합성 2 파일, 기존 preflight/Proxy/Lifecycle/AutoFit 파일 및 보호 정책 pin 변경 없음. 공개 API form 동일, SOURCE_ONLY.

## 4. 실제 시험 결과
고정 원본 제품/시험 및 fixture 직접 확보, 지역 시간 기본 KST의 기존 boot-watch 날짜 기대 1 FAIL(원본 코드 그대로); 기존 Linux CI UTC 재현 환경 지정 후 원본 29/29 PASS. 초기에 매우 큰 fixture를 chunk 조회로 확보(시험 전 exact check). RED: 기존 cockpit에서 신규 5 methods, 실패 8(미만료/역행·future, UNKNOWN/partial/malformed/과대 수 등). GREEN: 최종 boot-watch 35/35(기존 29+6), GPU clock 기존 TheClockIsReadWithThePowerAndTheTemperature 5/5(수동 갱신 binding 확인 추가), 원본 collector 4/4 → 44/44 PASS. 선택한 CI 실제 명령(root): TZ=UTC PYTHONDONTWRITEBYTECODE=1 python3 -m unittest dashboard.tests.test_cockpit_boot_watch dashboard.tests.test_cockpit_gpu_clock.TheClockIsReadWithThePowerAndTheTemperature -v (로컬 -q 40/40 PASS), py_compile 3 파일 PASS. 테스트 임시 HOME/fake GPU/sudo/clock, 실기 명령 미실행. 범위 전체 CPU/P9/GB10/운영 NOT_RUN/NOT_CERTIFIED. 실제 관측 결함은 SOURCE_VERIFIED(관련 회귀) 후보, exact CI 대기.

## 5. 진행 및 다음
- [x] P2.2 기존 원본 및 합성 구조 재점검(기존 KEEP/DEFER 재확인)
- [x] SR-04-A monotonic GPU cache age 및 public wrapper 보존
- [x] SR-04-B GPU amount UNKNOWN 보존 및 boot-watch regression
- [x] SR-04-A/B 구현 head `bc8b0537455cf6a7690bb6187977ab8f226e5610` [경량 CI 50645967568](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50645967568) SUCCESS, policy job 156276516188 필수 전체 성공; 선택 2 SKIPPED. 원격 변경 13/13 blob 및 PR head/base 일치.
- [ ] 체크 4 나머지 실제 차이(single pool/pressure/ownership/pending liability, 신규 자동 proposal 필요 여부) 평가
- [ ] 체크 4 조건 충족 시 수용, 체크 5 최종 회귀/이관. D1~D5 DEFER/HOLD, P2.2 3/5 Draft 유지.

복귀는 해당 patch의 non-force revert와 관련 검증; 실운영 변경 승인 없음.
