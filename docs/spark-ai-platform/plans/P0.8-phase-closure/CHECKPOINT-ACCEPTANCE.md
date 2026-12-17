# P0.8 체크포인트별 완료 기준

상태: 계획 검토 반영 / SOURCE_ONLY. 현재 16/16 산출물 DONE_WITH_LIMITATIONS, 실제 통합 대기([전수 검증](PLAN-VERIFICATION-INDEX.md)). 아래 최초 작성 당시 12/16의 이력은 유지. [상위 계획](implement_plan.md)의 체크리스트와 기존 요구사항을 대체하지 않는다. [공통 계획 규칙](PLANNING-RULES.md), [원본·참고 갱신 검토](UPSTREAM-REVIEW-PLAN.md). P0.8-1~4 및 -5.1~5.8 DONE (입력·정적·분류·공통 계획/P1~P8 상세 계획 범위); 당시 실제 제품 시험 및 나머지 체크포인트 수용은 미실행. 현재 -5.9/-6 계획 수용 완료, -7 및 -8 산출물 수용 완료, 실제 통합 대기.

## 1. 16개 체크포인트 산출물과 종료 기준

| 체크포인트 | 필수 산출물 / 판단 기준 |
|---|---|
| -1 | P0.1~P0.7/GOV 수용 근거 표(정확 SHA/PR/CI/체크리스트/제한), 현재 develop/active branch 및 R-01~03 관측 근거/조회 한계. 실제 이전 통합과 입력 일치, 역사적 FAIL·NOT_RUN 보존 |
| -2 | 기존 SA/위험/권리/Lane/계약/ADR/F/연구 근거 간 누락·충돌 및 외부 delta의 변경 영향 표. 전수 재감사 금지; 기존 등록 ID 재사용, 새로운 실제 발견만 필요 시 안정 ID 부여 |
| -3 | 발견·차단·이관의 범위/책임/해소·검증/시점 표. 아래 차단 분류 및 실제 종료 차단 판단, 기존 상태 무단 변경 금지 |
| -4 | 공통 설계/의존성/소유권 및 migration/rollback 규칙, [공통 규칙](PLANNING-RULES.md)의 공통 항목·교차 의존성 검토/근거·보류. 상세 -5.n과 중복 금지 |
| -5.1 | P1 상위 + 4 child 계획, P0.7의 29 시험 그룹/10개 연산/9 논리 모듈/legacy 수용 조건을 실제 파일/자료형/API/명령·수용 범위로 연결 |
| -5.2 | P2 상위 + 4 child 계획, resource observation/estimate/admission 단위·freshness·reservation/release 및 Fake GB10 실패 경계 |
| -5.3 | P3 상위 + 5 child 계획, durable journal·ownership·lifecycle/최소 admission 경계·queue/pin/TTL 및 경합·복구 |
| -5.4 | P4 상위 + 5 child 계획, protocol endpoint/field/error/stream coverage 및 lease/cancel/auth/bypass/선택적 LiteLLM |
| -5.5 | P5 상위 + 4 child 계획, P1/P3/P4의 읽기 전용 Recipe 조회 경계 및 durable registry/import/Forge/atomic activation·권리 |
| -5.6 | P6 상위 + 5 child 계획, pinned workload, identity-bound metrics/receipt, tool/agent eval, proposal-only 및 격리/rollback |
| -5.7 | P7 상위 + 4 child 계획, 선행 Core의 상태/오류/event 소비 및 Control API/role/CSRF/UI/CLI/Profile 호환 |
| -5.8 | P8 상위 + 4 child 계획, source sync와 장비 update 구분, install/migration/recovery/cleanup/실기·release 준비 및 P9 이관 계획 |
| -5.9 | P9 상위 + 6 child 계획, 원 시험 ID/variant별 이관 register, 실제 명령·환경·승인·복구 및 전체 검증/릴리스 수용 |
| -6 | 50개 계획의 기능/위험/권리/계약/ADR/SA/시험/증거 의미적 추적과 교차 Phase 요구 해결, 영구 외부 갱신 인덱스 |
| -7 | 41 child 고유 ID와 전체 dependency DAG, 경로/링크/예정 파일·명령/환경/합격·실패/rollback/재개 위치, 외부 갱신 예외 시나리오 검토 |
| -8 | Phase 0 최종 수용 보고서 및 실제 종료 차단 해소, P1 착수 가능/보류 근거, 동일 PR 종료 상태·필수 CI/검토 후 통합 및 실제 원격 검증 |

각 -5.n은 [공통 완료 조건](PLANNING-RULES.md)과 [공통 템플릿](../TEMPLATE.md)의 모든 해당 항목을 충족하고 예약 child 전체를 포함해야 한다. 검증 명령은 계획이며 실제 실행 결과를 기록하지 않는다. 부분 미완료는 명시하고 같은 P0.8 PR에 중간 커밋 및 재개 지점을 남긴다.

