# Implementation plans

Each task has a stable folder and implement_plan.md. [Master checklist](../../../task.md) is authoritative for task status; plans contain work steps, outputs and acceptance evidence. P0.7 defines P1 technical scope; expand each later phase plan separately in P0.8-5.1~5.9 (16 total P0.8 checkpoints) before P1 starts, preserving IDs and dependencies; refine affected plans against current evidence before each child implementation.

- [P0.1 — Foundation and Git baseline](P0.1-foundation/implement_plan.md)
- [P0.2 — Source inventory and history parity](P0.2-inventory/implement_plan.md)
- [P0.3 — CI and CPU baseline](P0.3-ci-baseline/implement_plan.md)
- [P0.4 — Installer, ownership and security audit](P0.4-safety-audit/implement_plan.md)
- [P0.5 — External source and license audit](P0.5-provenance/implement_plan.md)
- [P0.6 — Lane mapping and ADRs](P0.6-lane-mapping/implement_plan.md)
- [P0.7 — P1 scope and acceptance](P0.7-p1-scope/implement_plan.md) — DONE 7/7 ([종료 보고서](../audits/P0.7-CLOSURE.md), PR #8 MERGED)
- [P0.8 — Phase 0 closure and P1–P9 execution planning](P0.8-phase-closure/implement_plan.md) — [공통 규칙](P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [외부 갱신](P0.8-phase-closure/UPSTREAM-REVIEW-PLAN.md), [공통 구현 경계](P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md), [보존·갱신 경계](P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md), [계획 이력 01](P0.8-phase-closure/PLAN-HISTORY-01.md)
- [P1 — Recipe and engine adapters](P1-core/implement_plan.md) — [P1.1](P1-core/P1.1-recipe-schema/implement_plan.md) (계획 작성, TODO), [P1.2](P1-core/P1.2-engine-contract/implement_plan.md) (계획 작성, TODO), [P1.3](P1-core/P1.3-lane-adapters/implement_plan.md) (계획 작성, TODO), [P1.4](P1-core/P1.4-core-acceptance/implement_plan.md) (계획 작성, TODO); [P1 계획 수용·추적](P1-core/P1-PLAN-ACCEPTANCE.md) -5.1 DONE, P1 실제 TODO.
- [P2 — GB10 resource manager](P2-resources/implement_plan.md) — [P2.1](P2-resources/P2.1-resource-observation/implement_plan.md) (계획 작성, TODO); [P2.2](P2-resources/P2.2-memory-policy/implement_plan.md) (계획 작성, TODO), [메모리 계약](P2-resources/P2.2-memory-policy/MEMORY-POLICY-CONTRACT.md); [P2.3](P2-resources/P2.3-ple-storage/implement_plan.md) (계획 작성, TODO), [PLE/저장소](P2-resources/P2.3-ple-storage/PLE-STORAGE-CONTRACT.md), [예약/반환](P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md); [P2.4](P2-resources/P2.4-resource-acceptance/implement_plan.md) (계획 작성, TODO); [P2 계획 수용·추적](P2-resources/P2-PLAN-ACCEPTANCE.md) (4/4, 39 그룹).
- [P3 — Runtime and orchestration](P3-orchestration/implement_plan.md) — [P3.1](P3-orchestration/P3.1-runtime-journal/implement_plan.md) (계획 작성, TODO), [Journal/Authority](P3-orchestration/P3.1-runtime-journal/JOURNAL-AUTHORITY-CONTRACT.md); [P3.2](P3-orchestration/P3.2-lifecycle-manager/implement_plan.md) (계획 작성, TODO), [Lifecycle 계약](P3-orchestration/P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md); [P3.3](P3-orchestration/P3.3-admission-queue/implement_plan.md) (계획 작성, TODO), [Admission/Queue 계약](P3-orchestration/P3.3-admission-queue/ADMISSION-QUEUE-CONTRACT.md); [P3.4](P3-orchestration/P3.4-pin-ttl/implement_plan.md) (계획 작성, TODO), [Pin/Priority/TTL 계약](P3-orchestration/P3.4-pin-ttl/PIN-PRIORITY-TTL-CONTRACT.md); [P3.5](P3-orchestration/P3.5-runtime-acceptance/implement_plan.md) (계획 작성, TODO), [P3 계획 수용](P3-orchestration/P3-PLAN-ACCEPTANCE.md), [위험 50개 추적](P3-orchestration/P3-RISK-TRACE.md); 5/5 계획 완료.
- [P4 — Gateway and protocols](P4-gateway/implement_plan.md) — [P4.1](P4-gateway/P4.1-native-gateway/implement_plan.md) (계획 작성, TODO), [Native Gateway 계약](P4-gateway/P4.1-native-gateway/NATIVE-GATEWAY-CONTRACT.md); [P4.2](P4-gateway/P4.2-openai-anthropic/implement_plan.md) (계획 작성, TODO), [OpenAI/Anthropic 계약](P4-gateway/P4.2-openai-anthropic/OPENAI-ANTHROPIC-CONTRACT.md); [P4.3](P4-gateway/P4.3-ollama-adapter/implement_plan.md) (계획 작성, TODO), [Ollama 계약](P4-gateway/P4.3-ollama-adapter/OLLAMA-ADAPTER-CONTRACT.md); P4.4~4.5 계획 잔여.
- [P5 — Registry and Forge](P5-registry/implement_plan.md)
- [P6 — Benchmark and AI Lab](P6-lab/implement_plan.md)
- [P7 — Cockpit and CLI](P7-cockpit/implement_plan.md)
- [P8 — Installation and release preparation](P8-release/implement_plan.md)
- [P9 — 집중 통합 검증 및 안정화](P9-validation/implement_plan.md) — 예약, -5.9에서 6 child 상세 계획. [구현·검증 정책](../workflow/IMPLEMENTATION-VALIDATION-POLICY.md).

Use [template](TEMPLATE.md) for new tasks. Plans are not proof of execution. Update evidence and progress alongside changes.
