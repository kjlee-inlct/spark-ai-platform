# Runtime contract v0 draft

Single authority over owned GPU workloads. Persist job ID, recipe digest, image digest, container ID, service identity, PID/start identity where relevant, port ownership, lease generation and journal transitions. Lock across all start/stop paths; external workloads block incompatible changes.

States: idle, preflight, draining, stopping, waiting-release, starting, loading, warming, verifying, ready, degraded, wedged, failed, recovering, blocked. Every transition records reason, actor and evidence; no state jump based only on desired state. Before restart reconcile durable journal with actual Docker/systemd/process and resource evidence. Stale or unknown ownership blocks mutation.

Switch preflights target before draining source; verify shutdown and memory stabilization before launch; verify health plus bounded real generation before routing. Rollback requires the old recipe and resources to be valid and a fresh readiness check. Failed recovery is failed, not ready. Cancellation and duplicate requests are idempotent; use bounded deadlines, no infinite restart loop.