## 2. 차단 분류와 수용 기준

차단을 단일 상태로 취급하지 않는다. 하나의 발견은 여러 실행 게이트에 연결할 수 있으며 이전 위험/권리 ID 및 판정은 변경 근거 없이 변경하지 않는다.

| 분류 | 해소 시점과 판단 |
|---|---|
| Phase 0 종료 차단 | P0.8 종료 전 해소/검증된 정정 PR. 계획/근거 필수 결함이 남으면 DONE/merge 금지 |
| P1 착수 차단 | P1 branch/implementation 전 해소. Phase 0 종료와 별도 판정하되 원래 P0.8 필수 조건 완화 금지 |
| 특정 Child Task 차단 | 해당 child 착수/수용 전 해소, 정확 Task/조건/검증 명시 |
| 외부 코드/자산/의존성 채택 차단 | 실제 채택 전 G1~G8 적용 및 권리/identity/검증 |
| 실기 시험 차단 | 별도 승인/환경/복구/증거 전 실기 금지 |
| 운영/릴리스 차단 | P9 및 별도 승인/운영 게이트 충족 전 인증 금지 |
| 지속 검토/보류 | 책임/재검토 조건 및 backlog 보존, 미검토를 해소로 표기하지 않음 |

기존 위험 88개와 후보 24개의 실제 해결을 P0.8 완료 조건으로 새로 요구하지 않는다. Phase 0 종료 차단과 후속 실행 차단을 구분하고, 차단이 없다는 주장은 정확 범위와 증거가 필요하다.

## 3. -6과 -7 책임 분리

| 대상 | -6 의미적 정합성 | -7 구조적·실행 가능성 |
|---|---|---|
| 기능/위험/권리/계약 | 요구·소비·제공자와 책임 시험의 의미·충돌 대조, 실제 누락 정정 | 참조 ID/링크/조건 및 누락 검사 |
| 계획/의존성 | 선행 계획에 반영된 후속 요구와 의미적 수용 | 9 parent·41 child·50 plans, 중복/누락/순환/순서/예약 브랜치·PR 경로 검사 |
| 파일/시험 | 요구↔계약↔파일 책임↔정상/부정/회귀 시험 추적 | 기존 파일 확인 및 신규 예정 파일 분리, 시험 명령/환경/예상 결과/실패·rollback·승인 조건의 실행 가능성 |
| 외부 갱신 | 저장소별 관측/검토/채택/권리/보류 인덱스 정합성 | 정상·실패·충돌·재개 절차 및 참조 유효성 |

같은 자료를 두 번 전수 분석하지 않는다. -7에서 발견한 의미적 차이는 -6 및 해당 child 계획에 연결하여 필요한 부분만 재검토한다. 계획 검증의 PASS와 실제 제품 시험 PASS는 별개다. 종료 단계의 일반 PR 필수 CI와 관련 검증·독립 승인 요구를 우회하지 않는다. 실제 GPU, 전체 CPU, 운영 인증 및 릴리스 정책은 기존 [검증 게이트](../../workflow/VERIFICATION-GATES.md) 및 [CI 정책](../../workflow/CI-POLICY.md)을 따른다.

