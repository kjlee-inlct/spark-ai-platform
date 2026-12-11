# Task branch and PR routing

Canonical planned branch names and PR routing. Status and dependencies are authoritative in root task.md; live refs and PR state are authoritative on GitHub. This map reserves names, not actual refs or PR numbers.

## Rules
- All executable task PRs target the current integration role (initially develop). No task PR targets main or upstream/alzeo-baseline. Release PR is separate: integration or approved release branch -> main.
- Create a branch only when task is eligible and no existing matching branch/PR exists. Base from latest verified integration HEAD after prerequisite PRs merge. Never create all planned refs upfront.
- One executable leaf task = one branch = one PR. Multiple sessions/commits continue the same branch and PR. Search open AND closed/merged PRs by exact head and Task ID before creation; do not reopen merged work. Follow-up fixes use new tracked task ID and branch.
- PR title: [TASK-ID] type: concise goal; PR body includes stable Task ID, plan path, base/head, dependencies, tests and blockers. Actual PR numbers are assigned by GitHub; record only observed numbers. Draft for incomplete work; ready/review/merge under GIT-WORKFLOW.md.
- P0 leaf tasks use listed branches. P1–P8 are umbrella phases; once child tasks are approved in task.md and plans, use child branches directly into integration, NOT a long-lived phase branch plus nested PRs. Umbrella names are reserved fallback only if phase remains a single coherent task by documented decision; do not create both.
- Default serial order: next task starts after prerequisite PR integration and verified gates. P0.3/P0.4/P0.5 may run independently after P0.2, but shared checklist/cursor edits require coordination and conflict review; single-agent sequential execution is default. No stacked PRs without documented exception.
- After merge verify integration ref and record PR/merge SHA in session log and cursor; retain branch until explicit deletion approval. A merged PR does not certify hardware. No auto-merge or release approval is granted by this map.

## Current tasks and reserved names
| ID | Branch | PR title | Prerequisites | Observed/planned state |
|---|---|---|---|---|
| P0.1 | `docs/p0.1-foundation` | [P0.1] Foundation and baseline | NONE | Historical direct bootstrap; do not create retroactive PR |
| GOV-01 | `docs/git-workflow-policy` | [GOV-01] Git governance and task routing | P0.1 | PR #1 OPEN (observed); existing branch exception |
| P0.2 | `docs/p0.2-source-inventory` | [P0.2] Source inventory and history parity | GOV-01,P0.1 | PLANNED |
| P0.3 | `test/p0.3-ci-baseline` | [P0.3] CI and CPU baseline | P0.2 | PLANNED |
| P0.4 | `docs/p0.4-safety-audit` | [P0.4] Installer runtime and security audit | P0.2 | PLANNED |
| P0.5 | `docs/p0.5-source-provenance` | [P0.5] External source and license audit | P0.2 | PLANNED |
| P0.6 | `docs/p0.6-lane-mapping` | [P0.6] Lane mapping and ADRs | P0.3,P0.4,P0.5 | PLANNED |
| P0.7 | `docs/p0.7-p1-scope` | [P0.7] P1 scope and acceptance | P0.6 | PLANNED |
| P1 | `feat/p1-core` | [P1] Recipe and engine adapters | P0.7 | PLANNED umbrella |
| P2 | `feat/p2-resources` | [P2] GB10 resource manager | P1 | PLANNED umbrella |
| P3 | `feat/p3-orchestration` | [P3] Runtime and orchestration | P2 | PLANNED umbrella |
| P4 | `feat/p4-gateway` | [P4] Gateway and protocols | P3 | PLANNED umbrella |
| P5 | `feat/p5-registry` | [P5] Registry and Forge | P4 | PLANNED umbrella |
| P6 | `feat/p6-lab` | [P6] Benchmark and AI Lab | P5 | PLANNED umbrella |
| P7 | `feat/p7-cockpit` | [P7] Cockpit and CLI | P6 | PLANNED umbrella |
| P8 | `feat/p8-release` | [P8] Installation and operational acceptance | P7 | PLANNED umbrella |

P0.1 was completed as direct bootstrap commits on develop, not on its reserved historical name. GOV-01 is the active governance PR and must be resolved before normal task flow adopts this policy.

## Proposed child task reservations (not yet activated)
These are initial names and sequential dependencies within each phase; prior phase must be accepted first. Expand task.md and individual implement_plan.md before creation, revise against audit findings through reviewed changes. Every row targets integration directly. Acceptance child closes phase only if all mandatory gates are satisfied.

