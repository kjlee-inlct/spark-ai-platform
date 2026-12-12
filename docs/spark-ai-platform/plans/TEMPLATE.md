# Task ID — implementation plan

Status / dependency IDs / scope:
Goal and non-goals:
Read first (source/contracts):
Inputs and assumptions:
Implementation steps (checkboxes):
Expected files/artifacts:
Acceptance tests and negative paths:
Rollback / security / compatibility:
Evidence (SHA, commands, exit status, test count, environment):
Blockers:
Next exact action:

Mark checks complete only with evidence. Update master task.md, CURRENT, IMPLEMENTATION-STATUS and SESSION-LOG in same checkpoint.

Branch / PR title (한국어) / integration target / dependency PRs:
Permanent documents to create or update / index links:
Follow [문서 규약](../workflow/DOCUMENTATION-STANDARD.md) and standing Git delegation.

## 소스 분석 체크포인트 (실제 구현 순서에 삽입)
- [ ] 변경 전 관련 SA 파트의 기존 분석과 기준 SHA를 확인하고 필요한 범위만 검토한다.
- [ ] 검증 후 새 근거를 상세 문서에 누적하고 인덱스를 갱신한다. 과거 근거는 보존한다.

## 종료 문서 게이트
- [ ] 수용 조건 충족 근거와 task.md/계획 DONE, CURRENT/상태/세션 로그/라우팅/인수인계를 동일 Task PR에 반영한다. 실제 Merge SHA 및 MERGED 상태는 발생 전 기록하지 않는다.
- [ ] 종료 문서가 포함된 최종 head의 CI 및 diff 검토 후 Merge하고 원격 PR 및 통합 ref를 확인한다. 다음 Task에 이전 종료 변경을 전가하지 않는다.

외부 저장소 기능을 참조하는 경우 [비교 분석 인덱스](../research/README.md)의 해당 R/C/D ID와 검증된 revision, 라이선스, 채택 근거 및 관련 시험을 구현 전 체크포인트에 연결한다. 기존 계획·근거 보존.
