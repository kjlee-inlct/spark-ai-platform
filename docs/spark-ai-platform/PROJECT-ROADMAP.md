# Roadmap and acceptance gates

각 단계는 이전 단계의 필수 계약, 소스 수용 및 관련 필수 최소 검증을 충족해야 한다. [구현·검증 정책](workflow/IMPLEMENTATION-VALIDATION-POLICY.md)에 따라 전체 회귀·상세 수용 시험은 P9에서 집중 실행한다. 상태는 IMPLEMENTATION-STATUS.md에서 관리하며 계획을 완료로 표기하지 않는다.

| Phase | 작업 | 검증 목표 (P1~P8 소스 수용 및 전체 실행 P9) |
|---|---|---|
| P0 | Git 기준선, 전체 인벤토리, 라이선스, CI, 설치·권한·네트워크 감사 | 원본 SHA 검증, 소유권 경로와 위험 목록, 재현 가능한 CPU 기준선, P0.8 종합 수용 및 P1~P9 실행 계획 |
| P1 | Recipe schema, Engine adapter, 기존 Lane 호환 | 최소 2개 서로 다른 엔진의 fixture 계약, 기존 Lane 회귀, invalid recipe 거부 |
| P2 | GB10 resource manager, ATS/PLE, storage, telemetry | Fake GB10 경합·OOM·메모리 해제 실패 시험, 실제 장비는 별도 승인 |
| P3 | Lifecycle 및 orchestration, admission, queue, pin, TTL, drain | 중복 시작 방지, 취소 및 stale lease, crash recovery, rollback 실패 시험 |
| P4 | Native gateway 및 프로토콜 Adapter, 선택적 LiteLLM | SSE/취소/auth/오류/stream/tool-call 계약, 미지원 기능 명시, 우회 차단 |
| P5 | Recipe registry, SparkRun import, Forge, snapshot | dry-run, import 보안, revision/digest 및 provenance, 원자적 활성화 |
| P6 | Benchmark, Tool Eval, Agent Lab, Auto-Fix/Optimizer | 고정 workload, 품질·속도·메모리 비교, 승인 전 변경 불가, 실패 rollback |
| P7 | Cockpit, CLI, profiles, 관리 API | 인증, 권한, UX, 상태/로그 일치, 호환 운영 절차 |
| P8 | 설치·업데이트·백업·복구·삭제 보호 및 릴리스 후보 준비 | 소스 구현 및 필수 최소 검증, 실기 절차·복구 및 P9 인계 |
| P9 | 집중 통합 검증·안정화 및 릴리스 수용 | 원 P1~P8 시험 조건 전체, 별도 승인된 실제 GB10 설치/업그레이드/복구/장시간 부하 및 운영자 수용; 해당 증거 범위만 인증 |

## P0 실행 backlog
P0.1 기준선 및 문서 기록 (이번 작업). P0.2 파일 단위 inventory, upstream branch/태그 검증. P0.3 CI/local runner 감사 및 CPU 재현. P0.4 installer/uninstaller, systemd, Docker, sudoers, API 권한 및 외부 통신 조사. P0.5 외부 프로젝트의 기능별 소스·라이선스 감사. P0.6 기존 Lane 계약과 신규 contract의 매핑 및 ADR. P0.7 P1 최소 기술 설계 및 수용 조건 확정. P0.8 Phase 0 종합 점검 및 P1~P9 실행 계획 구체화·최종 수용.

[P0.8 계획](plans/P0.8-phase-closure/implement_plan.md)은 기존 P0.1~P0.7의 증거, 미해결 위험, 계약 및 채택 경계를 재대조하고, 모든 후속 Phase의 child Task, 의존성, 산출물, 시험 및 승인 게이트를 구체화한다. P0.7의 P1 기술 설계·수용 조건은 재사용하며 전체 P0 게이트 검토 및 P1~P9 Phase별 상세 실행 계획은 P0.8 책임이다. P0.8-5.1~5.9에서 9개 Phase 계획을 각각 완료·기록하고 전체 16단계 수용 및 P0.8 종료 PR 통합 검증 후 P1을 착수한다. 검토는 기존 근거를 재사용하고 발견된 실제 차이만 추적한다. 일반 PR 필수 platform-ci, 최소 핵심/관련 안전 검증 및 실제 운영 승인 경계는 유지한다. 상세 시험 시점은 2026-12-16 정책에 따라 조정한다.

향후 단계의 병렬 개발은 계약 의존성을 위반하지 않는 경우에만 허용한다. 운영 인증 없이 release-ready 또는 certified를 선언하지 않는다.

Execution tracking is canonical in [task.md](../../task.md), with [per-task implementation plans](plans/README.md) and [current cursor](workflow/CURRENT.md). Roadmap is phase-level design, not duplicate checklist.

Phase의 전체 검증 목표는 원 조건을 보존하되 P1~P8의 종료는 SOURCE_VERIFIED 및 TEST_DEFERRED 기록, P9는 실제 원 시험 수용이다. 개별 Task PR Merge 조건과 구분한다. 전체 CPU 회귀/운영 인증 미실행 자체는 일반 PR Merge 차단 사유가 아니다.

각 Phase 종료 시 [다음 Phase 계획 재평가](workflow/AUTONOMOUS-DEVELOPMENT.md)를 수행한다. 실제 구현·검증 결과와 다음 계획의 차이만 보완하고 현재 Phase 수용/통합과 다음 Phase READY 판정을 구분한다. P0.8에서 정한 상세 계획도 매 전환에서 실제 근거에 맞춰 갱신하며 기존 승인/안전/검증 경계는 유지한다.

## 원본 기반 Phase 실행 (2026-12-18)
기존 Task ID/의존성/수용 조건은 유지한다. P1~P9는 Alzeo 기능 계승·개선·확장과 참고 기능 선별 통합 단계다. [자율 개발 3절](workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 검토 범위를 child 착수와 전환 평가에 적용한다. P0 재실행·완료 기록 변경·전 Engine 즉시 구현 불필요.

## 세 프로젝트 융합 수용 (2026-12-28, GOV-03)
[필수 Phase 종료 융합 수용 기준](workflow/PHASE-FUSION-ACCEPTANCE.md) 적용. 최초 비교 9축의 강점 외곽선 확장을 목표로 당초 Phase 요구 대비 실제 원본/참조 코드 활용·제품 연결·보존/증분·검증 및 미달을 별도 판정한다. 정성 비교 점수·계획·기존 소스 수용을 실제 융합 PASS로 간주하지 않는다. P1/P2 기존 종료·시험 이력 유지.
