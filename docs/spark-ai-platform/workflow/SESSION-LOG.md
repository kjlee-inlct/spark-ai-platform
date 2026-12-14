# Durable session log — 인덱스

상태: ACTIVE. 세션별 상세 기록은 아래 Task별 분할 문서에 누적하고 본 파일은 최신 체크포인트 및 탐색 링크만 갱신한다. 기존 기록은 변경하지 않고 정정 기록을 추가한다. [CURRENT](CURRENT.md), [문서 규약](DOCUMENTATION-STANDARD.md).

활성 로그: [SESSION-LOG-P0.6-01.md](SESSION-LOG-P0.6-01.md). 이전 로그: [P0.5-02](SESSION-LOG-P0.5-02.md), [P0.5-01](SESSION-LOG-P0.5-01.md). 이전 기록 유지.

## 최신 체크포인트
P0.6-5 DONE (ADR 설계 결정 범위): 입력 79dc365b641989690529f921fbfa1d48bf37af33, platform-ci 49235531259 SUCCESS. ADR-0001~0004를 PROPOSED 입력 초안에서 ACCEPTED_DESIGN으로 구체화. 각 결정의 대안·이유·영향·불변조건·후속 검증과 CA01~08/CD01~12, F01~F12, G1~G8 연결을 기록. 실제 구현/권리/운영 승인 아님. P0.6 5/7, 다음 P0.6-6 migration 및 rollback 설계. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.
[ADR-0001](../adr/ADR-0001-ALZEO-BASE.md), [ADR-0002](../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../adr/ADR-0003-UNIVERSAL-RECIPE.md), [ADR-0004](../adr/ADR-0004-NATIVE-GATEWAY.md), [P0.8 계획](../plans/P0.8-phase-closure/implement_plan.md). 이전 이력은 활성 로그에 보존.

## 분할 원문 및 인덱스
분할 입력 commit: 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob: a32b07ab45382bf3e6d37a1947c6db7661104998. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/3c74302f94abc302a03861528e926f242e64ba63/docs/spark-ai-platform/workflow/SESSION-LOG.md). 분할 전 원문 줄을 연속 구간으로 보존하고 분할 전 본문을 정확히 복원하여 일치 확인했다. 각 파일은 원본과 같은 디렉터리에 두어 기존 상대 링크 의미를 유지한다.

| 상세 문서 | 분할 전 원문 줄 | 파일 크기(bytes) |
|---|---|---:|
| [세션 로그 P0.1~P0.3 및 GOV](SESSION-LOG-HISTORY-P0.1-P0.3.md) | 1–129 | 14,268 |
| [세션 로그 P0.4 전반](SESSION-LOG-HISTORY-P0.4-01.md) | 130–201 | 11,878 |
| [세션 로그 P0.4 후반 및 종료](SESSION-LOG-HISTORY-P0.4-02.md) | 202–273 | 20,998 |
| [세션 로그 P0.5 활성 기록](SESSION-LOG-P0.5-01.md) | 274–287 | 3,078 |
