# Current resume pointer

- Project: Spark AI Platform
- Integration branch (initial role): develop
- Active task branch: NONE for P0.2; discover existing task PR or create from latest integration
- Active task PR: NONE for P0.2
- Governance change: docs/git-workflow-policy (separate PR; inspect live PR status before adopting this policy)
- Immutable base: d4d82c196e378133670f1c8825537845974c0ce5
- Last verified prior checkpoint: 8315cbf644e6451055995deac3ff72fddff1fd6f (agent workflow bootstrap)
- Scope: SOURCE_ONLY
- Active task: P0.2 (IN_PROGRESS, audit queued; no new inventory evidence yet)
- Plan: [P0.2 implement_plan](../plans/P0.2-inventory/implement_plan.md)
- Checklist: [task.md](../../../task.md)
- Next exact action: retrieve selected task branch recursive tree, verify completeness, enumerate tracked blobs/gitlinks with SHA and categories; produce file-level inventory and reuse/refactor classification with REVIEW for unresolved files. Separately verify historical refs/tags/LFS using local git if available; record connector limitation otherwise.
- Blockers: full ref parity and local fsck not verified; baseline CI not run; external code license audit incomplete. No hardware approval.
- Do not merge existing diverged branches or modify upstream code during this audit.

This document is a resume cursor, not a moving HEAD declaration. A commit cannot contain its own SHA; record prior verified checkpoint and verify current HEAD at entry. See [session log](SESSION-LOG.md).
