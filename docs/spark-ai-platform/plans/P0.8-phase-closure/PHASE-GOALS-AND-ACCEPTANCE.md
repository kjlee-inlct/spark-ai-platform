# P0.8 — Phase별 목표·산출물·수용 기준

[상위](implement_plan.md). 2026-12-16 정책 정합화 후 본문 구간을 동일 디렉터리로 분할; 변경 전 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/21973b5984c349fe70efe109844805d7d3347441/docs/spark-ai-platform/plans/P0.8-phase-closure/implement_plan.md). 원 요구와 이관 조건 유지.

## Phase별 구체화 목표 (현재 계획, 구현 완료 아님)

| Phase | 기존 계획 | 구체화 초점 |
|---|---|---|
| P1 | [Core](../P1-core/implement_plan.md) | Recipe schema·digest·trust, 두 engine fixture, Adapter 호환 및 invalid input |
| P2 | [Resources](../P2-resources/implement_plan.md) | GB10 관측·예약·메모리 정책, PLE/ATS·저장소·외부 소유권, Fake GB10 |
| P3 | [Orchestration](../P3-orchestration/implement_plan.md) | 단일 Runtime, journal/lease, drain/release, 전환·취소·경합·복구 |
| P4 | [Gateway](../P4-gateway/implement_plan.md) | Native/API protocol 계약·인증·SSE·취소, 선택적 LiteLLM |
| P5 | [Registry](../P5-registry/implement_plan.md) | 불변 Registry·Forge·SparkRun import, provenance·atomic activation |
| P6 | [Lab](../P6-lab/implement_plan.md) | 비교 가능한 benchmark·Tool/Agent Eval, proposal-only Auto-Fix/Optimizer, 격리 |
| P7 | [Cockpit](../P7-cockpit/implement_plan.md) | 관리 API·역할·CSRF, UI/CLI/profile 및 상태 일관성 |
| P8 | [Release](../P8-release/implement_plan.md) | 설치·Migration·백업/복구·삭제 보호, 실기 및 릴리스 준비·P9 이관 |
| P9 | [Validation](../P9-validation/implement_plan.md) | 전체 unit/contract/CPU/Fake/실기/성능/설치·복구/최종 수용 |

## 산출물 및 관리

- Phase 0 최종 수용 보고서 (P0.7 범위 수용 보고서와 기존 증거에 링크; 중복 복제 금지).
- P1~P9 상위 계획 업데이트 및 child Task별 독립 implement_plan.md; 각 계획은 변경/추가 대상, 계약, 테스트·실패 경로, rollback, 승인 및 차단 조건을 갖춘다.
- 기능·위험·권리·Task·시험 추적 매트릭스와 차단/이관 목록: 기존 등록부를 갱신하고 신규 상세가 필요할 때만 분할 문서 생성.
- task.md, 계획 인덱스, 로드맵, TASK-BRANCH-PR-MAP, CURRENT, IMPLEMENTATION-STATUS, SESSION-LOG, 인수인계 최신화. 문서 크기 규약에 따라 세부 계획/근거는 분할한다.

## Acceptance and rollback

선행 수용 및 통합 확인, 실제 차단 사항의 분류/책임/해소 조건, 9개 Phase와 모든 승인된 child Task의 실행 계획 및 추적성, 검증·롤백 경계가 문서로 확인되어야 한다. 이전 완료/제한/FAIL 및 권리 미확인 근거를 보존한다. Phase 0 계획 수용은 전체 CPU/실제 GB10/운영 인증과 별개이며 관련 시험은 지정 시점과 별도 승인에 따른다. P1의 실제 착수는 P0.8 종료 PR의 필수 CI 및 merge/develop 원격 확인 후에만 가능하다. 정정은 owned 변경의 non-force revert/후속 추적 PR로 수행한다.

