# P0.8 — Phase 0 종합 점검 및 P1~P8 실행 계획 구체화

Status: TODO (계획 등록만). Dependencies: P0.7 (P0.1~P0.7 및 GOV-01/GOV-02의 수용·통합 근거 확인). Scope: SOURCE_ONLY / 계획·정합성 점검.
등록일: 2026-12-14. 등록 기준 head: 83ddc9725adcbd8dcf7f44d1da62836cd972bcc7, PR #7 Draft, platform-ci 49203475104 SUCCESS.
예약 브랜치: `docs/p0.8-phase-closure`; PR 제목: [P0.8] docs: Phase 0 종합 점검 및 후속 구현 계획; base: develop. 실제 브랜치/PR은 P0.7 통합 및 검증 후 생성한다.

## 목적 및 비목표

P0.1~P0.7에서 확보한 Git 기준선, 소스/CI/안전/출처 감사, Lane 매핑·ADR 및 P1 최소 구현 범위를 종합하여 누락·충돌·선후관계를 점검한다. 그 결과를 토대로 P1~P8의 구현 계획을 실행 가능한 단위로 구체화하고 Phase 0을 종료한다. P0.7의 기존 범위 및 수용 조건은 유지한다. P0.8은 기존 감사 전수 반복, 새로운 제품 구현, 새로운 전체 시험·실기 실행 또는 실제 운영 인증을 요구하는 단계가 아니다. 기존 근거를 재사용하고 변경 또는 실제 누락 범위만 추가 확인한다.

## 입력 문서 및 점검 기준

