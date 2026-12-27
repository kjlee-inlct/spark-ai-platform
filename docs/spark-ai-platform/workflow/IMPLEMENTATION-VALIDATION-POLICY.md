# 구현 우선 및 집중 검증 정책

상태 ACTIVE (2026-12-16 사용자 진행 지시, P0.8 계획 범위). [변경 전 기준](https://github.com/kjlee-inlct/spark-ai-platform/tree/3068a8f68bc25110bcb4f280049dd7bbd362e4c0) 및 직전 CI 49665840090 SUCCESS. 이 정책은 P1~P8의 실제 시험 시점을 조정하고 P9를 추가한다. P0.1~P0.7의 완료·실패·수용 제한, 기존 기능/권리/안전/운영 요구 및 시험 명세를 삭제하지 않는다. [시험 규약](TESTING-STANDARD.md), [CI](CI-POLICY.md), [게이트](VERIFICATION-GATES.md), [자율 전환](AUTONOMOUS-DEVELOPMENT.md), [P9 계획](../plans/P9-validation/implement_plan.md). 이 문서는 이전 계획의 일괄 시험 실행 시점보다 우선하며, 시험의 내용/합격 조건/권리 조건 자체는 원 명세가 기준이다.

## 1. 목적과 범위
P1~P8에서 기존 Alzeo 및 참고 저장소의 검증 가능한 소스/계약을 근거로 기능 구현을 먼저 완료한다. P9에서 전체 단위·계약·부정·통합·CPU/Fake GB10·실기·성능·설치/복구·릴리스 수용을 집중 수행한다. 독립 구현, 실제 채택 전 G1~G8, 출처/라이선스/보존, 단일 Runtime authority, 외부 자원 보호, no-fallback/unknown fail-closed 등 기존 안전 조건 유지. upstream-reported는 현 플랫폼 PASS가 아니다. 실제 장비/다운로드/서비스/삭제/배포/권한 변경/Release는 별도 승인, P9 예약으로 승인되지 않는다. P0.8 자체는 문서/계획만 수행한다.

## 2. 구현 기간 필수 검사 및 이관 경계
| 항목 | P1~P8 | P9 |
|---|---|---|
| 변경 소스/계약 및 고정 참조 비교, review, L0/L1 | 필수 | 최종 HEAD 재검증 |
| 기존 platform-ci 전체 필수 경량 workflow | 유지, exact head SUCCESS, develop CI 확인 | 유지 |
| L2 핵심 단위 및 좁은 계약 smoke | 필수(변경 기능의 정상 및 주요 실패 경계) | 전체 원 명세 variant |
| 안전/권한/ownership/identity/rollback 등 변경 관련 필수 최소 검사 | 관련 변경이 있으면 반드시 실행(필요하면 좁은 통합/보안 시험 포함) | 모든 관련 부정/경합/복구 재검증 |
| 상세 부정/계약 variant, 광범위 child 간 통합, Fake GB10, L4 CPU | 시험 명세/추적 보존, 실행 P9 이관 | P9.1~2 |
| 실제 engine/GB10, 성능, 장시간, 설치/복구, 릴리스 | NOT_RUN / 별도 승인 | P9.3~6, 승인별 범위 |
구현 중 테스트 harness/fixture 및 테스트 명세 자체가 해당 기능 산출물이면 구현한다. 기존 P1.2 합성 fixture, P1.4 harness, P2.4 Fake GB10 harness, P6 benchmark/eval 기능 등을 삭제하지 않는다. 필요한 최소 자체 검증은 수행하고 전체 실행만 이관한다. 문서 변경만 있는 PR은 기존 문서/정적 CI·검토. 최소 검사 선정은 변경 전 계약/위험/시험 ID·파일·명령·합격 조건을 명시하고 실제 수행한 결과를 기록한다. 정상 대표 case와 핵심 fail-closed 부정 case를 변경 모듈마다 포함하고, 중요한 새 cross-contract/보안 경계를 가르는 좁은 시험은 이관하지 않는다. 필수 시험 작성/실행이 불가능하면 BLOCKED, 무시험 SOURCE_VERIFIED 금지. 기존 CI 워크플로/검사 제거 또는 skip 확대 없음. 실제 결함, 기존 실패 및 관련 안전 필수 증거 부족은 P9로 보내는 이유로 통과시키지 않는다. 안전 관련 시험의 필요 여부가 불명확하면 검토/차단; 이관 허용을 안전 승인으로 사용하지 않는다.

## 3. Task와 검증 상태 분리
task.md의 기존 TODO/IN_PROGRESS/BLOCKED/DONE 및 8열 검사 유지. P1~P8 DONE은 해당 Task의 소스 구현/필수 최소 검증/이관 기록이 충족된 상태일 뿐 전체 시험 PASS가 아니다. 별도 evidence 필드: IMPLEMENTED(코드 완성), SOURCE_VERIFIED(필수 소스 검사/최소 관련 시험/검토 충족), TEST_DEFERRED(명시적 이관, 결과 NOT_RUN 또는 SKIPPED_BY_POLICY; 과거 FAIL은 FAIL), VERIFIED(P9 해당 범위 실제 증거), CERTIFIED(실기/릴리스 운영 승인 및 해당 범위 실제 수용). SOURCE_VERIFIED와 TEST_DEFERRED는 동시 기록 가능; 단순 하나의 상태 전이로 보지 않는다. 현재 모든 미래 Task TODO. 기존 V0~V8/NOT_CERTIFIED 의미 유지. 다음 Phase READY는 현재 SOURCE_VERIFIED + 필수 이관 기록 + 실제 통합 CI + next plan/계약/권리/범위/승인 확인을 의미하며 운영 READY와 다르다. P9 READY는 P8 소스 종료 및 전체 이관 manifest/시험 환경/승인 범위를 확인한다.

## 4. 이관 등록부 및 P9 책임
각 원 시험 ID/variant를 유지하고 child 종료 PR에 source SHA/tree, 원 명세 링크, 실제 테스트 경로/명령/환경, 합격/실패 기준, 관련 요구/위험/권리, 최소 검사 결과 및 별도 실행 잔여, 이유/차단/승인, P9 목적지, 상태를 기록한다. P9 통합 등록부는 P0.8-5.9에서 상세 스키마/경로/수용 기준을 계획하고 P1부터 실제 기록을 누적한다. 동일 ID의 여러 variant와 여러 목적지를 구분; 새 ID로 이전 FAIL을 숨기지 않는다. P9에서 현재 HEAD 및 원 범위와 비교하고 정정 후 영향 시험 재실행; old receipt를 새 HEAD 결과로 전용하지 않는다.
| 원 Child | 개발 중 산출물/수용 | 집중 실행 목적지 |
|---|---|---|
| P1.1~1.4 | schema/adapter/legacy 및 acceptance harness 구현, 좁은 RC/EA/LG 검사 | P9.1 전체 29 그룹, P9.2 통합/회귀 |
| P2.1~2.4 | observation/policy/reservation 및 fake harness, 핵심 단위/계약 | P9.1/2 전체 RO 및 후속 시험, P9.3 실제 GB10 |
| P3.1~3.5 | journal/lifecycle/queue/pin/TTL, 좁은 ownership/실패 검사 | P9.1/2 전체 복구/경합/lease, P9.3 actual |
| P4.1~4.5 | gateway/protocol/adapter, 핵심 auth/cancel/route 경계 | P9.1/2 전체 protocol/stream/우회, P9.3 actual |
| P5.1~5.4 | registry/import/Forge/activation, 최소 identity/권리/atomicity 검사 | P9.1/2 전체 import/registry/rollback, P9.3 승인된 actual |
| P6.1~6.5 | benchmark/eval/proposal-only optimizer 기능, 최소 증거 검사 | P9.1/2 harness 검증, P9.4 실제 성능/안정성 |
| P7.1~7.4 | API/Cockpit/CLI/profile 및 권한 경계 구현 | P9.1/2 전체 UI/CLI/보안/호환 |
| P8.1~8.4 | install/migration/backup/recovery 및 dry-run/실기 절차/릴리스 후보 준비 | P9.2 격리 복구, P9.3 승인된 GB10 시험, P9.4 성능, P9.5 설치/복구, P9.6 최종 수용 |
P8.3 기존 ID/branch 예약은 유지하되 실제 장비 시험 준비(환경/명령/승인/회복/합격·실패 조건)로 범위 변경. 실제 승인 및 실행은 P9.3/4/5. P8.4는 release 후보/증거 manifest 준비 및 P9 인계; 운영 인증/main 릴리스 아님. P1.4/P2.4/P3.5/P4.5/P5.4/P6.5/P7.4 기존 acceptance child는 test asset 구현·최소 검증·이관/Phase 소스 수용 및 다음 계획 평가 담당, 전체 시험의 원래 조건을 P9로 연결한다. 기존 branch/ID/의존 순서 유지.

## 5. P0.8 적용 및 완료 기준
P0.8-5.1~5.8은 구현 계획, -5.9는 집중 검증 계획(신규); 기존 15개 체크포인트에서 16개, 기존 35 child에 P9.1~6을 추가하여 41개 child, 9 parent + 41 child = 50개 계획. 기존 -5.1 완료(계획 명세 범위) 및 29개 그룹 유지, 수정된 수용/이관 경계 확인. 정책 도입 시점은 -5.2 부분 A 이후 P2.2 계획이었다. 최신 재개는 [CURRENT](CURRENT.md) 참조. -5.9에서 P9 6 child 상세 실행 계획 및 전체 이관 register 설계, -6에서 누락/중복/원래 조건/위험 책임 추적, -7에서 50개 계획/41 child/16 checkpoint 및 이관·재검증·승인·차단 정상/예외 흐름 대조, -8에서 P0.8 수용/통합 및 P1 READY. P0.8 16/16, 통합 CI 전 P1 금지. P9 상세 계획/실제 결과는 이 정책 반영 자체로 완료되지 않는다.

2026-12-17 -5.9 부분 A [등록부 계약](../plans/P9-validation/P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md) 및 [원 그룹 인벤토리](../plans/P9-validation/TRANSFER-GROUP-INDEX.md): 원 ID 중복(RA P2.4/P5.4/P8.4)을 owner_task:original_group_id 및 stable variant_id로 구분한다. 572 그룹은 계획 인벤토리이며 실제 variant/시험 수 아님. 원 ID/FAIL/권리 보존, -6/-7 재대조, actual P1~P8 ledger 누적.

## 계승 우선 구현 및 회귀 (2026-12-18)
[자율 개발 3절](AUTONOMOUS-DEVELOPMENT.md)의 원본/참고 실제 소스, 기능 차이, 재사용 및 최소 변경/연결 판단을 착수·수용에 적용한다. 구현 우선은 기존 구현 재작성 지시가 아니다. 기존 시험 자산을 먼저 검토하고 안전한 관련 회귀와 최소 신규 검증을 유지한다. 원본 동작 보존과 신규 기능 수용을 구분하며 P9 이관/일반 Merge 필수 CI/원 시험 및 운영 승인 조건 불변.

[원본·참고 코드 재사용 및 ADAPT 규약](REFERENCE-REUSE-STANDARD.md) 적용: 확장에도 실제 코드와 원본 회귀/현장 경험을 우선 활용한다. 참고 시험 원문/실기 주장/현 플랫폼 시험 실제 실행은 별도 증거 상태로 기록하며 검증 이관·승인 정책은 그대로 유지한다.

## 중간 운용 호환성 유지 (2026-12-20)
[확장 선행 및 중간 운용 호환성 규약](REFERENCE-REUSE-STANDARD.md) 적용. P1~P8 소스 구현 우선은 기존 Alzeo 기능을 P9까지 비활성화하거나 단계 종료 후 일괄 연결하는 접근을 허용하지 않는다. 공개 체크포인트에서 기존 운용 경로와 설정·데이터·API 호환을 보존하고 미완성 확장은 격리한다. 변경 관련 최소 기존 회귀 및 필요 안전·통합 검증으로 판단; 전체 시험 P9 이관 및 실제 운용 미인증은 그대로 유지.

## 세 프로젝트 융합 수용 (GOV-03)
[필수 Phase 종료 수용 규약](PHASE-FUSION-ACCEPTANCE.md): SOURCE_VERIFIED + TEST_DEFERRED와 Phase 융합 수용을 별도로 기록한다. 실제 제품 기능 도입 예정 범위의 미구현·미연결은 상세 시험 이관으로 대체하지 않는다. 다음 의존 Phase READY에 융합 판정도 적용한다. 전체 시험 시점/P9 승인 불변.
