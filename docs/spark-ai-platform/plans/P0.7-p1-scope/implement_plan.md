# P0.7 — P1 scope and acceptance

Status: IN_PROGRESS (2/7, 단계 2 완료). Dependencies: P0.6. Scope: SOURCE_ONLY unless separate approval.

## Goal
Define and accept the minimal P1 slice, retaining all existing P0 gate reviews. Final cross-phase closure and P1–P8 execution planning belong to [P0.8](../P0.8-phase-closure/implement_plan.md).

## Read first
Read P0 evidence, roadmap and contract drafts.

## Implementation checklist
- [x] [기능 채택 추적표](../../research/decisions/FEATURE-ADOPTION-MATRIX.md)의 각 기능을 Task, 계약, 수용시험 및 라이선스/미확인 근거에 연결한다. 후속 Task 계획에 해당 비교 재검토 시점을 명시한다.
- [x] 소스 분석 체크포인트 (SA-03, SA-07, SA-11): P1 범위 및 수용 조건 확정 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 계약과 구현의 차이.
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
입력 fea1f077a4701472bac21cfadce3a691d93a0f46; PR #7 MERGED, 최종 head efabf8b015d198329e230906b7a6af837d920792 / CI 49252606580 SUCCESS, develop push CI 49252791010 SUCCESS. 기존 P0.7 branch 동일 입력에서 재개. P0.7-1 부분: F01~F12 12/12, P0.5-7 후보 24/24 고유·합집합 확인, 6 계약 및 수용시험 계획을 [기능 추적표](../../research/decisions/FEATURE-ADOPTION-MATRIX.md)에 연결. 다음 P1~P8 계획의 재검토 시점 갱신 후 단계 1 체크. 신규 제품 시험 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. 이번 head의 PR/CI는 원격 확인. Phase 0 final closure is P0.8; retain all P0.7 acceptance conditions.

2026-12-15 P0.7-1 DONE (계획 추적 범위): 입력 `7c537e0bb60d60685b18c3d2d2f599a1c3fe723d`, PR #8 OPEN Draft. F01~F12의 기존 관련 Phase를 8개 후속 계획에 연결하고 예약 child별 구현 전 및 Phase 수용 재검토 배치를 기록했다. 기존 체크리스트/권리/위험/Task 의존성 유지. 실제 제품 시험 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. 다음 단계 2 SA-03/07/11 계약·구현 차이 검토. 최종 head의 문서 CI는 원격 확인.

2026-12-15 P0.7-2 DONE (정적 범위): 입력 `718212908c458bf3d8971e772689093e31bb1423` / platform-ci 49357545106 SUCCESS. [SA-03/07/11](../../audits/source-analysis/README.md)의 기존 근거를 재사용하고 9개 고유 원본의 관련 줄 및 blob, 12개 제품 문서·6계약 blob, 최신 4 ADR을 대조했다. GAP01~05 각 파트 및 Adapter 경계를 P1 후보 child/후속 Phase에 연결. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. 다음 단계 3 P0 게이트 및 미해결 차단 검토.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
