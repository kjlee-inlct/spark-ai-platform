## 내부 단계 분할 및 수용 규칙 (2026-12-15, 사용자 승인)

기존 P0.8-1~8 식별자를 유지하되 묶음 P0.8-5는 상위 그룹(별도 체크박스 없음)으로 남기고 P0.8-5.1~5.8을 독립 완료 가능한 8개 체크포인트로 분리한다. 총 **15개 체크포인트**(1~4, 5.1~5.8, 6~8), 규칙 수립 당시 0/15 (최신 상태는 상위 계획 참조). 단계 5는 하위 8개가 모두 수용되어야 완료된 것으로 본다. 순차 진행하며 각 Phase 계획의 완료/부분 완료를 기록하고 동일 P0.8 브랜치/PR에 커밋한다. P0.8-5.n은 실제 Pn 구현 Task가 아니며 독립 구현 브랜치/PR이나 실제 실행을 활성화하지 않는다. 기존 예약 child ID는 그대로 사용한다.

### P0.8-5.1~5.9 공통 완료 조건 (각 Phase에 독립 적용)

- 해당 Phase 상위 계획 및 기존 예약 child를 대조하고 목표/비목표, 기능 채택/미채택, 모듈 경계, 계약 입출력, 데이터/실행/소유권, 기존 호환, migration/rollback을 정의한다. P1은 P0.7 기술 설계를 재사용하며 차이만 정정한다.
- 각 child별 독립 implement_plan.md를 작성하고 task.md, 계획 인덱스 및 브랜치/PR 맵의 ID·순서·의존성·예약 경로를 일치시킨다. 기존/신규 대상 파일·모듈, 산출물, 제외 범위, 검증 명령/환경 계획, 정상·부정·회귀시험 및 수용/실패/rollback 조건을 구체화한다. 아직 생성하지 않은 파일과 실제 소스 확인 결과를 구분한다.
- F01~F12 중 해당 기능, 관련 위험·권리 G1~G8, 계약/ADR, SA 체크포인트(구현 전/마감), 최소 관련 시험 및 별도 승인·미해결 차단·Phase 수용 조건을 기존 근거로 연결한다. 실제 시험 실행/권리 해제/운영 수용을 뜻하지 않는다.
- 해당 Phase의 예약 child 전체가 계획에 포함되었는지, 범위/의존성/파일 경로/수용시험/실패 경계가 누락되지 않았는지 확인한다. 변경된 ID·의존성은 이유와 기존 대응 관계를 남기며 기존 조건을 삭제하지 않는다. 선행 Phase 계획과 충돌이 있으면 정정·근거를 기록한다.
- 각 체크포인트를 완료하기 전 해당 Phase 계획과 상태/재개 위치·세션 로그·관련 인덱스를 함께 갱신하고 정적 문서 검토 및 필수 CI 상태를 기록한다. 한 Phase가 커지면 부분 산출물과 다음 child를 기록하고 중간 커밋한다. 다음 세션은 첫 미완료 체크포인트와 그 내부 child에서 이어간다. 모든 단계 수용 및 최신 head 필수 CI/검토 전 P0.8 PR merge 금지.

### 조정 전 요구사항 보존

[조정 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/78ee2e9f4a00825cceed1e6468e483faf85888df/docs/spark-ai-platform/plans/P0.8-phase-closure/implement_plan.md). 기존 P0.8-1~3/7~8의 요구와 상태는 유지하고, 기존 -4/-5/-6의 요구는 아래처럼 분할하여 삭제/면제하지 않는다.

| 기존 단계 | 조정 후 책임 |
|---|---|
| -4 전체 Phase 범위 | -4 공통 경계 및 -5.1~5.8 각 Phase 목표/비목표·모듈/계약·호환·migration/rollback |
| -5 전체 child 상세 계획 | -5.1~5.8 각 Phase의 child/파일/의존성/산출물/브랜치·PR/수용 조건 (상위 -5는 집계) |
| -6 검증·추적 매트릭스 | -5.1~5.8 Phase별 추적 작성 및 -6 전체 정합성·누락 검증 |

P0.7에서 이관한 전체 P0 게이트/미해결 차단은 -1~3, P1 기술 단위 이후 실행 상세는 -5.1, 미결정/운영자 검토의 전역 분류는 -3/4 및 관련 -5.n에서 담당한다. 기존 감사·설계·시험 근거는 링크로 재사용한다. [P0.7 설계 인계](../P0.7-p1-scope/P1-DESIGN-HANDOFF.md)의 미확정 실행 상세, 별도 승인·증거 조건 및 후속 Phase→P1 보강 책임을 해당 기존 단계에서 확인한다. P0.4-8 수행 기록은 유지하고 외부 연구를 Phase 0 공통 입력으로 재사용한다. 이는 계획 입력 연결이며 P0.8 착수/수용이 아니다.

