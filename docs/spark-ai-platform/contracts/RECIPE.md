# Recipe contract v0 draft

A recipe is immutable once activated; modification creates new revision. Separate model identity (repo/path, revision, file hashes, format, quantization, tokenizer/draft), engine identity (adapter version, image digest, platform), runtime settings (context, concurrency, structured args/env), resources (GPU, KV, PLE, host/disk margins), API capabilities, orchestration policy and verification plan. Include schema version, provenance, canonical digest and explicit trust class. Secret values are references only.

Reject unknown fields unless namespaced extension is explicitly supported. No arbitrary shell, hooks, mounts or credential templates in imported recipes. Dry-run, validation and approval precede activation. Local model paths need canonical ownership and allowed root checks. Engine-specific extensions must be validated by adapter.

Verification levels V0 imported, V1 schema, V2 compatible, V3 boot, V4 generation/stream, V5 functional, V6 benchmark, V7 stability, V8 certified. Each level requires evidence tied to recipe digest, engine/image/model, hardware and test version. Changes invalidate affected evidence; unknown never means passed. A verified upstream recipe is upstream-reported until reproduced locally.

## P1.2 형식 검증 등록 경계 (5B-2)
[구현/검증 근거](../evidence/P1.2/2026-12-18-TRUSTED-FORMAT-HANDLERS.md), [ADR-0005](../adr/ADR-0005-ENGINE-EXTENSIBILITY.md). Caller-owned ValidationPolicy.format_registry는 optional transient snapshot(기본 None→v1 built-ins). model/draft exact scope/format 등록, 역할 및 bounded metadata callback; 명시 미등록/중복/기본 handler 교체 거부. 공통 pin/path/hash/size/reader identity/cleanup 불변, tokenizer/ple/view opaque 의미 검증 아님. registry는 Recipe JSON·canonical digest에 포함되지 않으며 explicit snapshot 달라지면 원 bytes에서 재parse/reverify. callback은 trusted pure code, 검증 결과는 실행/권한 증거 아님. P1.1 schema/version/기본 결과 유지, composite 및 신규 vendor는 별도 승인·계약 검토.

## P1.5 native decimal 입력과 owner waiver (2026-12-31)
v1 JSON 소수 token은 계속 거부한다. 신뢰된 caller의 `ValueRule(decimal)`이 명시한 정규 십진 **문자열** 범위만 argv 옵션으로 수용해 원본 `mem_fraction` float의 왕복 값을 정수 비율로 바꾸지 않는다. 값과 계약 digest는 구분하며 새 옵션만으로 실제 Recipe/READY가 되지 않는다. P1.5 HF cache blob 소유자 증명은 사용자 결정에 따라 수용 필수에서 제외하지만, local root/링크 범위·artifact hash·실행/삭제 자원 권한은 유지한다.
