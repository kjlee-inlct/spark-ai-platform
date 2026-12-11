# Master task checklist

Canonical task IDs and completion checklist. Current pointer: [CURRENT.md](docs/spark-ai-platform/workflow/CURRENT.md). Detailed plans are linked below. Phase-level P1–P8 plans are initial drafts; expand into numbered subtasks before implementation. P0.1 DONE applies only to original foundation documentation and observed baseline, not full history/CI validation.

| Done | ID | Task | State | Dependencies | Implementation plan |
|---|---|---|---|---|---|
| [x] | P0.1 | Foundation and Git baseline | DONE | — | [plan](docs/spark-ai-platform/plans/P0.1-foundation/implement_plan.md) |
| [ ] | P0.2 | Source inventory and history parity | IN_PROGRESS | P0.1 | [plan](docs/spark-ai-platform/plans/P0.2-inventory/implement_plan.md) |
| [ ] | P0.3 | CI and CPU baseline | TODO | P0.2 | [plan](docs/spark-ai-platform/plans/P0.3-ci-baseline/implement_plan.md) |
| [ ] | P0.4 | Installer, ownership and security audit | TODO | P0.2 | [plan](docs/spark-ai-platform/plans/P0.4-safety-audit/implement_plan.md) |
| [ ] | P0.5 | External source and license audit | TODO | P0.2 | [plan](docs/spark-ai-platform/plans/P0.5-provenance/implement_plan.md) |
| [ ] | P0.6 | Lane mapping and ADRs | TODO | P0.3,P0.4,P0.5 | [plan](docs/spark-ai-platform/plans/P0.6-lane-mapping/implement_plan.md) |
| [ ] | P0.7 | P1 scope and acceptance | TODO | P0.6 | [plan](docs/spark-ai-platform/plans/P0.7-p1-scope/implement_plan.md) |
| [ ] | P1 | Recipe and engine adapters | TODO | P0.7 | [plan](docs/spark-ai-platform/plans/P1-core/implement_plan.md) |
| [ ] | P2 | GB10 resource manager | TODO | P1 | [plan](docs/spark-ai-platform/plans/P2-resources/implement_plan.md) |
| [ ] | P3 | Runtime and orchestration | TODO | P2 | [plan](docs/spark-ai-platform/plans/P3-orchestration/implement_plan.md) |
| [ ] | P4 | Gateway and protocols | TODO | P3 | [plan](docs/spark-ai-platform/plans/P4-gateway/implement_plan.md) |
| [ ] | P5 | Registry and Forge | TODO | P4 | [plan](docs/spark-ai-platform/plans/P5-registry/implement_plan.md) |
| [ ] | P6 | Benchmark and AI Lab | TODO | P5 | [plan](docs/spark-ai-platform/plans/P6-lab/implement_plan.md) |
| [ ] | P7 | Cockpit and CLI | TODO | P6 | [plan](docs/spark-ai-platform/plans/P7-cockpit/implement_plan.md) |
| [ ] | P8 | Installation and operational acceptance | TODO | P7 | [plan](docs/spark-ai-platform/plans/P8-release/implement_plan.md) |

## Completion rules
- DONE requires checked plan acceptance steps, evidence and commit verification; a blocked gate remains unchecked.
- IN_PROGRESS is the active documentation/audit cursor, not proof an execution has started.
- Update checklist, active plan, CURRENT, implementation status and session log in one change. Keep task IDs stable; record split/added tasks and dependencies here.
- Hardware approval is separate; a phase may have source-only evidence without operational certification.

Branch and PR selection follows [Git workflow](docs/spark-ai-platform/workflow/GIT-WORKFLOW.md). The active task branch and PR are recorded in CURRENT.md; discover live state before work.
