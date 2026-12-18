# P9.4 — 승인된 성능·품질·안정성 집중 검증

상태 TODO / P0.8-5.9 부분 D 계획. 입력 b04956feb834c84250e508c98c9944dd0be40c07, PR #9 Draft, platform-ci 49894667913 SUCCESS. 실제 선행 P9.3 해당 범위 VERIFIED/통합 CI/READY. 예약 branch test/p9.4-performance-stability, base develop, PR [P9.4] test: 성능 및 안정성 시험. SOURCE_ONLY; 실제 branch, benchmark, GPU 부하, 외부 호출, cache/clock 변경 및 시험 NOT_RUN.

## 1. 목표 및 범위
[상위](../implement_plan.md), [P9.3](../P9.3-gb10-engine/implement_plan.md), [실기 계약](../P9.3-gb10-engine/GB10-EXECUTION-CONTRACT.md), [측정 실행 계약](PERFORMANCE-STABILITY-CONTRACT.md), [BM 측정 원 계약](../../P6-lab/P6.1-benchmark/BENCHMARK-MEASUREMENT-CONTRACT.md), [OP 계약](../../P6-lab/P6.4-optimizer/OPTIMIZER-CONTRACT.md), [P8.3](../../P8-release/P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md). Actual workload/quality/performance/stability only after separately approved exact GB10 and function scope. Preserve original 572 groups and VL16/IV22/GV22; use P2 resource/P3 authority/P4 bounded gateway/P6 measurement and P7 typed projection. No tuning, auto switch, real agent/provider/dataset, cache flush, clock change, service stop or destructive pressure without separate scope. P9.5 full installation/recovery, P9.6 final evidence independent.

