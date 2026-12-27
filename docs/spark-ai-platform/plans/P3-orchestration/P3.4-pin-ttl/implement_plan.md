# P3.4 — Pin·Priority·TTL

상태 TODO / P0.8-5.3 부분 D 계획. 입력 781c6e3c36a439d2e8529e5f446199b3dc2a5ded, PR #9 Draft, platform-ci 49698007212 SUCCESS(policy SUCCESS, probe/history SKIPPED). 선행 P3.3 SOURCE_VERIFIED/실제 통합 CI 및 READY. 예약 branch feat/p3.4-pin-ttl, PR [P3.4] feat: Pin·Priority·TTL, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 범위
[상위 P3](../implement_plan.md), [P3.1 journal/authority](../P3.1-runtime-journal/JOURNAL-AUTHORITY-CONTRACT.md), [P3.2 lifecycle](../P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md), [P3.3 admission/queue](../P3.3-admission-queue/ADMISSION-QUEUE-CONTRACT.md), [P2 reservation/release](../../P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md), [ORCHESTRATION](../../../contracts/ORCHESTRATION.md), [RUNTIME](../../../contracts/RUNTIME.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md).
P3.2의 PinDecisionPort 및 P3.3의 rank/eligibility provider 구현. 모델 고정 소유권/expiry, authorized priority, aging/fairness, 마지막 요청 완료 기준 idle TTL, load churn 방지, bounded scheduled intent를 설계. P3.1 sole writer가 정책 상태/타이머 proposal 및 실제 gate/lease 변경을 CAS로 처리, P3.2만 stop/start/switch 승인 및 실행. Manual/exclusive 기본, auto/idle unload/scheduled는 별도 명시 활성화 전 비활성. Multi-resident, GPU OCR beside, 실제 boot/systemd/crontab 변경, 외부 scheduler 코드/의존성 채택 금지. P4 request completion evidence, P5 immutable registry pin과 runtime pin 구분, P7 관리 UI/CLI, P8 운영 전환, P9 실제 계측.

