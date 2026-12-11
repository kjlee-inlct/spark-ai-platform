# P0.3 — CI and CPU baseline

Status: TODO. Dependencies: P0.2. Scope: SOURCE_ONLY unless separate approval.

## Goal
Reproduce inherited CPU baseline and assess CI side effects.

## Read first
Read docs/TESTING.md, tools/ci-local.sh and all .github/workflows.

## Implementation checklist
- [ ] Inventory CI jobs, triggers, dependencies, external writes and credentials.
- [ ] Determine isolated arm64/x86 test capability; inspect runner before use.
- [ ] Run safe static/CPU gates with exact commands and capture exit/status; document skipped architecture-specific tests.
- [ ] Investigate reproducible failures, separate inherited from new; do not weaken tests to pass.
- [ ] Record baseline and CI run URLs or NOT_RUN with blocker.

## Deliverables
audits/CI-BASELINE.md; sanitized test evidence.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
No tests run. develop push does not trigger inherited ci.yml.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

GOV-01의 CI 변경 이후 최신 정책에 따라 전체 회귀 기준선을 검증한다. 문서 PR의 경량 PASS는 전체 기준선 PASS가 아니다.

전체 CPU 회귀는 독립 검증 업무이며 일반 Task PR Merge의 선행 필수 시험이 아니다. 실행하지 못한 결과는 NOT_RUN/BLOCKED로 기록한다. 실제 변경 관련 시험은 유지한다.
