# Orchestration contract v0 draft

Manual and exclusive mode are initial defaults. Future modes: automatic request-driven, pinned, priority, scheduled, multi-resident, development and maintenance. Policy resolves requested model alias into immutable recipe and obtains resource admission plus lifecycle lease; only Runtime Manager performs launch.

Bound queue size and wait time; define priority, aging/fairness, cancellation, overload response, pin ownership and expiry. Never evict a pinned or busy model silently; drain in-flight requests before switch, with explicit timeout policy. Idle TTL starts after last request completion, not arrival. Concurrent requests for same loading target coalesce. Race tests cover competing targets, cancellation, lease expiry, manager restart, duplicate completion and external GPU activity. Multi-resident is disabled until measured and explicitly authorized. No independent llama-swap or Studio runner may bypass authority.
