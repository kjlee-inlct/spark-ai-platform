# Phase 교차 의존성 및 기존 계획 검증 근거

[공통 구현 경계](COMMON-IMPLEMENTATION-BOUNDARIES.md). 분할 기준 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/e89c2aca4022d823c0d47a4a6ef372b98ac332c3/docs/spark-ai-platform/plans/P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md). 원 구간 변경 없이 이동, 재결합 EXACT. 이후 시험 시점 정책은 대표 문서 참조.

## 4. Phase 교차 의존성 — 선행 계약 먼저, 구현 역방향 금지

| 소비자 / 제공자 | 결정된 공통 경계 | 상세 계획의 필수 확인 |
|---|---|---|
| P1→P2 | P1 estimate/observation 공통 contract, P2는 actual/fake resource provider/accounting. P1이 P2 implementation을 import하지 않는다. | P1.2와 P2.1/2.2 단위·freshness·unknown·capacity/measurement 구분, P2.4 failure case. |
| P2→P3.1→P3.2→P3.3 | P2에서 reservation/release observation 의미 제공, P3.1에서 durable identity/lease 및 reservation port 책임을 정의, P3.2는 검증된 최소 admission/reservation/release interface와 fail-closed isolated fake로 lifecycle 구현. P3.3에서 실제 queue/admission 정책을 연결. | -5.2/-5.3에서 P2.2/2.4와 P3.1/3.2 input/output 및 실패 계약 확정; P3.2가 P3.3 concrete에 의존하거나 fake 성공으로 운영 승인하지 않음. P3.5 전체 회귀. |
| P3→P4 | P3가 ready generation 및 request lease/cancel/complete port를 제공. P4는 인증·protocol·capability 및 scoped lease 소비, engine direct dispatch 금지. | P3.1/3.3~3.5에서 request lease contract를 미리 제공, P4.1/4.2/4.5 SSE/NDJSON/stream/cancel/backpressure/lease replay. P08-C01 구조적 text transform 및 opaque field 보호. |
| P1→P3/P4→P5 | P1.1에서 읽기 전용 Recipe Provider 추상 경계, P1.3 legacy/fake resolver가 alias→immutable validated recipe 또는 error 제공. P3/P4는 provider를 주입받으며 persistent Registry의 선행 구현을 요구하지 않음. P5에서 durable provider/activation으로 확장. | -5.1에서 read-only lookup/identity/error/ownership 및 no-fetch/no-write, -5.3/5.4 소비, -5.5 provider contract regression과 pointer/serving 분리. |
| P1~5→P6 | exact identity/evidence/metrics/event를 선행 Phase가 제공. P6는 검증 소비자, proposal-only 및 독립 workload. | P1.1/1.4, P2 metrics, P3/P4 events, P5 revision, P6.1~6.5 측정 비교·격리·실패. |
| P1~6→P7 | typed status/error/event/command port와 stable IDs를 UI/CLI가 소비. 실제 실행권 없음. | P7.1~7.4 role/CSRF, 상태 갱신, P08-C02/C04, stale/unknown 표시 및 legacy 회귀. |
| P1~7→P8 | 모든 version/identity/ownership/rollback 및 실제 관련 시험 결과를 installer/migration/recovery가 소비. Git source sync와 실제 장치 update 분리. | P8.1~8.4 RC00~06, restore/ownership/실기/릴리스 별도 승인, source provenance. |

위 두 선행 인터페이스(Recipe Provider와 최소 reservation/admission/release port)는 P0.7/P0.8 준비 규칙에 제시된 후보를 기존 ADR의 실행 경계 내에서 채택한 **계획 방향**이다. 별도 child/PR/권한 확대 또는 구체 signature 확정 없음. 실제 새 요구가 기존 계약/ADR을 변경한다면 상세 -5.n에서 변경 근거와 영향받는 선행 계획을 함께 보완한다. 후속 Phase가 선행 계획에 피드백하는 것은 문서 수정이며 구현 의존 cycle이 아니다.

예약 [Task 라우팅](../../workflow/TASK-BRANCH-PR-MAP.md) 35행을 실제 파싱하여 ID 35/35 고유, Phase 수량 4+4+5+5+4+5+4+4, 선행 edge 35/35(직전 Phase 마지막 수용 child로 해석, P1.1은 P0.8 acceptance/integration), 순서 대조/위상 순회 통과. 이는 기존 예약 DAG의 정적 검증이며 43개 상세 계획과 실제 package import의 무순환 시험은 -7에서 별도 수행한다.

## 5. 검증·호환 및 다음 단계

기존 [검증 게이트](../../workflow/VERIFICATION-GATES.md), [CI 정책](../../workflow/CI-POLICY.md), [자율 개발](../../workflow/AUTONOMOUS-DEVELOPMENT.md). unit/contract/integration/fake GB10/legacy regression은 변경 관련 단계별 수용, 운영 실기/전체 CPU/릴리스와 분리. 기존 P1 RC/EA/LG 29 그룹, 10 Engine 연산, 9 논리 모듈 그대로. G1~G8, 위험 88/24 후보 및 P08-C01~04 책임 유지. 각 Phase의 마지막 child는 실제 수용과 다음 계획 READY 평가를 구분. 신규 권한/의존성/포팅/fixture/제품 변경 없음.

공통 경계 9개 영역 및 교차 의존성 7개 관계를 문서로 확정 또는 상세 책임에 이관. 실제 package/자료형 signature/serialization/lock 순서/저장 backend/retention·시험 명령은 해당 -5.n의 세부 책임; 외부 갱신과 보존 영역 결정/차단은 [보존·갱신 경계](SOURCE-SYNC-BOUNDARIES.md). -6에서 요구·계약·파일/시험 의미 정합성, -7에서 실제 계획/경로/DAG 검증. P0.8-4의 수용은 이 두 상세 문서의 공통 계획 범위이며 제품 구현/시험 NOT_RUN, 운영 NOT_CERTIFIED.

