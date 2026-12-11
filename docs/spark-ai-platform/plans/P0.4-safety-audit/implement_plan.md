# P0.4 — Installer, ownership and security audit

Status: TODO. Dependencies: P0.2. Scope: SOURCE_ONLY unless separate approval.

## Goal
Audit all operational mutation paths before runtime refactor.

## Read first
Read install.sh, get.sh, uninstall.sh, switch-model.sh, lanes/, systemd/, dashboard/, servers/.

## Implementation checklist
- [ ] Trace start/stop/restart/cleanup/download/update call paths and authority.
- [ ] Inventory system paths, ports, sudoers, Docker socket, auth, CSRF and external requests.
- [ ] Map ownership and bypasses; distinguish observed source from hypotheses.
- [ ] Review scheduled workflows and upstream URLs; propose safe migration.
- [ ] Produce risk register with severity, evidence, mitigation, acceptance owner and residual risk.

## Deliverables
audits/RUNTIME-OWNERSHIP-AUDIT.md, INSTALLER-AUDIT.md, SECURITY-AUDIT.md, RISK-REGISTER.md.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Source-only audit; no service changes.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