## 2. 고정 project source 및 원 분석
8 distinct project blobs inspected at selected lines, not proof of upstream origin or actual local measurement.
| 고정 경로 / blob | 관측 및 계획 적용 |
|---|---|
| [bench/bench.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/b04956feb834c84250e508c98c9944dd0be40c07/bench/bench.sh#L1-L203) / c897737fc805b531ee91f6d67181971154e35884 | Health and model alias, CPU contention, workload strata, wall clock and usage-or-chunk fallback; no missing token counts or excluded samples treated as success. |
| [bench/bench-matrix.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/b04956feb834c84250e508c98c9944dd0be40c07/bench/bench-matrix.sh#L1-L96) / 3bb4a6c8bdc5152e65f907d1710bffb598305557 | Fixed battery, wall-clock two-call delta, warmup and invalid samples; estimate not engine decode rate, comparable only with controlled inputs. |
| [bench/conc-check.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/b04956feb834c84250e508c98c9944dd0be40c07/bench/conc-check.py#L72-L152) / e0183c726acb08c638b79134da225fba8bb60b3c | Serial vs concurrent, seeded filler, exact/verbose/wrong/contamination/error; preserve all attempts and confirm contamination with unique identity. |
| [bench/bench-agent.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/b04956feb834c84250e508c98c9944dd0be40c07/bench/bench-agent.py#L102-L242) / f501c39918d4be221ac4d28acea0651727bfa161 | Pinned turn work, wall clock, partial exit and optional flush with fallback; no unapproved cache mutation or mislabeled cold run. |
| [bench/bench-systemone.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/b04956feb834c84250e508c98c9944dd0be40c07/bench/bench-systemone.py#L1-L85) / e30cff5e5f176cd669f069b331e5b5f2f954857c | Local/hosted targets, third-party corpus and resumption; external endpoint and data rights independent. |
| [tests/test_bench_median.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/b04956feb834c84250e508c98c9944dd0be40c07/tests/test_bench_median.py#L1-L85) / e75d41a83e87d33a8e862f46ffd09acaf8abc09a | Synthetic omitted invalid timing; report denominator and excluded cases. |
| [tests/test_bench_agent_exits.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/b04956feb834c84250e508c98c9944dd0be40c07/tests/test_bench_agent_exits.py#L1-L70) / d8faf35169759ff2560553ac97296616798a4155 | Fake timeout/disconnect and incomplete loop exit; no real load proof. |
| [tests/test_gpu_clock_removal.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/b04956feb834c84250e508c98c9944dd0be40c07/tests/test_gpu_clock_removal.py#L1-L75) / 57700b09cd10fd12e8c203b3eacfa1ef91a2233c | Clock cap ownership and approved restoration; no generic cap reset. |
[SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA-09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [C-09](../../../research/comparisons/BENCHMARK-COMPARISON.md), [원본 연결 요구](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). -6/-7 original repo/commit/path/blob/range and semantic trace. Legacy behavior differences are source observations, not proven defects of future implementation.

## 3. 실제 실행 순서
- [ ] Exact P9.3 accepted identity/functional receipts, P1~P8 actual owner variants and P9.4 route matrix, rights and approval. Lock versioned workload, baseline/candidate, metric definitions, grading and limits before actual run.
- [ ] Observe authorized baseline and cache/thermal/power/clock/side workloads, resource admission, known recovery generation. Reject missing required metrics, unknown limits and incomparable trial.
- [ ] Serial correctness with owned synthetic canaries, bounded warmup/measurement and cache strata, then separately approved concurrency ladder and agent/quality workloads. Only advance after safety and correctness; no forced stress or actual OOM.
- [ ] Execute matched repetitions and approved soak with monitoring and bounded pressure. Capture all attempt outcomes, monotonic events, actual token and request counts, P2 resource and P3 terminal evidence. Partial/unknown distinct, no silent retry.
- [ ] Compare only controlled dimensions; quality, error, latency and resource guardrails first, TPS alone not acceptance. P6 optimizer remains proposal-only, no actual automatic activation. Document failure/impact/fix and approved reruns.
- [ ] Preserve exact result ledger and protected evidence, known retained resources/abort/recovery; P9.5 and P9.6 handoff. Actual approved operator recovery only; owned non-force Git correction. No release.
Proposed logical assets: versioned performance trial/workload manifest, measurement/quality/resource ledger, tests/contract/test_performance_trial_manifest.py (synthetic only), reviewed actual command manifests bound to P6/P3/P4 interfaces. No new executable in P0.8. Exact future selectors and limits confirmed at actual start.

## 4. PV24 신규 검증 그룹 (NOT_RUN)
| ID | 조건 | 부정/차단 |
|---|---|---|
| PV-01 | candidate and accepted P9.3 functional identity | stale/changed identity or unresolved required evidence blocks |
| PV-02 | scope-bound load and resource approval | unknown limit/expired approval denies scheduling |
| PV-03 | immutable workload, corpus and grading rights | unapproved corpus/provider or changed digest blocks |
| PV-04 | actual tokenization and sampling settings | requested counts not actual; no hidden work shrink |
| PV-05 | monotonic timing and clock resolution | wall-clock jumps, mixed clock domains invalid |
| PV-06 | semantic/visible TTFT and E2E | heartbeat/role-only/partial not valid completion |
| PV-07 | TPOT/ITL/decode and prefill definitions | chunk count not tokens; unsupported exact rate stays unknown |
| PV-08 | two-call delta and common-interval aggregate | nonpositive/confounded delta or summed per-stream rate invalid |
| PV-09 | all-attempt counts and percentile/replicate rules | excluded/timeout/skip not silently removed |
| PV-10 | cold/warm/prefix/ngram cache strata | unknown cache not labeled cold; no implicit flush |
| PV-11 | serial correctness baseline and canary | wrong/corrupt/cross-request result stops escalation |
| PV-12 | closed/open-loop bounded concurrency ladder | offered vs achieved load and queue bounds |
| PV-13 | agent multi-turn pinned work | unequal/partial loop not matched comparison |
| PV-14 | quality/tool/JSON independent rubric | speed gain cannot waive quality and safety |
| PV-15 | UMA peak/headroom and reserve/release | no overlapping host+GPU addition, sampled peak only |
| PV-16 | PLE/ATS/NVMe actual storage observations | missing mapping or unapproved copy/pressure blocks |
| PV-17 | thermal/power/clock/CPU/side workloads | missing telemetry or drift invalidates required metric |
| PV-18 | bounded soak and resource trend | no forced OOM, leak or uncontrolled restart |
| PV-19 | queue/fairness/TTL/lease and stable generation | late/duplicate/unknown terminal blocks further load |
| PV-20 | gateway/parser/DB/UI/CLI overhead | match request/workload and route; no external fallback |
| PV-21 | paired baseline/candidate comparison | incomparable or insufficient evidence not improvement |
| PV-22 | optimizer recommendation only | no automatic activation, tuning or rollback |
| PV-23 | abort/recovery and retained resource witness | limit breach stops new work, owner-only settlement |
| PV-24 | exact evidence and P9.5/6 handoff | partial/fail history retained, no release certification |
PV24 separate from original group counts. [측정 실행 계약](PERFORMANCE-STABILITY-CONTRACT.md) binds original route, metric/command/approval and stop conditions.

## 5. 수용
All applicable original and PV variants accepted on exact candidate and authorized environment; required metric/quality/terminal evidence present, no unresolved required failure, unsafe effect or unjustified exclusion. Thresholds from approved product/workload, never historical numbers or universal gain. Unknown/partial/unapproved = BLOCKED or NOT_RUN, not PASS. [위험](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md). All 88 risks/24 candidates and rights including R-03 G7/restore UNKNOWN, SA08-F02/SA09-F08, B04/B06/B07/B08 unchanged. Actual P9.5 READY requires accepted applicable scope and exact integrated CI; separate install/recovery approval. Next P9.5 plan, -5.9 unchecked, actual NOT_RUN/NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md): 기존 bench/eval/clock ownership regression and P6 exact workload/receipt/order/cache/thermal/quality/error/all attempts. Approximate vs verified metrics, no auto optimizer/cache reset/clock reset, restore and limits separate approved. PV24 및 원 variants, actual NOT_RUN. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
