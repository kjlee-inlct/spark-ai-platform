# P9.4 — 성능·안정성 측정 실행 및 비교 계약 (계획)

[계획](implement_plan.md), [P9.1 결과 계약](../P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md), [P9.3 실기 계약](../P9.3-gb10-engine/GB10-EXECUTION-CONTRACT.md), [P6.1 측정](../../P6-lab/P6.1-benchmark/BENCHMARK-MEASUREMENT-CONTRACT.md), [P6.4 최적화](../../P6-lab/P6.4-optimizer/OPTIMIZER-CONTRACT.md), [P8.3](../../P8-release/P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md). SOURCE_ONLY; actual values TBD/BLOCKED, no approval or measurements.

## 1. 원 그룹 경로
[원 그룹 인덱스](../TRANSFER-GROUP-INDEX.md) major route P9.4: P8.3 HW-04/05/10/11/13/14/15/16 (8), P8.4 RA-10/11/12 (3). 11 explicit major-route groups. Supplemental routes below copied from original phase acceptance prose, slash/range abbreviations retain original meaning and owner; groups not variant/execution counts. P1 lacks explicit P9.4 supplemental list, review applicable owner variants at -6/-7. 
| 원 책임 / 근거 | 보충 P9.4 경로 |
|---|---|
| [P2](../../P2-resources/P2-PLAN-ACCEPTANCE.md) | MP-04/06/10, RL-03, RA-03/05 |
| [P3](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md) | LM-06/07/09, AQ-03/04/06/10/12, PT-05~10, OA-02/03/06 |
| [P4](../../P4-gateway/P4-PLAN-ACCEPTANCE.md) | NG-05/10~13, PA-13~17, OL-09~13/15, LGW-06/11~15, GA-06~09 |
| [P5](../../P5-registry/P5-PLAN-ACCEPTANCE.md) | IR-06~08/15, SI-02/03/09/13/14, FA-03/11~15, RA-03/06/07/11/12 |
| [P6](../../P6-lab/P6-PLAN-ACCEPTANCE.md) | BM-03/05~12/15~16/19~22, EV-01~02/15~17/20~21/23~24, AF-17~18, OP-01~04/08~10/12~15/21~22, LA-01~06/10/13 |
| [P7](../../P7-cockpit/P7-PLAN-ACCEPTANCE.md) | CT09/17~20, UI12~17/20/22~23, CL10~11/22~23, CA07~10/13 |
Exact counts/owner namespace of supplemental IDs reconciled against register; optional LGW only if adopted and rights, no PASS from exclusion. All 572 original groups retained. Additional variants from child contracts reviewed -6/-7, no silent omission or double count.

## 2. Approval, experimental design and budgets
Exact P9.3 verified candidate and authorized host, target generation, P3 lease/authority and P2 observations. Separate P9.4 approval for workload corpus/rights, actor/endpoint, request/data scope, allowed cache/clock state, experiment change axis, max requests/concurrency/context/output/time/queue, min headroom/free disk, max thermal/power/error, sampling interval/missing telemetry deadline, abort/recovery and expiry. Baseline/candidate IDs, expected SLO/quality and min samples/replicates declared before trials, not selected after results. Actual numerical budgets all TBD/BLOCKED until verified and approved; no arbitrary default or historical upstream performance as threshold. P6.1 examples 1/2/4/8 are planning only, not permitted ladder. No uncontrolled memory allocation, cache purge, forced hang or clock cap manipulation. If actual setup absent, separately approved prerequisite via P8/P9.5, not implicit install.
Lock immutable corpus/version/input bytes and item IDs, tokenizer/template/model/engine/image/recipe/quant/draft/PLE/KV/context/seed/sampling, endpoint route, actual token counts, planned and achieved arrival/concurrency, environment/clock/thermal/power/side workloads, observation method/overhead. Independent run IDs, same generation within run. Randomized/interleaved matched A/B order only if approved and safe; otherwise document order and confound. Cold model, cold prefix, warm prefix, warm model, ngram reuse strata distinct. No implicit flush; failed/unavailable cache proof UNKNOWN and comparison blocked if required. Repetition does not guarantee determinism; preserve all attempts and confidence/coverage.

