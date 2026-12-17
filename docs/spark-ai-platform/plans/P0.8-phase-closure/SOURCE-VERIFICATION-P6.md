# P0.8-7 B6 — P6 원본 및 분석 근거 검증

상태 VERIFIED_WITH_LIMITATIONS (계획 근거). 입력 b6da4fc160c108461ce90dd9231b853b9d0d317a, platform-ci 49956979173 SUCCESS. [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [P6 수용](../P6-lab/P6-PLAN-ACCEPTANCE.md). SOURCE_ONLY, 실제 fixture/benchmark/agent/GB10 NOT_RUN.

## 1. 고정 객체 및 계획 pin

6개 계획과 전용 SOURCE-REFERENCES 본문을 읽고 비절단 tree 대조. A=d4d82c196e378133670f1c8825537845974c0ce5, B=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D=bfd1c571c30edfc0deca48d5623e4d9523d45aba, Studio=6062680394b43e487a175c55c877350929fad2b6.

| 근거 | URL 발생 | 접근/blob | 상대 경로 |
|---|---:|---:|---:|
| [P6](../P6-lab/SOURCE-REFERENCES.md) | 27 | 27 | 38 |
| [P6.1](../P6-lab/P6.1-benchmark/SOURCE-REFERENCES.md) | 29 | 29 | 33 |
| [P6.2](../P6-lab/P6.2-tool-agent-eval/SOURCE-REFERENCES.md) | 31 | 31 | 33 |
| [P6.3](../P6-lab/P6.3-auto-fix/SOURCE-REFERENCES.md) | 13 | 13 | 33 |
| [P6.4](../P6-lab/P6.4-optimizer/SOURCE-REFERENCES.md) | 20 | 20 | 33 |
| [P6.5](../P6-lab/P6.5-lab-acceptance/SOURCE-REFERENCES.md) | 34 | 34 | 33 |
| 합계 | 154 | 154 | 203 |

고유 68/68 접근/blob, R-01 19경로 A=B=D(57 조합), Studio 11. 선언 blob 불일치 0, 상대 경로 누락 0. SAME_BLOB은 동일 객체만 의미. 초기 P6.1 dc8fbab8fed3e5a8ff31195e440f02710dfc9057 11 pin, P6.2 368ab50bfe4196a0d686a72811c79eef76896c0b 13 pin, P6.3 47f225f1bb1863ccbd68365785ee1e4cddc7d26e 7 pin, P6.4 318dd5be310e1482193f3e62cf74edc6fcffe386 5 pin을 project/Studio tree와 대조(36 직접, 중복 포함). P6.5 입력 272f60236089c0f61110aa616bdf7772015a27ad 및 각 초기 project tree의 legacy 19/19 일치; 상속 Studio 11도 고정 tree 일치(30 상속). 외부 실행/채택 없음.

## 2. 고정 원본 직접 검토

30 고유 원본의 대표 구간 및 추가 5개 기존 anchor(아래 §3)를 직접 읽었다. 동일 blob의 B/D 본문 중복 조회는 제외. 아래는 EOF 정정 후 유효 줄 기준.

| 원본 | blob | 관찰 |
|---|---|---|
| [bench/bench.sh:L108–203](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench.sh#L108-L203) | c897737fc805b531ee91f6d67181971154e35884 | wall clock, chunk fallback, median |
| [bench/bench-matrix.sh:L47–96](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench-matrix.sh#L47-L96) | 3bb4a6c8bdc5152e65f907d1710bffb598305557 | paired delta/estimate |
| [bench/bench-systemone.py:L435–510](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench-systemone.py#L435-L510) | e30cff5e5f176cd669f069b331e5b5f2f954857c | resume/append/error |
| [bench/conc-check.py:L72–152](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/conc-check.py#L72-L152) | e0183c726acb08c638b79134da225fba8bb60b3c | serial/concurrent grade |
| [docs/BENCHMARKS.md:L10–29](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/docs/BENCHMARKS.md#L10-L29) | 3c870188b5e1cc0c8d0a0a35af03bb483042cb5d | reported conditions |
| [bench/bench-agent.py:L90–202](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench-agent.py#L90-L202) | f501c39918d4be221ac4d28acea0651727bfa161 | multi-turn/timeout |
| [tools/extras/opencode/auto-continue.js:L13–77](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tools/extras/opencode/auto-continue.js#L13-L77) | 489db43ad0b975beacc9d7d8a530e6d62a78efa9 | relaunch budget |
| [tests/test_bench_median.py:L56–83](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_bench_median.py#L56-L83) | e75d41a83e87d33a8e862f46ffd09acaf8abc09a | untimed exclusion |
| [tests/test_bench_lane.py:L67–193](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_bench_lane.py#L67-L193) | 5ad56422cf8f346574c290ede0652ebd9ffef3e1 | fake endpoint/legacy checks |
| [tests/test_bench_systemone.py:L70–134](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_bench_systemone.py#L70-L134) | 0c7cda1f7ac1825dfc94a54e8a4a09fd1051ea08 | incomplete refusal |
| [dashboard/tests/test_benches_close_side_lanes.py:L23–55](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/tests/test_benches_close_side_lanes.py#L23-L55) | c01b8c0e6da765dfafcc8853249bf8466ae9a5ee | legacy side-lane guard |
| [bench/evals/humaneval.py:L14–26](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/evals/humaneval.py#L14-L26) | cab7596110d7d057724e31fbbd1bd1a059840605 | spawn/sample entry |
| [bench/evals/mmlu.py:L110–123](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/evals/mmlu.py#L110-L123) | 7388244bb812990a3e87ef41356d9fdd146e1f0c | CSV URL/input |
| [bench/evals/README.md:L3–28](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/evals/README.md#L3-L28) | f69522ec44683bf7ed0f8a185b950a9ba8ac2e75 | infra failure vs score |
| [tests/test_eval_drivers.py:L45–128](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_eval_drivers.py#L45-L128) | 5c6e06f19012a0868dc41a6602b52ce071929173 | fake sampler/helper |
| [tests/test_bench_agent_exits.py:L26–70](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_bench_agent_exits.py#L26-L70) | d8faf35169759ff2560553ac97296616798a4155 | timeout/drop harness |
| [tests/test_bench_agent_slope.py:L28–69](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_bench_agent_slope.py#L28-L69) | 19db9a1025b44e300ed4a8ea14a03c87037cfdf1 | fake slope harness |
| [dashboard/tests/agent-bench.mjs:L30–105](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/tests/agent-bench.mjs#L30-L105) | 400f899e8092ad7bb3930445007e6671edac793b | binary/browser prerequisites |
| [tests/test_engine_health_no_generation.py:L1–55](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_engine_health_no_generation.py#L1-L55) | 36d185de832c1a444cc2693a27faf42fb4f94951 | whole static health guard |
| [bench.py:L22–164](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/bench.py#L22-L164) | 83355cdf6e69645d25543cddce19173bd4247f83 | stream/time/concurrency |
| [tooleval.py:L111–181](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/tooleval.py#L111-L181) | a3659ca27b7816bdcf6f256bb6c4460e00b92644 | permissive args |
| [taskbench.py:L396–468](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/taskbench.py#L396-L468) | f002ec17970aa94f7ecb464e624450507e043233 | workspace/verifier/invoke |
| [agents.py:L336–463](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py#L336-L463) | d73223a4f09c68549261da63eb4dbb8be3a8e75f | subprocess/env |
| [server.py:L1634–1790](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/server.py#L1634-L1790) | 0c79b978202f13e216a42eb00d53d4166e4c2152 | auto-fix effects |
| [README.md:L555–556](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/README.md#L555-L556) | d6c58b18aa4417d32d9e89285ffbc652cb5caef4 | reported optimize |
| [benchy.py:L21–85](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/benchy.py#L21-L85) | 9a7d49982b240055ed6f6c068aad959d7a6bd5aa | binary availability |
| [agentlab.py:L1320–1460](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agentlab.py#L1320-L1460) | 3bdcfc91e7b936cd2dd3f234abab5b7d79833e1c | agent worker boundary |
| [doctor.py:L1–160](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/doctor.py#L1-L160) | 153ffa341b0bfc8ab6ee76fb391c364ce7261ada | probe commands |
| [recipe_guard.py:L121–203](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recipe_guard.py#L121-L203) | 9c456d049c6d5433087a1841afff50ec49357f18 | snapshot/prune/restore |
| [tests/test_agents_auth.py:L1–111](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/tests/test_agents_auth.py#L1-L111) | 5007fb61451b18ca8030bb2bb77040618d03dbbe | mocked auth/redaction |

9개 실제 EOF 오차: bench.sh 204→203, bench-matrix.sh 97→96, test_benches_close_side_lanes.py 56→55, auto-continue.js 209→208, Studio bench.py 165→164, tooleval.py 538→537, agents.py 797→796, recipe_guard.py 204→203, test_agents_auth.py 114→111. 전체 응답 또는 P5에서 확인한 동일 blob의 EOF 기준. P6 전용 근거/계획의 해당 링크와 plain-text 범위만 정정. 요구/원본 blob/체크리스트 유지.

## 3. 의미 및 기존 시험 근거

- BM/EV: [bench/bench-systemone.py:L512–558](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench-systemone.py#L512-L558) calibration/bootstrap, [bench.py:L1–130](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/bench.py#L1-L130) wall clock/chunk fallback/usage override. paired delta/median/부분 성공을 exact prefill/decode/전체 PASS로 해석 금지. monotonic clock, verified counts, warm/cold strata, immutable workload/attempt/lease, 실패 포함 denominator 유지. docs/BENCHMARKS 수치는 UPSTREAM_REPORTED.
- EV: [tooleval.py:L416–537](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/tooleval.py#L416-L537) timeout retry 및 context 변경, [taskbench.py:L498–589](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/taskbench.py#L498-L589) local endpoint 및 bounds, [agents.py:L289–409](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py#L289-L409) CLI 발견/실행. malformed/첫 call만 평가/자동 retry는 strict all-call schema의 대체 아님. loopback/workdir/prompt는 sandbox가 아님. corpus/split/rubric/runner exact pin, 외부 다운로드 및 credential 사용 금지. generated code 실제 실행은 별도 격리 승인.
- AF/OP: [tools/extras/opencode/auto-continue.js:L153–208](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tools/extras/opencode/auto-continue.js#L153-L208) error/compaction/idle trigger; [agents.py:L563–620](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py#L563-L620) context 구성, [agents.py:L676–796](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py#L676-L796) permissive JSON/provider fallback, [server.py:L1778–2015](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/server.py#L1778-L2015) optimize loop, benchmark/start/stop/restore. proposal-only, redacted evidence, explicit provider, bounded complete JSON, no automatic resume/launch/restore, P3 terminal/lease/READY proof 및 P5 immutable epoch 유지.
- OP: [agents.py:L96–125](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py#L96-L125), [agents.py:L161–180](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py#L161-L180), [agents.py:L220–241](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py#L220-L241) backend tuning hints; [README.md:L60–60](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/README.md#L60-L60), [README.md:L966–966](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/README.md#L966-L966) upstream reported workflow. 동일 workload/품질/메모리/오류율 조건 및 추천만 허용. 10% 목표나 raw tuning flag를 기본값으로 채택하지 않음.
- 시험: median L56~83 실제 숫자 assertion, systemone L70~134 incomplete/mixed model 거부, fake agent exits/slope 전체 파일에서 timeout/drop/gone 및 ms 단위 assertion 확인; eval driver 전체 파일의 fake sampler/fixture 범위 및 health guard 전체 파일 확인. 실제 외부 client/agent/benchmark 미실행, fake 결과도 이번 실행 아님. SA08-F02 부분 skip≠PASS, SA09-F08 실행 권한/부하 제한. BM22+EV24+AF22+OP22+LA14=104 및 [2 위험](../P6-lab/P6-RISK-TRACE.md) 유지.

## 4. 분석·계약·권리

203 상대 경로 존재, 22 고유 분석/계약/ADR 본문 확인: [SA08](../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA09](../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [SA10](../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md), [C08](../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C09](../../research/comparisons/BENCHMARK-COMPARISON.md), [R01](../../research/repositories/ALZEO-ANALYSIS.md), [R02](../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [R03](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md), [F08/F09](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [D03](../../research/decisions/SOURCE-REUSE-CANDIDATES.md), [RECIPE](../../contracts/RECIPE.md), [ENGINE](../../contracts/ENGINE.md), [RESOURCE](../../contracts/RESOURCE.md), [RUNTIME](../../contracts/RUNTIME.md), [GATEWAY](../../contracts/GATEWAY.md), [ADR2](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR3](../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [G1~8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md), [Studio B1](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md), [B3](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md). 기존 104 그룹 및 2 위험 REVIEW/NOT_RUN 유지. F08 R04/R06/R07/I02/D03/D04/D05 및 B04/B06/B07/B08, F09 R07/I02/D03/B06 및 G1/G2/G4/G5/G6/G8 원 조건 유지. CLI/SDK/binary/corpus/runner/model exact artifact 및 권리 미승인. R-03 직접 대응 없음(INDEPENDENT/N/A, 확인되지 않음); 이번 R-03 신규 조회 없음, 과거 404/G7/R09/B02/복원 UNKNOWN 유지. P3만 실행 권한, P5만 publication/activation, P6 proposal-only/isolated fake, P7 typed read/intent, 실제 P8/P9 별도 승인.

결론: P6 6/6 계획 근거 VERIFIED_WITH_LIMITATIONS, 누적 33/50(상태 갱신은 후속 동일 PR checkpoint). -7 미체크/14/16, 다음 B7 P7 5개. 실제 NOT_RUN/NOT_CERTIFIED. C/D/E/-8 잔여.
