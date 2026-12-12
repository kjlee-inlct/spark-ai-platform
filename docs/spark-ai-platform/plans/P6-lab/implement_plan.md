# P6 — Benchmark and AI Lab

Status: TODO. Dependencies: P5. Scope: SOURCE_ONLY unless separate approval.

## Goal
Comparable benchmark and constrained AI development lab.

## Read first
Spark Studio audit, Alzeo benchmark docs.

## Implementation checklist
- [ ] [개발 도구 비교](../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md) 및 [벤치마크 비교](../../research/comparisons/BENCHMARK-COMPARISON.md)를 격리된 workload/품질/rollback 시험과 연결한다.
- [ ] 소스 분석 체크포인트 (SA-08): 각 Benchmark/Eval child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 측정 도구 및 격리.
- [ ] Define pinned workload, quality metrics, TTFT/TPS, memory and concurrency evidence.
- [ ] Implement tool eval and agent task fixtures.
- [ ] Implement proposal-only Auto-Fix and optimizer with approval and isolated execution.
- [ ] Test regression rejection, bounded retries, rollback and secret redaction.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
Benchmark harness, evaluation reports, development lab.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; live GPU and external Agent data transmission require approval.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
