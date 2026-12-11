# Gateway contract v0 draft

Default native gateway based on Alzeo keepalive behavior; LiteLLM optional outer gateway. Stable endpoint identity separates API clients from engine ports. OpenAI, Anthropic and Ollama are distinct protocol adapters with documented endpoint/field/error/streaming coverage. No claim of full compatibility until contract tests pass.

Authenticate before reading costly bodies; validate limits and model capability; orchestrator grants request lease before upstream dispatch. Streaming preserves event semantics and backpressure, propagates cancellation/disconnect and releases lease exactly once. Long prefill keepalives must conform to protocol. Reject unsupported fields explicitly; never silently change token/logprob semantics. Health, readiness and metrics have defined exposure policies. Redact keys, prompts and sensitive logs; default loopback engine binding, management auth and CSRF protections. Direct backend bypass is not allowed in managed production mode.
