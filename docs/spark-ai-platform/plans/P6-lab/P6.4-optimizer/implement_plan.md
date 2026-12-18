# P6.4 — Proposal-only Optimizer 상세 실행 계획

상태 TODO / P0.8-5.6 부분 D 계획. 입력 318dd5be310e1482193f3e62cf74edc6fcffe386, PR #9 Draft, platform-ci 49761866001 SUCCESS(policy SUCCESS; history-evidence/p03-runner-probe SKIPPED). 선행 P6.3 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p6.4-optimizer, PR [P6.4] feat: 성능 최적화, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목적 및 경계
[상위](../implement_plan.md), [최적화 계약](OPTIMIZER-CONTRACT.md), [BM](../P6.1-benchmark/BENCHMARK-MEASUREMENT-CONTRACT.md), [EV](../P6.2-tool-agent-eval/TOOL-AGENT-EVAL-CONTRACT.md), [AF](../P6.3-auto-fix/AUTO-FIX-PROPOSAL-CONTRACT.md), [P5 Forge](../../P5-registry/P5.3-recipe-forge/FORGE-ACTIVATION-CONTRACT.md), [P3 lifecycle](../../P3-orchestration/P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md), [P2 memory](../../P2-resources/P2.2-memory-policy/MEMORY-POLICY-CONTRACT.md), [P2 예약](../../P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md), [C-08](../../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C-09](../../../research/comparisons/BENCHMARK-COMPARISON.md).
정상 serving의 정확한 baseline 증거를 입력으로 engine-specific typed 후보와 비교 결과/권고만 생성. 품질·안전·workload·SLO 불변 조건 우선, 단일 TPS 순위나 10% 목표로 자동 활성화 금지. P1 validator/P5 proposal-only, P3 sole authority/P2 reservation. 실제 실험의 register/stage/activate/start/stop/rollback 승인 분리, 후보별 exact scope와 독립 비교; P6은 catalog/runtime/source/config/cache 변경, 실제 외부 agent, GPU, tune/build/download를 직접 수행하지 않는다. 실제 성능·품질 증명은 P9.4 및 별도 승인. 지원 미확인 engine/backend/parameter는 명시 UNSUPPORTED, 기존 P1 범위 확장 아님.

## 2. 고정 소스 근거 (정적 확인)
R-02 Studio pin 6062680394b43e487a175c55c877350929fad2b6; 5개 distinct blob의 지정 구간 재확인. [R-02](../../../research/repositories/SPARK-STUDIO-ANALYSIS.md). 기존 BM/EV/AF 근거 재사용, 수치/튜닝값은 upstream 관측 또는 가설일 뿐.
| 경로 / blob | 관측 / 신규 경계 |
|---|---|
| [server.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/server.py) / 0c79b978202f13e216a42eb00d53d4166e4c2152 | L1778–2015: default margin 10%, runs=2/max_tokens=256, tries clamp 1–4, SSE GET, upsert/start/force stop/fastest restore. disconnect는 generator return, 최종 restore launch 후 READY 재확인 없음. 신규 scope/terminal proof, no direct effects, no auto winner |
| [agents.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py) / d73223a4f09c68549261da63eb4dbb8be3a8e75f | L96–125/161–180/220–241: backend/KV dtype/batch/context/memory/cache/quant/env tuning hints. 모델·품질·context 변경 trade-off와 권리 및 version/capability gate; 숫자/flag 기본값 채택 안 함 |
| [bench.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/bench.py) / 83355cdf6e69645d25543cddce19173bd4247f83 | L1–130: wall clock, chunk fallback, usage override, partial concurrency; P6.1 exact monotonic/tokens/coverage/terminal, incomplete not comparable |
| [recipe_guard.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recipe_guard.py) / 9c456d049c6d5433087a1841afff50ec49357f18 | L121–203: snapshots/prune/overwrite restore. P5 immutable prior ref/new epoch and P3 reconcile; no direct restore/prune |
| [README.md](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/README.md) / d6c58b18aa4417d32d9e89285ffbc652cb5caef4 | L60/555–556/966: hands-free optimize/10% early victory; UPSTREAM_REPORTED not reproduced; replace with configurable predeclared objective and recommendation-only |
5 pinned blob; no source copied, provider dependency/engine flags not adopted. R07/I02/D03 conditional, B06 BLOCKED.

