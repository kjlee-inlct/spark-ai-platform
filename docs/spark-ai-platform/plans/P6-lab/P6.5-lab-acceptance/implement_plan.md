# P6.5 — AI Lab 통합 수용 및 P7 인계

상태 TODO / P0.8-5.6 부분 E 계획. 입력 272f60236089c0f61110aa616bdf7772015a27ad, PR #9 Draft, platform-ci 49774125618 SUCCESS(policy SUCCESS; unrelated jobs SKIPPED). 선행 P6.1~6.4 SOURCE_VERIFIED/통합 CI/READY. 예약 branch test/p6.5-lab-acceptance, PR [P6.5] test: AI Lab 수용 시험, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 경계
[상위](../implement_plan.md), [계획 수용](../P6-PLAN-ACCEPTANCE.md), [위험 추적](../P6-RISK-TRACE.md), [BM](../P6.1-benchmark/BENCHMARK-MEASUREMENT-CONTRACT.md), [EV](../P6.2-tool-agent-eval/TOOL-AGENT-EVAL-CONTRACT.md), [AF](../P6.3-auto-fix/AUTO-FIX-PROPOSAL-CONTRACT.md), [OP](../P6.4-optimizer/OPTIMIZER-CONTRACT.md), [P5 수용](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P3 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P2 수용](../../P2-resources/P2-PLAN-ACCEPTANCE.md), [P4 수용](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [P1 수용](../../P1-core/P1-PLAN-ACCEPTANCE.md).
BM22/EV24/AF22/OP22 원 조건 90개와 LA14 횡단 그룹, 통합 시험 자산 및 P9 이관. 앞선 고정 소스 검토 재사용; 4 child 원문 blob/시험 ID 정적 대조, 실제 실행 아님. 착수 전 exact SHA/SA08/09/F08/F09, 변화한 소스·권리만 재검토. Source acceptance is not actual quality/performance, production sandbox certification or operating approval. No real engine, GPU, external agent/provider/tool, model/dataset fetch, host diagnostics, system/service/config/cache change or actual recovery without separate approval.

## 2. 예정 시험 자산/환경
| 예정 경로 | 책임 |
|---|---|
| tests/p6_acceptance.py | 104 group ID/variant/selector/expected/actual/scope/rights/evidence/P9 destination manifest |
| tests/fixtures/p6/acceptance/ | synthetic identity/workload/events/token counts/rubrics/diagnosis/candidate/approval/lease/fault scripts |
| tests/integration/test_p6_measurement_acceptance.py | LA01~04, LA06, LA13 comparable BM/EV, evidence and quality |
| tests/integration/test_p6_proposal_acceptance.py | LA05~12 no-effect AF/OP, boundaries, cancellation/recovery |
| tests/integration/test_p6_lab_handoff.py | LA13~14 P7 scoped projection/P9 manifest |
| 선행 | P6.1~4 unit/contract, affected P1/P5 validator/registry, P2/P3/P4 port and inherited bench/agent safety tests |
Use actual changed P6 source, injected deterministic fake clock, receipts, mock tool broker and provider OFF/fake, owned temp workspace/DB, effect spies, controlled fault injection. No real generated code, arbitrary host process, network or credentials. P1/P5 actual isolated validator/read port where available, P2/P3/P4 fake authority/effect port, actual external execution deferred. Fake sandbox tests do not attest production isolation. Never silently substitute fake for actual variants.

## 3. 횡단 시험 명세 (NOT_RUN)
| ID | 원 조건 / 합격 | 개발 중 최소 대표 |
|---|---|---|
| LA-01 | Exact cross-phase identity P1/P5 immutable revision, model/artifact/engine/plan, P3 generation/lease; changed identity invalidates evidence | stale/mixed digest rejected |
| LA-02 | Pinned workload, tokenizer/template, input/output/sampling, cache/environment and quality rubric; no silent workload change | changed workload NOT_COMPARABLE |
| LA-03 | Monotonic metrics, exact token/terminal semantics, TTFT/visible TTFT/aggregate vs stream and complete denominator | chunk fallback or missing count not exact; partial not PASS |
| LA-04 | Strict tool/JSON/call identity, independent rubric, mock broker and isolated workspace | malformed/extra call or workspace escape denied |
| LA-05 | AF deterministic scoped redaction/classification, typed protected diff and P1/P5 independent validation | secret canary absent, unauthorized field rejected |
| LA-06 | OP matched evidence, predeclared objective/uncertainty and quality/resource guardrails | faster but quality regression rejected |
| LA-07 | P2 headroom/UMA/PLE/ATS/storage, P3 sole admission/one-use lease and exact P4 dispatch | no unauthorized load or direct engine calls |
| LA-08 | Provider OFF/fake; rights, dataset/runner/artifact provenance and consent; untrusted data treated as data | blocked or unknown rights, no real external send |
| LA-09 | No-effect proposal only; separate register/stage/activate/start/rollback approvals and P5 CAS | effect spies zero; no automatic promotion |
| LA-10 | Bounded attempts/candidates/turns/time/resources, duplicate/no-op/cycle and concurrency | no blind retries or hidden fallback |
| LA-11 | Cancel/disconnect/timeout and ambiguous receipt, exact reconcile and terminal release | UNKNOWN_HELD until P3/P2 proof |
| LA-12 | Failed trial and rollback recommendation with exact prior ref, ownership and verified READY | no auto restore or false READY |
| LA-13 | Immutable redacted all-attempt reports, failure/skip/unsupported, legacy regression and P7 role-scoped projections | no false PASS, no raw logs or UI direct effects |
| LA-14 | Manifest completeness, 90 original IDs + LA14, risk/rights/SA evidence and P9 variant transfer, P7 readiness | missing/empty/stale evidence blocks source acceptance |
LA14 신규; 원 90개 유지. Mandatory child safety/negative/contract/regression representatives and LA14 plus relevant LA cases during P6.5; complete harness variants P9.1/2, approved actual scope P9.3, matched performance/quality/stability P9.4, recovery P9.5, evidence P9.6. No skip-as-pass, no optional adoption or execution approval implied.

## 4. 실제 작업 체크리스트 및 명령
- [ ] P6.1~4 exact merged source/CI/receipts, SA08/09, F08/F09, 2 original risk IDs and rights gates.
- [ ] implement 104-group manifest and isolated fixtures, cross-phase identity/evidence/authority/quality/no-effect paths.
- [ ] run mandatory representative LA and affected BM/EV/AF/OP/P1~P5 safety tests; verify actual nonempty selectors and failure/rollback cases, resolve blocking defects.
- [ ] record exact SHA/command/env/selector/count/rc/expected/actual/scope/approval/rights/remaining reason, P9 ID+variant+destination ledger, SA analysis/index, P7 handoff.
- [ ] P6 SOURCE_VERIFIED only after required checks, evaluate P7 READY/CHANGE_REQUIRED/BLOCKED; same-PR merge basis before merge, exact CI/review/conflict, post-merge develop SHA/CI/delta and P7 READY before actual P7.1.
예정 Python 3.12 stdlib, tempdir/fake ports, PYTHONDONTWRITEBYTECODE=1, 120s per command. `python3 -m unittest discover -s tests/integration -p 'test_p6*acceptance.py' -v`, `python3 -m unittest discover -s tests/integration -p 'test_p6_lab_handoff.py' -v`, affected `tests/unit` and `tests/contract` selectors defined in P6.1~4 plans, `python3 tests/test_engine_health_no_generation.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. Integration에서 tests/p6_acceptance.py manifest/receipt/집계 자체를 호출하여 LA14 empty/missing/duplicate/FAIL/skip/stale/rights/scope/actual-vs-fake 부정을 검증. LA13~14 test_p6_lab_handoff.py 별도 selector 필수. 임시 manifest/report, actual entry/count 및 finite bound 명시; 별도 CLI 강제 아님. Verify paths/safe scope and exact affected legacy tests at implementation; all prospective NOT_RUN. No empty selector PASS.

## 5. 수용·복구·인계
[정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md), [시험](../../../workflow/TESTING-STANDARD.md), [Git](../../../workflow/GIT-WORKFLOW.md), [자율 전환](../../../workflow/AUTONOMOUS-DEVELOPMENT.md), [위험](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md). SA08-F02 and SA09-F08 original REVIEW/NOT_RUN retained; F08/F09 candidate/rights gate unchanged, R-03 G7/restore/YAML restrictions retained. P7 consumes redacted immutable report/status/error/attempt/receipt and proposal recommendation, never raw credentials/logs or direct execution. Explicit control intents/role/CSRF and separate P5/P3 authority, no auto resume/activate/rollback or result promotion; P7 SA09-F08 joint responsibility. Owned non-force Git revert only; operational restore separate P5/P3/P8/P9. Plan acceptance -5.6 only; actual P6 TODO and P7 not activated.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
R01-DELTA-04: LA-11/13/14: bounded log wait는 cancel/close/lease release와 독립 assertion으로 분리. fake log 발생 또는 transport 종료만으로 terminal/release PASS 금지, timeout/partial retained. 기존 CI 정책/G1/G6 유지, 외부 시험 포팅 미승인. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

## 5R-2B3 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P6-LAB.md): BM22+EV24+AF22+OP22+LA14=104 및 모든 variants 유지. 기존 harness 우선, isolated real validator/read port 및 deterministic fake authority/broker, no actual load/worker/provider; log/EOF와 terminal/release 독립, P7 read-only redacted receipt 및 P9 exact evidence handoff. 실제 TODO, 선행·원 체크박스·수용 조건 불변.

## Phase 융합 수용 직접 연결 (GOV-04)
기존 마지막 종료 평가 체크에 [필수 융합 수용](../../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
