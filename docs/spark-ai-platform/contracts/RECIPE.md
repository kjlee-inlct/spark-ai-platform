# Recipe contract v0 draft

A recipe is immutable once activated; modification creates new revision. Separate model identity (repo/path, revision, file hashes, format, quantization, tokenizer/draft), engine identity (adapter version, image digest, platform), runtime settings (context, concurrency, structured args/env), resources (GPU, KV, PLE, host/disk margins), API capabilities, orchestration policy and verification plan. Include schema version, provenance, canonical digest and explicit trust class. Secret values are references only.

Reject unknown fields unless namespaced extension is explicitly supported. No arbitrary shell, hooks, mounts or credential templates in imported recipes. Dry-run, validation and approval precede activation. Local model paths need canonical ownership and allowed root checks. Engine-specific extensions must be validated by adapter.

Verification levels V0 imported, V1 schema, V2 compatible, V3 boot, V4 generation/stream, V5 functional, V6 benchmark, V7 stability, V8 certified. Each level requires evidence tied to recipe digest, engine/image/model, hardware and test version. Changes invalidate affected evidence; unknown never means passed. A verified upstream recipe is upstream-reported until reproduced locally.
