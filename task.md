# Master task checklist

Canonical task IDs and completion checklist. Current pointer: [CURRENT.md](docs/spark-ai-platform/workflow/CURRENT.md). Detailed plans are linked below. Phase-level P1–P8 plans are initial drafts; expand into numbered subtasks before implementation. P0.1 DONE applies only to original foundation documentation and observed baseline, not full history/CI validation.

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [x] | P0.1 | Foundation and Git baseline | DONE | — | [plan](docs/spark-ai-platform/plans/P0.1-foundation/implement_plan.md) | `docs/p0.1-foundation` | Historical direct |
| [ ] | P0.2 | Source inventory and history parity | IN_PROGRESS | P0.1,GOV-01 | [plan](docs/spark-ai-platform/plans/P0.2-inventory/implement_plan.md) | `docs/p0.1-foundation` | Historical direct | `docs/p0.2-source-inventory` | PLANNED |
| [ ] | P0.3 | CI and CPU baseline | TODO | P0.2 | [plan](docs/spark-ai-platform/plans/P0.3-ci-baseline/implement_plan.md) | `docs/p0.2-source-inventory` | PLANNED | `test/p0.3-ci-baseline` | PLANNED |
| [ ] | P0.4 | Installer, ownership and security audit | TODO | P0.2 | [plan](docs/spark-ai-platform/plans/P0.4-safety-audit/implement_plan.md) | `docs/p0.2-source-inventory` | PLANNED | `docs/p0.4-safety-audit` | PLANNED |
| [ ] | P0.5 | External source and license audit | TODO | P0.2 | [plan](docs/spark-ai-platform/plans/P0.5-provenance/implement_plan.md) | `docs/p0.2-source-inventory` | PLANNED | `docs/p0.5-source-provenance` | PLANNED |
| [ ] | P0.6 | Lane mapping and ADRs | TODO | P0.3,P0.4,P0.5 | [plan](docs/spark-ai-platform/plans/P0.6-lane-mapping/implement_plan.md) | `docs/p0.6-lane-mapping` | PLANNED |
| [ ] | P0.7 | P1 scope and acceptance | TODO | P0.6 | [plan](docs/spark-ai-platform/plans/P0.7-p1-scope/implement_plan.md) | `docs/p0.6-lane-mapping` | PLANNED | `docs/p0.7-p1-scope` | PLANNED |
| [ ] | P1 | Recipe and engine adapters | TODO | P0.7 | [plan](docs/spark-ai-platform/plans/P1-core/implement_plan.md) | `docs/p0.7-p1-scope` | PLANNED | `feat/p1-core` | Umbrella; child PRs planned |
| [ ] | P2 | GB10 resource manager | TODO | P1 | [plan](docs/spark-ai-platform/plans/P2-resources/implement_plan.md) | `feat/p1-core` | Umbrella; child PRs planned | `feat/p2-resources` | Umbrella; child PRs planned |
| [ ] | P3 | Runtime and orchestration | TODO | P2 | [plan](docs/spark-ai-platform/plans/P3-orchestration/implement_plan.md) | `feat/p2-resources` | Umbrella; child PRs planned | `feat/p3-orchestration` | Umbrella; child PRs planned |
| [ ] | P4 | Gateway and protocols | TODO | P3 | [plan](docs/spark-ai-platform/plans/P4-gateway/implement_plan.md) | `feat/p3-orchestration` | Umbrella; child PRs planned | `feat/p4-gateway` | Umbrella; child PRs planned |
| [ ] | P5 | Registry and Forge | TODO | P4 | [plan](docs/spark-ai-platform/plans/P5-registry/implement_plan.md) | `feat/p4-gateway` | Umbrella; child PRs planned | `feat/p5-registry` | Umbrella; child PRs planned |
| [ ] | P6 | Benchmark and AI Lab | TODO | P5 | [plan](docs/spark-ai-platform/plans/P6-lab/implement_plan.md) | `feat/p5-registry` | Umbrella; child PRs planned | `feat/p6-lab` | Umbrella; child PRs planned |
| [ ] | P7 | Cockpit and CLI | TODO | P6 | [plan](docs/spark-ai-platform/plans/P7-cockpit/implement_plan.md) | `feat/p6-lab` | Umbrella; child PRs planned | `feat/p7-cockpit` | Umbrella; child PRs planned |
| [ ] | P8 | Installation and operational acceptance | TODO | P7 | [plan](docs/spark-ai-platform/plans/P8-release/implement_plan.md) | `feat/p7-cockpit` | Umbrella; child PRs planned | `feat/p8-release` | Umbrella; child PRs planned |

| [ ] | GOV-01 | Git governance and task routing | IN_PROGRESS | P0.1 | [plan](docs/spark-ai-platform/plans/GOV-01-git-governance/implement_plan.md) | `docs/git-workflow-policy` | #1 OPEN |

## Completion rules
- DONE requires checked plan acceptance steps, evidence and commit verification; a blocked gate remains unchecked.
- IN_PROGRESS is the active documentation/audit cursor, not proof an execution has started.
- Update checklist, active plan, CURRENT, implementation status and session log in one change. Keep task IDs stable; record split/added tasks and dependencies here.
- Hardware approval is separate; a phase may have source-only evidence without operational certification.

Branch and PR selection follows [Git workflow](docs/spark-ai-platform/workflow/GIT-WORKFLOW.md). The active task branch and PR are recorded in CURRENT.md; discover live state before work.

See [task branch and PR map](docs/spark-ai-platform/workflow/TASK-BRANCH-PR-MAP.md) for exact routing and proposed child reservations. GOV-01 is pending integration; P0.2 audit is queued, not started.
