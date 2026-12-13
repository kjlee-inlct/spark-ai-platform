# 현재 작업 재개 위치

- 통합 브랜치: develop
- 활성 Task: P0.5 / IN_PROGRESS (3/8)
- 작업 브랜치: docs/p0.5-source-provenance
- PR: #6 OPEN Draft
- 기준 SHA: 5c5bfa09c519ea8690ab0dab507be0e5300f8426
- 선행 PR #5 MERGED / platform-ci 49001461437 SUCCESS
- 범위: SOURCE_ONLY / 문서 및 정적 감사
- [계획](../plans/P0.5-provenance/implement_plan.md)
- 직전 검증 head: 917ff308896b38f6a1af2aa85f13522fc160e20e / platform-ci 49165169759 SUCCESS
- 다음: P0.5-4 E1 모델/recipe 인벤토리. [정확한 재개 위치](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D-ACCEPTANCE.md).
- 운영 NOT_CERTIFIED, 신규 시험 NOT_RUN. 기존 착수 보류는 사용자 재개 지시로 해제.

- [상세 감사 인덱스](../audits/EXTERNAL-SOURCE-AUDIT.md), [세션 로그 인덱스](SESSION-LOG.md), [구현 상태](../IMPLEMENTATION-STATUS.md).
- CURRENT는 최신 재개 위치만 유지한다. 이전 상태/부분 상세는 해당 Task 세션 로그 및 근거 문서에 누적한다.

2026-12-14 P0.5-4 D 수용: 입력 917ff308896b38f6a1af2aa85f13522fc160e20e, platform-ci 49165169759 SUCCESS. D1~D3e 문서 9/9 tree blob·감사 인덱스·계획 링크 일치, 감사 상대 링크 누락 0. D 정적 선별 범위 DONE_WITH_LIMITATIONS, SOURCE-PROVENANCE/THIRD-PARTY-LICENSES 통합 연결, 실제 채택/배포 미수용. 다음 E1 모델/recipe 인벤토리. 3/8 유지, 제품/시험/운영 변경 없음.

2026-12-14 CI 보정: 입력 02eb3c7127b0286d9844eaaad209a28ab6650963, platform-ci 49165400441 FAILURE, policy job 151243632577. 문서/경로 검사 PASS, 정책 회귀 6/6 PASS, test_layout.py 7/8 PASS (exit 1). D 수용 문서 33행의 Python 선택 의존성 설명에 포함된 경로형 문자열이 이동 경로 검사에 검출됨. 설명 표현만 수정, 정책/시험/제품 코드 변경 없음. 후속 검사 SKIPPED, 신규 CI 확인 필요. E1 재개 위치 및 3/8 유지.

## 분할 원문 및 인덱스
분할 입력 commit: 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob: 0c0ec38be1790a1c9469c2875182c2ad3b76a6be. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/3c74302f94abc302a03861528e926f242e64ba63/docs/spark-ai-platform/workflow/CURRENT.md). 분할 전 원문 줄을 연속 구간으로 보존하고 분할 전 본문을 정확히 복원하여 일치 확인했다. 각 파일은 원본과 같은 디렉터리에 두어 기존 상대 링크 의미를 유지한다.

| 상세 문서 | 분할 전 원문 줄 | 파일 크기(bytes) |
|---|---|---:|
| [재개 위치 기록 1 (이전 P0.4/P0.3/GOV-02)](CURRENT-HISTORY-01.md) | 1–83 | 7,312 |
| [재개 위치 기록 2 (이전 P0.2~P0.4)](CURRENT-HISTORY-02.md) | 84–173 | 16,093 |
| [재개 위치 기록 3 (P0.5-1)](CURRENT-HISTORY-P0.5-01.md) | 174–184 | 2,582 |
