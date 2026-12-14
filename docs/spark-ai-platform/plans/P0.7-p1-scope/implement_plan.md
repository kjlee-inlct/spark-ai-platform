# P0.7 — P1 scope and acceptance

Status: TODO. Dependencies: P0.6. Scope: SOURCE_ONLY unless separate approval.

## Goal
Define and accept the minimal P1 slice, retaining all existing P0 gate reviews. Final cross-phase closure and P1–P8 execution planning belong to [P0.8](../P0.8-phase-closure/implement_plan.md).

## Read first
Read P0 evidence, roadmap and contract drafts.

## Implementation checklist
- [ ] [기능 채택 추적표](../../research/decisions/FEATURE-ADOPTION-MATRIX.md)의 각 기능을 Task, 계약, 수용시험 및 라이선스/미확인 근거에 연결한다. 후속 Task 계획에 해당 비교 재검토 시점을 명시한다.
- [ ] 소스 분석 체크포인트 (SA-03, SA-07, SA-11): P1 범위 및 수용 조건 확정 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 계약과 구현의 차이.
- [ ] Review all P0 gates and unresolved blockers; do not waive mandatory gates silently.
- [ ] Specify two distinct engine fixtures, schema and adapter acceptance tests.
- [ ] Split P1 into numbered subtasks with dependencies and scope.
- [ ] Record approved decisions or pending operator review.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
P0 acceptance report (P0.7 scope and inputs for final P0.8 review); expanded P1 plan and task checklist. No P1 implementation or branch activation before P0.8 integration.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
P0.7 not started. Phase 0 final closure is P0.8; retain all P0.7 acceptance conditions.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
