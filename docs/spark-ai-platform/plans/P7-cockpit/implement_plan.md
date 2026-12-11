# P7 — Cockpit and CLI

Status: TODO. Dependencies: P6. Scope: SOURCE_ONLY unless separate approval.

## Goal
Unified Cockpit and CLI with safe control API.

## Read first
Existing dashboard, approved runtime/gateway contracts.

## Implementation checklist
- [ ] Preserve authentication and add role/CSRF checks.
- [ ] Expose model/recipe/runtime/gateway/bench/maintenance views through control API.
- [ ] Add CLI and beginner/advanced profiles.
- [ ] Test authorization, state consistency, browser UX and failure messages.

## Deliverables
Cockpit, CLI, UI and management API tests.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; no direct GPU control from UI.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
