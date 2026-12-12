# Integration matrix — design candidates

| Feature | Reference | Target approach | Gate |
|---|---|---|---|
| Installer, pinned lanes | Alzeo | compatibility adapter, preserve existing scripts | P0/P1 |
| Lifecycle and cockpit | Alzeo dashboard/lifecycle.py | extract states, single authority | P1/P3 |
| PLE and ATS | Alzeo lanes/flash-ats-check.sh and flash docs | per-engine resource preflight | P2 |
| Download integrity | Alzeo ckpt-fetch.py, gguf-fetch.py | storage manager and immutable receipts | P2/P5 |
| Keepalive, API guards | Alzeo servers/keepalive-proxy.py | native gateway compatibility | P4 |
| Admission, priority, pin, TTL | Orchestration Stack | independent implementation, no source copy pending permission | P3 |
| Adaptive memory | Orchestration Stack design + Alzeo measurements | per-engine fixed/adaptive/profiled policy | P2 |
| LiteLLM / llama-swap | official upstreams | optional gateway/adapter, never second GPU authority | P3/P4 |
| Forge, registry, SparkRun | Spark Studio forge.py, registry.py | audited MIT reuse or adapter | P5 |
| Auto-Fix / Optimize | Spark Studio agents.py, recipe_brain.py | isolated proposal and controlled bench loop | P6 |
| Bench and tool eval | Spark Studio bench.py, benchy.py, tooleval.py; Alzeo bench/ | comparable workload and quality checks | P6 |
| Doctor, recovery | Spark Studio doctor.py, recovery.py; Alzeo existing diagnostic tools | read-only doctor and owned-resource recovery | P0/P2/P8 |
| UI profiles | both MIT projects | Alzeo UI base, beginner/advanced | P7 |

Exact external revision and source-level reuse decisions remain pending. No independent manager may start GPU jobs outside Runtime Manager. Existing upstream paths are reference points, not confirmation that all advertised features pass.

## 상세 비교 근거 및 추적성 (2026-12-12)
[외부 비교 분석](research/README.md), [기능 채택 추적표](research/decisions/FEATURE-ADOPTION-MATRIX.md), [소스 재사용 후보](research/decisions/SOURCE-REUSE-CANDIDATES.md)를 연결한다. 위 초기 통합 계획은 보존한다. 원본별 상세 근거, 수치의 조건, 미채택 이유 및 검증 과제를 별도 문서에서 관리한다. P0.5 exact source/license, P0.6 ADR, P0.7 Task/시험 연결은 아직 미완료.

## P0.4 감사 연계 (2026-12-13)
[위험 등록부](audits/RISK-REGISTER.md)의 88개 위험 및 책임 Task, [재사용·재설계 매트릭스](audits/REUSE-REFACTOR-MATRIX.md)의 조건부 후보를 기존 후속 계획에서 참조한다. 신규 채택 결정, ADR, 시험 또는 구현 완료를 주장하지 않는다.
