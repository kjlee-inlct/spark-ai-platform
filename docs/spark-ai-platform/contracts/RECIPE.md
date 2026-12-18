# Recipe contract v0 draft

A recipe is immutable once activated; modification creates new revision. Separate model identity (repo/path, revision, file hashes, format, quantization, tokenizer/draft), engine identity (adapter version, image digest, platform), runtime settings (context, concurrency, structured args/env), resources (GPU, KV, PLE, host/disk margins), API capabilities, orchestration policy and verification plan. Include schema version, provenance, canonical digest and explicit trust class. Secret values are references only.

Reject unknown fields unless namespaced extension is explicitly supported. No arbitrary shell, hooks, mounts or credential templates in imported recipes. Dry-run, validation and approval precede activation. Local model paths need canonical ownership and allowed root checks. Engine-specific extensions must be validated by adapter.

Verification levels V0 imported, V1 schema, V2 compatible, V3 boot, V4 generation/stream, V5 functional, V6 benchmark, V7 stability, V8 certified. Each level requires evidence tied to recipe digest, engine/image/model, hardware and test version. Changes invalidate affected evidence; unknown never means passed. A verified upstream recipe is upstream-reported until reproduced locally.

## P1.2 형식 검증 등록 경계 (5B-2)
[구현/검증 근거](../evidence/P1.2/2026-12-18-TRUSTED-FORMAT-HANDLERS.md), [ADR-0005](../adr/ADR-0005-ENGINE-EXTENSIBILITY.md). Caller-owned ValidationPolicy.format_registry는 optional transient snapshot(기본 None→v1 built-ins). model/draft exact scope/format 등록, 역할 및 bounded metadata callback; 명시 미등록/중복/기본 handler 교체 거부. 공통 pin/path/hash/size/reader identity/cleanup 불변, tokenizer/ple/view opaque 의미 검증 아님. registry는 Recipe JSON·canonical digest에 포함되지 않으며 explicit snapshot 달라지면 원 bytes에서 재parse/reverify. callback은 trusted pure code, 검증 결과는 실행/권한 증거 아님. P1.1 schema/version/기본 결과 유지, composite 및 신규 vendor는 별도 승인·계약 검토.
