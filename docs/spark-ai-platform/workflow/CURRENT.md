# Current resume pointer

- Project: Spark AI Platform
- Integration branch (initial role): develop
- Active task branch: docs/git-workflow-policy for GOV-01; P0.2 reserved docs/p0.2-source-inventory (not created)
- Active task PR: #1 for GOV-01; NONE for P0.2
- Governance change: GOV-01, docs/git-workflow-policy, PR #1 OPEN (last observed); resolve before P0.2 starts
- Immutable base: d4d82c196e378133670f1c8825537845974c0ce5
- Last verified prior checkpoint: 53545d8c6ef1def7a8ad6d646fd200243a90656c (initial governance PR commit)
- Scope: SOURCE_ONLY
- Active task: GOV-01 (IN_PROGRESS, policy PR pending); P0.2 queued, no inventory evidence yet
- Plan: [GOV-01](../plans/GOV-01-git-governance/implement_plan.md); next [P0.2](../plans/P0.2-inventory/implement_plan.md)
- Checklist: [task.md](../../../task.md)
- Next exact action: verify PR #1 review/CI and merge only if authorized; after integration, retrieve selected P0.2 task branch recursive tree, verify completeness, enumerate tracked blobs/gitlinks with SHA and categories; produce file-level inventory and reuse/refactor classification with REVIEW for unresolved files. Separately verify historical refs/tags/LFS using local git if available; record connector limitation otherwise.
- Blockers: full ref parity and local fsck not verified; baseline CI not run; external code license audit incomplete. No hardware approval.
- Do not merge existing diverged branches or modify upstream code during this audit.

This document is a resume cursor, not a moving HEAD declaration. A commit cannot contain its own SHA; record prior verified checkpoint and verify current HEAD at entry. See [session log](SESSION-LOG.md).

Routing: [TASK-BRANCH-PR-MAP.md](TASK-BRANCH-PR-MAP.md).
