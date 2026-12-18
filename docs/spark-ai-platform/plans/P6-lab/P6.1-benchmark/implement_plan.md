# P6.1 — Benchmark 시험 체계

상태 TODO / P0.8-5.6 부분 A 계획. 입력 dc8fbab8fed3e5a8ff31195e440f02710dfc9057, PR #9 Draft, platform-ci 49736869820 SUCCESS. 선행 P5 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p6.1-benchmark, PR [P6.1] feat: Benchmark 시험 체계, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 경계
[상위 P6](../implement_plan.md), [측정 계약](BENCHMARK-MEASUREMENT-CONTRACT.md), [P5 수용](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P1 schema](../../P1-core/P1.1-recipe-schema/implement_plan.md), [P3 lifecycle](../../P3-orchestration/P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md), [P4 수용](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [RECIPE](../../../contracts/RECIPE.md), [ENGINE](../../../contracts/ENGINE.md), [RESOURCE](../../../contracts/RESOURCE.md), [C-09](../../../research/comparisons/BENCHMARK-COMPARISON.md), [SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [F08](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md).
고정 Workload와 정확한 recipe/model/engine/artifact/plan/generation, tokenizer/template/quant/draft/context/seed/cache/environment 및 요청별 관측을 묶는 reproducible run manifest. TTFT, visible TTFT, E2E, inter-token/decode/prefill/aggregate TPS, p50/p95, memory/headroom/thermal/concurrency, quality/error/contamination 및 완료/skip 구분. CPU/fake/local isolated harness, existing bench parity. P3 sole authority and P2 resource accounting; no automatic engine switch, clock cap, stop side lanes, cache clear, real GPU load, external data transmission, dataset download or package adoption. Actual measurements separately approved P9.3/4. P6.2 tool/agent eval consumes workload/evidence, P6.3/4 proposal-only.

## 2. 고정 소스 근거
현재 input tree nontruncated. Direct legacy source/test/doc 9 blobs and Studio 2 blobs (static only, no execution). [기존 비교](../../../research/comparisons/BENCHMARK-COMPARISON.md), [Studio](../../../research/repositories/SPARK-STUDIO-ANALYSIS.md).
| path / blob | 관측 및 설계 차이 |
|---|---|
| bench/bench.sh / c897737fc805b531ee91f6d67181971154e35884 | 108–203 usage or chunk fallback, wall clock first/last content/reasoning, greedy median excludes untimed/free prose; ngram first-run only, CPU contention warning; separate verified counts/timebase/cache strata, no chunk=token |
| bench/bench-matrix.sh / 3bb4a6c8bdc5152e65f907d1710bffb598305557 | 47–96 paired 80/680 max-token delta, warmup, low delta skip, JSON output; paired estimate only, cache/order confounding, no direct prefill/decode proof |
| bench/bench-systemone.py / e30cff5e5f176cd669f069b331e5b5f2f954857c | 435–510 resume by target/item/model name, explicit error, parallel calls and append; full digest-bound resume/lease and no raw sensitive log; 512–558 calibration/bootstrap declarations for later Eval |
| bench/conc-check.py / e0183c726acb08c638b79134da225fba8bb60b3c | 72–152 fixed seed/serial vs concurrent, exact/verbose/wrong/contaminated/exception; observed text collision is signal not proof, unique item/lease identity and all-attempt denominator |
| tests/test_bench_median.py / e75d41a83e87d33a8e862f46ffd09acaf8abc09a | 56–83 untimed excluded from numeric median, maintain legacy behavior but incomplete ≠ PASS |
| tests/test_bench_lane.py / 5ad56422cf8f346574c290ede0652ebd9ffef3e1 | 67–193 fake endpoint, CPU hog and ngram repeat semantics |
| tests/test_bench_systemone.py / 0c7cda1f7ac1825dfc94a54e8a4a09fd1051ea08 | 70–134 incomplete/mixed-model report refusal; preserve exact digest and completion evidence |
| dashboard/tests/test_benches_close_side_lanes.py / c01b8c0e6da765dfafcc8853249bf8466ae9a5ee | 23–55 legacy side lane closure assertions; P6 must not directly close other lanes, preserve existing path and require P3 approved transition for managed path |
| docs/BENCHMARKS.md / 3c870188b5e1cc0c8d0a0a35af03bb483042cb5d | 10–29 reported clock/cache/model/quant/effort/concurrency differences, 1285-line document not full measurement audit; no headline comparison as controlled trial |
| Studio bench.py / 83355cdf6e69645d25543cddce19173bd4247f83 | 22–164 stream timing, concurrency sweep and averages (function/selected lines), own measured scope |
| Studio benchy.py / 9a7d49982b240055ed6f6c068aad959d7a6bd5aa | 21–85 binary availability/run/concurrency declaration, external runner candidate only |
Studio pin 6062680394b43e487a175c55c877350929fad2b6; R04/R06 and D04/D05 conditional. Historical upstream reported numbers not local reproduction. No copying source/dataset; no actual dependency or binary selected. SA08-F02 original partial skip rc=0 warning and SA09-F08 load approval remain.

## 3. 예정 파일/순서
| 예정 경로 | 책임 |
|---|---|
| lab/__init__.py, lab/benchmark/__init__.py, lab/benchmark/workload.py, identity.py | pinned manifest, canonical digest via P1 identity primitives/domain separation, validation |
| lab/benchmark/runner.py, observations.py | bounded scheduling, injected P3/P4 request port and P2 observations, exact per-request lifecycle |
| lab/benchmark/metrics.py, comparison.py | typed timing/counts/statistics, comparability/delta and missing evidence |
| lab/benchmark/results.py, report.py | append-only receipt/attempt ledger, scoped resume and redacted export |
| tests/unit/test_benchmark_identity.py, test_benchmark_metrics.py, test_benchmark_comparison.py | pure metrics/golden/identity |
| tests/contract/test_benchmark_runner.py, tests/fixtures/p6/benchmark/ | synthetic stream/clock/lease/resources, failures and exact counts |
| 기존 필요 수정 | tests/test_layout.py — lab root 실제 생성 시 ROOT_DIRS에만 추가, 기존 ROLE/exact 검사 보존. |

- [ ] P5 source acceptance and F08/SA08/SA09 exact legacy delta; check rights and fixed approved workload sources.
- [ ] strict manifest/identity and workload/attempt/result records; separate SCOPE and evidence from metric value.
- [ ] isolated bounded runner, deterministic fake clock/stream/queue, P3/P4 exact admission and terminal, P2 observation binding; no direct execution.
- [ ] pure statistics/comparability, all-attempt counts, no chunk fallback, cache and quality strata, redacted receipt/resume.
- [ ] mandatory checks/CI/SA/P9, P6.2 Eval and P6.3/4 proposal handoff.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| BM-01 | canonical run/workload identity incl input bytes, generator seed, tokenizer/template and source pin | any semantic change alters appropriate digest |
| BM-02 | immutable recipe/model/engine/artifact/plan/generation, exact serving binding vs alias | stale/mismatched rejected, no re-resolution |
| BM-03 | workload schedule, sample IDs, prompt length actual tokens, output limits and sampling | no ambiguous defaults or requested=actual |
| BM-04 | synthetic/actual/upstream-reported separation, rights and source/dataset approval | blocked/no external sends |
| BM-05 | monotonic ns timestamps, first semantic/reasoning/visible content, SSE fragmentation | control/usage/heartbeat not first token |
| BM-06 | exact output count and tokenizer semantics, burst chunks, one/zero token, missing usage | unknown not chunk count or fabricated speed |
| BM-07 | TTFT/E2E/queue/service and prefill/decode measurement definitions, paired delta guard | nonpositive/ambiguous durations invalid |
| BM-08 | concurrency ladder, closed/open-loop profiles and aggregate common interval | sum counts / wall interval, not per-stream sum |
| BM-09 | warmup/cold/hot prefix/ngram/speculative and cache evidence | no mixed cache strata, no implicit flush |
| BM-10 | p50/p95/median/dispersion and small N, actual denominator | no empty/untimed sample as zero or PASS |
| BM-11 | P2 memory/available/headroom/pressure, units/freshness/UMA | no host+GPU double counting, UNKNOWN explicit |
| BM-12 | clock/power/thermal/side workload/driver/OS environment binding | mismatched/unknown comparison disallowed or scoped |
| BM-13 | P3 approval/budget/pin/reservation, no direct side-lane stop or unapproved load | denied path zero effects |
| BM-14 | timeout/cancel/partial stream/retry/late callback and backend settlement | UNKNOWN_HELD, no replay or freed credit |
| BM-15 | correctness, exact/verbose/wrong/contamination/error and denominator | separate quality/error, no inferred PASS |
| BM-16 | paired comparison identical controlled fields, explicit change axis, cross-tokenizer fairness | different workload/missing identity INCOMPARABLE |
| BM-17 | resume exact manifest/item/attempt and generation, mixed model and concurrent append | no duplicate or mixed identity success |
| BM-18 | redaction/export/secret refs/dataset rights and external endpoint policy | no raw prompt/key or unapproved upload |
| BM-19 | all attempt outcomes/skip/rc/empty selector and partial success | SA08-F02 no full PASS with skipped required sample |
| BM-20 | bounded matrix, resource/queue/pressure abort and safe settle | no unlimited retry, no automatic service change |
| BM-21 | legacy bench parity and historical upstream reporting limits | original fixtures unchanged, no measured claim |
| BM-22 | receipt/manifest and P6.2/3/4/P9 transfer, quality safety thresholds | exact evidence scope, no activation/certification |
BM22 groups; P9.1/2 all synthetic/contract variants, P9.3 separately approved exact engine/client/artifact, P9.4 actual workload/thermal/concurrency/quality/stability, P9.5 resume/recovery, P9.6 evidence. No real load under this plan. Minimum related tests + mandatory safety/negative/contract/regression remain, original IDs and FAIL retained. 
예정 Python 3.12 stdlib/tempdir/fake clock/localhost fake server; PYTHONDONTWRITEBYTECODE=1, 120s/command. `python3 -m unittest discover -s tests/unit -p 'test_benchmark*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_benchmark_runner.py' -v`, affected P1~P5 interfaces, `python3 tests/test_bench_median.py`, `python3 tests/test_bench_lane.py`, `python3 tests/test_bench_systemone.py`, `python3 -m unittest discover -s dashboard/tests -p 'test_benches_close_side_lanes.py' -v`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. Legacy test_bench_lane.py의 다수 child timeout=180s, test_bench_median.py child=120s 및 CPU hog observation을 고려하여 finite 외부 bound/실제 호출 수/selector를 기록(120s 초과 시 사유 명시); 신규 suite 120s 유지. 격리 CPU/HOME/env/fake endpoint/Docker shim/no egress/owned child cleanup 확인 없으면 BLOCKED. Script main/rc/실제 case coverage 확인, 빈 discovery 금지. BM05~10/16/19 golden은 unknown/token count mismatch/clock/p50 vs median/denominator를 포함. Inspect actual safe execution path and selector first; legacy actual bench scripts NOT_RUN, no production endpoint or data. Record SHA/env/command/rc/collected/executed/skip/expected/actual/scope/evidence. Nonempty mandatory PASS and forbidden-effect spies zero.

## 5. 위험/권리/수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [등록부](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md). SA08-F02 (skip vs PASS) → BM06/10/17/19/22; SA09-F08 (agent resume/load) → BM08/13/14/17/20; original REVIEW/NOT_RUN, P6.5 full trace. F08 R04 G1/G4/G5/G6, R06 G1/G2/G4/G6, R07 later P6.2~4, I02 G1/G6, D03 G2/G6, D04 G2/G4/G6, D05 G1/G2/G5/G6; B04 G4/G8, B06 G2/G8, B07 G2/G4/G8, B08 G2/G8 stay BLOCKED. Dataset/vendor/runner/artifact rights separate, no automatic copy/installation or actual benchmark. P5 R-03 G7/restore and YAML restrictions unchanged.
[정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). Acceptance: deterministic metric goldens, exact manifest/identity, explicit comparability/UNKNOWN and all-attempt evidence, no unsafe load/side effects, actual minimum checks/CI/SA/P9 ledger. Owned non-force revert; real runtime rollback P3 and P8/P9 separately. Next -5.6 부분 B P6.2 Tool/Agent Eval, P6 plan 1/5, P0.8 9/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B3 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P6-LAB.md): 기존 bench workload·median/matrix/SystemOne/concurrency regression KEEP. monotonic TTFT/ITL·exact usage와 approximate/untimed 분리, immutable RunSpec+P3 lease/P4 receipt·all attempts·matched env/cache/thermal. P1G-06 nontext unit 별도, legacy side lane closure를 managed 직접 stop으로 재사용 금지. BM22 유지. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