| ID | Reserved branch | Planned PR title | Dependency |
|---|---|---|---|
| P1.1 | `feat/p1.1-recipe-schema` | [P1.1] Recipe schema and digest | Previous phase acceptance |
| P1.2 | `feat/p1.2-engine-contract` | [P1.2] Engine contract and fixtures | P1.1 |
| P1.3 | `refactor/p1.3-lane-adapters` | [P1.3] Inherited lane adapters | P1.2 |
| P1.4 | `test/p1.4-core-acceptance` | [P1.4] Core acceptance | P1.3 |
| P2.1 | `feat/p2.1-resource-observation` | [P2.1] Resource observations | Previous phase acceptance |
| P2.2 | `feat/p2.2-memory-policy` | [P2.2] Memory policies | P2.1 |
| P2.3 | `feat/p2.3-ple-storage` | [P2.3] PLE ATS and storage | P2.2 |
| P2.4 | `test/p2.4-resource-acceptance` | [P2.4] Fake GB10 acceptance | P2.3 |
| P3.1 | `feat/p3.1-runtime-journal` | [P3.1] Runtime journal and ownership | Previous phase acceptance |
| P3.2 | `feat/p3.2-lifecycle-manager` | [P3.2] Lifecycle and switching | P3.1 |
| P3.3 | `feat/p3.3-admission-queue` | [P3.3] Admission and queue | P3.2 |
| P3.4 | `feat/p3.4-pin-ttl` | [P3.4] Pin priority and TTL | P3.3 |
| P3.5 | `test/p3.5-runtime-acceptance` | [P3.5] Recovery and race acceptance | P3.4 |
| P4.1 | `refactor/p4.1-native-gateway` | [P4.1] Native gateway | Previous phase acceptance |
| P4.2 | `feat/p4.2-openai-anthropic` | [P4.2] OpenAI and Anthropic contracts | P4.1 |
| P4.3 | `feat/p4.3-ollama-adapter` | [P4.3] Ollama adapter | P4.2 |
| P4.4 | `feat/p4.4-litellm-integration` | [P4.4] Optional LiteLLM | P4.3 |
| P4.5 | `test/p4.5-gateway-acceptance` | [P4.5] Protocol acceptance | P4.4 |
| P5.1 | `feat/p5.1-registry` | [P5.1] Immutable registry | Previous phase acceptance |
| P5.2 | `feat/p5.2-sparkrun-import` | [P5.2] Secure SparkRun import | P5.1 |
| P5.3 | `feat/p5.3-recipe-forge` | [P5.3] Forge and activation | P5.2 |
| P5.4 | `test/p5.4-registry-acceptance` | [P5.4] Registry acceptance | P5.3 |
| P6.1 | `feat/p6.1-benchmark` | [P6.1] Benchmark harness | Previous phase acceptance |
| P6.2 | `feat/p6.2-tool-agent-eval` | [P6.2] Tool and agent evaluation | P6.1 |
| P6.3 | `feat/p6.3-auto-fix` | [P6.3] Proposal-only Auto-Fix | P6.2 |
| P6.4 | `feat/p6.4-optimizer` | [P6.4] Optimizer | P6.3 |
| P6.5 | `test/p6.5-lab-acceptance` | [P6.5] Lab acceptance | P6.4 |
| P7.1 | `feat/p7.1-control-api` | [P7.1] Control API and auth | Previous phase acceptance |
| P7.2 | `feat/p7.2-cockpit` | [P7.2] Cockpit views | P7.1 |
| P7.3 | `feat/p7.3-cli-profiles` | [P7.3] CLI and profiles | P7.2 |
| P7.4 | `test/p7.4-ui-acceptance` | [P7.4] UI acceptance | P7.3 |
| P8.1 | `feat/p8.1-installer` | [P8.1] Installer and migration | Previous phase acceptance |
| P8.2 | `feat/p8.2-backup-recovery` | [P8.2] Backup recovery and cleanup | P8.1 |
| P8.3 | `test/p8.3-hardware-acceptance` | [P8.3] Approved hardware acceptance | P8.2 |
| P8.4 | `docs/p8.4-release-readiness` | [P8.4] Release readiness and evidence | P8.3 |

## PR tracking record
For active leaf task record task ID, actual branch, integration target, creation base SHA, current head (observed), PR number/state, dependency PRs, review/CI status, merge SHA and next action in CURRENT and SESSION-LOG. Use NONE for nonexistent PR; PLANNED is not created. Closed unmerged PR is not DONE. If policy changes, update this map and task.md together.
