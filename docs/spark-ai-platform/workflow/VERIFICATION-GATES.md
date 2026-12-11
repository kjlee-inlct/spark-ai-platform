# 검증 게이트

## 일반 Task PR Merge (통합 브랜치)
| 변경 범위 | 필수 |
|---|---|
| Markdown/문서 | platform-ci 및 문서 검토 |
| CI 정책 파일 | platform-ci + Workflow diff 및 정책 테스트 검토 |
| 기능 코드/설정 | platform-ci + 변경 관련 단위/통합/보안 시험 및 검토 |

최신 Head, Git 충돌 없음, 승인된 범위, 차단 검토 의견 해결이 공통 조건이다. 전체 CPU 회귀 및 운영 인증은 일반 PR Merge 필수 요소가 아니다. 선택적 시험 미실행/실패만으로 차단하지 않되, 실제 변경 관련 결함은 무시하지 않는다.

## 별도 수용
Phase 검증, 전체 CPU 회귀, 실제 GB10 시험, 운영 인증, Release는 별개로 기록하고 해당 계획의 수용 조건과 별도 승인을 따른다. 일반 Merge는 이 수용을 대신하지 않는다. 필요한 결과가 없으면 NOT_RUN/BLOCKED/NOT_CERTIFIED 등 실제 상태를 기록한다.
