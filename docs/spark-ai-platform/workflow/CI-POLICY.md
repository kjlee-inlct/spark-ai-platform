# CI 실행 정책

Task: GOV-01 / 사용자 승인 2026-12-11. 신규 정책은 PR 통합 후 적용한다.

- platform-ci: 모든 PR 및 main/develop push에서 경량 문서/경로/Task/문법 검증. 문서 PR의 필수 Gate.
- 기존 ci.yml: 코드·운영 설정 변경 PR에서 전체 CPU 회귀를 유지한다. docs/**, Markdown, CI 정책 관련 지정 파일만 변경된 PR은 전체 회귀를 SKIPPED_BY_POLICY 처리한다. 해당 지정 파일은 platform-ci에서 검사하고 CI 정책 변경은 Workflow diff 자체도 검토한다. main push는 기존 전체 회귀 유지. 수동 실행 및 Phase 완료 시 전체 회귀 실행(기본 브랜치의 workflow_dispatch 지원 여부에 따라 local runner 대체).
- 문장부호 제한은 신규 프로젝트와 무관한 스타일이므로 제거. 기존 안전성, offline guard, mutation, coverage, sudoers 등 검사는 보존.
- nightly 및 pin-watch는 예약 제거, 수동 실행 전용. 외부 호출/Issue 작성 가능성에 유의. 실제 GPU 시험은 별도 승인. 운영 장비에서 CI 실행 금지.
- 필수 CI 실패/미실행/대기 상태는 Merge 차단. 적용 제외는 PASS가 아니라 SKIPPED_BY_POLICY. GitHub paths-ignore 필터의 파일 수 제한/실행 여부를 확인하고 코드 변경에 필수 회귀가 누락되면 수동 실행 또는 차단 기록.
- CI 변경 자체의 필수 검증: 정책 검사 자체 단위시험, 경로/링크 회귀, Workflow YAML/트리거 및 diff 검토. 실패 검사 무조건 제거 금지.
- CI 정책 변경 PR에서 과거 Head의 실패는 이력으로 보존하며 새로운 Head의 적용 게이트를 판정한다.
- 전체 회귀의 기존 로컬 진입점 tools/ci-local.sh 유지. 하드웨어 또는 Release 수용은 CPU PASS로 대체할 수 없다.
