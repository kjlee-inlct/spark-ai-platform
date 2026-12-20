# ADR-0001 — Alzeo 기준선 및 호환 계승

상태: ACCEPTED_DESIGN / P0.6-5 (목표 설계 결정, 실제 구현·권리·운영 미승인). 결정 입력: 79dc365b641989690529f921fbfa1d48bf37af33, platform-ci 49235531259 SUCCESS. 이전 P0.6-1 입력 초안은 아래 이력으로 보존.
입력: cf8ab420f515d6fdd97f05a75ffa29dffa1731f5; 비교 C-01/C-02/C-03/C-10, D-01/D-03/D-04; 기능 F01/F03/F08/F11/F12.

## P0.6-1 비교 및 결정 입력 (이력)
계승 기준선 및 기존 Lane/installer/systemd 경로를 유지하고 호환 Adapter로 점진 분리. 전체 프로젝트 합병이나 역사적 분기 전체 merge를 제외한다.

## 연결 근거
[통합 매트릭스](../INTEGRATION-MATRIX.md), [비교 인덱스](../research/README.md), [기능 추적표](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [P0.5 권리 게이트](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [ENGINE 계약](../contracts/ENGINE.md), [P0.6 계획](../plans/P0.6-lane-mapping/implement_plan.md).

## P0.6-1 후속 검토 (이력)
SA-03/07/11 및 Lane·제어 경로 매핑 결과를 대조한 후 대안, 결정 이유, 결과, 호환/검증 조건을 구체화한다. Migration 및 rollback 순서는 P0.6-6에서 확정한다. 권리 G1~G8 및 기존 위험/실패 상태 유지. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.


## 결정 (2026-12-14, P0.6-5)
Alzeo 계승 기준선 d4d82c196e378133670f1c8825537845974c0ce5 및 기존 이력을 보존한다. 기존 Lane ID 22개, switch target 29개, unit/installer/client 및 운영자에게 보이는 기존 의미를 호환 기준으로 삼는다. 8개 호환 Adapter 군(CA01~08)을 통해 엔진별 선언·계획·관측을 공통 계약에 연결하고, 설치·다운로드·실행·정리의 부작용은 승인된 별도 경계로 이전한다. 기존 공개 인터페이스의 변경이 필요한 경우 migration 문서 및 해당 구현 Task에서 명시적 호환/폐기 판단을 기록한다. 기존 단일 모델 경로, CPU side-service 3개, GPU OCR side-service의 상이한 의미를 보존한다. OCR 병행은 자동 보장이 아니며 자원 검증/승인에 종속된다.

### 대안과 선택 이유
| 대안 | 판정 및 근거 |
|---|---|
| Alzeo 기반 호환 계승 + 공통 계약으로 점진 이전 | 채택. 기존 22 Lane, 원본 이력, 설치·복구·client 동작과 기존 시험 자산을 활용할 수 있음 |
| Spark Studio 또는 Orchestration을 새 기반으로 교체 | 미채택. 기존 호환 손실, 이중 실행 권한 및 외부 의존성/권리 검증 부담 |
| 세 프로젝트 전체 병합 또는 역사적 분기 일괄 merge | 미채택. 충돌/출처 혼재와 중복 제어권 위험. P0.5-6 판정 유지 |
| 전부 신규 구현 | 미채택(전체 전략). 독립 구현 I01/I02는 개별 공통 계약 또는 권리 미확인 기능의 대체 경로로 유지 |

### 영향 및 불변조건
- 초기 기존 기능과 신규 기능의 차이를 구분하며 Adapter 추가 자체가 새로운 모델/엔진 지원 인증은 아니다. Ollama engine은 기존 Lane 목록에 없으며 추후 별도 검증.
- R01~R04 계승·선별 재사용, Studio R05~R08 및 Orchestration R09는 기능별 조건부 후보. G1/G2/G3/G4/G5/G6/G7/G8 중 해당 조건을 실제 채택 전에 적용하고 BLOCKED가 우선한다. 두 역사적 분기 REVIEW_ONLY/CONDITIONAL_REUSE 판정 보존.
- 기존 원본 MIT 고지, 실패/위험 기록, 보존된 외부 비교 근거를 유지한다. 기존 제품 코드를 무조건 KEEP 또는 안전 인증으로 승격하지 않는다.
- 신규 설계의 실행 권한은 ADR-0002, Recipe 계약은 ADR-0003, client endpoint는 ADR-0004를 따른다. 병행 이전 및 복귀 순서는 P0.6-6 책임.

### 후속 검증 (계획, NOT_RUN)
| 책임 | 최소 수용 입력 |
|---|---|
| P1 / P5 | 22 Lane 및 29 target ID, 기존 aliases, pins, unit·설정 의미 및 오류 경로의 호환 지도; 지원 불가/미확인 명시 |
| P2 / P3 | 기존 PLE/ATS, engine별 resource, side-service 및 external workload 안전; Adapter는 실행권한을 소유하지 않음 |
| P6 / P7 | 기존 bench/client/UI 기능의 회귀 및 기능별 권한/접근 검증 |
| P8 | 설치/갱신/제거와 기존 환경 보존, 승인된 migration/rollback 및 readiness 재검증 |

실제 소스 복사/패키지 설치와 운영 변경은 승인하지 않는다.

## 결정 근거 및 제한
[Lane 실행·자원 지도](../audits/LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md), [호환 Adapter/제어권 지도](../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [SA-11](../audits/source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md), [위험 등록부](../audits/RISK-REGISTER.md). 기존 C/D 비교 원문, P0.5 후보/게이트 및 실패 상태 보존. 실제 코드·fixture·DGX 실행 없음. P0.6-5 설계 산출물 수용, 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## P0.6-6 migration 연결
[Migration/rollback 설계](../plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md): MG00~08 개발·검증 순서, RC00~06 운영 전환 후보 게이트 및 복귀 조건. 이 ADR의 ACCEPTED_DESIGN 및 기존 승인/제약을 변경하지 않는다. 실제 전환 NOT_RUN.

## 2026-12-18 계승 우선 결정 실행 보강
기존 ACCEPTED_DESIGN 유지. 독립 프로젝트는 별도 저장소·거버넌스이며 greenfield 구현이 아니다. 기존 Lane/Installer/Runtime/Proxy/Registry/Cockpit/시험 및 실제 caller를 개발 시작점으로 삼고 원본 안전 결함은 정정한다. R-02/R-03 선별 채택/독립 확장과 권리 게이트 유지. [자율 개발 3절](../workflow/AUTONOMOUS-DEVELOPMENT.md), [5R](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md). 기존 완료/권리/운영 제한 불변.

## 2026-12-20 중간 운용 호환성 및 확장 참조 우선
기존 ACCEPTED_DESIGN 유지. Alzeo는 완성된 운용 기반이며 각 공개 Commit 체크포인트·Task PR·통합 상태에서 기존 지원 범위, 설치/전환/실행/복구, Proxy/client/UI, 설정·데이터 호환 및 단일 권한을 보존한다. 미완성 신규 기능은 기존 경로의 필수 의존성으로 만들지 않는다. 모든 확장도 R-01/R-02/R-03 실제 참고 원문/시험을 설계 전에 비교해 최소 REUSE/ADAPT/EXTEND를 선택한다. [구현 및 검증 불변조건](../workflow/REFERENCE-REUSE-STANDARD.md). 실제 운영 인증·전환·배포는 별도 승인 및 검증이며 본 결정은 운영 승인 아님.

## 2026-12-20 누적 패치 원칙 명확화

사용자 목표: Alzeo에 적용하는 누적 패치에 가까운 제품 확장. 기존 ACCEPTED_DESIGN의 계승 전략을 구체화하며 독립 신규 Runtime/관리자 재개발은 기본안에서 제외한다. R-01 기존 실제 caller/기능/시험을 유지하고 R-02/R-03 검증된 코드의 조건부 ADAPT 및 실제 차이만 최소 EXTEND. 기존 독립 계약 후보·시험은 재평가 후 보존/재사용/이관하고 제품 필수 의존으로 자동 채택하지 않는다. 기존 history/별도 저장소/호환 및 안전·권리·운영 승인 불변. [패치 규약](../workflow/REFERENCE-REUSE-STANDARD.md#alzeo-누적-패치-우선-원칙-2026-12-20), [P2/P3 정합화](../plans/P2-resources/P2.2-memory-policy/CHECK-3-PATCH-CONTRACT-ALIGNMENT.md).
