# P0.8-7 C6 — P6 실행 가능성 검증

상태 REVIEWED_WITH_LIMITATIONS (정적 계획 검토 P6 5/5, C 누적 27/41). 입력 94fb4e639dbd19bd082d2ac717f312abbba2f214, PR #9 Draft, platform-ci 49980215148 SUCCESS (exact head). [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [C5](EXECUTION-VERIFICATION-P5.md), [B6 원본](SOURCE-VERIFICATION-P6.md), [P6 수용](../P6-lab/P6-PLAN-ACCEPTANCE.md). recursive tree truncated=false, 5 child 계획/4 상세 계약/기존 회귀 후보/P9 등록부 대조. 제품/fixture/실측/외부 provider/agent NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 경로 및 책임

| Child / 선행 | 신규 예정 경로 / 현재 존재 | 책임 |
|---|---:|---|
| [P6.1](../P6-lab/P6.1-benchmark/implement_plan.md) / P5 통합·READY | 15 / 0 | benchmark identity/runner/metrics/report, package 2 |
| [P6.2](../P6-lab/P6.2-tool-agent-eval/implement_plan.md) / P6.1 | 17 / 0 | Eval/rubric/mock broker/workspace, package 1 |
| [P6.3](../P6-lab/P6.3-auto-fix/implement_plan.md) / P6.2 | 15 / 0 | redacted evidence/rules/proposal, package 1 |
| [P6.4](../P6-lab/P6.4-optimizer/implement_plan.md) / P6.3 | 12 / 0 | bounded comparison/recommendation, package 1 |
| [P6.5](../P6-lab/P6.5-lab-acceptance/implement_plan.md) / P6.4 | 5 / 0 | test-only harness/integration/manifest |

59+package 5 = 64 경로(59 파일/5 fixture 디렉터리), 모두 부재. P1~5 선행 실제 ports/types/identity 확인 필요. P6.2는 BM metrics/identity 및 P4 protocol semantics, P6.3은 EV/BM receipts와 P5 proposal validator, P6.4는 AF redactor/provider boundary와 BM/EV comparison 재사용. 별도 canonical recipe digest/engine writer/authority/production sandbox 생성 아님.

- P6.1: `lab/__init__.py`, `lab/benchmark/__init__.py`, `lab/benchmark/workload.py`, `lab/benchmark/identity.py`, `lab/benchmark/runner.py`, `lab/benchmark/observations.py`, `lab/benchmark/metrics.py`, `lab/benchmark/comparison.py`, `lab/benchmark/results.py`, `lab/benchmark/report.py`, `tests/unit/test_benchmark_identity.py`, `tests/unit/test_benchmark_metrics.py`, `tests/unit/test_benchmark_comparison.py`, `tests/contract/test_benchmark_runner.py`, `tests/fixtures/p6/benchmark`
- P6.2: `lab/eval/__init__.py`, `lab/eval/spec.py`, `lab/eval/cases.py`, `lab/eval/scoring.py`, `lab/eval/tool_calls.py`, `lab/eval/structured.py`, `lab/eval/agent.py`, `lab/eval/mock_tools.py`, `lab/eval/workspace.py`, `lab/eval/quality.py`, `lab/eval/verifier.py`, `lab/eval/report.py`, `tests/unit/test_tool_eval.py`, `tests/unit/test_agent_eval.py`, `tests/unit/test_quality_eval.py`, `tests/contract/test_eval_isolation.py`, `tests/fixtures/p6/eval`
- P6.3: `lab/autofix/__init__.py`, `lab/autofix/evidence.py`, `lab/autofix/redact.py`, `lab/autofix/classifier.py`, `lab/autofix/rules.py`, `lab/autofix/proposal.py`, `lab/autofix/policy.py`, `lab/autofix/provider.py`, `lab/autofix/attempts.py`, `lab/autofix/report.py`, `tests/unit/test_autofix_evidence.py`, `tests/unit/test_autofix_rules.py`, `tests/unit/test_autofix_proposal.py`, `tests/contract/test_autofix_boundary.py`, `tests/fixtures/p6/autofix`
- P6.4: `lab/optimizer/__init__.py`, `lab/optimizer/policy.py`, `lab/optimizer/candidates.py`, `lab/optimizer/comparison.py`, `lab/optimizer/ranking.py`, `lab/optimizer/trials.py`, `lab/optimizer/report.py`, `tests/unit/test_optimizer_policy.py`, `tests/unit/test_optimizer_comparison.py`, `tests/unit/test_optimizer_ranking.py`, `tests/contract/test_optimizer_boundary.py`, `tests/fixtures/p6/optimizer`
- P6.5: `tests/p6_acceptance.py`, `tests/fixtures/p6/acceptance`, `tests/integration/test_p6_measurement_acceptance.py`, `tests/integration/test_p6_proposal_acceptance.py`, `tests/integration/test_p6_lab_handoff.py`

