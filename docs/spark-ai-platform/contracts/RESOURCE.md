# GB10 resource contract v0 draft

Observations include timestamp/age, MemTotal/MemAvailable, swap activity, CUDA-visible headroom where supported, GPU activity, owned and external workloads, disk capacity, HF cache, PLE path/size/residency, ATS/HMM capability, driver, temperature. Distinguish estimated, measured and unavailable values. Unified memory is shared; cgroup host limit is not a GPU allocation guarantee.

Fixed profiles use validated per-model settings; adaptive estimates include weights, KV, recurrent state, draft, CUDA graph, transient allocations, page cache and OS reserve; profiled settings use reproducible peak measurements. Never assume generic attention formula covers hybrid/PLE. Admission reservation is accounting, not physical reservation. Unknown/stale samples block high-risk launch. Check stable release across consecutive samples after stop; threshold and timeout are recipe-specific.

Storage checks account for image pulls, partial downloads, HF blobs, PLE rewrite and filesystem headroom. No deletion by inferred duplication; canonical paths, references and explicit ownership needed. External resources are protected. Start with exclusive GPU policy; multi-resident requires measured compatibility and failure tests.
