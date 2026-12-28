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

## P1~P8 Child 실행 계획의 필수 구성 (P0.8 상세 계획 작성 규칙)

아래 항목은 기존 템플릿을 구체화한다. 상위 계획/Task별 책임 및 관련 SA/연구/계약/ADR의 기존 근거를 연결하고 복제하지 않는다. 각 child 계획이 이전 대화 없이 구현 가능한 수준이 되도록 작성하되 실제 구현·검증 결과는 별도 기록한다.

| 항목 | 필수 내용 |
|---|---|
| 1. 식별·상태 | Task ID, parent, dependency IDs 및 선행 수용/통합, scope, 입력 SHA, 계획 TODO와 실제 결과 구분 |
| 2. 목적·비목표 | 기능 범위, 채택/미채택, 제외 범위 및 기존 호환 |
| 3. 소스 근거 | 기존/변경 원본 경로·revision·blob·줄, 관련 SA/R/C/D/F, 실제 누락 및 미확인 |
| 4. 기술 설계 | 결정/제안/보류 및 근거, 계약/ADR, 소비자·제공자 및 후속 영향 |
| 5. 인터페이스 | package/import 방향, API signature/자료형·단위·버전·오류, 데이터/실행/소유권·동시성/비밀 경계 |
| 6. 파일 | repository-relative 경로, 기존 수정/신규 예정/테스트/문서, 각 책임 및 변경 이유 |
| 7. 구현 | 순서 있는 독립 체크리스트, 소스 분석 전/마감, 부분 체크포인트 |
| 8. 시험 명세 | case ID/관련 요구/위험, 정상·부정·회귀 입력·예상 결과, 기존 수용 조건 및 실패 경계 |
| 9. 시험 실행 계획 | 실제 계획 명령, cwd/환경/의존성/fixture/timeout/기대 exit 및 증거; 실행 전 NOT_RUN, 실제 결과는 해당 child에서 기록 |
| 10. 위험·권리·승인 | 기존 위험 및 G1~G8, 외부 변경 영향, 승인/차단/해소 시점, 실제 운영·GB10·외부 전송 분리 |
| 11. 수용 기준 | child 수용 vs Phase 수용 vs 일반 PR merge, 필수 관련 시험/platform-ci/검토 및 후속 gate |
| 12. 실패·복구 | mutation/ownership 제한, rollback/revert 범위 및 실패 상태, 데이터/legacy/migration 보존 |
| 13. Git·문서 | 예약 branch/PR 제목/base/dependency, Commit 및 종료 문서, merge 후 원격 확인; 실제 branch는 승인 시점만 |
| 14. 증거·재개 | 입력/변경 SHA·실제 명령/환경/결과/제한, 부분 완료·잔여·정확 다음 단계·로그/인덱스 |

해당하지 않는 항목은 이유를 표시한다. 정확한 구현 파일, signature, 알고리즘, 시험 명령이 미정인 필수 항목은 책임/기한/해소 조건을 남기고 계획 수용에 미치는 영향을 판단한다. [P0.8 공통 규칙](P0.8-phase-closure/PLANNING-RULES.md) 및 [단계별 완료 기준](P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md)을 참조한다. 기존 Task ID/순서/의존성 및 과거 실패·미실행 보존.

## 자율 실행 및 Phase 마지막 수용 Child
[자율 개발 및 Phase 전환 규칙](../workflow/AUTONOMOUS-DEVELOPMENT.md)에 따라 계획/실제 차이·실패·권한·세션 재개 절차와 관련 게이트를 적용한다. Phase의 마지막 수용 Child이면 종료 보고서에 다음 Phase 계획 평가(입력 SHA/항목별 근거/영향·정정·보류·판정)를 포함하고 통합 후 최신 기준을 확인한다. 다음 Phase가 없거나 해당하지 않으면 이유를 기록한다. 별도 Task ID 추가 없음.

## 구현 우선 및 P9 이관 필수 항목 (2026-12-16)
[구현·검증 정책](../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용. P1~P8 child는 원 시험 ID/variant 및 전체 합격 조건을 보존하고 최소 필수 실행 vs P9 이관을 구분한다. 구현/시험 자산 작성, 변경 관련 정상·핵심 실패·좁은 계약/필수 안전 시험, exact CI 및 소스 수용, 이관 manifest 필드·목적지·NOT_RUN/FAIL/승인 조건을 명시. 마지막 child는 소스 수용과 다음 계획 평가. P9 child는 기존 14 항목을 사용하여 actual 시험/명령/환경/승인/rollback/정정 재시험 및 증거의 최종 scope를 구체화한다. P9.6은 최종 수용 및 유지보수 인계, 운영 승인 별도.

## 원본 계승 우선 착수·수용 (2026-12-18)
- [ ] [자율 개발 3절](../workflow/AUTONOMOUS-DEVELOPMENT.md)의 원본/참고 actual source·caller/시험·권리, 기존 동작과 차이를 대조하고 기능별 재사용 판단과 READY/CHANGE_REQUIRED/BLOCKED 기록.
- [ ] KEEP/REUSE/REFACTOR/EXTEND/ADAPT/ADOPT/NEW/DEFER/REJECT/BLOCKED/UNKNOWN 및 이유; NEW/추상화 대안, 기존 수정·신규 파일, 실제 연결점/소비자, 권리·안전·호환/rollback·기존 회귀/신규 시험/P9.
- [ ] 수용에서 실제 diff/기존 기능 보존·중복 책임·연결 및 관련 시험/정확 CI 확인. 기존 완료/실패/원 시험 보존.

## Phase 융합 종료 평가 (필수)
[규약](../workflow/PHASE-FUSION-ACCEPTANCE.md) 적용. 마지막 수용 child의 기존 마감 체크에서 원 due 요구·F/축·원본 pin/caller·실제 선택/권리·제품 호출/필수 검증·미달·다음 의존 READY를 명시. 일반 Task 소스 수용/Phase 융합/P9/운영 인증 분리. 계획과 실제 상태의 차이는 [CURRENT](../workflow/CURRENT.md)와 Task에 반영한다.
