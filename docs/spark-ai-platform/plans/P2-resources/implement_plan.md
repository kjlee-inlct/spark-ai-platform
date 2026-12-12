# P2 — GB10 resource manager

Status: TODO. Dependencies: P1. Scope: SOURCE_ONLY unless separate approval.

## Goal
Implement resource observations and fail-closed GB10 policy.

## Read first
contracts/RESOURCE.md; memory/ATS and storage audits.

## Implementation checklist
- [ ] [자원 비교](../../research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md)를 엔진별 memory/PLE/ATS 및 stale/pressure 시험과 대조한다.
- [ ] 소스 분석 체크포인트 (SA-04, SA-05): 각 자원 정책 child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: GB10 관측, 메모리, 저장소.
- [ ] Define observation freshness and ownership evidence.
- [ ] Implement fixed/adaptive/profiled estimates, ATS/PLE and storage checks.
- [ ] Test fake GB10 stale observations, memory pressure, release timeout and external workload.
- [ ] Document real-device tests requiring approval.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
Resource manager, fake fixtures and hardware test plan.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; no real GPU authorized.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
