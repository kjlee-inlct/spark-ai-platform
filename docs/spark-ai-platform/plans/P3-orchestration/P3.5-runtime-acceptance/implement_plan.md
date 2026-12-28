# P3.5 — Runtime 복구·경합 수용 및 P4 인계

상태 TODO / P0.8-5.3 부분 E 계획. 입력 0107678ce51a1127d22f74e6b3bfd7aabb2318a1, PR #9 Draft, platform-ci 49701896283 SUCCESS(policy SUCCESS, probe/history SKIPPED). 선행 P3.4 SOURCE_VERIFIED/통합 CI/READY 및 P3.1~3.3 동일 수용. 예약 branch test/p3.5-runtime-acceptance, PR [P3.5] test: 복구 및 경합 수용 시험, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 경계
[상위 P3](../implement_plan.md), [전체 계획 수용](../P3-PLAN-ACCEPTANCE.md), [위험 추적](../P3-RISK-TRACE.md), [P3.1](../P3.1-runtime-journal/JOURNAL-AUTHORITY-CONTRACT.md), [P3.2](../P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md), [P3.3](../P3.3-admission-queue/ADMISSION-QUEUE-CONTRACT.md), [P3.4](../P3.4-pin-ttl/PIN-PRIORITY-TTL-CONTRACT.md), [P2 수용](../../P2-resources/P2-PLAN-ACCEPTANCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [ORCHESTRATION](../../../contracts/ORCHESTRATION.md), [GATEWAY](../../../contracts/GATEWAY.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md).
목표: actual P3 source 구현 이후 isolated end-to-end harness, durable journal/crash/fence, competing admission, drain/stop/release/readiness/rollback, request queue/cancel/pin/TTL, no bypass, evidence/transfer manifest. RJ12+LM14+AQ14+PT12 원 그룹 및 신규 OA10 횡단 그룹 추적. 부분 A~D 고정 source/test 조회 7/6/5/4(중복 포함)와 SA-02/05/06 및 기존 CA/CD 근거 재사용, 이번 신규 제품 소스 재감사/실행 없음. 실제 착수 시 변경 source/SA/기존 시험 영향 범위 검토. 비목표: 실제 GB10/engine/OS supervisor, 운영 GPU/port/secret/host config 변경, 외부 의존성 채택, 실제 P4 protocol 구현, P5/8 artifact 및 privileged migration, release 인증. P3.5 시험 자산 구현 유지, 발견 결함은 소유 모듈에서 좁게 수정하고 영향 검증.

## 2. 파일 및 harness 후보
| 예정 파일 | 책임 |
|---|---|
| tests/p3_acceptance.py | manifest-driven test runner, ID/variant/selector/expected/receipt, nonempty/dedup/identity |
| tests/fixtures/p3/acceptance/ | synthetic recipe/resources/owner/clock/queue/pin/lease/epoch/terminal outcomes |
| tests/integration/test_p3_runtime_acceptance.py | OA-01~04/07/08, actual source modules with isolated journal and fake side effects |
| tests/integration/test_p3_request_acceptance.py | OA-05/06, gate/dispatch/cancel/TTL/pin |
| tests/integration/test_p3_evidence_acceptance.py | OA-09/10, policy/privilege/no bypass and evidence |
| 기존/선행 검토 | P3.1~4 unit/contract, P2 RA/RL, P1 core, tests/test_layout.py, tests/test_platform_ci.py, tools/platform_ci.py, 영향 있는 legacy tests |
실제 P3 SQLite journal은 임시 local directory의 시험 인스턴스, deterministic barrier/injected fault/clock, isolated subprocess only for CPU writer contention/crash (own child only), fake Observation/Executor/Probe/Recipe/Resource/Gateway port. fake executor records intended effect and identity without actual backend. No actual host proc/SMI, Docker/systemctl/sudo/network, external payload/secret or production store access; forbidden-call spy fails immediately. Bound scheduler steps/deadlines, no real GPU/load/pressure generation, no destructive fault outside tempdir. Actual P4 protocol and P8 broker not fabricated: fake port only, actual integration deferred.

## 3. 횡단 시험 명세 (NOT_RUN)
| ID | 원 시나리오와 합격 조건 | 개발 중 최소 대표 |
|---|---|---|
| OA-01 | P1 immutable alias/recipe, P2 fresh assessment, P3.1 authority→P3.2 start/switch→P3.3 request→P3.4 policy; actual identity vs boot/installed/desired; capability-specific proof | fake READY correct generation only, wrong/unknown target denied |
| OA-02 | independent writers/callers and competing targets, same-recipe coalescing, stale CAS, old epoch/restart, external workload | barrier two contenders one authorized intent/reservation, no external mutation |
| OA-03 | source stop rc0 vs residual, stable receipt + independent FS settlement, PLE/ATS/pressure/owner/port mismatch, fresh actual reservation | fake timeout/unknown holds liability, stable receipt only enables recheck, no premature launch |
| OA-04 | crash boundaries: before/after intent commit, before/after fake effect, before result, stale worker, replay/duplicate | journal replay consistent or BLOCKED_HELD; no blind second effect |
| OA-05 | drain vs acquire/dispatch, cancel/disconnect/terminal/late callback, no-effect proof, partial/unknown abort | one winner, no double close, ambiguous active liability retained |
| OA-06 | pin renew/expiry vs switch, priority aging/competing target, completion TTL vs new acquire, schedule dedup/clock/restart | pin protected, old timer stale, fairness bounded, no automatic release |
| OA-07 | target preflight failure source retained, partial prepare/start/probe failure, rollback unavailable/fails, original stopped or ready | failed rollback never READY, exact old recipe/new generation if recovered |
| OA-08 | shared artifact/reader/maintenance leases, read-only plan/prepare, partial install/patch/config failure, unknown inventory, external root/owner | no actual prepare/delete/mutation, held on unknown, legacy state preserved; P5/P8 actual writer deferred |
| OA-09 | mode/rights/privilege/identity boundaries, unauthorized actor, direct CLI/UI/outer executor, optional dependency blocked, redacted evidence | all forbidden-effect spies zero, no new adoption, no secrets |
| OA-10 | manifest coverage, nonempty exact selectors/SHA/env/rc, duplicate/missing/fail/skip, stale receipt, P9 transfer and P4 readiness gate | reject missing/FAIL/mismatch and false actual PASS; preserve original IDs/conditions |
OA groups augment, not replace 52 originals. Full P9.1/2 all variants; P9.3 separately authorized actual generation/lifecycle/protocol and external/owner validation, P9.4 actual pressure/residency/load times, P9.5 separately approved persistence/restore/migration.

## 4. Actual implementation checklist
- [ ] 4 child integrated source/CI/transfer, F02/F03/F04/F06 and 50 risk IDs/rights/SA/source delta recheck.
- [ ] implement manifest of all 62 groups, cases/variants, exact selectors/expected/scope, fake harness + evidence checks; no silent original condition reduction.
- [ ] run OA-01~10 representative and changed related mandatory minimum safety/contract/regression; verify prior child exact test evidence, rerun impacted/stale/failed/missing cases.
- [ ] actual test commands/count/exit/evidence, transfer registry, failure/unknown and approvals; SA-02/05 closure and index, SA-06 interface handoff.
- [ ] P3 actual SOURCE_VERIFIED acceptance (all 5 child), P4 plan evaluation/needed amendments; exact head CI/required checks/review/conflicts, merge non-force after documented basis, develop SHA/CI/delta and P4 READY check. P4 blocked if contract/source/approval required missing.
예정 Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, isolated tempdir, deterministic clock/barriers, 120s bound each. `python3 -m unittest discover -s tests/integration -p 'test_p3*acceptance.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_runtime*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_lifecycle*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_admission.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_orchestration*.py' -v`, contract selectors test_runtime*/test_lifecycle*/test_orchestration*/test_residency_policy.py, P2 reservation/release/RA and P1 relevant selectors, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. OA-02/04의 해당 독립 writer/crash case는 P3.1 temp SQLite/별도 connection·process/barrier 및 bounded join/reopen을 재사용하고 fake-only effect를 보존한다. Integration에서 tests/p3_acceptance.py의 manifest/집계/receipt 경로 자체를 호출하여 OA-10 empty/missing/duplicate/FAIL/skip/stale identity 부정을 검증한다. 임시 manifest/report 경로, actual entry 및 120s 외부 bound 명시; 별도 CLI 강제 아님. Actual exact selector/path/expected count/timeout and rc recorded; OA representative nonempty, all selected PASS, forbidden effect spies zero, existing related failures not waived. Full suite deferred P9, current NOT_RUN.

## 5. Acceptance, rights and rollback
[정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md), [자율 전환](../../../workflow/AUTONOMOUS-DEVELOPMENT.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md). All original F02/F03/F04/F06 and G1~G8 conditions retained, R09/G7, B01/B02/B03/B08 excluded, R-03 restore UNKNOWN. Existing risk REVIEW/NOT_RUN. P3 no second runtime authority, no multi-resident/actual privilege activation, optional integrations deferred. Record defect/effect/ownership and fix impacted source before actual acceptance; Git owned non-force revert only; actual DB migration/service/restore separate P8/P9 approval. Actual P3 TODO and P4 actual READY not granted by this plan. Next planning P0.8-5.4 P4.1 Native Gateway.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### 5R-2B1 구체 인계 (계획, 기존 TODO 유지)
[원본 계승·최소 보강 및 회귀](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P3-RUNTIME.md). 원 52+10 및 P1/P2 이관 유지. legacy boundary, durable ambiguity/ownership/lease/abort/member/TTL, no bypass 대표 회귀 및 P4 consume 계약 READY 평가. 시험/권리/실패 보존. 실제 착수 직전 선행 통합/CI/READY 및 source delta 대조.

## Phase 융합 수용 직접 연결 (GOV-04)
기존 마지막 종료 평가 체크에 [필수 융합 수용](../../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
