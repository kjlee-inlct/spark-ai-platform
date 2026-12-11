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
