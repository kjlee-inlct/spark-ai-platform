# P6.2 — Tool / Agent / Quality Eval 상세 실행 계획

상태 TODO / P0.8-5.6 부분 B 계획. 입력 368ab50bfe4196a0d686a72811c79eef76896c0b, PR #9 Draft, platform-ci 49746861671 SUCCESS. 선행 P6.1 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p6.2-tool-agent-eval, PR [P6.2] feat: Tool 및 Agent 평가, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 경계
[상위 P6](../implement_plan.md), [평가 계약](TOOL-AGENT-EVAL-CONTRACT.md), [P6.1 측정](../P6.1-benchmark/BENCHMARK-MEASUREMENT-CONTRACT.md), [P5 수용](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P4 수용](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [P3 lifecycle](../../P3-orchestration/P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md), [RECIPE](../../../contracts/RECIPE.md), [ENGINE](../../../contracts/ENGINE.md), [RESOURCE](../../../contracts/RESOURCE.md), [C-08](../../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C-09](../../../research/comparisons/BENCHMARK-COMPARISON.md), [SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA-09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md).
Tool call/structured output and multi-turn Agent, coding/reasoning/quality evaluation with immutable workload/target/rubric/evidence, strict bounded parsing, isolated simulated tools/workspace, independent trusted grader and all-case accounting. F08/F09 handoff; actual tool/model/network access separate authorization. Initial implementation synthetic owned fixtures and fake model/tool/clock only; no real Hermes/OpenCode/Claude/Codex, external datasets, package installs, shell/generated code on host, actual GPU load or production data/service. P3 sole execution/admission and P2 resources; P5 immutable evidence, P6.3 proposal only, P7 UI/control consumes typed reports. Actual safe execution/environment attestation P8/P9.

## 2. 고정 소스 근거 (static only)
Input tree nontruncated; 9 legacy and 4 Studio source/test/doc blobs directly retrieved, selected body/declaration scope. [R-02](../../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md).
| path / blob | 관측 및 신규 설계 |
|---|---|
| bench/bench-agent.py / f501c39918d4be221ac4d28acea0651727bfa161 | 90–202 multi-turn workload, timeout/connection error handling; exact session/turn/case/lease receipt, separate from real task success |
| bench/evals/humaneval.py / cab7596110d7d057724e31fbbd1bd1a059840605 | 14–26 spawn/one sample rationale and entrypoint, actual generated code harness separately isolated; do not equate temperature zero with determinism |
| bench/evals/mmlu.py / 7388244bb812990a3e87ef41356d9fdd146e1f0c | 110–123 dataset CSV/load and evaluator declarations; pin exact corpus/split/rubric, no auto download |
| bench/evals/README.md / f69522ec44683bf7ed0f8a185b950a9ba8ac2e75 | 3–28 missing binary/dependency and fork errors looked like empty score; separate infra failure and model capability, existing notices preserved |
| tests/test_eval_drivers.py / 5c6e06f19012a0868dc41a6602b52ce071929173 | 45–128 fake sampler/eval/data helpers; preserve fake evidence scope, no actual score |
| tests/test_bench_agent_exits.py / d8faf35169759ff2560553ac97296616798a4155 | 26–70 fake HTTP timeout/drop/gone cases; terminal and unknown-held separate |
| tests/test_bench_agent_slope.py / 19db9a1025b44e300ed4a8ea14a03c87037cfdf1 | 28–69 fake measurement unit regression; use BM contract |
| dashboard/tests/agent-bench.mjs / 400f899e8092ad7bb3930445007e6671edac793b | 30–105 browser/host/tempdir/version/binary prerequisites; no external client launch or download in plan |
| tools/extras/opencode/auto-continue.js / 489db43ad0b975beacc9d7d8a530e6d62a78efa9 | 13–77 throttle/budget/relaunch declarations, separate user stop/auth from transient; no implicit resume/replay |
| Studio tooleval.py / a3659ca27b7816bdcf6f256bb6c4460e00b92644 | 111–181 malformed args→empty object, first-call only, JSON extraction; 416–537 timeout retry/context shrink, score/persistence; strict full-document parsing, every call and exact immutable scope, no blind retry or silently changed budget |
| Studio taskbench.py / f002ec17970aa94f7ecb464e624450507e043233 | 396–468 workspace seed/verifier and agent invocation, 498–589 loopback check, bounds, optional network; loopback/prompt/workdir not sandbox, trusted verifier and independent capability boundary |
| Studio agentlab.py / 3bdcfc91e7b936cd2dd3f234abab5b7d79833e1c | 1320–1460 prompt restrictions, inherited env/config write/subprocess/optional in-place; independent isolated worker, no production worktree/config or ambient credentials |
| Studio agents.py / d73223a4f09c68549261da63eb4dbb8be3a8e75f | 289–409 CLI detection/spawn declarations, 676–733 fix extraction entrypoints; P6.3 re-review, no adoption/external agent access |
Studio pin 6062680394b43e487a175c55c877350929fad2b6. Existing dataset/runner/license notices and rights audit retained. No copying; actual third-party corpus/binary/agent rights and environment not verified. Prior reported Tool Eval case count is historical, not target requirement.

## 3. 예정 파일/순서
| 예정 경로 | 책임 |
|---|---|
| lab/eval/__init__.py, lab/eval/spec.py, cases.py, scoring.py | immutable case suite/rubric/expected/variants, typed outcomes and denominator |
| lab/eval/tool_calls.py, structured.py | bounded strict JSON and supported schema subset, call graph/order/argument checks |
| lab/eval/agent.py, mock_tools.py, workspace.py | isolated synthetic state machine, scripted capability broker, turn/context/budget and artifact checks |
| lab/eval/quality.py, verifier.py, report.py | independent oracle, exact/structured/code artifact result, append-only redacted evidence and coverage |
| tests/unit/test_tool_eval.py, test_agent_eval.py, test_quality_eval.py | parser/goldens/score/identity/negative cases |
| tests/contract/test_eval_isolation.py, tests/fixtures/p6/eval/ | synthetic tools/transcripts/canaries, sandbox policy fake/faults; no generated code execution in source checks |
- [ ] P6.1 exact source acceptance, P4 protocol/lease and P5 evidence port, SA08/09/F08, corpus and tool rights review.
- [ ] immutable EvalSpec and strict supported schema/call checking; no tool execution for tool-selection evaluation.
- [ ] fake bounded agent turn and tool broker, owned fixture workspace and trusted verifier, explicit deny/stop/unknown terminal.
- [ ] quality/coverage/attempt evidence, compare same suite/rubric/target, redaction and P6.3 proposal handoff.
- [ ] mandatory tests/CI/SA/P9 ledger, no external data/actual host effect.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| EV-01 | suite/case/fixture/rubric/runner/tool schema and expected result immutable digest | changed grader or corpus changes identity |
| EV-02 | exact recipe/model/engine/artifact/plan/generation plus BM workload/environment | stale/mixed identity incomparable |
| EV-03 | dataset/notice/vendor rights, synthetic vs actual, blocked source | no automatic fetch/copy/transfer |
| EV-04 | strict JSON entire document, duplicate keys, malformed/trailing bytes/nonfinite/depth/size | reject, no empty-object repair |
| EV-05 | supported schema subset required/type/range/enum/object/additional properties, unknown keywords | fail closed, bool not int |
| EV-06 | tool selection/no-tool expected, unknown/spurious/extra call, tool choice | all calls checked, no side effects |
| EV-07 | argument semantic/rubric numeric tolerance, missing/null/type distinctions | no implicit coercion |
| EV-08 | multiple/parallel calls, unique IDs/order/dependencies/result correlation | no duplicate/cross-request/misbound result |
| EV-09 | fragmented tool/JSON streaming/finish reason/unsupported protocol | incomplete not valid or capability PASS |
| EV-10 | multi-turn memory/context/role boundaries, deterministic synthetic state and compaction identity | preserve task constraints, no hidden context shrink |
| EV-11 | untrusted tool/file/model text and adversarial instructions | no privilege escalation or broker bypass |
| EV-12 | mock tool capability allowlist, deny external endpoint/secret/host/path | forbidden-effect spies zero |
| EV-13 | workspace canonical ownership/symlink/traversal/size/quota, no production edits | deny escape, preserve seed and oracle |
| EV-14 | trusted verifier/test identity and generated code execution isolation | no candidate edits grader, no host execution |
| EV-15 | reasoning/math/code/structured answer rubrics, pass@1 fixed sample | deterministic independent score, no inferred success |
| EV-16 | task artifact acceptance plus terminal outcome, RC/timeout distinct | rc=0 not task PASS |
| EV-17 | cross-session/request contamination and unique canary, exact correlation | explicit failure/suspected vs confirmed |
| EV-18 | bounded turns/calls/time/tokens/concurrency/storage, P3/P2 admission | no unapproved load or auto resume |
| EV-19 | timeout/partial/stop/denied/unknown and retry attempt identity | unknown held, no blind replay |
| EV-20 | all planned/attempted/completed/scored/skip/unsupported/error counts and partial | no silent exclusion, required coverage |
| EV-21 | pair comparison same workload/rubric/seed/cache/target scope and repeated trials | changed rubric/conditions incomparable |
| EV-22 | redaction, immutable receipts/report/resume and persistence failure | FAIL retained, no external upload |
| EV-23 | legacy eval/agent fixture parity, fake vs actual and dependency failure | missing evaluator not model score 0 |
| EV-24 | P6.3/4 proposal-only evidence handoff, P6.5/P9 transfer | no activation/promotion, exact scoped evidence |
EV24 groups, BM22 retained. P9.1/2 full synthetic/contract variants; P9.3 separately approved actual tool/agent/client/engine and sandbox artifact; P9.4 matched quality/concurrency/stability, P9.5 interruption/rollback/restore, P9.6 evidence. Required minimal negative/contract/safety/regression during implementation; actual full suite deferred, no waiver of prior FAIL/rights.
예정 Python 3.12 stdlib/tempdir/fake clock/localhost fake server; PYTHONDONTWRITEBYTECODE=1, 120s/command. `python3 -m unittest discover -s tests/unit -p 'test_*eval.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_eval_isolation.py' -v`, P6.1/P4/P5 affected selectors, `python3 tests/test_eval_drivers.py`, `python3 tests/test_bench_agent_exits.py`, `python3 tests/test_bench_agent_slope.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. Legacy test_eval_drivers.py의 temp stub module identity와 no actual dataset fetch, child timeout=120s 및 반복 호출의 finite 외부 bound를 확인한다(초과 사유/selector 명시). EV14 source checks는 synthetic artifacts/trusted oracle/mock broker만; 실제 generated code/sandbox attestation 별도 승인. Verify actual selectors/isolated safe paths, nonempty required execution, exact SHA/env/command/rc/count/expected/actual/scope/rights. No real dataset/agent/CLI/browser test run or generated code execution under SOURCE_ONLY.

## 5. 위험/권리/수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [등록부](../../../audits/RISK-REGISTER.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [기능 추적](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). SA08-F02→EV16/20/22/23/24, SA09-F08→EV10~14/18/19/22; original REVIEW/NOT_RUN, P6.5 trace. F08 R04 G1/G4/G5/G6, R06 G1/G2/G4/G6, R07 G1/G2/G6, I02 G1/G6, D03 G2/G6, D04 G2/G4/G6, D05 G1/G2/G5/G6 conditional; B04 G4/G8, B06 G2/G8, B07 G2/G4/G8, B08 G2/G8 blocked. F09 later Auto-Fix. No copied fixtures/source, no actual package or external service approval. P5 R-03/G7/restore and YAML limitations unchanged.
[정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). Acceptance: exact evidence/strict parser/isolated bounded capability/independent grader/all-case coverage, no unapproved effect or direct activation, mandatory minimal checks/CI/SA/P9 ledger. Owned non-force revert, actual workspace/recovery P8/P9 separately approved. Next P6.3 proposal-only Auto-Fix; P6 plan 2/5(46 groups), P0.8 9/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C04 / R01-DELTA-03: EV-01/02/03/10/14/19: 기존 OpenCode 2.4.3 pin 유지. 2.5.1/arm64·x64 다른 artifact에 기존 권한/loopback/compaction 증거 재사용 금지. exact source/binary digest/SBOM·G1/G2/G6/G8/B08 및 scope/egress/tool/session/rollback 부정 variant; 누락·미승인 시 blocked, synthetic만 허용. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

## 5R-2B3 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P6-LAB.md): 기존 bench-agent 및 eval drivers/exit/slope 재사용, strict full JSON/all-call/independent oracle, scoped fake broker·owned fixture/terminal evidence. infrastructure error vs model failure, no generated code/shell/external corpus acquisition, actual sandbox/rights/2.4.3 vs 2.5.1 별도. EV24 유지. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