## 상세 계획 작성·교차 보강 (2026-12-15 계획 검토 반영)

상태: 계획 규칙만 확정, 실제 설계/구현/시험 NOT_RUN. [상위 체크리스트](implement_plan.md), [단계별 완료 기준](CHECKPOINT-ACCEPTANCE.md). 기존 [ARCHITECTURE](../../ARCHITECTURE.md)의 목표 디렉터리와 6계약·4 ADR을 시작점으로 사용한다. 새 package 체계나 실제 함수 signature를 이번 준비 커밋에서 확정하지 않는다.

### P0.8-4 공통 설계 확정 범위

| 공통 항목 | -4 산출물에서 결정할 사항 (세부 구현은 해당 -5.n) |
|---|---|
| Package/의존성 | 기존 목표 core/engines/gateway/registry/development/integrations/deploy/tests 구조와 실제 소스 비교, 소유 모듈 및 import 방향, 순환 금지, 기존 dashboard/lanes/servers/clients/systemd/tools/bench 보존 |
| 공통 자료형 | Recipe/Engine/Artifact/Resource/Runtime identity, versioned schema, immutable plan, observed/estimated/unavailable, 단위·시간·freshness 및 증거 연결 |
| 오류·상태 | invalid/unsupported/unknown/stale/blocked/failure 구분, ready와 health/generation 분리, zero/absent와 UNKNOWN 분리 |
| 설정·비밀 | Default/Profile/Override 우선순위, 명시 native, typed allowlist, secret reference 및 redaction, 임의 shell/mount 금지 |
| 저장·버전·복구 | Journal/Registry/Snapshot/Evidence 소유권, atomicity, schema/API 버전 및 migration/rollback, 기록 보존 |
| 동시성·권한 | lock/lease/generation/deadline/cancel, single Runtime authority, external ownership 보호, exclusive default |
| 로그·관측 | structured event, correlation/identity, 최소 공개 및 비밀 제거, 로그/증거의 책임·보관 경계 |
| 시험 및 호환 | unit/contract/integration/fake GB10, 실제 시험·승인 분리, legacy 22 Lane/29 target/8군 및 CLI/Installer/API 호환·회귀 |
| 지속 갱신 | [세 저장소 갱신 계획](UPSTREAM-REVIEW-PLAN.md), Git source sync와 실제 설치 갱신 분리 |

-4는 공통 계약/권한/의존성의 기준을 결정하거나 근거와 담당 Task·해소 시점을 붙여 보류한다. 상세 자료형/API/파일/함수·알고리즘·시험은 -5.n에서 작성하며 -4에서 중복 구현 계획을 만들지 않는다. ADR/계약 변경은 실제 누락/충돌과 영향이 확인될 때만 기존 정책에 따라 검토한다.

### Phase 사이 교차 의존성

| 소비 관계 | 상세 설계에서 검토할 계약 및 순서 |
|---|---|
| P1↔P2 | 엔진 estimate/observation과 실제 resource accounting 분리, 단위·freshness·UNKNOWN, PLE/ATS·storage |
| P2↔P3 및 P3.2↔P3.3 | P3.2 시작/전환에 필요한 최소 admission/reservation/release 계약이 P3.3보다 먼저 소비 가능한지 검토. P2 및 P3.1/3.2의 좁은 인터페이스/격리 fake를 후보로 검토하고 P3.3에서 실제 queue/admission orchestration 연결. 권한 없이 실행하거나 미승인 상태에서 admission 성공을 가정하지 않음 |
| P3↔P4 | request lease, readiness generation, stream/cancel exactly-once release, direct backend bypass 금지 |
| P1/P3/P4↔P5 | P5 정식 Registry 이전의 alias→immutable recipe 조회 책임. P1 읽기 전용 Recipe Provider 계약 및 legacy/fake provider를 후보로 검토하고 P5에서 durable registry를 연결. in-memory provider를 actual registry/activation 승인으로 취급하지 않음 |
| P1~P5↔P6 | 검증 receipt 및 measurement identity, pinned workload, benchmark/eval과 실제 운영 분리 |
| P1~P6↔P7 | control API가 소비할 typed 상태/오류/event와 auth/role/CSRF, UI 직접 실행 금지 |
| P1~P7↔P8 | install/migration/rollback 및 schema/API/version compatibility, 소유 변경/backup/recovery, 외부 갱신 추적 |