## 4. 자율 실행 준비도 및 전환 검증
[자율 개발 및 Phase 전환 규칙](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 적용. -7에서 이전 대화가 없는 Agent의 관점으로 50개 계획에서 실제 입력·대상 파일·검증/복구·재개·사용자 승인·의존성의 근거를 찾을 수 있는지 평가한다. 계획 차이, 시험/CI 실패, 선행 계약 결함, 외부 변경, 세션/Agent 교체, 권리/운영 차단, Phase 전환(READY/CHANGE_REQUIRED/BLOCKED) 정상·예외 흐름을 문서로 점검하고 누락은 해당 계획에 연결해 보완한다. -8은 P1 계획 평가 및 현재 Phase 수용·통합 후 READY 확인을 포함한다. 실제 제품·장비 시험 PASS로 승격하지 않는다.

## 5. 외부 소스 보존·복원 수용
[보존 정책](../../workflow/UPSTREAM-SOURCE-PRESERVATION.md) 및 [갱신 계획](UPSTREAM-REVIEW-PLAN.md)의 단계별 추가 조건을 적용한다. -1 실제 고정 SHA 접근 및 보존 상태, -2 분석·변경 비교 근거, -3 권리/접근/장치 차단, -4 독립 보존 방식·장소·책임·실제 구축/복원 시점, -6 Manifest/등록부/Port Mapping, -7 복원 및 비교 정상·실패 시나리오, -8 계획 수용과 물리 보존 및 P1 착수 차단을 구분한다. 실제 근거 없이는 ARCHIVE_VERIFIED/RESTORE_VERIFIED를 기록하지 않는다. 기존 P0.4-8/P0.5 완료 조건·제한은 보존한다. 실제 장치 구축/복원은 별도 승인 범위이며 필요한 후속 채택 전 검증을 면제하지 않는다.

단계 -3 실제 분류 및 책임: [차단 판정](../../audits/P0.8-BLOCKER-DISPOSITION.md), [위험·권리 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md). 기존 게이트 유지.

단계 -4 실제 공통 경계: [공통 구현 경계](COMMON-IMPLEMENTATION-BOUNDARIES.md), [보존·갱신 경계](SOURCE-SYNC-BOUNDARIES.md). 상세 -5.n에서 계약/API/파일/시험/보류 책임을 구체화한다.

단계 -5.1 실제 계획 수용 근거: [P1 계획 수용·추적](../P1-core/P1-PLAN-ACCEPTANCE.md), 4 child·29 그룹·10 연산·9 논리 모듈. P1 실제 TODO, 후속 -6/-7/-8 재대조 유지.

[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) (2026-12-16): -5.1~5.8 소스 수용/최소 필수 검사/원 시험 이관, -5.9 집중 실행, -6 이관 누락·중복·원 합격 조건·권리 확인, -7 50개 계획·41 child·16 checkpoint 및 정상/실패/승인 시나리오, -8 P1 착수 게이트. 기존 계획 수용 범위 및 과거 근거 보존.

단계 -5.2 계획 수용 근거: [P2 계획 수용·추적](../P2-resources/P2-PLAN-ACCEPTANCE.md), 4 child·31 원+8 RA=39 그룹, 최소 검사·P9 이관/P3 authority 인계. 실제 P2 TODO, -5.3/-5.9/-6/-7/-8 재대조.

단계 -5.3 계획 수용 근거: [P3 계획 수용·추적](../P3-orchestration/P3-PLAN-ACCEPTANCE.md), 5 child·52 원+10 OA=62 그룹, [50 위험](../P3-orchestration/P3-RISK-TRACE.md), 최소 검사 및 P9 이관/P4 request lease 인계. 실제 P3 TODO, -5.4/-5.9/-6/-7/-8 재대조.

단계 -5.4 계획 수용 근거: [P4 계획 수용·추적](../P4-gateway/P4-PLAN-ACCEPTANCE.md), 5 child·68 원+12 GA=80 그룹, [10 위험](../P4-gateway/P4-RISK-TRACE.md), 최소 검사 및 P9 이관/P5 read-only RecipeProvider 인계. 실제 P4 TODO, -5.5/-5.9/-6/-7/-8 재대조.

단계 -5.5 계획 수용 근거: [P5 계획 수용·추적](../P5-registry/P5-PLAN-ACCEPTANCE.md), 4 child·60 원+14 RA=74 그룹, [18 위험](../P5-registry/P5-RISK-TRACE.md), 최소 검사/P9 이관/P6 pinned identity·proposal-only Forge 인계. 실제 P5 TODO, -5.6/-5.9/-6/-7/-8 재대조.

단계 -5.6 계획 수용 근거: [P6 계획 수용·추적](../P6-lab/P6-PLAN-ACCEPTANCE.md), 5 child·90 원+14 LA=104 그룹, [2 위험](../P6-lab/P6-RISK-TRACE.md), 최소 검사/P9 이관/P7 scoped read/control intent handoff. 실제 P6 TODO, -5.7/-5.9/-6/-7/-8 재대조.

단계 -5.7 계획 수용 근거: [P7 계획 수용·추적](../P7-cockpit/P7-PLAN-ACCEPTANCE.md), 4 child·76 원+14 CA=90 그룹, [20 위험](../P7-cockpit/P7-RISK-TRACE.md), 최소 검사/P9 이관/P8 immutable profile manifest·config/credential migration·ownership 인계. 실제 P7 TODO, -5.8/-5.9/-6/-7/-8 재대조.

## 2026-12-16 추가 필수 수용 조건
[최종 평가 및 개별 계획서 원본 연결](FINAL-EVALUATION-AND-SOURCE-LINKS.md): -6 50개 계획별 원본 코드·원본 분석 직접 연결, -7 전수 유효성/의미적 추적 및 누락 검증, -8 P0.8 자체 종합 평가 결과와 시정/차단 근거. 완료 전에 평가 실제 산출물 및 검증 확인. 기존 16 checkpoint 유지, 전수 연결/평가 NOT_RUN.

P0.8-5.8 [P8 수용](../P8-release/P8-PLAN-ACCEPTANCE.md) 94 그룹/45 위험, CI 49826539192 SUCCESS. -5.9 부분 A [P9.1](../P9-validation/P9.1-unit-contract/implement_plan.md) 및 [이관 등록부](../P9-validation/TRANSFER-GROUP-INDEX.md) 572 qualified groups/35 child; RA 14 원 ID 충돌은 복합 키로 보존. 전체 variant/추가 actual route/권리·실행 가능성 전수 미완료, 다음 P9.2. -5.9 미체크.

-5.9 부분 B [P9.2](../P9-validation/P9.2-cpu-integration/implement_plan.md) 및 [CPU 격리 계약](../P9-validation/P9.2-cpu-integration/CPU-INTEGRATION-CONTRACT.md) IV22, 원 572 그룹과 VL16 보존, 입력 CI 49827582096 SUCCESS. P9 계획 2/6, 다음 P9.3, -5.9 미체크. 실제 L3/L4 NOT_RUN.

-5.9 부분 C [P9.3](../P9-validation/P9.3-gb10-engine/implement_plan.md) 및 [실기 계약](../P9-validation/P9.3-gb10-engine/GB10-EXECUTION-CONTRACT.md) GV22, HW11+RA4 major route, 원 572/VL16/IV22 유지, 입력 CI 49830078029 SUCCESS. P9 계획 3/6, 다음 P9.4, -5.9 미체크. 실제 GB10/승인/수치/시험 NOT_RUN/TBD.

-5.9 부분 D [P9.4](../P9-validation/P9.4-performance-stability/implement_plan.md) 및 [측정 실행 계약](../P9-validation/P9.4-performance-stability/PERFORMANCE-STABILITY-CONTRACT.md) PV24, HW8+RA3 major route, P2~P7 보충 경로 연결, 원 572/VL16/IV22/GV22 유지. 입력 CI 49894667913 SUCCESS. P9 계획 4/6, 다음 P9.5, -5.9 미체크, 실제 성능/품질/안정성 NOT_RUN.

-5.9 부분 E [P9.5](../P9-validation/P9.5-install-recovery/implement_plan.md) 및 [실행 계약](../P9-validation/P9.5-install-recovery/INSTALL-RECOVERY-EXECUTION-CONTRACT.md) RV26, IN28+BR28+HW6+RA9=71 major route, P2~P7 보충 경로 연결, 원 572 및 P9.1~4 유지. 입력 CI 49898953807 SUCCESS. P9 계획 5/6, 다음 P9.6, -5.9 미체크, 실제 설치/복구 NOT_RUN.

P0.8-5.9 DONE(계획 6/6): [P9.6](../P9-validation/P9.6-release-acceptance/implement_plan.md), [P9 계획 수용](../P9-validation/P9-PLAN-ACCEPTANCE.md). 입력 e8808cf0ccf2a5084af19059b6810781b9f2c32f / CI 49899872799 SUCCESS. 원 572 복합 키/35 child 유지, P9 자체 134 그룹(VL16/IV22/GV22/PV24/RV26/FV24), P9.6 major route 16, 고정 project blob 6개. 실제 variant/권리/실행 가능성 및 50개 원본 연결 -6/-7, 종합 평가 -8. 실제 P1~P9 TODO, 제품/GB10/릴리스 NOT_RUN, 운영 NOT_CERTIFIED. P0.8 13/16, 다음 P0.8-6.

P0.8-7 E DONE(계획 검증, 제한 명시): A~D 50 계획/41 child/18 시나리오 수용, 입력 504106d5e6a4846f0c4e70d676263b834b328c77 / CI 50008481469 SUCCESS. 최신 50/50 직접 링크, 상대 경로 1178/1178, child 완료 체크 0, 572 원+134 자체 그룹 및 위험/권리 원문 유지. 원본 접근/권리·실제 variant/승인 제한 미해소. P0.8 15/16, 다음 -8 자체 종합 평가·P1 준비 및 종료 게이트. 실제 NOT_RUN/NOT_CERTIFIED, PR #9 Draft. [최종 수용](PLAN-VERIFICATION-ACCEPTANCE.md).

P0.8-8 산출물 수용 DONE 16/16(계획·제한 명시), 통합 전 종료 체크포인트. 입력 1ed12a72540fa46654849328c408068c45bf805c / CI 50029656592 SUCCESS. 50 계획/41 child/706 그룹, 88 위험/24 후보/G1~8, 18 시나리오; P1 기존 pin 16/16 및 예정 42 경로 부재. P1 계획 준비 PASS(독립 범위), 실제 착수 BLOCKED until PR #9 merge/develop CI/delta/READY. 최종 head 필수 CI·검토 후 merge, 실제 통합 미발생. 제품/실기 NOT_RUN, 운영 NOT_CERTIFIED. [최종 평가](P0.8-FINAL-EVALUATION.md).