[task.md](../../../../task.md), [Phase 로드맵](../../PROJECT-ROADMAP.md), [계획 인덱스](../README.md), [구현 상태](../../IMPLEMENTATION-STATUS.md), [세션 로그](../../workflow/SESSION-LOG.md), [SA 인덱스](../../audits/source-analysis/README.md), [위험 등록부](../../audits/RISK-REGISTER.md), [통합 매트릭스](../../INTEGRATION-MATRIX.md), [비교 연구](../../research/README.md), [기능 추적표](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [외부 감사](../../audits/EXTERNAL-SOURCE-AUDIT.md), [G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), P0.6에서 작성할 Lane 맵/ADR, P0.7 수용 보고서 및 P1 계획, [검증 게이트](../../workflow/VERIFICATION-GATES.md), [Task 경로](../../workflow/TASK-BRANCH-PR-MAP.md), [문서 규약](../../workflow/DOCUMENTATION-STANDARD.md).

## Implementation checklist

- [ ] P0.8-1 — 입력 기준선 및 선행 수용: P0.1~P0.7/GOV의 계획 체크리스트·종료 문서·PR/merge SHA·CI를 대조한다. 완료/제한 수용/미실행/실패/차단을 구분하고 현재 입력 SHA 및 근거 인덱스를 기록한다.
- [ ] P0.8-2 — 종합 정합성 점검: SA-01~11, 위험 등록부, Lane 맵, 계약·ADR, F01~F12 및 재사용 후보/권리 게이트, 기존 기능 호환 및 보안 경계 간 누락·충돌을 식별한다. 기존 분석은 유지하고 변경된 범위만 조사한다. 실제 차이는 기존 ID에 연결하거나 안정적인 새 ID를 부여한다.
- [ ] P0.8-3 — 미완료 및 차단 처리: 각 발견사항의 영향, 근거, 책임 Task, 선행조건, 해소 기준, 검증 방법을 기록한다. Phase 0 종료 자체를 막는 결함은 해결 또는 추적된 정정 PR로 처리하고 P1 착수를 보류한다. 후속 구현에서 해소할 항목은 책임과 실행 전 게이트를 명시한다. 기존 DONE/FAIL/NOT_RUN을 임의 재분류하지 않는다.
- [ ] P0.8-4 — P1~P8 구현 범위 정합화: 목표·비목표, 기능 채택/미채택, 모듈 경계, 입력/출력 계약, 데이터·실행·소유권 흐름, 기존 호환, 단계적 migration 및 rollback을 Phase별로 확정 또는 명시적 보류한다. P0.7의 최소 P1 slice를 보존한다.
- [ ] P0.8-5 — 실행 단위 구체화: 기존 예약 child Task(P1.1~P8의 해당 ID)를 기준으로 모든 Phase의 child Task, 순서·의존성, 작업 브랜치/PR 경로, 구현 대상 파일/모듈(기존/신규 구분), 산출물, 제외 범위 및 수용 조건을 작성한다. 필요한 조정은 이유·기존 ID 대응을 기록하며 기존 Task/수용 조건을 삭제하지 않는다. 신규 branch/PR은 해당 Task가 실제 적격해질 때만 생성한다.
- [ ] P0.8-6 — 검증·추적 매트릭스: 요구/기능 F01~F12, 위험 및 출처 제한을 관련 Task·계약/ADR·정상/부정 시험·회귀·검증 증거에 연결한다. 각 child Task의 SA 체크포인트와 최소 관련 시험, Phase 수용 및 실제 권리 G1~G8, 별도 GB10/운영/릴리스 승인 조건을 분리한다.
- [ ] P0.8-7 — 계획 검증: 전체 child ID/의존성의 중복·누락·순환 및 미등록 참조, 산출물·검증 책임·추적 누락, 상대 링크, 이전 체크리스트/근거 보존을 확인한다. 각 Phase의 구체화 여부를 평가하고 미완료는 명시한다. 계획 점검과 실제 기능 시험을 구분한다.
- [ ] P0.8-8 — Phase 0 최종 수용 및 종료: 종합 수용 보고서에 결과와 제한, P1 착수 가능 여부, 미해결 차단 및 후속 게이트를 기록한다. 최종 산출물 수용 후 같은 P0.8 PR에 task.md/계획/CURRENT/구현 상태/세션 로그/라우팅/인수인계 변경을 반영하고 필수 CI 및 검토 후 통합한다. 실제 Merge SHA 및 통합 CI 확인은 후속 체크포인트에 기록한다.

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
| P8 | [Release](../P8-release/implement_plan.md) | 설치·Migration·백업/복구·삭제 보호, 별도 승인된 실기 및 릴리스 수용 |

## 산출물 및 관리

- Phase 0 최종 수용 보고서 (P0.7 범위 수용 보고서와 기존 증거에 링크; 중복 복제 금지).
- P1~P8 기존 상위 계획 업데이트 및 child Task별 독립 implement_plan.md; 각 계획은 변경/추가 대상, 계약, 테스트·실패 경로, rollback, 승인 및 차단 조건을 갖춘다.
- 기능·위험·권리·Task·시험 추적 매트릭스와 차단/이관 목록: 기존 등록부를 갱신하고 신규 상세가 필요할 때만 분할 문서 생성.
- task.md, 계획 인덱스, 로드맵, TASK-BRANCH-PR-MAP, CURRENT, IMPLEMENTATION-STATUS, SESSION-LOG, 인수인계 최신화. 문서 크기 규약에 따라 세부 계획/근거는 분할한다.

## Acceptance and rollback

선행 수용 및 통합 확인, 실제 차단 사항의 분류/책임/해소 조건, 8개 Phase와 모든 승인된 child Task의 실행 계획 및 추적성, 검증·롤백 경계가 문서로 확인되어야 한다. 이전 완료/제한/FAIL 및 권리 미확인 근거를 보존한다. Phase 0 계획 수용은 전체 CPU/실제 GB10/운영 인증과 별개이며 관련 시험은 지정 시점과 별도 승인에 따른다. P1의 실제 착수는 P0.8 종료 PR의 필수 CI 및 merge/develop 원격 확인 후에만 가능하다. 정정은 owned 변경의 non-force revert/후속 추적 PR로 수행한다.

## Evidence / blockers / Resume

현재 TODO: P0.6 및 P0.7 미완료. 이 계획 등록은 P0.8의 어떤 체크리스트도 수용하지 않는다. 실제 점검 결과·명령·환경·exit code·CI는 실행 시 기록한다. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. P0.7 통합 후 최신 develop을 확인하고 P0.8-1부터 순차 수행한다.
