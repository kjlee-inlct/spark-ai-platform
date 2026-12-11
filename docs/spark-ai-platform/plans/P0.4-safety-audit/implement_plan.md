# P0.4 — Installer, ownership and security audit

Status: TODO. Dependencies: P0.2. Scope: SOURCE_ONLY unless separate approval.

## Goal
Audit all operational mutation paths before runtime refactor.

## Read first
Read install.sh, get.sh, uninstall.sh, switch-model.sh, lanes/, systemd/, dashboard/, servers/.

## Implementation checklist
- [ ] 소스 분석 체크포인트 (SA-01, SA-02, SA-04, SA-05, SA-06, SA-09): 설치·권한·보안 감사 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 소유권, 실패 처리, 외부 부작용.
- [ ] Trace start/stop/restart/cleanup/download/update call paths and authority.
- [ ] Inventory system paths, ports, sudoers, Docker socket, auth, CSRF and external requests.
- [ ] Map ownership and bypasses; distinguish observed source from hypotheses.
- [ ] Review scheduled workflows and upstream URLs; propose safe migration.
- [ ] Produce risk register with severity, evidence, mitigation, acceptance owner and residual risk.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
audits/RUNTIME-OWNERSHIP-AUDIT.md, INSTALLER-AUDIT.md, SECURITY-AUDIT.md, RISK-REGISTER.md.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Source-only audit; no service changes.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