## 3. 예정 구현 및 순서
| 예정 파일(논리 경로) | 책임 |
|---|---|
| lab/optimizer/__init__.py, lab/optimizer/policy.py, candidates.py | versioned typed allowlist, objective and budget, deterministic candidates and dedupe; reuse AF redactor and P1/P5 validators |
| lab/optimizer/comparison.py, ranking.py | BM/EV immutable manifests, comparability, paired confidence/uncertainty, guardrail and deterministic ordering |
| lab/optimizer/trials.py, report.py | no-effect trial intents, scoped receipt and terminal/reconcile ledger, recommendation/result export |
| tests/unit/test_optimizer_policy.py, test_optimizer_comparison.py, test_optimizer_ranking.py | synthetic inputs, stale/quality/confidence/budget/guardrail cases |
| tests/contract/test_optimizer_boundary.py, tests/fixtures/p6/optimizer/ | injected fake ports, isolated trial evidence, cancel/recovery/forbidden effect spies |
- [ ] P6.3 integration/CI/READY; current exact SHA F08/F09/SA08/09, pinned delta, P1–P5 contracts and rights review.
- [ ] Define immutable objective, workload/quality/SLO and environment comparability, engine allowlist and typed candidate proposal.
- [ ] Implement deterministic bounded search and optional OFF/fake provider, compare complete independent BM/EV evidence, rank feasible candidates only.
- [ ] Trial request is proposal/intent; authorized P3/P2/P5 path external to optimizer; exact terminal/reconcile ledger, prior refs and recovery recommendation.
- [ ] Mandatory related tests/CI/SA/P9 ledger and P6.5 handoff.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| OP-01 | baseline exact recipe/model/engine/artifact/plan/generation/lease and healthy receipt | stale/unknown baseline rejected |
| OP-02 | objective version, metric/units/direction/min gain, fixed sample design and SLO | invalid/undefined objective rejects |
| OP-03 | workload/template/tokenizer/seed/concurrency/context/output limit equal | workload shrink NOT_COMPARABLE |
| OP-04 | environment/cache/thermal/power/traffic and sequence controlled | interference or unknown rejects |
| OP-05 | candidate typed engine/version capability and allowed parameter ranges | incompatible flag rejects |
| OP-06 | protected model/quant/draft/parser/identity/security fields and expected old value | unapproved semantic change rejects |
| OP-07 | P1 validation and P5 immutable proposal lineage, pinned artifacts | no hidden defaults/substitution |
| OP-08 | P2 UMA/PLE/ATS/storage/headroom pressure and reservation bounds | resource guardrail rejects |
| OP-09 | explicit budget max candidates/repetitions/time/resources/attempt | exhaustion no further intent |
| OP-10 | deterministic candidate dedup/order, no-op/cycle handling | repeated candidate no trial |
| OP-11 | optional provider OFF/fake, scoped redaction and strict typed result | no CLI/raw commands/external send |
| OP-12 | independent matched BM samples, exact token/clock/coverage/terminal proof | skipped/partial/error not comparable |
| OP-13 | predeclared paired uncertainty and minimum effect | noisy point estimate not winner |
| OP-14 | EV quality/tool/JSON/accuracy and error/TTFT/memory SLO | faster but regression REJECTED |
| OP-15 | valid baseline/candidate gain calculation and stable tie handling | no zero divide/NaN or false improvement |
| OP-16 | proposal-only trial intent, separate registration/staging/launch approval | forbidden-effect spies zero |
| OP-17 | P3 one-use authority/lease and P2 exact reservation | no direct load/side-lane stop |
| OP-18 | cancel/disconnect/timeout/unknown terminal and no blind replay | reconcile, no retry until proof |
| OP-19 | failed trial/rollback prior exact refs and verified readiness, separate authority | no auto restore/false READY |
| OP-20 | concurrent/stale scope/changed generation/CAS and evidence invalidation | retain attempts, reject old recommendation |
| OP-21 | redacted immutable report all outcomes and no implicit V-level promotion | no cherry-picking or false PASS |
| OP-22 | P6.5/P7/P9 handoff and independent confirmation | no auto activate, deferred IDs preserved |
OP22 + existing BM22/EV24/AF22 = 90 groups. P9.1/2 complete synthetic and contract variants; P9.3 separately approved runtime/provider/GB10; P9.4 actual matched performance/quality/stability; P9.5 recovery; P9.6 evidence. Implementation mandatory minimum relevant safety/negative/contract/regression checks and exact platform-ci.
예정 Python 3.12 stdlib, fake clocks/evidence/ports, tempdir, 120s per command. `python3 -m unittest discover -s tests/unit -p 'test_optimizer*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_optimizer_boundary.py' -v`, changed AF/BM/EV/P5 contracts, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. OP12~15 대표는 동일 paired workload/quality, missing/partial/insufficient sample 및 predeclared uncertainty/minimum effect의 negative를 확인; noisy gain만으로 winner 금지. 신규 suite PYTHONDONTWRITEBYTECODE=1. Confirm actual paths/selectors and scope; nonempty cases, exact SHA/env/command/rc/count/expected/actual and forbidden-effect spies zero. Actual product tests NOT_RUN.

## 5. 위험·권리·수용
[위험 등록부](../../../audits/RISK-REGISTER.md), [이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [F08/F09](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [G1~8](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md). SA08-F02→OP12/13/14/21/22; SA09-F08→OP16~20; original REVIEW/NOT_RUN. F08 R04/R06/R07/I02/D03/D04/D05 and B04/B06/B07/B08, F09 R07/I02/D03/B06 retain original gates, no external source or execution adopted. P5 R-03/G7/restore/YAML unchanged. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md).
Acceptance: pinned objective/identity, comparable evidence, typed policy/candidate, quality/resource/authority fail-closed, bounded no-effect recommendation, terminal and rollback handoff, mandatory checks/CI/SA/P9 ledger. Owned non-force Git revert only; operational restoration P5/P3/P8/P9 authority. Next P6.5 Lab acceptance, P6 4/5(90 groups), P0.8 9/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B3 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P6-LAB.md): 기존 BM/EV receipts·Studio optimizer의 matched trial 개념만 ADAPT. exact digest/units/quality/resource/coverage/uncertainty, controlled axes/order/cache/thermal, fail/partial/incomparable retained. P3/P5 separately approved trial, recommendation-only/no auto winner activate/restore/prune. OP22 유지. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