위 해결 방향은 상세 설계의 검토 후보이지 이번에 승인된 새로운 API/ADR가 아니다. 기존 예약 35개 Child ID와 기본 순차 의존을 유지하고 P9 6개 Child를 후행 추가한다(현재 41개, 9 Phase). 후속 Phase가 선행 Phase 계획의 누락을 발견하면 해당 -5.n에서 (1) 요구/근거/소비·제공자 식별, (2) 계약·자료형·파일·시험·권리/위험 영향 기록, (3) 영향받은 선행 Child/상위 계획 및 필요 시 기존 계약/ADR 수정 또는 보류, (4) 변경 관련 계획 재검토와 상태/로그 갱신, (5) -6 의미적 검증 및 -7 실행 가능성 재검증으로 연결한다. 선행 계획의 산출물 수용을 무효화하는 변경은 해당 계획을 다시 수용하기 전 완료로 간주하지 않는다. P1 계획은 -5.1만으로 동결하지 않으며 P0.8 전체 종료 시 최종 정합성을 갖춘다. 새로운 구현 의존 cycle을 만들지 않고 필요 시 기존 정책에 따라 명시적 계획 정정/사용자 검토를 기록한다.

### 계획 파일 및 부분 재개

[공통 계획 템플릿](../TEMPLATE.md)을 사용하여 상위 9개 및 예약 child 41개(4+4+5+5+4+5+4+4+6), 총 50개 계획의 독립 실행 가능성을 검증한다. 기존 상위 계획은 보강하며 child는 각 상위 계획 하위의 안정적 Task ID 기반 디렉터리(정확 경로는 해당 -5.n에서 기록)로 관리한다. 이 준비 단계에서는 실제 child 계획·파일·브랜치/PR을 선생성하지 않는다. 계획은 기존 소스와 신규 예정 파일, 실제/예정 명령, 확정/보류 결정, 설계/실제 검증을 구분한다. 한 번에 모든 child를 작성할 필요가 없으며 부분 단위의 완료/잔여/입력 SHA/정확 다음 child를 기록하고 동일 P0.8 PR에 커밋한다. [문서 규약](../../workflow/DOCUMENTATION-STANDARD.md)의 16 KiB 분할 검토 및 32 KiB 기준을 따른다. 상위 계획에 상세 근거를 무한 누적하지 않고 링크/체크리스트/최신 포인터를 관리한다.

## 자율 실행 및 Phase 전환 평가 반영
[자율 개발 및 Phase 전환 규칙](../../workflow/AUTONOMOUS-DEVELOPMENT.md)을 -4에서 공통 실행·차단 경계로 대조하고 각 -5.n의 상위 계획/마지막 수용 child에 다음 Phase 계획 평가·통합 후 재확인 책임을 연결한다. -6/-7에서 추적/재개/실패/변경/전환의 문서 검증, -8에서 P1 계획 평가 및 실제 통합 후 착수 게이트를 확인한다. 추가 Task/PR을 기본 생성하지 않으며 P0.8 내부 계획 순서와 실제 Phase 전환을 구분한다.

## 원본 보존 경계
-4 공통 정책 및 각 -5.n은 [원본 소스 보존·복원 정책](../../workflow/UPSTREAM-SOURCE-PRESERVATION.md)에 따라 해당 외부 코드/기능의 기준 SHA·보존/복원·변경 비교·권리·채택 이력을 연결한다. 실제 장치 구축/검증 시점 및 승인 책임은 기존 계획에 명시하고, 미확인 보존 상태를 검증 완료로 취급하지 않는다.

## 구현 우선 및 P9 집중 검증 조정 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용. 위 2026-12-15 15개 단계/8 Phase 분할은 역사적 결정, 현재 16개 단계(1~4, 5.1~5.9, 6~8)로 확장, -5는 하위 9개 집계. 기존 35 child/ID/경로 보존 및 P9.1~6 추가. P1~P8 상세 계획은 최소 필수 시험·소스 수용과 P9 이관 register를 구분, 실제 합격 조건/권리/FAIL 보존. P9.1~6 상세 계획은 -5.9에서 작성하며 이전 단계 실제 구현 착수 아님. -6/7은 원 시험의 완전한 이관/책임 및 50개 계획, 41 child, 16 checkpoint를 검증. P8.3/4는 실제 시험·릴리스 준비 및 인계, 실제 승인·실행은 P9. P1~P8 시험 자산/도구 자체의 구현은 유지. 기존 P0.8-5.1 수용은 명세 범위, 시험 시점만 조정.

## 2026-12-16 사용자 추가 최종 수용 조건
[최종 평가 및 개별 계획서 원본 연결](FINAL-EVALUATION-AND-SOURCE-LINKS.md). -6: 50개 개별 계획서에 해당 원본 코드(immutable repo/commit/path/blob/범위)와 원본 분석 문서 직접 연결, 독립/N/A 및 UNKNOWN/BLOCKED 구분. -7: 전수 정확성·유효성·실행 가능성 검사. -8: P0.8 자체 종합 평가 결과/차단/시정 근거를 PR merge 전 작성. 16 checkpoint/기존 규칙 유지. 아직 전수 검증/평가 미실행.