기존 project 경로 20/20:
- `bench/bench.sh` — blob c897737fc805b531ee91f6d67181971154e35884
- `bench/bench-matrix.sh` — blob 3bb4a6c8bdc5152e65f907d1710bffb598305557
- `bench/bench-systemone.py` — blob e30cff5e5f176cd669f069b331e5b5f2f954857c
- `bench/conc-check.py` — blob e0183c726acb08c638b79134da225fba8bb60b3c
- `bench/bench-agent.py` — blob f501c39918d4be221ac4d28acea0651727bfa161
- `bench/evals/humaneval.py` — blob cab7596110d7d057724e31fbbd1bd1a059840605
- `bench/evals/mmlu.py` — blob 7388244bb812990a3e87ef41356d9fdd146e1f0c
- `bench/evals/README.md` — blob f69522ec44683bf7ed0f8a185b950a9ba8ac2e75
- `docs/BENCHMARKS.md` — blob 3c870188b5e1cc0c8d0a0a35af03bb483042cb5d
- `dashboard/tests/test_benches_close_side_lanes.py` — blob c01b8c0e6da765dfafcc8853249bf8466ae9a5ee
- `tests/test_bench_median.py` — blob e75d41a83e87d33a8e862f46ffd09acaf8abc09a
- `tests/test_bench_lane.py` — blob 5ad56422cf8f346574c290ede0652ebd9ffef3e1
- `tests/test_bench_systemone.py` — blob 0c7cda1f7ac1825dfc94a54e8a4a09fd1051ea08
- `tests/test_eval_drivers.py` — blob 5c6e06f19012a0868dc41a6602b52ce071929173
- `tests/test_bench_agent_exits.py` — blob d8faf35169759ff2560553ac97296616798a4155
- `tests/test_bench_agent_slope.py` — blob 19db9a1025b44e300ed4a8ea14a03c87037cfdf1
- `tests/test_engine_health_no_generation.py` — blob 36d185de832c1a444cc2693a27faf42fb4f94951
- `tests/test_layout.py` — blob bfa3409f34da9f6624ca4d23babb0ca2863c7728
- `tests/test_platform_ci.py` — blob 365c0fbe91c0a57d949a531ea37d475f731a5af8
- `tools/platform_ci.py` — blob a74bd42c07d7979cc1b7d9d1ffc0a096ee514002

Studio 등 외부 근거는 B6 및 기존 4 child 고정 source/권리 기록 재사용; 이번 C6 외부 원본 재조회/코드·시험 복사/실행 없음.

## 2. 명령·환경·fixture·기대

공통 격리 repo root Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, owned tempdir/fake clock/ports/receipt/broker, no real model/engine/GPU/provider/dataset/credentials/host diagnostic. 신규 suite 각 120s 외부 bound. C1~5 guards: actual selector/count/rc/expected/actual/SHA/environment/evidence, exact base, nonempty mandatory cases, no skip-as-pass. Legacy script entry는 unittest discover가 아니라 직접 python script인 경우 포함; affected legacy safe regression은 기존 scope 및 내부 timeout과 맞춘 finite bound 필요(C6-02).

| Child | 예정 선택 명령 | 최소 검증과 원 조건 |
|---|---|---|
| P6.1 | unit test_benchmark*, contract test_benchmark_runner.py, P1~5 relevant; legacy test_bench_median/lane/systemone, dashboard test_benches_close_side_lanes | BM01~22 대표, exact identity/monotonic/semantic-vs-visible TTFT/verified token count/aggregate/common interval/cache/UMA/freshness/all-attempt coverage/compare/receipt |
| P6.2 | unit test_*eval.py, contract test_eval_isolation.py; P6.1/P4/P5; test_eval_drivers, test_bench_agent_exits/slope | EV01~24 대표, strict whole JSON, every call/correlation, bounded mock broker/workspace/trusted verifier, no execution, rubric/coverage/error distinct |
| P6.3 | unit test_autofix*, contract test_autofix_boundary.py, P5/BM/EV; test_engine_health_no_generation | AF01~22 대표, evidence scope/freshness, redaction before serialization, protected diff, provider OFF, no direct effect, separate approvals/no retry on ambiguity |
| P6.4 | unit test_optimizer*, contract test_optimizer_boundary.py, AF/BM/EV/P5 | OP01~22 대표, predeclared objective/matched pairs/min effect/uncertainty, guardrails, finite deterministic search, no automatic winner/activation |
| P6.5 | integration test_p6*acceptance.py **and** test_p6_lab_handoff.py, affected child/P1~5; static health check | LA01~14 original representatives and changed safety tests as required, all 104 group manifest, LA13/14 separate handoff, no actual proof from fake |

