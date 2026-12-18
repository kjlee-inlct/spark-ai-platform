# GB10 resource contract v0 draft

Observations include timestamp/age, MemTotal/MemAvailable, swap activity, CUDA-visible headroom where supported, GPU activity, owned and external workloads, disk capacity, HF cache, PLE path/size/residency, ATS/HMM capability, driver, temperature. Distinguish estimated, measured and unavailable values. Unified memory is shared; cgroup host limit is not a GPU allocation guarantee.

Fixed profiles use validated per-model settings; adaptive estimates include weights, KV, recurrent state, draft, CUDA graph, transient allocations, page cache and OS reserve; profiled settings use reproducible peak measurements. Never assume generic attention formula covers hybrid/PLE. Admission reservation is accounting, not physical reservation. Unknown/stale samples block high-risk launch. Check stable release across consecutive samples after stop; threshold and timeout are recipe-specific.

Storage checks account for image pulls, partial downloads, HF blobs, PLE rewrite and filesystem headroom. No deletion by inferred duplication; canonical paths, references and explicit ownership needed. External resources are protected. Start with exclusive GPU policy; multi-resident requires measured compatibility and failure tests.

## 5B-3 공통 resource와 독립 optional profile
[구현 근거](../evidence/P1.2/2026-12-18-NAMESPACED-CAPABILITY-RESOURCE.md). 원 14 common units/strict v1 Recipe estimates 불변. GMU basis points, context tokens, slots, PLE/ATS bytes는 기존 의미 그대로이며 static memory fraction/CPU threads/non-text 값을 강제 대입하지 않는다. exact descriptor/kind/version의 optional schema 및 별도 typed profile로 declaration identity, unit, source/assumption/time/state를 확인. 0과 unavailable None 구분; 측정값/용량 산정/할당 권한을 보장하지 않음. 기존 resource profile matching 공통화는 동일 비교만, 실제 P2 관측 및 P3 runtime 책임 유지.
