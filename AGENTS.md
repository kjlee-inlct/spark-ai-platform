# Agent entry point — Spark AI Platform

Applies to all agents and all paths in this repository unless a narrower instruction is compatible with these rules. Start here even in a new conversation with no history.

1. Read [agent.md](agent.md), [rules.md](rules.md), [task.md](task.md) and [CURRENT.md](docs/spark-ai-platform/workflow/CURRENT.md).
2. Read the active task's linked implementation plan, relevant contracts, [project index](docs/spark-ai-platform/README.md) and [handoff](docs/spark-ai-platform/SESSION-HANDOFF-PROMPT.md).
3. Discover integration/active task branches and open PRs using [Git workflow](docs/spark-ai-platform/workflow/GIT-WORKFLOW.md); verify SHA, ancestry and working tree; reconcile changes since checkpoint. Do not assume the conversation is current.
4. Resume the first actionable unchecked task whose dependencies are satisfied. Execute within user-authorized scope, verify, and commit coherent changes on the task branch and create/reuse a PR under the Git workflow. Update task checklist, current pointer, plan evidence, implementation status and session log together.
5. Report exact commit, tests, blockers and next task. Never treat planned or upstream-reported features as locally validated.

Default SOURCE_ONLY. No live GPU, downloads, system/service changes, deletion, or deployment without separate operator approval. Preserve original Alzeo history, main and baseline. Never force push. Do not copy unlicensed third-party code.

For environments without GitHub connector, use local git/gh if available; otherwise prepare a patch and explicitly report no commit. Do not fabricate a successful tool action.

Use [task branch and PR map](docs/spark-ai-platform/workflow/TASK-BRANCH-PR-MAP.md) for reserved names and routing; verify actual refs and PR numbers live before creating anything.
