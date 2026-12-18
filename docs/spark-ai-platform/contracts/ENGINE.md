# Engine adapter contract v0 draft

Adapter exposes discover, capabilities, validate_recipe, estimate_resources, build_launch_plan, observe, health, generation_probe, stop_plan and collect_metrics. Launch/stop execution belongs exclusively to Runtime Manager. Plans use structured argv, immutable image/model references, scoped mounts and explicit ports. Adapter must report unsupported capability rather than silently dropping options.

Existing Alzeo lanes are first compatibility adapters. vLLM, SGLang, llama.cpp, Ollama and TensorFold need independent feature matrices (streaming, tools, embeddings, vision, speculative decoding, PLE, context, logprobs). Health and generation checks are distinct. A process or /v1/models alone does not prove readiness. Tests cover invalid params, missing image, unsupported GPU mode, malformed output and failure after launch.

## Engine 추가·지원 종료 경계 (P1.2, 2026-12-18)
[ADR-0005](../adr/ADR-0005-ENGINE-EXTENSIBILITY.md) 및 [구현 계획](../plans/P1-core/P1.2-engine-contract/ENGINE-EXTENSIBILITY.md): 명시적 trusted plugin catalog와 정확 family/adapter version/contract version/schema 연결, 신규 선택과 역사적 read-only parser 분리. 비활성·폐기·미등록 자동 대체 금지. Runtime만 실제 실행·정지 권한, 원 10연산 유지. 모델 format 검증 확장과 capability/resource versioning은 후속 5B 단계에서 구현/검증하며 실제 vendor/운영 지원 아님.

5B-2 구현: [관련 근거](../evidence/P1.2/2026-12-18-TRUSTED-FORMAT-HANDLERS.md). 명시 format registry를 ValidationPolicy로 전달하며 기존 adapter validate/reparse/plan 호출을 유지. ArtifactManifest/ArtifactCheck의 명시 registry 참조가 일치하지 않는 선언/receipt는 거부, canonical plan digest는 불변. 이는 transient injected proof binding이며 durable receipt/실제 launch 권한 아님. 5C new family 실제 합성 통합 및 P9 운영은 후속.

## 5B-3 선택적 Capability/Resource 경계
[구현·검증 근거](../evidence/P1.2/2026-12-18-NAMESPACED-CAPABILITY-RESOURCE.md). CapabilityMatrix의 공통 9 entries/demand()는 유지. trailing optional extensions는 EngineExtensionKey(exact descriptor, kind, version)로만 선택; 미등록/다른 버전 UNKNOWN, 공통 이름/중복/혼합 descriptor 거부. optional schema는 typed capabilities/resource specs, exact declaration identity와 unit/state/provenance를 가진 별도 profile. 기존 estimate_resources common tuple/10 operation 및 family validators/builders 유지. 선택적 proof 검사는 실행 권한/실측 호환성 아님. 새로운 service probe·운영 검증은 후속 단계.

## 5C 제3 합성 확장 예제
[근거](../evidence/P1.2/2026-12-18-SGLANG-SYNTHETIC-EXTENSION.md): `sglang-synthetic` 및 `synthetic-sglang-v1`은 trusted 시험 composition에서만 명시 등록. 1 ACTIVE/2 EXPERIMENTAL, 같은 schema 및 정확 adapter version, no fallback; retire metadata/과거 parser 분리. 기존 Core/Engine/Fixture 및 common 10연산·9/14 불변. optional static fraction은 GMU가 아니며 CPU/DFLASH 미확인. 실제 SGLang/native 실행·format·capacity·권한 인증이 아님.