## 3. Metric definitions and acceptance
Use P6.1 integer monotonic ns and verified counts, versioned units/formulas, same collector clock; no subtraction across unsynchronized clocks. Keep timestamps arrival/admit/send/first semantic/first visible/last token/protocol terminal/backend terminal separate.
| Metric | Definition / rejection |
|---|---|
| TTFT | first semantic arrival minus send; visible TTFT separately; heartbeat/framing/role-only not output |
| E2E | protocol terminal minus send for completed response; partial/timeouts separate |
| TPOT / exact decode TPS | actual matched token event times with N>=2: (last-first)/(N-1), inverse in tokens/s; coalesced streams only labeled estimate |
| ITL / prefill | actual adjacent token events; prefill tokens / engine prefill interval only with exact instrumentation; no TTFT proxy |
| paired delta | actual output-count difference / matched duration difference; estimate only; nonpositive/small/early stop/confounded delta invalid |
| aggregate | completed verified tokens / common measurement interval including failures; no sum of stream rates |
| percentile/coverage | nearest-rank p50/p95 per declared policy and N; median separately; all planned/admitted/attempted/complete/invalid/fail/timeout/cancel/skip/unknown counts; min sample threshold predeclared |
| quality | independent rubric/version, exact/verbose/wrong, tool/schema/JSON and unique canary; suspected contamination signal requires identity evidence, stop escalation |
| resources | single UMA accounting, observed sampled peak/min headroom, freshness/gaps, NVMe I/O/PLE mapping, actual thermal/power/throttle/clock/CPU/side loads; no double count or unsampled peak claim |
Baseline/candidate comparability includes same workload/rendered input, measurement definition, cache/arrival/concurrency, environment and grading except declared axis. Tokenizer differences: token rates not directly comparable; common workload E2E/quality or predeclared normalized measure. Missing required metric/drift/mixed generations -> INCOMPARABLE/UNKNOWN/PARTIAL, not zero. No average of percentiles or cherry picking. Guardrails quality/safety/latency/resource/error precede gain; no universal 10% goal. Optimizer suggestion only, separately approved activation.

## 4. Stage, command and stop boundaries
| Stage | Reviewed planned command or selector / gate |
|---|---|
| preflight | P9.3 read-only observations plus approved P2 telemetry collector; optional `nvidia-smi --query-gpu=temperature.gpu,power.draw,clocks.sm --format=csv,noheader` if supported; exact field/timeout preflight and missing UNKNOWN |
| manifest | proposed `python3 -m unittest discover -s tests/contract -p 'test_performance_trial_manifest.py' -v` (synthetic, isolated, 120s); actual paths verified at implementation |
| baseline | P6.1 typed workload through approved P4 port/P3 admission, serial canary and bounded warmup; separate run IDs |
| concurrency | approved closed-loop workers or open-loop offered rate, explicit queue/drop/achieved concurrency, advance only after valid terminal and limits |
| agent/quality | P6.2 approved owned workload, fixed turn tokens/context, independent grading; no external judge/provider by default |
| soak | predeclared duration/sampling/limits, periodic correctness and generation/lease checks, no forced OOM/driver hang; record leaks/trends and actual window |
| comparison | P6.4 proposal-only exact matched receipts, no auto stage/activate/restart |
| settle | P3 cancel/drain and actual backend terminal/release, P2 retained/unknown ledger, P8.2 separately approved restore if needed |
Read-only probe timeout proposed 15s subject to tool/host approval; actual request/stage/soak budgets mandatory before execution. No direct legacy bench script by default: bench.sh uses wall clock and usage-or-chunk fallback, matrix is two-call estimate with skipped invalid sample, agent --flush may mutate cache then measure fallback, systemone has external target/corpus. Preserve historical tools/conditions but approved typed runner or reviewed equivalent exact selectors only; no hidden direct backend, real service/clock/side-lane changes, external download/call or arbitrary credentials. Do not run bench scripts now.
On drift, telemetry deadline, pressure/headroom/thermal/power/queue/budget/quality/security violation or lost terminal, stop new work, scoped P3 cancel, observe release, preserve all receipts. No auto retry/reset/kill/evict/rollback; unknown-held blocks admission and escalation to operator. No arbitrary pressure injection. Actual restoration P9.5 boundary.
 
## 5. Evidence
Ledger binds source/tree, workload/spec, target/engine/recipe/generation, environment, approval, run/item/variant/attempt, exact command/env/timeout, expected/actual counts/events/metrics, quality rubric/results, telemetry samples and gaps, comparability decision, raw protected evidence digest, effects and abort/recovery. Historical FAIL immutable, rerun new attempt; changes invalidate affected evidence. P9.5 receives retained resources and recovery constraints; P9.6 exact final scope/affected rerun. Actual results NOT_RUN, operational certification NOT_CERTIFIED.

## P0.8-7 C9-B 측정 경계
C9-A synthetic runner guard 적용. 관측기/clock identity, resolution 및 measurement overhead/coverage를 사전 기록한다. flush 거절/미확인 cache, measurement drift, partial/invalid attempt는 원인과 함께 ledger 보존; 새 표본으로 대체하여 실패·분모 은폐 금지. 승인 만료/철회 시 새 부하 중지, 기존 승인된 bounded settlement만 수행하고 terminal/retained witness 또는 operator escalation 기록. [검증](../../P0.8-phase-closure/EXECUTION-VERIFICATION-P9-B.md).
