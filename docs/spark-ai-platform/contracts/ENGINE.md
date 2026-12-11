# Engine adapter contract v0 draft

Adapter exposes discover, capabilities, validate_recipe, estimate_resources, build_launch_plan, observe, health, generation_probe, stop_plan and collect_metrics. Launch/stop execution belongs exclusively to Runtime Manager. Plans use structured argv, immutable image/model references, scoped mounts and explicit ports. Adapter must report unsupported capability rather than silently dropping options.

Existing Alzeo lanes are first compatibility adapters. vLLM, SGLang, llama.cpp, Ollama and TensorFold need independent feature matrices (streaming, tools, embeddings, vision, speculative decoding, PLE, context, logprobs). Health and generation checks are distinct. A process or /v1/models alone does not prove readiness. Tests cover invalid params, missing image, unsupported GPU mode, malformed output and failure after launch.