공통 layout/platform-ci/syntax --base 명령 유지. [BM](../P6-lab/P6.1-benchmark/BENCHMARK-MEASUREMENT-CONTRACT.md) versioned units/formula, monotonic ns, nearest-rank vs median, no chunk=token, missing≠0, all attempts and cache/identity comparable only. [EV](../P6-lab/P6.2-tool-agent-eval/TOOL-AGENT-EVAL-CONTRACT.md) separate TOOL_SELECTION/MOCK_AGENT/QUALITY, oracle outside candidate-visible workspace, independent rubric, strict all-planned denominator, no generated code in source checks. [AF](../P6-lab/P6.3-auto-fix/AUTO-FIX-PROPOSAL-CONTRACT.md) redacted allowlist and strict provider output, protected fields, no host scan/fallback/login/actual effect. [OP](../P6-lab/P6.4-optimizer/OPTIMIZER-CONTRACT.md) compare complete matched evidence, objective/uncertainty/guardrails predeclared, no rank on missing/partial/failed, P5 proposal-only/P3 authority and separate approval. Actual engine performance and sandbox attestation unavailable until P9/P8.

기존 코드 정적 직접 검토: bench/bench.sh L108–160 urllib timeout=900, wall time, usage or chunk count fallback, CPU hog output; legacy timing semantics not managed measurement proof. tests/test_bench_lane.py L67–105 fake HTTP loopback, fake HOME/key/Docker shim, child bash timeout=180 and inherited env; L116–138/208–240 real owned CPU spin children with finally kill/wait, invokes benchmark repeatedly. tests/test_bench_median.py L57–72 fake server/HOME/stub, child timeout=120. test_eval_drivers.py L145–207 temp stub sglang/pandas, PYTHONPATH/OPENAI_API_KEY stub, child timeout=120, MMLU URL is checked in fake path, no actual dataset proof. test_bench_agent_exits.py L40–76 fake local HTTP, timeout=60 child and shutdown/server_close. test_bench_systemone.py L70–134 mixed/incomplete report guards. tests/test_engine_health_no_generation.py static string checks of run templates, not actual probe. Existing test bodies not all exhaustively reviewed; inspect complete selected path before running.

## 3. 발견 및 조치

- C6-01: lab 신규 root/package 소유 불명확. P6.1 lab/__init__.py 및 benchmark/__init__.py, P6.2 eval, P6.3 autofix, P6.4 optimizer init 명시. P6.1 실제 root 생성 PR에서만 tests/test_layout.py ROOT_DIRS 좁은 변경; existing ROLE/exact paths checks 유지. 실제 파일/CI 변경 아님.
- C6-02: 기존 bench/eval 테스트의 내부 child timeout과 전체 120s 외부 bound가 충돌할 수 있음. test_bench_lane.py는 180s/child 다수 호출과 실제 CPU spin/host CPU observation, median/eval은 child 120s. 신규 suite 120s 유지; legacy는 실제 선택 단위의 전체 호출 수·내부 deadline/teardown을 확인하고 명시적 유한 외부 예산을 승인된 시험 환경에서 기록(기본 120s 초과 시 사유/selector/예산 명시). 직접 script의 main/rc 및 실제 assertion/case count 확인, discovery 0 PASS 금지. 해당 legacy benchmark는 fake endpoint이지만 shell/CPU observation 수행; 별도 격리 CPU runner, mock HOME/env/key/Docker, no egress, owned process-tree cleanup, real host data 미노출 확인 없으면 BLOCKED. 기존 결과/timeout/필수 검증 면제 아님. P6.2 fake evaluator stub의 module identity와 dataset fetch 없음도 확인하며 실제 HumanEval/generated code 실행 금지. 
- C6-03: 기존 성능/품질 계산과 managed proof를 구분한다. BM05~10/16/19의 chunk/usage mismatch, unknown counts, monotonic invalid/zero duration, p50 vs median 및 all-attempt denominator golden; OP12~15의 동일 workload/quality 및 최소 표본/불확실성 없는 winner 금지. EV14의 실제 sandbox attestation, AF08/OP11의 actual provider approval/egress는 별도 P9/P8. Source-only mock broker/structured redaction 및 canary tests mandatory, actual code/agent execution not authorized. 기존 contract에 명시된 조건의 대표 selector에 연결.
- C6-04: P6.5 manifest runner 자체 실행 및 LA13/14 lab handoff 별도 selector 명확화. Empty/missing/duplicate/FAIL/skip/stale/rights/scope/actual-vs-fake 부정은 tests/p6_acceptance.py receipt/aggregation 경로에서 확인; test_p6_lab_handoff.py는 acceptance glob에 포함 안 됨. 임시 manifest/report, actual entry/count/timeout 및 owner+ID, variant/destination 유지. 별도 CLI 강제 아님.

