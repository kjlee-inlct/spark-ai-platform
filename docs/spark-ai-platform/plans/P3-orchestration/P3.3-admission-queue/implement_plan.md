# P3.3 — Admission 및 Queue

상태 TODO / P0.8-5.3 부분 C 계획. 입력 ea20633068680232961a37a9041177b76c334a9c, PR #9 Draft, platform-ci 49696831774 SUCCESS. 선행 P3.2 SOURCE_VERIFIED/통합 CI 및 READY. 예약 branch feat/p3.3-admission-queue, PR [P3.3] feat: Admission 및 Queue, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표·범위
[상위 P3](../implement_plan.md), [P3.1 journal](../P3.1-runtime-journal/JOURNAL-AUTHORITY-CONTRACT.md), [P3.2 lifecycle](../P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md), [P2 memory](../../P2-resources/P2.2-memory-policy/MEMORY-POLICY-CONTRACT.md), [P2 reservation](../../P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md), [P1 recipe](../../P1-core/P1.1-recipe-schema/implement_plan.md), [ORCHESTRATION](../../../contracts/ORCHESTRATION.md), [GATEWAY](../../../contracts/GATEWAY.md), [RUNTIME](../../../contracts/RUNTIME.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md).
요청을 immutable recipe/capability에 연결, bounded admission/queue/coalescing/cancellation 및 fair scheduling, P3.1 single authority의 request lease와 P3.2 transition 호출 연결. manual/exclusive 기본, auto request-driven 선택 후보 비활성. 실제 launch/stop/rollback은 P3.2만 승인된 authority를 통해 수행. P3.3은 P2 순수 평가를 연결하며 실제 reservation writer가 아니다. P3.4 pin/priority/TTL/scheduled policy 확장, P4 auth/protocol/transport/stream, P5 Registry, P7 UI/CLI, P8 실제 migration. Multi-resident/peer forwarding 자동 활성화, external orchestrator 직접 실행, 운영 endpoint 변경 없음.

