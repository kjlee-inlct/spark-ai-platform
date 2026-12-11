# 검증 게이트

| 변경 범위 | 필수 |
|---|---|
| Markdown/문서 | platform-ci |
| 지정 CI 정책 파일 | platform-ci + Workflow diff 및 정책 테스트 검토 |
| 기타 코드/설정 | platform-ci + 기존 ci.yml 전체 회귀 + 관련 신규 시험 |
| Phase 종료 | 전체 CPU 회귀 및 Phase 수용 조건 |
| Hardware/Release | 별도 승인 및 해당 수용 증거 |

실제 PR diff로 분류한다. 예상 필수 Job이 없으면 NOT_RUN/BLOCKED, 적용 대상이 아니면 SKIPPED_BY_POLICY, 실행 중이면 PENDING. 실패를 PASS로 기록하지 않는다. 정상 Task Merge는 최신 Head의 적용 게이트, 검토, 충돌 및 상시 위임 조건을 충족할 때만 수행한다.