## 4. SA·권리·이관 및 복구

[SA 인덱스](../../audits/source-analysis/README.md), [위험 추적](../P6-lab/P6-RISK-TRACE.md), [원 이관](../P9-validation/TRANSFER-GROUPS-P5-P8.md), [수용](../P6-lab/P6-PLAN-ACCEPTANCE.md). SA08/09 사전·마감, SA08-F02/SA09-F08 REVIEW/NOT_RUN 유지. F08/F09 후보 R04/R06/R07/I02/D03/D04/D05, B04/B06/B07/B08 blocked, G1/G2/G4/G5/G6/G8 원 조건. R-03 G7/restore UNKNOWN, P5 YAML dependency restriction 유지. Dataset/vendor/provider/model/runner artifact rights 별도; no external source/model acquisition or execution approval.

| 원 owner | 원 그룹 | 주요 목적지 | 수 |
|---|---|---|---:|
| P6.1 | BM-01, BM-02, BM-03, BM-04, BM-05, BM-06, BM-07, BM-08, BM-09, BM-10, BM-11, BM-12, BM-13, BM-14, BM-15, BM-16, BM-17, BM-18, BM-19, BM-20, BM-21, BM-22 | P9.1/2 | 22 |
| P6.2 | EV-01, EV-02, EV-03, EV-04, EV-05, EV-06, EV-07, EV-08, EV-09, EV-10, EV-11, EV-12, EV-13, EV-14, EV-15, EV-16, EV-17, EV-18, EV-19, EV-20, EV-21, EV-22, EV-23, EV-24 | P9.1/2 | 24 |
| P6.3 | AF-01, AF-02, AF-03, AF-04, AF-05, AF-06, AF-07, AF-08, AF-09, AF-10, AF-11, AF-12, AF-13, AF-14, AF-15, AF-16, AF-17, AF-18, AF-19, AF-20, AF-21, AF-22 | P9.1/2 | 22 |
| P6.4 | OP-01, OP-02, OP-03, OP-04, OP-05, OP-06, OP-07, OP-08, OP-09, OP-10, OP-11, OP-12, OP-13, OP-14, OP-15, OP-16, OP-17, OP-18, OP-19, OP-20, OP-21, OP-22 | P9.1/2 | 22 |
| P6.5 | LA-01, LA-02, LA-03, LA-04, LA-05, LA-06, LA-07, LA-08, LA-09, LA-10, LA-11, LA-12, LA-13, LA-14 | P9.2 | 14 |

원 수용표와 이관표 owner+ID+주요 route 순서 104/104 EXACT, 5 owner, 90 원+LA14. LA01~14 P9.2. 보충 원 route P9.3 actual runtime/provider/agent isolation/GB10 (BM02/04/11~14/17/20, EV03/11~14/18~19/23, AF08/10~11/14~16/19, OP05~08/11/16~20, LA07~12); P9.4 matched actual performance/quality/stability (BM03/05~12/15~16/19~22, EV01~02/15~17/20~21/23~24, AF17~18, OP01~04/08~10/12~15/21~22, LA01~06/10/13); P9.5 recovery (BM14/17/20, EV19/22, AF14/16/18~20, OP18~20, LA11~12); P9.6 final evidence/affected rerun. 실제 variants/receipts 미생성. Preserve failed/partial/held attempts, no blind retry, no implicit stop/restore/release/activate. P5/P3/P8 separate approval and exact prior ref/READY verification, Git owned non-force revert. P7 role-scoped read/control handoff only after P6 actual integration/CI/READY.

C6 제한 명시 정적 검토 완료, 누적 27/41. 다음 C7 P7.1~7.4(90 그룹) 실행 가능성·이관 검증. -7 미체크, C7~C9/D/E 미완료.
