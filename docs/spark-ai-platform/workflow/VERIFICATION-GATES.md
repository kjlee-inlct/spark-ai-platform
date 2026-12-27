# 검증 게이트

## 일반 Task PR Merge (통합 브랜치)
| 변경 범위 | 필수 |
|---|---|
| Markdown/문서 | platform-ci 및 문서 검토 |
| CI 정책 파일 | platform-ci + Workflow diff 및 정책 테스트 검토 |
| 기능 코드/설정 | platform-ci + 최소 핵심 단위·좁은 계약·변경 관련 필수 안전/통합/보안 시험 및 검토 |

최신 Head, Git 충돌 없음, 승인된 범위, 차단 검토 의견 해결이 공통 조건이다. 전체 CPU 회귀 및 운영 인증은 일반 PR Merge 필수 요소가 아니다. 선택적 시험 미실행/실패만으로 차단하지 않되, 실제 변경 관련 결함은 무시하지 않는다.

## 별도 수용
Phase 검증, 전체 CPU 회귀, 실제 GB10 시험, 운영 인증, Release는 별개로 기록하고 해당 계획의 수용 조건과 별도 승인을 따른다. 일반 Merge는 이 수용을 대신하지 않는다. 필요한 결과가 없으면 NOT_RUN/BLOCKED/NOT_CERTIFIED 등 실제 상태를 기록한다.

## 외부 소스 실제 채택 전 권리 게이트 (P0.5-7)
[권리 게이트 G1~G8](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 외부 후보 채택·복사·설치·배포 전에 적용한다. 해당 권리 및 artifact 근거, 차단 해제 기록과 관련 Task 기술 검증을 별개로 확인한다. 이 게이트는 문서 전용 감사 PR에 실제 모델 다운로드/운영 시험을 요구하지 않으며 기존 일반 Merge 조건을 변경하지 않는다.

## Phase 0 종료 및 P1 착수 게이트 (P0.8)
[P0.8 계획](../plans/P0.8-phase-closure/implement_plan.md)의 종합 점검, 기존 차단/제한의 명시적 분류, P1~P8 실행 계획·Task/계약/시험 추적 및 P0.8 종료 PR 통합 검증을 P1 착수 전 충족한다. 이는 계획 수용 게이트이며 일반 Task PR Merge의 검사 목록을 변경하지 않는다. 실제 외부 권리 G1~G8, 전체 CPU·GB10·릴리스·운영 수용은 각 지정 시점의 별도 조건이며 이 단계에서 PASS로 승격하지 않는다.

## Phase 전환 시 다음 계획 재평가
[자율 개발 및 Phase 전환 규칙](AUTONOMOUS-DEVELOPMENT.md)의 현재 수용·다음 계획 평가 및 통합 후 재확인(READY/CHANGE_REQUIRED/BLOCKED)을 P0→P1 및 이후 Phase 전환마다 적용한다. 이는 다음 Phase 착수 게이트이며 일반 Task PR의 검사 목록이나 별도 운영/실기 승인을 변경하지 않는다.

## 구현 소스 수용과 P9 집중 검증 (2026-12-16)
[구현·검증 정책](IMPLEMENTATION-VALIDATION-POLICY.md)에 따라 P1~P8은 SOURCE_VERIFIED + 명시 TEST_DEFERRED, P9는 전체 실제 시험/실기/Release 수용. 원 시험 조건/기존 실패/권리/운영 승인은 유지. P0.8-5.9 계획과 16/16 체크포인트, P0.8 통합 및 READY를 P1 착수 전 충족. P9에서 실제 필수 검증/승인이 미충족이면 해당 범위 BLOCKED, NOT_CERTIFIED. P8 소스 종료나 PR merge가 운영 인증 아님.

## 기존 기능 계승 및 확장 수용 (2026-12-18)
[자율 개발 3절](AUTONOMOUS-DEVELOPMENT.md)의 실제 source·재사용·차이·최소 변경 및 연결/호환 회귀를 착수와 수용에서 대조한다. 중복 책임/원본 기능 누락/권리·안전 우회/설명되지 않은 호환 손실은 관련 수용 차단. 합성 지원과 실제 기존 기능 지원 구분. 일반 Merge 검사 목록/P9/운영 승인 불변.

## 실제 원본 caller 우선 수용 및 구현 보류 (2026-12-20)
[자율 개발 3.1.3](AUTONOMOUS-DEVELOPMENT.md) 적용. 실제 기존 caller/권한·남는 요구가 확인되지 않은 신규 독립 구조의 확장·수용 금지. 현재 [P2.2 보류](../plans/P2-resources/P2.2-memory-policy/SOURCE-FIRST-ARCHITECTURE-HOLD.md)는 기존 platform-ci 정책 검사로 보호하며 승인 범위의 다른 작업 및 기존 P9/권리/실기 게이트는 불변이다.

## 참조 코드 우선 및 중간 운용 호환성 (2026-12-20)
[불변조건](REFERENCE-REUSE-STANDARD.md) 적용: 확장 설계 이전 R-01/R-02/R-03 실제 코드·시험 비교 및 선택/권리 기록, 공개 체크포인트/PR/통합의 기존 운용 경로·기본값 보존, 미완성 기능 격리, 관련 기존 회귀/복귀 검토를 착수·수용 조건으로 확인한다. 알려진 기존 기능 손실은 관련 수용·Merge 차단. 문서 전용은 제품 비변경 및 N/A 근거 기록. 전체 CPU·실기·운영 인증 필수 범위를 확대하지 않음.

## 세 프로젝트 융합 수용 (GOV-03)
[필수 Phase 종료 수용 규약](PHASE-FUSION-ACCEPTANCE.md): Phase의 융합 수용은 개별 Task 소스 Merge·운영 수용과 별도 필수 판정이다. due 요구의 미구현/미확인/권리 차단은 융합 PASS 금지, 영향받는 다음 제품 구현의 READY 보류. 일반 PR 검사 목록 및 P9 이관/운영 승인 불변.