## 2. 고정 소스 검토
| 경로 / blob | 직접 확인 줄 / 근거 |
|---|---|
| servers/keepalive-proxy.py / bc2de50ed1c94f623475da4e550037740924ba8d | 6520–6536/6667–6699: network connection ceilings, local exempt; 7484–7534/7562–7602: scoped rid/close abort 및 race; 7754–7814: bounded restart hold, stream keepalive, engine_answers; 10534–10584: body budget/oldest reader wait, finally release. Transport protection≠durable request queue/lease; same port answer≠same model |
| tests/test_proxy_hold.py / 959383a2360950b281f05c4d2782315ae37859bd | 1–85: fake engine/systemctl, stream/nonstream wait, health/down/cancel input |
| tests/test_proxy_rejudge_after_hold.py / f07ea9150d80613370c0f1edc8c681a18084e68e | 1–85: after hold vocab rejudge when new lane shares port; target identity guard 필요 |
| tests/test_proxy_connection_ceiling.py / eca0bf4ffb42809e78c22b7159d5d547c64fc3b3 | 1–65: connection limit/header timeout, localhost-only test adapter |
| tests/test_proxy_abort.py / def241ffedf1e0b482a138bf0f30ca4fd887f327 | 1–60: SGLang abort ordering and rid, fake isolation; cancel ack≠backend terminal |
5개 고정 source/test blob의 지정 구간 직접 검토, 기존 [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [CA/CD](../../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [C-05](../../../research/comparisons/ORCHESTRATION-COMPARISON.md), [C-06](../../../research/comparisons/GATEWAY-COMPARISON.md) 참조. 기존 테스트 실행 아님, 모든 proxy 분기 재감사 아님. R-03 외부 코드 재조회/복사/채택 없음. 기존 hold/guard/abort semantics는 P4 회귀 입력, 관리 모드에서는 exact target/generation lease와 재평가 없이 replay 금지.

## 3. 상세 계약 및 파일 후보
[ADMISSION-QUEUE-CONTRACT.md](ADMISSION-QUEUE-CONTRACT.md): typed request, scheduler policy, bounded queue/store, coalescing, cancellation, backpressure, exact dispatch and recovery.
| 신규/확장 예정 파일 | 책임 |
|---|---|
| core/orchestration/__init__.py, types.py, ports.py, policy.py | immutable request/decision, narrow admission/pin policy provider, mode/limits |
| core/orchestration/admission.py | recipe/capability/rights/observation 및 P2 assessments, P3.2 command proposal |
| core/orchestration/queue.py, scheduler.py, coalescing.py | bounded queue/reducer, deterministic fairness, leader selection, group/single-flight |
| core/orchestration/coordinator.py | P3.1 queue metadata transaction/lease acquire and P3.2 operation port, cancel/reconcile; no executor |
| core/journal/schema.py, store.py, reducer.py (확장) | P3.1 sole writer의 queue/group/dispatch transition 및 atomic revision, migration version |
| tests/unit/test_admission.py, test_orchestration_queue.py, test_orchestration_scheduler.py, test_orchestration_cancel.py | fake clock/identity/pressure/queue, no actual calls |
| tests/contract/test_orchestration_ports.py, tests/fixtures/p3/admission/ | P1/P2/P3.1/P3.2/P4 port and synthetic cases |
실제 path/type은 선행 구현과 대조. P3.1의 durable journal store를 확장하며 독립 DB writer 금지. Gateway transport/body spool 구현 P4, P3.3 queue에는 secret/prompt/body 없음.
- [ ] F02/F04·SA/CD·권리 및 P3.2 최소 port, P2/P1 contract recheck.
- [ ] request schema/modes/limits/typed decision, queue atomics/metadata, finite deadlines, fairness.
- [ ] exact coalescing/group ownership, current reservation/admission and P3.2 lifecycle delegation, ready acquire CAS.
- [ ] cancel/deadline/dispatch ambiguity/restart reconciliation, idempotent outcomes and error mapping boundary.
- [ ] P3.4 policy extension port, P4 payload/stream/lease binding, SA 마감, 필수 검사/P9 register, PR/CI/통합.

## 4. 시험 명세 (NOT_RUN)
AQ-01~14 신규 계획 그룹, 기존 RJ12/LM14 유지. 전체 variant P9.1/2, 실제 승인된 concurrency/serving P9.3, pressure/profile P9.4, restart/recovery P9.5. 개발 중 아래 최소 및 변경 관련 필수 안전/계약/회귀 검사.
| ID | 원 시험 조건 / 합격 | 최소 대표 |
|---|---|---|
| AQ-01 | alias snapshot, capability/rights/role/mode, invalid/stale/unsupported | unauthorized/unknown denied, pinned digest immutable |
| AQ-02 | manual/exclusive default, auto explicitly enabled policy, no silent switch | different model manual returns MODEL_NOT_READY, no operation |
| AQ-03 | bounded total/per-principal/per-target tickets, byte/token/cost metadata, invalid caps | cap exceeded rejects without side effect or counter leak |
| AQ-04 | FIFO/aging/fairness, stable tie-break, bounded bypass and deadline, incompatible targets | deterministic order, no infinite head-of-line |
| AQ-05 | same immutable target/cohort single-flight, different plan/rights incompatible, duplicate request ID | one operation, no merge conflicting digest |
| AQ-06 | P2 fresh/conditional assessment, rights/expiry/ledger CAS, competing target | conditional never commit, only authority commits one transition |
| AQ-07 | READY exact generation gate/acquire race, no route before proof, dispatch token uniqueness | drain close blocks acquire; stale generation cannot dispatch |
| AQ-08 | queued/group cancel, one/all waiters, group sponsor authorization, last waiter race | one detach no peer cancel; no blind stop/release |
| AQ-09 | dispatch/cancel/complete race, duplicate terminal, transport loss/abort UNKNOWN | lease held until terminal evidence, no decrement twice |
| AQ-10 | monotonic deadlines, queue wait vs execution cap, expiration during load/hold, late callback | no deadline reset; expired ticket no dispatch |
| AQ-11 | restart with queued metadata/no payload, partial commit, stale epoch, in-flight ambiguous | no auto replay, blocked/held reconciliation |
| AQ-12 | pressure/backpressure, overload typed result/retry-after, metrics/privacy | redacted counters; no body/secret persisted |
| AQ-13 | ready same generation vs new target after hold, nontext capability, explicit follow policy | no silent substitute; revalidate before dispatch |
| AQ-14 | P3.2 narrow ports, P3.4 injected decision, P4 lease/cancel, no external executor bypass | fake-only, no concrete reverse import/actual effect |
예정 Python 3.12 stdlib/tempdir/fake clock/backend, PYTHONDONTWRITEBYTECODE=1, 120s/명령. `python3 -m unittest discover -s tests/unit -p 'test_admission.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_orchestration*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_orchestration*.py' -v`, P3.1 runtime/P3.2 lifecycle/P2 resource/P1 contract 관련 선택 검사, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. 기존 proxy hold/rejudge/abort/connection/body budget 회귀는 P4 및 P9.1/2; 직접 영향 있는 변경이면 최소 관련 기존 테스트를 격리 localhost fake 환경에서 필수 실행. 정확 path/count/SHA/rc/evidence 및 P9 이관 register; empty suite/미실행을 PASS 처리 금지, 기존 관련 FAIL/필수 미충족 BLOCKED.

## 5. 위험·권리·수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [기능 추적](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). F02 R03/R09/I02/D02/B02/B03 G1/G2/G3/G6/G7/G8, F04 R09/I01/I02/B02 G1/G6/G7/G8. R09 G7, R-03 복원 UNKNOWN, B02/B03 기존 차단 유지. R-03 비교는 역사적 설계 입력, 독립 작성만. SA02-F01/F02/F03/F05/F12/F13, SA04-F02/F05/F07/F09/F13/F15, SA05-F03/F04/F10, SA09-F03/F04/F06 → AQ-01~14 (identity/admission/dispatch/cancel/reconcile). CD07/08/09/12 직접 제어 우회 금지; SA06 gateway 위험의 실제 protocol/body 처리 P4, 전체 P3 50 위험 보존 및 P3.5 추적. 
수용: bounded queue/atomic metadata/one transition/same recipe readiness, fail-closed admission & cancellation, no P3.4 concrete import, P4 request lease port, 필수 최소 검사/CI/검토/P9 이관. Git rollback non-force owned revert, 운영 recovery P3.2/P8 별도. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). 다음 P0.8-5.3 부분 D P3.4 Pin·Priority·TTL, 계획 3/5, P0.8 6/16. 운영 NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### 5R-2B1 구체 인계 (계획, 기존 TODO 유지)
[원본 계승·최소 보강 및 회귀](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P3-RUNTIME.md). proxy hold/body budget/abort dialect 보존, P3 immutable ticket/authority lease/terminal proof만 보강, P4 transport/payload 소유. 같은 endpoint의 다른 target에 자동 replay 금지, manual/exclusive 기본. AQ14 및 기존 회귀 유지. 실제 착수 직전 선행 통합/CI/READY 및 source delta 대조.

2026-12-20 인계(아직 TODO): [P2.2 누적 패치 계약 정합화](../../P2-resources/P2.2-memory-policy/CHECK-3-PATCH-CONTRACT-ALIGNMENT.md). 사용자의 Alzeo 누적 패치 목표에 따라 실제 caller/기존 기능·시험과 검증된 참고 코드 비교를 우선하고 이 계획의 기존 추상 타입/파일 후보를 독립 재개발 지시로 해석하지 않는다. 실제 차이만 기존 경로에 보강; 기존 ID/시험·안전·권리/의존성 유지. 실제 구현/브랜치 착수 금지.

2026-12-27 [P2.3 소스 범위 처분/48 BLOCKED 원장](../../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): PS-01/02/08 및 RL 협력. P2.2 HOLD 해소 조건, 실제 existing capability/UMA/composed read-only consumer·실제 포트 검토. 원본·참고 실제 caller 우선, 실제 기능/fixture/시험 아직 BLOCKED 또는 NOT_RUN, 권한/안전/기존 선행 착수 조건 불변.

2026-12-27 [P2 실제 입력 기반 P3 계획 평가·보강](../../P2-resources/P2.4-resource-acceptance/P3-READINESS-REVIEW.md): P3.1 7 source pins 중 5 CHANGED/2 SAME, 실제 P2 admission_ports/reservation/release 및 composed authority 미존재, D1~D5 HOLD. 예정 파일/추상 구조를 선행 구현 또는 신규 의무로 해석 금지. RL/RA actual 책임 유지; 해당 child 처음 실제 caller 및 R01~03 근거·최소 변경/권리/검증을 독립 판정하고 then READY, 기존 제품 운영 경로 보존. P2.4 실제 통합/develop CI 전 P3.1 착수 금지. 상세 구현 READY 아님.
