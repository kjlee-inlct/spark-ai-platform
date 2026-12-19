# P2.1 — GB10 자원 관측 및 소유권 증거

상태 IN_PROGRESS 3/5 / 체크 3 freshness/collection 및 exact ownership 완료, 실제 관측 NOT_RUN. Parent P2; P1 전체 소스 수용(SOURCE_VERIFIED 및 이관 기록)·실제 통합/CI 및 P2 READY 선행; P9 전체 시험 선행 요구 아님. SOURCE_ONLY. 입력 b7ea0964c63e50958a333ae63f004d13a773866d, PR #9 Draft, platform-ci 49662582930 SUCCESS. 예약 branch feat/p2.1-resource-observation, PR 제목 [P2.1] feat: 자원 상태 관측, base develop, 선행 P1.4 PR/SHA/CI 실제 착수 시 확인. 최초 계획 당시 branch/PR 미생성; 실제 branch는 선행 통합 확인 후 생성. [착수 입력](START-READINESS.md).

2026-12-16 [구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용: 필수 최소 검사 후보 — RO-01 정상 bytes/unknown, RO-02 partial/N/A, RO-03 stale/reboot, RO-04 wrong owner/PID reuse, RO-07 partial/timeout, RO-08 side-effect 대표 case 및 변경 관련 필수 안전 검사. 전체 원 명세/명령/합격 조건은 P9.1/2로 이관하며 기존 필수 CI 및 실제 변경 관련 안전 시험 유지. 아래 전체 variant PASS는 P9 판정 기준. 실제 child SOURCE_VERIFIED + 명시 TEST_DEFERRED register, 원 FAIL/권리/승인 보존. P9 상세 계획 -5.9; 실제 실행 NOT_RUN.

## 1. 목적·비목표·근거
[상위 P2](../implement_plan.md), [P1 계획](../../P1-core/P1-PLAN-ACCEPTANCE.md), [P1.2](../../P1-core/P1.2-engine-contract/implement_plan.md), [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [ENGINE](../../../contracts/ENGINE.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [공통 경계](../../P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md), [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [C-04](../../../research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md), [C-10](../../../research/comparisons/SECURITY-COMPARISON.md), [F02/F11](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). [보존](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [갱신 경계](../../P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md), R-01/02/03 비교는 기존 고정 근거의 범위 내 재사용.
목표: 읽기 전용 typed observation/field provenance/freshness, memory/driver/ATS/GPU workload/cgroup/filesystem/PLE 관측 입력과 정확한 identity join, UNKNOWN/STALE/partial 구분, synthetic Fake GB10 provider. 비목표: 실제 장비 접근/실행, resource admission/예약·해제(P2.2/2.3), actual PLE 검증(P2.3), Runtime mutation/lease/journal(P3), 모델 다운로드/삭제/설정 변경, 기존 dashboard/preflight 교체, 실기·운영 승인. 기존 호환성 보호 유지.

## 2. 기존 소스 직접 검토
| 경로 | blob / 줄 및 기존 의미 |
|---|---|
| lanes/boxmem.py | 510af274be3da0048c212d9b0c6d81d41d958f26 L74–112: MemTotal kB→bytes, forced memory class 및 static fits_64, 현재 headroom 아님 |
| lanes/engine-preflight.sh | e0087ccea2029c0754867fb1420b5a9ae82f1f67 L35–220: timeout, Docker 부분 응답, cgroup substring, PID 및 N/A 행 skip, orphan 추정, rc=0에도 외부 GPU 작업 가능 |
| lanes/flash-ats-check.sh | d9f5e43919383884d2c241ee1a70908f204ae828 L19–32: ATS/HMM/None, 미보고/조회 실패에도 legacy rc=0 |
| dashboard/cockpit.py | 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 L648–670/790–895/4096–4162/8413–8418: meminfo, statvfs, GPU field fallback, procs None vs [], util 보정, cgroup, wall-time cache 및 foreign_procs skip/threshold, disk -1 |
| systemd/qwen38-flash-launch.sh.template | 38440b0eabdeab14eb31db0ea190176063650d1f L49–64: 기본 96 GiB floor, 180s 이후 부족해도 시작 |
위 5개 blob은 기존 SA/지도와 일치. 관측만 읽고 기존 코드/실행 동작 변경 없음. 실제 GB10에서 확인된 값이 아니라 source behavior. 기존 64/128 class, preflight rc0, legacy UI 표시값, HMM/ATS 미보고, orphan heuristic을 신규 admission 성공의 근거로 사용 금지. 특히 procs 조회 성공 빈 목록과 실패/partial/N/A 구별, 전력/활동률로 workload 부재 확정 금지, cgroup/SMI memory를 unified pool에 별도 추가하지 않음. SA04-F01/F02/F03/F06/F09/F11/F15, SA05-F03/F04 및 P08-C02 연결.

## 3~4. 예정 계약·자료형·관측 포트·Freshness 정책
[관측 계약 상세](OBSERVATION-CONTRACT.md)로 분할했다. 분할 전 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/385955490dcdd25fcaa29551cd8b358fa071efe0/docs/spark-ai-platform/plans/P2-resources/P2.1-resource-observation/implement_plan.md), blob 910044294fb96fb8eb3dcc946309bbb4fda6bb74, L19~34. 동일 디렉터리, 원문 재결합 EXACT. 실제 구현/시험 NOT_RUN.

## 5. 예정 파일 및 구현 순서
| 구분 | 파일 및 책임 |
|---|---|
| 신규 | core / resources / __init__.py, observation.py — immutable typed fields/snapshot |
| 신규 | core / resources / observation_ports.py, parsers.py — injected ports 및 strict bounded raw parser |
| 신규 | core / resources / freshness.py, ownership.py — monotonic/domain 및 exact identity join |
| 신규 | tests / fixtures / p2 / observations/ — synthetic meminfo/SMI/cgroup/disk/identity/ATS/PLE 및 malformed/partial |
| 신규 | tests / unit / test_resource_observation.py, test_resource_freshness.py, test_resource_ownership.py |
| 신규 | tests / contract / test_resource_observation_contract.py — P1 port/synthetic scope & no side effect |
| 기존 확인 | lanes / boxmem.py, lanes / engine-preflight.sh, lanes / flash-ats-check.sh; dashboard / cockpit.py; systemd / qwen38-flash-launch.sh.template; tests / test_boxmem.py, tests / test_layout.py |
| 문서 | SA-04/05 기존 근거/인덱스, 계획/상태/Task/log/라우팅/인계 |
- [x] P1 실제 수용/통합 및 P2 READY, 최신 source/권리/F02/F11/SA-04/05 및 P1 타입·error/identity 계약 대조.
- [x] typed fields/source units, bounded parser·scope 및 scripted fake input 구현.
- [x] freshness/collection consistency/partial semantics, exact process/container/service/cgroup identity join 및 external protection 구현.
- [ ] P1.2 estimates와 다른 observation port, P2.2/2.3 consumer contract; 합성-only side effect spies 및 RO 핵심 필수 검사, 기존 관련 회귀; 전체 RO variant P9.1/2 이관.
- [ ] 실제 명령/환경/결과/제한 기록, SA 마감 및 영구 문서 동일 PR에 반영. exact head CI/diff/검토 조건 충족 시 non-force merge, develop CI 확인 후 P2.2.

## 6. 시험 명세 (예정, NOT_RUN)
P2 내부 trace ID 후보 RO-01~08, 기존 위험/시험 ID 변경 없음. P2.4에서 Phase 전체 그룹/variant 확정.
| ID | 정상/부정 및 기대 결과 |
|---|---|
| RO-01 | meminfo 정상/0/missing/duplicate/malformed/overflow/wrong unit, swap reset → 정확 bytes 및 UNKNOWN/INVALID; class/forced hint ≠ availability |
| RO-02 | SMI complete empty/nonempty/N/A/partial/timeout/denied/unsupported, invalid pid/duplicate → complete vs UNKNOWN, raw util≠heuristic, no false idle |
| RO-03 | monotonic boundary age=limit/limit+1, future/inverted/reboot/domain mismatch/wall-clock jump/stale cached field → FRESH/STALE/INVALID/UNKNOWN |
| RO-04 | exact owner mapping, same name/port/cgroup substring, PID reuse, different boot/start/namespace/generation, proc missing/permission, competing external → matched only exact, external/unknown protected |
| RO-05 | cgroup v2 numeric/max/missing/unsupported v1, overlap/partial; memory cap≠GPU reserve, no double count |
| RO-06 | statvfs same fs roots, inode missing/zero, unavailable, PLE logical/allocated/resident split, ATS/HMM/None/unknown, driver unsupported, GB10 class override → typed semantics only |
| RO-07 | collection skew/timeout/cancel/truncation, mixed generations/source failure, partial empty vs full empty, source spoofing → incomplete/blocked, no freshness reset |
| RO-08 | P1.2 typed estimate/observation/identity scope, fake reader/clock/cancel, no live device/subprocess/network/secret/write/cleanup, legacy files unchanged |
예정 명령: repo root isolated CPU checkout, Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, synthetic fixtures 및 tempdir만. `python3 -m unittest discover -s tests/unit -p 'test_resource*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_resource*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -v`, `python3 tests/test_boxmem.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>` (SHA 치환; 각 120s). 기존 preflight 회귀는 실제 파일/환경을 확인해 fake reader 및 격리된 안전 명령만 선별, 실제 장비 접근 금지. 기대 rc=0/RO-01~08 모든 필수 variant PASS/spy 0; 실제 count/commands/exit/identity/환경/skip/fail 기록. 현재 제품·fixture/GB10 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.

## 7. 위험·권리·수용/복구·재개
SA04-F01/F06→RO-01/06, F02/F09→RO-02/03/04/07, F03→RO-06, F11/F15→RO-06/07, SA05-F03/F04→RO-04/08; SA04-F04/F05/F07/F08/F10/F12/F13/F14 및 실제 storage/manifest/삭제 P2.3/P3/P5/P8 책임 유지. [위험 등록부](../../../audits/RISK-REGISTER.md), [권리 게이트](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md). F02 R03/R09/I02/D02/B02/B03 및 F11 R04/R08/I02, 해당 G1~G8·G7/R03 restore UNKNOWN 유지. 기존 권리·위험 상태 변경 없음, 외부 포팅/실기 미승인. 독립 synthetic parser/reader 우선. [Git](../../../workflow/GIT-WORKFLOW.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [자율 판단](../../../workflow/AUTONOMOUS-DEVELOPMENT.md).
Child 소스 수용: RO 8그룹 명세·핵심 필수 variant/관련 P1·legacy 회귀 및 P9 이관, exact platform-ci/검토/충돌/권한, immutable typed contract 및 no real side effects. UNKNOWN/STALE/partial 또는 실패를 launch/release/cleanup 승인으로 사용 금지. 실패 시 독립 owned source만 non-force revert, 기존 관측·제품·증거 보존. 실제 P2.1 착수는 P1 수용·통합/READY 이후. 이번 정적 근거 5 source blobs, 실제 시험 미실행. 다음 P0.8-5.2 부분 B P2.2 상세 계획, 이후 P2.3/2.4/상위 수용; -5.2 미체크, 5/16 유지.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### 5R-2B1 구체 인계 (계획, 기존 TODO 유지)
[원본 계승·최소 보강 및 회귀](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P2-RESOURCES.md). 기존 boxmem/class, preflight/cockpit 관측·ATS 및 source 단위를 재사용. 64/128 class, rc0, partial/N/A 및 UI fallback을 실제 availability/owner 증거로 승격 금지. P1 typed estimate/observation/identity 및 비텍스트/member 구분, RO-01~08/관련 기존 회귀 유지. 실제 착수 직전 선행 통합/CI/READY 및 source delta 대조.

## P1 실제 소스 연계 보완 (2026-12-19)
[재평가 및 최소 검사 후보](../P1-TO-P2-READINESS.md). P1 Clock/SampleTime/Deadline/CancellationToken을 재사용하고 동일 domain·총 budget 및 최대 5s를 보장한다. deadline_ns만으로 독립 시간권한 부여 금지. P1 freshness UNKNOWN/STALE vs malformed INVALID; timeout/cancel/partial은 domain 사유. generation 및 freshness는 실제 owner/boot/host/source 검증과 구분한다. 원 체크리스트/시험/권리 유지. 구현·시험 NOT_RUN.

2026-12-19 착수 준비: P1/P1.4 DONE 4/4·6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #13 MERGED, 최종 head `3dabd44f1915f3802c4427c09845b5f2086f40b9` / [PR CI 50480457305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480457305) SUCCESS; develop `63c20c902e263d1190c127bb3590768b971745fa`, tree `cd740e817e6c65edf1fd340e0e1644928c4f2f43`, [push CI 50480555464](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480555464) SUCCESS, policy job 155761491853. 실제 checkout/tree/base exact; 필수 검사·31 integration methods·HARNESS CLI 2/2 (4 assertions, 12 spy/0 attempts) SUCCESS. P2.1 READY/IN_PROGRESS 0/5, 신규 구현·관측·시험 NOT_RUN; P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [착수 입력](START-READINESS.md). 다음 첫 체크(source/F/SA/권리 및 P1 계약) 미완료.

2026-12-19 PR #14 Draft 실제 생성, 최초 착수 head `8a671cc29f699e11e4637ae30b0aacc9cd346465`, tree `1009956dc085fe975c1ed579eacb3a876d8799ec`, 17/17 Markdown 원격 내용 exact, 선행 원문 5/5 blob exact, ahead 1/behind 0. [최초 착수 CI 50480838151](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480838151) SUCCESS, policy job 155762342250, 실제 checkout/tree exact 및 필수 steps, HARNESS CLI 2/2 PASS. 0/5 준비 상태 유지; 최신 head의 필수 CI 확인 후 체크 1 착수.

2026-12-19 최신: P2.1 체크 1 DONE(정적 입력 검토), 1/5, PR #14 Draft. 입력 head `c44dac25e78e890cfeb86a728b7f71da36aad8eb`, CI 50480912118 SUCCESS; 체크 2 typed fields/bounded parser/synthetic reader 한정 READY(이번 문서 head exact CI 확인 후). 신규 P2 코드/시험 NOT_RUN, P9 NOT_RUN, 운영 NOT_CERTIFIED. [체크 1 근거](CHECK-1-INPUT-REVIEW.md).

2026-12-19 최신: 체크 2 부분 A 구현 제출(typed byte fields/meminfo/raw port), 로컬 9/9 PASS; exact PR CI 대기. 공식 1/5 유지. 다음 부분 B SMI/device/ATS/cgroup/storage/PLE 및 scripted fake reader. P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](CHECK-2-OBSERVATION-FOUNDATION.md).

2026-12-19 체크 2 부분 A 검토 보완: 구현 head `478dffbf8df84c79e570dc74d2e37dd865d66696` [CI 50484756265](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50484756265) SUCCESS. 계약 대조 중 실패 조회가 diagnostic OK로 표시되는 경계를 발견하여 NOT_SUPPORTED→UNSUPPORTED, MALFORMED→INVALID, FAILED→FAILED, timeout/denied/cancelled→UNKNOWN 및 value=None으로 정정. 합성 9/9 로컬 재시험 PASS, 정정 head CI 별도 확인. 공식 1/5, 부분 B 미완료.

2026-12-19 최신: 체크 2 부분 B1 GPU/SMI·ATS/compute-process 관측 및 scripted reader 구현 제출. 입력 head `7d0b1b8b38e3031c2535ec172d349bf64f7cdee5`, CI 50484861245 SUCCESS; 격리 로컬 합성 20/20 PASS(신규 11, 기존 9). 공식 1/5 유지, exact PR CI 대기. 다음 B2 swap/cgroup/filesystem/PLE 및 나머지 typed 입력, 체크 3 freshness/identity 후속. 실제 GB10/운영 NOT_CERTIFIED, P9 NOT_RUN. [근거](CHECK-2-GPU-AND-READER.md).

2026-12-19 최신: 체크 2 부분 B2 swap counter/cgroup v2/filesystem/PLE/cache metadata typed parser 구현 제출. B1 head `e9cde91bb515be638cb57131b94eafb6122b9747`, CI 50497282490 SUCCESS. 로컬 29/29 PASS(신규 9 + 기존 20), 최초 1 error(누락 시험 fixture의 빈 줄)를 정정 후 재시험. 공식 1/5 유지, exact PR CI 확인 후 체크 2 수용 검토. 다음 체크 3 collection/freshness/identity join. 실제 GB10 NOT_RUN, 운영 NOT_CERTIFIED, P9 NOT_RUN. [근거](CHECK-2-HOST-METADATA.md).

2026-12-19 최신: P2.1 체크 2 DONE(typed source fields/units·bounded parser/scope·scripted synthetic reader 범위), 2/5, PR #14 Draft. 구현 head `2c75dd1d3ac2c77ae7498f812126220821ce61e1`, tree `a350297a81b469c9bc8c9492220719435c95e04c`, [CI 50497628429](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50497628429) SUCCESS; policy job 155813693835 실제 checkout a7fa5b15(merge 2c75dd1d3ac2c77ae7498f812126220821ce61e1 into develop), 필수 steps 3~19 SUCCESS, resource 29 methods PASS, 선택 2 SKIPPED. 로컬 29/29 PASS, 최초 fixture ERROR 및 정정 이력 보존. 다음 체크 3 freshness/collection/swap delta 및 exact identity join·protected external 한정 READY(마감 head exact CI 이후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [체크 2 근거](CHECK-2-HOST-METADATA.md).

2026-12-20 최신: 체크 3 부분 A monotonic freshness/수집 일관성·bounded collection 및 swap delta 구현 제출. 입력 head `d9a4944fd6c11d818acfa2077a9cd19c01358749`, [CI 50497767336](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50497767336) SUCCESS; 로컬 40/40 PASS(신규 11 + 기존 29). 공식 2/5 유지, exact PR CI 대기. 다음 부분 B PROC_IDENTITY/expected authority exact join·GPU workload ownership 및 external 보호. P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](CHECK-3-FRESHNESS-COLLECTION.md).

2026-12-20 최신: 체크 3 부분 B PROC_IDENTITY 및 GPU 전후 exact OS/P1 generation authority join 구현 제출. 입력 head `2d87ae550b4e833db80c118fb18a4c8d6387cee0`, [CI 50503851346](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50503851346) SUCCESS. 로컬 49/49 PASS(신규 9 + 기존 40), 최초 1 시험 fixture ERROR 정정 후 재실행. external/unknown 보호, 원 stamp/complete scope 및 실제 authority 미검증 경계 유지. 공식 2/5, exact CI 및 코드 검토 후 체크 3 수용; 체크 4 consumer/contract/no-side-effect 후속. P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](CHECK-3-OWNERSHIP.md).

2026-12-20 최신: P2.1 체크 3 DONE(합성 freshness/collection·swap delta·GPU exact identity join 및 external/unknown 보호), 3/5, PR #14 Draft. 구현 head `acf538611ec46e25ade0dad9eafa0c891b76ef9f`, tree `d78a32945b90af203f7be7aa092752bc6a8e0edd`, [CI 50504456830](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50504456830) SUCCESS; policy job 155834770935 실제 checkout 543bdc84(merge acf538611ec46e25ade0dad9eafa0c891b76ef9f into develop 63c20c902e263d1190c127bb3590768b971745fa), 필수 steps 3~19 SUCCESS, Resource 49 methods PASS, 선택 2 SKIPPED. 로컬 49/49 PASS, 최초 시험 입력 ERROR 정정 이력 보존. 다음 체크 4 estimate/observation 분리·P2.2/2.3 consumer contract·side-effect spies 및 변경 관련 회귀(마감 head exact CI 확인 후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED. [근거](CHECK-3-OWNERSHIP.md).
