# P7 — Cockpit and CLI

Status: TODO. Dependencies: P6. Scope: SOURCE_ONLY unless separate approval.

## Goal
Unified Cockpit and CLI with safe control API.

## Read first
Existing dashboard, approved runtime/gateway contracts.

## Implementation checklist
- [ ] [개발 도구 비교](../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md) 및 [보안 비교](../../research/comparisons/SECURITY-COMPARISON.md)를 역할/인증/CLI/UI 계약에 연결한다.
- [ ] 소스 분석 체크포인트 (SA-09, SA-06): 각 Cockpit/CLI child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: API, 권한 및 사용자 흐름.
- [ ] Preserve authentication and add role/CSRF checks.
- [ ] Expose model/recipe/runtime/gateway/bench/maintenance views through control API.
- [ ] Add CLI and beginner/advanced profiles.
- [ ] Test authorization, state consistency, browser UX and failure messages.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
Cockpit, CLI, UI and management API tests.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; no direct GPU control from UI.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
