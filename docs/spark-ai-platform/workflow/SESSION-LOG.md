# Durable session log — 인덱스

상태: ACTIVE. 세션별 상세 기록은 아래 Task별 분할 문서에 누적하고 본 파일은 최신 체크포인트 및 탐색 링크만 갱신한다. 기존 기록은 변경하지 않고 정정 기록을 추가한다. [CURRENT](CURRENT.md), [문서 규약](DOCUMENTATION-STANDARD.md).

활성 로그: [SESSION-LOG-P0.6-01.md](SESSION-LOG-P0.6-01.md). 이전 로그: [P0.5-02](SESSION-LOG-P0.5-02.md), [P0.5-01](SESSION-LOG-P0.5-01.md). 이전 기록 유지.

## 최신 체크포인트
P0.6-6 DONE (migration/rollback 설계 범위): 입력 9da9c9d84c388b3c233ddb570977b7a0af63e567, platform-ci 49244848672 SUCCESS. MG00~08 개발·검증 순서, RC00~06 승인된 운영 전환 후보 게이트, 단일 authority 인계·기존 동작 보존 및 rollback/실패 조건을 CA/CD·ADR·기존 위험에 연결. P0.6 6/7, 다음 P0.6-7 소스 분석·영향·검증 마감. 실제 전환/시험 NOT_RUN, 운영 NOT_CERTIFIED.
[Migration/rollback](../plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md), [Lane 지도](../audits/LANE-CONTRACT-MAP.md), [P0.8 계획](../plans/P0.8-phase-closure/implement_plan.md). 이전 이력은 활성 로그에 보존.

## 분할 원문 및 인덱스
분할 입력 commit: 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob: a32b07ab45382bf3e6d37a1947c6db7661104998. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/3c74302f94abc302a03861528e926f242e64ba63/docs/spark-ai-platform/workflow/SESSION-LOG.md). 분할 전 원문 줄을 연속 구간으로 보존하고 분할 전 본문을 정확히 복원하여 일치 확인했다. 각 파일은 원본과 같은 디렉터리에 두어 기존 상대 링크 의미를 유지한다.

| 상세 문서 | 분할 전 원문 줄 | 파일 크기(bytes) |
|---|---|---:|
| [세션 로그 P0.1~P0.3 및 GOV](SESSION-LOG-HISTORY-P0.1-P0.3.md) | 1–129 | 14,268 |
| [세션 로그 P0.4 전반](SESSION-LOG-HISTORY-P0.4-01.md) | 130–201 | 11,878 |
| [세션 로그 P0.4 후반 및 종료](SESSION-LOG-HISTORY-P0.4-02.md) | 202–273 | 20,998 |
| [세션 로그 P0.5 활성 기록](SESSION-LOG-P0.5-01.md) | 274–287 | 3,078 |