## 2. 고정 소스 검토
| 경로 / blob | 직접 조회 및 판단 |
|---|---|
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 4456–4525: num_reqs/waiting, IDLE_SINCE, wall time, cooldown, quiet/progress, pool flush/autoheal 후보; missing load zero 및 요청 순간 간 공백은 authoritative idle 아님 |
| servers/keepalive-proxy.py / bc2de50ed1c94f623475da4e550037740924ba8d | 7754–7814: monotonic restart hold cap/rounds, client disconnect; wait deadline≠resident TTL |
| dashboard/static/js/base.js / 9cbcfa809d7451f02ce48501f583d14989449cb4 | 1325–1368: OCR beside/turn 및 enable-at-boot 구분, UI memory heuristic/여러 job; runtime pin/approval 아님 |
| switch-model.sh / 2bc44c0102b505e117d60dc056b3b7416575848f | 310–346: boot lane note/enable/disable, switch queued, 실제 serving 별도; boot choice≠runtime pin |
4 고정 source blob의 지정 구간 재대조. 기존 [SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [CA/CD](../../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [C-05](../../../research/comparisons/ORCHESTRATION-COMPARISON.md)의 비교/위험 유지. P3.1~3.3 기존 근거 재사용, 새로운 외부 소스 조회/복사/전수 분석 및 동적 시험 아님. 관측 heuristic/UX/default boot는 호환 입력이며 정책 권한 또는 lease로 승격하지 않음.

## 3. 계약과 예정 모듈
[PIN-PRIORITY-TTL-CONTRACT.md](PIN-PRIORITY-TTL-CONTRACT.md): 정책 타입, 권한/expiry CAS, rank/aging, residency/idle timer, scheduled intent, race/restart/failure.
| 신규 또는 확장 후보 | 책임 |
|---|---|
| core/orchestration/pin.py, priority.py | runtime pin reducer 및 scoped ownership, deterministic ranking |
| core/orchestration/ttl.py, schedule.py | generation-bound idle/residency timer 및 bounded scheduled proposal |
| core/orchestration/policy.py, ports.py, types.py (P3.3 확장) | versioned policy, pure decision/provider 구현 및 P3.2/3.3 adapter |
| core/orchestration/scheduler.py, coordinator.py (확장) | policy/revision recheck, bounded wake, event handling, authority proposal only |
| core/journal/schema.py, store.py, reducer.py (확장) | P3.1 단일 transaction의 pin/policy/timer/occurrence 및 request completion projection |
| tests/unit/test_runtime_pin.py, test_orchestration_priority.py, test_orchestration_ttl.py, test_orchestration_schedule.py | fake clock/store/backend, race/expiry/restart |
| tests/contract/test_residency_policy.py, tests/fixtures/p3/residency/ | P3.1~3.3 및 P4 completion contract, isolated synthetic profile |
실제 파일/함수 경로는 선행 소스 기준 확정. 별도 DB writer, direct backend, 운영 cron/service 변경 없음.
- [ ] P3.3 통합/CI/READY, F04·SA/CD/권리 및 provider 최소 계약 recheck.
- [ ] scoped pin acquisition/renew/revoke/expire, immutable target binding 및 revision/authority CAS.
- [ ] priority/aging/fairness, bounded bypass/cooldown/batch, busy/pin hard guards.
- [ ] generation idle timer projection, last verified completion, no-request/cancel/restart semantics, TTL proposal & drain race.
- [ ] opt-in scheduled occurrence dedup/deadline, policy mutation/audit/recovery, no unauthorized timer effects.
- [ ] 최소 필수 검사/P9 이관, SA 마감, exact PR/CI/검토/통합, 다음 P3.5.

## 4. 시험 명세 (NOT_RUN)
PT-01~12 신규 계획 그룹; 기존 RJ12/LM14/AQ14 유지. 전체 variant P9.1/2, 실제 승인된 residency/queue P9.3, load churn/pressure/TTL profile P9.4, restart/clock/recovery P9.5. 개발 중 최소 및 변경 관련 필수 안전/계약/회귀 검사.
| ID | 원 시험 조건 / 합격 | 최소 대표 |
|---|---|---|
| PT-01 | mode/policy version/role/scope/limits, default manual/exclusive, optional auto/scheduled off | invalid/unauthorized/unknown denied, no operation |
| PT-02 | runtime pin exact recipe/generation/owner/expiry, create/renew/revoke/idempotence, stale CAS | foreign revoke denied, stale revision denied |
| PT-03 | multiple compatible pins and conflicting target, generation rebind/restart, expiry unknown | one expired pin cannot remove another, no silent rebind |
| PT-04 | pinned/busy/external/unknown protected against priority, TTL, scheduled, pressure | high priority cannot evict, stop spy 0 |
| PT-05 | authorized priority mapping, FIFO ties, aging monotonic/capped/overflow, no self-escalation | deterministic rank and denied escalation |
| PT-06 | starvation/bounded bypass under repeated arrivals, quota and incompatible head, deadlines | oldest eligible protected at safe point; expiry observable |
| PT-07 | min residency/cooldown/max batch limits, same target coalescing vs switch, measured estimate unknown | no churn bypass of hard gates, bounded deferral |
| PT-08 | idle start after last verified terminal among concurrent leases; zero/unknown and no-request ready | arrival or client close not idle completion; unknown blocks |
| PT-09 | idle TTL proposal vs new acquire/dispatch/pin/renew or policy change | one CAS winner, no stop on stale timer |
| PT-10 | expiry/cancel/stop rc0 never reservation release, stable receipt via P2/P3.2 | liability retained until verified settlement |
| PT-11 | same boot restart/new boot/wall jump/expired pins, scheduled dedup/missed occurrence | no auto replay/catch-up or stale timer; closed uncertainty |
| PT-12 | provider/authority/P4 completion and P3.5 integration, no reverse dependency or actual effects | fake-only, exact lease/identity, legacy unchanged |
예정 Python 3.12 stdlib/tempdir/fake monotonic & wall clocks/backend, PYTHONDONTWRITEBYTECODE=1, 120s/명령. `python3 -m unittest discover -s tests/unit -p 'test_runtime_pin.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_orchestration*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_residency_policy.py' -v`, P3.1 runtime/P3.2 lifecycle/P3.3 admission/P2 reservation 관련 선택 검사, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. 실제 exact selectors/count/rc/SHA/evidence 및 이관 register 기록; empty suite PASS 금지, 관련 기존 FAIL/필수 누락 BLOCKED. 실제 장비/운영 정책값은 별도 승인 및 P9.

## 5. 위험·권리 및 수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [기능 추적](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). F04 R09/I01/I02/B02, G1/G6/G7/G8; R09 G7 및 B02, R-03 복원 UNKNOWN 유지. C-05 역사적 비교 입력, 독립 구현. CD02/06/07/08/09/12 및 SA02-F01/F02/F03/F05/F08/F12, SA04-F02/F05/F09/F13/F15, SA05-F03/F04/F10, SA09-F03/F04/F06 → PT-01~12 (mode/pin/ownership/aging/TTL/race/recovery). P3 전체 50개 위험은 P3.5에서 모든 책임·추적 재대조, 해결/수용 승격 없음. 외부 관리자·unmanaged 자원 보호.
수용: pin scope/expiry/권한 검증, priority 안전 경계, idle completion evidence 및 timer CAS, no premature release/unauthorized eviction, P3.2/3.3 provider integration, P4 completion handoff, 필수 최소 검사/CI/검토/P9 register. Git rollback owned non-force revert, 실제 정책/DB/서비스 복귀 P8 별도. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). 다음 -5.3 부분 E P3.5 복구·경합 수용 및 P3 전체 계획 마감; P3 계획 4/5(52 그룹), P0.8 6/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### 5R-2B1 구체 인계 (계획, 기존 TODO 유지)
[원본 계승·최소 보강 및 회귀](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P3-RUNTIME.md). boot 선택/legacy idle 표시와 scoped runtime pin/priority/verified terminal TTL 분리. proposal only, CAS/close gate 및 기존 authority; priority/expiry/pressure 외부/unknown 보호 우회 금지. PT12/기존 회귀 보존. 실제 착수 직전 선행 통합/CI/READY 및 source delta 대조.

2026-12-20 인계(아직 TODO): [P2.2 누적 패치 계약 정합화](../../P2-resources/P2.2-memory-policy/CHECK-3-PATCH-CONTRACT-ALIGNMENT.md). 사용자의 Alzeo 누적 패치 목표에 따라 실제 caller/기존 기능·시험과 검증된 참고 코드 비교를 우선하고 이 계획의 기존 추상 타입/파일 후보를 독립 재개발 지시로 해석하지 않는다. 실제 차이만 기존 경로에 보강; 기존 ID/시험·안전·권리/의존성 유지. 실제 구현/브랜치 착수 금지.

2026-12-27 [P2.3 소스 범위 처분/48 BLOCKED 원장](../../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): RL-02 협력, TTL/cancel은 자동 release 또는 credit 아님. 원본·참고 실제 caller 우선, 실제 기능/fixture/시험 아직 BLOCKED 또는 NOT_RUN, 권한/안전/기존 선행 착수 조건 불변.
