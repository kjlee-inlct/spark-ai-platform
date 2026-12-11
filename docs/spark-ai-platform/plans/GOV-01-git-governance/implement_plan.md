# GOV-01 — Git governance and task routing

Status: IN_PROGRESS. Dependency: P0.1. Scope: documentation only.
Branch: docs/git-workflow-policy. PR: #1 (observed OPEN). Target: integration (develop).

- [x] Define dynamic branch selection, commit/PR policy and template (commit 53545d8c6ef1def7a8ad6d646fd200243a90656c).
- [ ] Verify task routing map, checklist and resume cursor in resulting remote commit.
- [ ] Inspect exact PR head CI and review; address blockers.
- [ ] Merge only with authorization and required gates; verify integration ref.
- [ ] Record merged SHA and advance CURRENT to P0.2.

No runtime operations, no server-side protection changes. If review/CI/authorization missing, leave PR open and record blockers. P0.2 branch created only after GOV-01 integrated.
