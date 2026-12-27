# P3.2 — Lifecycle Manager 및 모델 전환

상태 TODO / P0.8-5.3 부분 B 계획. 입력 e83e4f6d0087459b9d498cdb0abf495e54c921a9, PR #9 Draft, platform-ci 49690732547 SUCCESS (policy SUCCESS, probe/history SKIPPED). 선행 P3.1 SOURCE_VERIFIED/실제 통합 CI 및 READY. 예약 branch feat/p3.2-lifecycle-manager, PR [P3.2] feat: Lifecycle 및 모델 전환, base develop. 현재 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목적과 경계
[상위 P3](../implement_plan.md), [P3.1 journal/authority](../P3.1-runtime-journal/JOURNAL-AUTHORITY-CONTRACT.md), [P2 예약/반환](../../P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md), [P1 엔진 계약](../../P1-core/P1.2-engine-contract/implement_plan.md), [P1 Lane 호환](../../P1-core/P1.3-lane-adapters/LEGACY-INTERFACES.md), [RUNTIME](../../../contracts/RUNTIME.md), [ENGINE](../../../contracts/ENGINE.md), [ORCHESTRATION](../../../contracts/ORCHESTRATION.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [migration/rollback](../../P0.6-lane-mapping/MIGRATION-ROLLBACK.md), [교차 의존](../../P0.8-phase-closure/CROSS-PHASE-BOUNDARIES.md).
Runtime Manager가 start/stop/switch/restart/recover/rollback의 단일 승인·실행 순서 담당. P3.1 authority port와 P2 pure assessment 및 P1 immutable recipe/adapter만 의존; P3.3 concrete queue/admission import 금지. 좁은 injected AdmissionPort, Gate/RequestLeasePort 및 PinDecisionPort(unknown은 거부, manual/exclusive default)로 구현 가능. 실제 policy/queue P3.3, pin/TTL P3.4, Gateway P4, 준비/배치 P5/P8, 전체 수용 P3.5/P9. 실제 운영 backend/broker는 별도 승인 전 비활성, fake executor만. 기존 동작 및 boot/alias/ports/side-service 의미 보존.

## 2. 고정 소스 대조
| 경로 / blob | 직접 조회 줄 및 설계 입력 |
|---|---|
| switch-model.sh / 2bc44c0102b505e117d60dc056b3b7416575848f | 289–346: staged unit 설치/daemon-reload, enable/disable, Switch queued 및 추후 start/restart; boot≠serving |
| lanes/vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a | 362–455: service proof, health 및 generation/tool probe, EXIT restore; stop 실패 무시/restore warning, 복귀 ready 증명 아님 |
| dashboard/static/js/base.js / 9cbcfa809d7451f02ce48501f583d14989449cb4 | 1325–1420/1601–1698: 별개 prepare/apply_pending/switch/start/stop job, OCR beside/turn, browser chain 실패 중지, 원자적 전환 아님 |
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 4456–4578: health OK와 canary 실패/진행 정체의 구분, cache flush 및 autoheal/zombie 독립 요청; recovery 단일 authority로 수렴 |
| lanes/prepare-lane.sh / a788acea32b383f0d2af3d0e6ec357466a3862dd | 241–308: pull/fetch/patch와 mount/pending 관계, 64GB guard, prepare 실제 side effects |
| dashboard/lifecycle.py / 39671d1ecb574593fca4513692d44f77fc282439 | 1–90: 순수 표시 state/stage/ETA 및 engine별 marker; log/health만으로 승인된 READY 아님 |
6개 고정 source blob 대표 범위. [SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [CA/CD 지도](../../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [C-05](../../../research/comparisons/ORCHESTRATION-COMPARISON.md) 및 P3.1 7 blob 재사용. 전체 기존 호출 전수 재감사/외부 원본 재조회/복사/동적 시험 아님.

## 3. 상세 계약 및 구현 경로
[LIFECYCLE-TRANSITION-CONTRACT.md](LIFECYCLE-TRANSITION-CONTRACT.md) — state graph, preflight/commit/stop/release/start/verify, cancel/rollback/failure matrix, typed ports. 
| 파일 후보 | 책임 |
|---|---|
| core/lifecycle/manager.py, transitions.py | deterministic operation reducer + bounded coordinator, journal intent/result |
| core/lifecycle/preflight.py, readiness.py | immutable target/rollback validation, P2 conditional vs actual admission, capability-specific proof |
| core/lifecycle/drain.py, recovery.py | request gate/drain, scoped abort request, reconciliation/rollback |
| core/lifecycle/ports.py | P3.1 port extensions if necessary, injected minimal admission/pin/prepare/probe/clock |
| tests/unit/test_lifecycle_transitions.py, test_lifecycle_manager.py, test_lifecycle_readiness.py, test_lifecycle_rollback.py | isolated fake and deterministic clock |
| tests/contract/test_lifecycle_ports.py, tests/fixtures/p3/lifecycle/ | P1/P2/P3.1 contract & lane coverage, no real calls |
실제 경로는 선행 구현과 충돌 없이 착수 시 확인. 기존 dashboard/lifecycle.py와 분리, legacy pure progress parser 조건부 재사용. 
- [ ] P3.1 통합/CI 및 F02/F03/F04/F06·SA02/05/CA/CD·권리 재대조, actual P1/P2 ports와 정확히 연결.
- [ ] transition plan/typed stages/outcome, explicit deadlines and cancel semantics, no side effect before durable intent.
- [ ] isolated preflight + source untouched guard; drain gate/lease/ownership, verified stop+release, fresh target reservation, launch/verify.
- [ ] health/function probe 및 READY gate, distinct desired/boot/installed/serving, fail-closed identity/reconciliation.
- [ ] partial failure/cancel/deadline and bounded rollback, prior immutable recipe with fresh generation, no external mutation.
- [ ] 필수 최소 안전/계약/회귀, full test register/P9 이관, SA 근거/PR exact CI/검토/통합 및 develop CI.

## 4. 시험 명세 (NOT_RUN)
LM-01~14 신규 계획 그룹. 전체 variant P9.1/2, 실제 승인된 전환/실제 probe P9.3, PLE/ATS/pressure P9.4, rollback/storage/recovery P9.5. 개발 단계에는 아래 최소 및 관련 기존 필수 검사 모두 수행.
| ID | 원 시험 조건 및 합격 | 최소 대표 |
|---|---|---|
| LM-01 | start/stop/switch/restart/recover legal graph, idempotent same recipe vs incompatible generation | illegal edge 거부, same digest READY evidence 없으면 no-op 성공 금지 |
| LM-02 | recipe/image/model/draft/tokenizer/PLE/ATS/rights/pending/port/preflight missing or stale | target preflight 실패 source gate/stop spy 0 |
| LM-03 | conditional feasibility excludes unjustified double credit; prepare approval missing or unsafe shared mutation | conditional result commit 불가, source untouched |
| LM-04 | busy/pinned/unknown gate and concurrent acquire, bounded drain, explicit scoped cancel | gate close atomic, active lease/unknown blocks stop |
| LM-05 | exact old owner/generation stop intent, foreign/name/port reuse, duplicate stop | no foreign stop, old epoch reject |
| LM-06 | rc0 but residual/pressure/unknown/storage unsettled, stale/duplicate samples, timeout | stable+settlement required; no target launch |
| LM-07 | post-release fresh actual admission, competing writer/expiry/cancel, memory+storage atomic CAS | stale/insufficient/conditional denied, launch spy 0 |
| LM-08 | dispatch lost/restart/crash, wrong image/port/identity, partial start, unauthorized executor | retain held/route closed, no blind retry |
| LM-09 | progress stages, startup no-progress/hard timeout, PLE long load, malformed observation | log/health alone no READY |
| LM-10 | fresh health + bounded capability probe, failed/malformed/foreign/stale probe, route commit CAS | healthy but probe fail no READY; exact proof passes fake only |
| LM-11 | cancel before drain, during drain, after stop/start, late result, duplicate request | safe return only when source reverified; effect ambiguity held |
| LM-12 | rollback old artifact/rights/budget invalid, cleanup/release/health fail, original stopped/ready | failed rollback never READY; new generation required |
| LM-13 | CPU side lanes, OCR beside/turn, non-text functionality and legacy desired/boot/pending semantics | no unauthorized side-service stop, no silent multi-resident |
| LM-14 | P1/P2/P3.1 narrow ports, no P3.3 concrete dependency, disabled actual executor, non-secret evidence | isolated fake spy 0 for actual operations |
예정 Python 3.12 stdlib/tempdir/fake clocks and backend; PYTHONDONTWRITEBYTECODE=1, each 120s, no network/actual backend. `python3 -m unittest discover -s tests/unit -p 'test_lifecycle*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_lifecycle*.py' -v`, P3.1 runtime + P2 resource/release + P1 engine/legacy 관련 selectors, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. actual path/count/command/SHA/rc/evidence 기록, 최소 cases nonempty/pass; existing FAIL/required missing BLOCKED, full suite 이관 사유/원 조건/P9 destination 보존.

## 5. 위험/권리/수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [기능 추적](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). CD02/03/05/07/10 및 SA02-F01/F03/F05/F09/F12, SA05-F05/F08 → LM-01~03/11/12/13; CD04/06/08/09 및 SA02-F02/F06/F07/F08, SA05-F03/F04/F10, SA09-F03/F04 → LM-04/05/08~12/14; P2 SA04-F02/F05/F07/F09/F13/F15 및 SA02-F10/F11 → LM-02/03/06/07/13. 기존 전체 P3 위험 50개 보존, P3.5 전체 trace 점검. F02 R03/R09/I02/D02/B02/B03, F03 R02/I01/I02, F04 R09/I01/I02/B02, F06 I02/D01/B01/B08, 해당 G1~G8 및 차단 그대로. R-03 bundle/restore UNKNOWN, G7 미해제. P3.2 no external code/dependency adoption, multi-resident 비활성, actual privilege/cleanup 승인 없음.
수용: P3.1 journal 및 P2 stable receipt/settlement와 통합, preflight 실패 source 보호, exact old stop, fresh admission 후 launch, capability-specific readiness/rollback fail-closed, 최소 검사 및 P9 이관 register/CI/검토. Git rollback은 owned change non-force revert, 운영 rollback 별도. [검증](../../../workflow/VERIFICATION-GATES.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [Git](../../../workflow/GIT-WORKFLOW.md). 다음 -5.3 부분 C P3.3 Admission/Queue, P3 계획 2/5, P0.8 6/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C02/C03 / R01-DELTA-01/02: LM-02/03/08/11/12: 표시 포트만 일치 또는 note 부재/빈 값/손상/다른 generation인 target preflight·prepare에서 source를 보호한다. 기존 serving 중단 및 target dispatch 금지, 승인된 reconcile/rollback 후 새 positive identity/readiness 필요. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

### 5R-2B1 구체 인계 (계획, 기존 TODO 유지)
[원본 계승·최소 보강 및 회귀](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P3-RUNTIME.md). 기존 renderer·prepare/pending/switch/fetch/proof·service 경계 REUSE, 단일 durable transition/fake executor로 연결. exact stop/release/new admission/health+capability proof; nontext/composite UNKNOWN/UNSUPPORTED 및 새 generation rollback. LM14/기존 회귀 유지. 실제 착수 직전 선행 통합/CI/READY 및 source delta 대조.

2026-12-20 인계(아직 TODO): [P2.2 누적 패치 계약 정합화](../../P2-resources/P2.2-memory-policy/CHECK-3-PATCH-CONTRACT-ALIGNMENT.md). 사용자의 Alzeo 누적 패치 목표에 따라 실제 caller/기존 기능·시험과 검증된 참고 코드 비교를 우선하고 이 계획의 기존 추상 타입/파일 후보를 독립 재개발 지시로 해석하지 않는다. 실제 차이만 기존 경로에 보강; 기존 ID/시험·안전·권리/의존성 유지. 실제 구현/브랜치 착수 금지.

2026-12-27 [P2.3 소스 범위 처분/48 BLOCKED 원장](../../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): RL-03/05 및 PS/RL 협력. 실제 기존 stop/prepare/release caller와 exact owner·fresh evidence, stable threshold/approval 후 재판정. 원본·참고 실제 caller 우선, 실제 기능/fixture/시험 아직 BLOCKED 또는 NOT_RUN, 권한/안전/기존 선행 착수 조건 불변.

2026-12-27 [P2 실제 입력 기반 P3 계획 평가·보강](../../P2-resources/P2.4-resource-acceptance/P3-READINESS-REVIEW.md): P3.1 7 source pins 중 5 CHANGED/2 SAME, 실제 P2 admission_ports/reservation/release 및 composed authority 미존재, D1~D5 HOLD. 예정 파일/추상 구조를 선행 구현 또는 신규 의무로 해석 금지. RL/RA actual 책임 유지; 해당 child 처음 실제 caller 및 R01~03 근거·최소 변경/권리/검증을 독립 판정하고 then READY, 기존 제품 운영 경로 보존. P2.4 실제 통합/develop CI 전 P3.1 착수 금지. 상세 구현 READY 아님.
