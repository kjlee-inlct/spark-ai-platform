# Git, branch, commit and PR workflow (normative)

## Discover before selecting
The newest commit by date is not necessarily the correct working branch. Read repository default branch, all relevant remote refs, open PRs (head/base/state), current task cursor and recorded checkpoint. Read the policy and cursor on the integration branch and, if a task branch is recorded, its own current cursor and diff. Verify ancestry, ahead/behind, permissions, local dirty work and existing task ownership. Never choose a branch by timestamp alone or assume develop is always the work branch.

Selection order: explicit user branch/scope (subject to safety); recorded active task branch with matching task and valid ancestry; existing open PR for the same task; otherwise create a task branch from current integration HEAD. If cursor and PR conflict, inspect evidence; do not merge unrelated or stale branches. Record unresolved conflict as BLOCKED. For local git use fetch (no reset), status, branch -vv, log, merge-base; for remote agents use equivalent GitHub reads.

## Branch roles
| Role | Initial name | Policy |
|---|---|---|
| Release | main | only reviewed release PR from integration; explicit release authorization |
| Integration | develop | current default target for task PRs; role may change only by documented decision |
| Immutable upstream baseline | upstream/alzeo-baseline | never write or merge into |
| Task | feat/<task>-<slug>, fix/<task>-<slug>, docs/<task>-<slug>, test/<task>-<slug>, refactor/<task>-<slug> | one coherent task per branch |
| Upstream port | sync/alzeo-<sha-or-version> | reviewed selective port, not blind merge |
| Release preparation | release/<version> | separate approved release workflow |

Existing inherited feat/platform-doctor and claude/epic-mccarthy-evpuhg are divergent reference branches, not active task branches. Preserve them. Do not force push or delete branches/tags. Direct integration commits only for explicitly authorized bootstrap/emergency exception, documented in session log; normal work uses PR.

## Commit rules
Use atomic, reviewable commits with source, tests, task evidence and related docs. Message: type(scope): imperative summary; e.g. docs(p0.2): inventory inherited source. Types feat, fix, docs, test, refactor, chore, ci, perf, security. Do not commit secrets, models, caches, raw logs or unrelated changes. Verify expected parent and remote head before writing; reconcile concurrent commits without force. Keep task ID and rationale in body when useful. Use non-force merge commits for synchronization if needed; avoid history rewriting on shared branches.

## PR lifecycle
Create or reuse one PR per coherent task to integration. Draft while incomplete; include task ID, scope, source/base/head SHA, changed behavior, verification commands/results, blockers, risks, rollback, and linked plan. Review exact diff and tests, resolve conflicts and review threads, refresh base and head, re-run affected checks after changes. Self-review is not independent approval. Mark ready only when task acceptance is satisfied. Merge only with user authorization or explicit standing delegation, required CI green on current head (and merge result if required), no unresolved blocking findings, and allowed scope. Do not bypass checks or fake approvals. If CI is pending, absent, or failed, record it and keep PR open; no automatic exception. Documentation-only PRs follow same policy unless an explicit documented exception is approved. Preserve history via merge commit by default; no squash/rebase of inherited history. Verify merged SHA and integration ref; update next-task cursor via reviewed checkpoint. Release PR to main requires separate approval and operational gates; no release/tag/deploy implied by task merge.

## Resume and checkpoints
CURRENT.md records integration branch, active task branch (or NONE), PR number/state (or NONE), last verified prior SHA, task ID, next step and blockers. Read live PR/ref each session. Task branch may contain more recent checkpoint than integration; inspect it before resuming. Never embed a commit's own SHA as a preclaimed result. Record confirmed SHA in subsequent checkpoint or report. Keep unfinished branch and draft PR discoverable; do not start duplicate PRs. After merge, verify integration and clear/advance cursor. If tool cannot create PR or merge, report capability limit and leave branch intact.

## Enforcement status
2026-12-11: GitHub branch metadata reported protected=false for main, develop and baseline; no open PRs at policy drafting. These rules are repository policy, not server-side enforcement. Configure rulesets/required checks separately with explicit authorization; do not claim enabled protections. Existing CI triggers on pull_request and main push; verify current workflow for each PR.

## Task routing
[Task branch and PR map](TASK-BRANCH-PR-MAP.md) reserves names for all current tasks and proposed phase children. Create only eligible leaf task branches from latest integration. Do not create duplicate umbrella and child PRs. Discover actual PR numbers and state live.
