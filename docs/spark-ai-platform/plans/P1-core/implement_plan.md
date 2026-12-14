# P1 — Recipe and engine adapters

Status: TODO. Dependencies: P0.8 (includes P0.7). Scope: SOURCE_ONLY unless separate approval.

## Goal
Introduce versioned recipe schema and engine adapter without breaking lanes.

## Read first
contracts/RECIPE.md, ENGINE.md; P0 lane map.

## Implementation checklist
- [ ] [엔진 비교](../../research/comparisons/ENGINE-COMPARISON.md) 및 [Recipe 비교](../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md)의 최신 검증 근거를 계약/fixture에 연결한다.
- [ ] 소스 분석 체크포인트 (SA-03, SA-07): 각 Recipe/Adapter child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 엔진과 설정 경계.
- [ ] Define canonical recipe digest, validation and schema fixtures.
- [ ] Implement adapter interface and two distinct engine fixtures.
- [ ] Wrap existing lane behavior without second runtime controller.
- [ ] Test invalid inputs, unsupported capabilities and inherited regression.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
Core contracts, adapters, CPU tests and compatibility docs.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft only; P0.7 defines the minimal P1 slice, [P0.8](../P0.8-phase-closure/implement_plan.md) consolidates and expands P1–P8 plans before P1 starts. Recheck current evidence before each child Task.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
