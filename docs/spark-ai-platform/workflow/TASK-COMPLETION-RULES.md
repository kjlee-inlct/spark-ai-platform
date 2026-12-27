## Completion rules
- DONE requires checked plan acceptance steps, evidence and commit verification; a blocked gate remains unchecked.
- IN_PROGRESS is the active documentation/audit cursor, not proof an execution has started.
- Update checklist, active plan, CURRENT, implementation status and session log in one change. Keep task IDs stable; record split/added tasks and dependencies here.
- Hardware approval is separate; P1–P8 DONE requires SOURCE_VERIFIED and explicit TEST_DEFERRED ledger under the policy, not operational certification. P9 executes deferred acceptance.

Branch and PR selection follows [Git workflow](GIT-WORKFLOW.md). The active task branch and PR are recorded in CURRENT.md; discover live state before work.

See [task branch and PR map](TASK-BRANCH-PR-MAP.md) for exact routing and proposed child reservations. GOV-01 및 P0.2 통합 완료. GOV-02는 종료 문서 정정 전용이며 P0.3 실제 작업은 정정 통합 후 재개한다.

신규 Task는 문서 규약에 따라 계획/브랜치 예약/PR 제목을 함께 등록한다. 정상 Task Git 작업은 상시 위임 아래 자동 수행하며 신규 메시지는 한국어로 작성한다.

소스 분석은 [파트별 통합 인덱스](../audits/source-analysis/README.md)와 문서 규약에 따라 영구 기록한다. 분석 문서 생성은 Task 완료를 뜻하지 않는다.

## 세 프로젝트 융합 수용 (GOV-03)
[필수 Phase 종료 수용 규약](PHASE-FUSION-ACCEPTANCE.md): 기존 Task DONE과 Phase 융합 PASS를 구분한다. 당초 계획의 due 기능 및 참고 강점의 실제 제품 연결이 미달/차단이면 융합 PASS 및 영향받는 다음 Phase READY 금지. 기존 완료/시험 이력은 보존하고 원 요구와 후속 해소 책임을 관리한다.
