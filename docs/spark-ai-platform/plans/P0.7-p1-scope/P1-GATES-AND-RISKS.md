# P0.7-3 — P1 직접 관련 게이트·위험·선행조건

상태: DONE (정적 선별 및 기술 설계 입력 범위), SOURCE_ONLY. 입력 `4eb6451faf9cb692dec9e3f9953dba37513d6243`, platform-ci 49364260038 SUCCESS, PR #8 OPEN Draft. 실제 P1 착수·권리 해제·제품 수용은 아님. [P0.7 계획](implement_plan.md), [P1 계획](../P1-core/implement_plan.md), [P0.8 계획](../P0.8-phase-closure/implement_plan.md).

## 1. 범위와 이유

P1은 P2~P8이 사용할 immutable Recipe, typed Adapter, capability/observation/plan 계약과 기존 Lane 호환 경계를 먼저 확립한다. [ADR-0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [ENGINE](../../contracts/ENGINE.md), [RECIPE](../../contracts/RECIPE.md), [Migration MG00~08](../P0.6-lane-mapping/MIGRATION-ROLLBACK.md)의 MG01 → MG02 → MG03 등 의존 순서에 따른다. P1을 먼저 기술적으로 구체화하는 것은 P1의 계약 변경이 전체 후속 Phase로 전파되기 때문이며 P2~P8의 위험·설계·수용을 제외하거나 유예 승인한다는 뜻이 아니다. P0.7은 P1 기술 수용, P0.8-1~3 전체 게이트/위험 정합성, -4 공통 경계, -5.1~5.8 Phase별 상세 계획, -6~8 전체 검증·종료를 담당한다. P1 설계에서도 후속 Phase에 영향을 주는 공통 인터페이스/안전 조건을 보존한다. 전체 위험 재감사·새 위험 등급·외부 권리 재감사·제품 시험은 범위 밖.

## 2. 실제 선별 및 입력 근거

고정 입력의 [위험 등록부](../../audits/RISK-REGISTER.md) blob c6801aafac7f6f50e51af44cfe02f954b7152afb: 표 88행/고유 88개, 87 REVIEW / NOT_RUN, SA08-F05만 CLOSED / PASS_SOURCE_ONLY. 수용 책임 열을 "/" 단위로 분리하여 P1 정확 일치 4개 추출. 나머지 84개는 이 직접 책임 추출에 해당하지 않을 뿐 P1에 무관하다는 판정 아님. 다음 표의 간접 경계는 실제 관측·실행 분리를 위한 대표 입력이며 전체 위험 재분류는 P0.8-2/3. [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md) blob 4828840dc8061bdfcac66e3b885538c1dc22efdd: 후보 24개에서 P1 직접 책임 9개(I02의 P1~P8 공통 포함)를 추출. [F01/F03/F07](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [SA-03/07/11](../../audits/source-analysis/README.md) 및 P0.7-2 입력을 연결한다. 각 수치는 고정 원문 문자열 대조 결과이며 시험 결과가 아니다.

## 3. P1 직접 책임 위험 (4개, 원래 책임·상태 유지)

| 기존 ID / 원래 책임 | P1 기술 수용 입력 (계획, NOT_RUN) | 후속 실제 경계 |
|---|---|---|
| SA01-F16 / P1/P5 | P1.1·P1.3·P1.4: 명시 revision missing/empty/dangling, mutable ref 거부; fallback 및 write 없는 격리 fixture. 기존 SA08-F05 회귀를 재사용하되 동일 위험의 해결로 간주하지 않음 | P5 실제 registry/ref/promotion |
| SA01-F25 / P1/P3/P8 | P1.1·P1.2·P1.3·P1.4: typed pin/argv, 추가·잘못된 인자, 승인되지 않은 revision, unknown extension, shell 평가 거부. 기존 공개 CLI 의미 보존 | P3 실행/broker, P8 실제 installer |
| SA04-F10 / P1/P2/P5 | P1.1·P1.2·P1.4: manifest/hash/revision/format 및 observation 분리, wrong revision/same-size corruption을 합성 파일로 거부, presence로 READY 금지 | P2 실제 storage/resource, P5 실제 artifact 검증 |
| SA04-F14 / P1/P2/P5 | P1.1·P1.2·P1.4: 필수 artifact manifest, missing link/empty index/조회 오류, PRESENT/ABSENT/UNKNOWN 구분, READY 금지 | P2 실제 file checker, P5 준비/활성화 |

4개 모두 REVIEW / NOT_RUN. P1 계획에서 각 부정/회귀 시험의 기술 요구를 보존하되 실제 risk closure는 해당 책임과 증거를 따른다.

## 4. 공통 경계에 필요한 간접 위험 (대표 참조, 책임 변경 없음)

| 기존 ID | P1에 필요한 계약/fixture 제한 | 실제 해소 책임 |
|---|---|---|
| SA02-F01/F03/F05 | boot/installed/serving 구분, plan/observe에서 fetch·start·stop·restore 금지; 복귀 결과를 readiness로 오인 금지 | P3/P5/P8 (각 원래 등록부 책임) |
| SA01-F13/F20/F22 | prepare/plan을 순수 관측으로 가장하지 않음. 합성 executor에서 host/Git/cache/config write 0 | P2/P3/P8 |
| SA04-F01/F03/F04/F06/F08/F15 | supported/estimated/UNKNOWN, canonical allowed root, image/mtime과 실제 generation 구분. 실제 ATS/PLE·admission·ownership 판단은 하지 않음 | P2/P3/P5 |
| SA05-F01/F02/F10 | secret reference, immutable payload/generation, 승인 경계; 실제 secret 파일 읽기/권한 변경 금지 | P3/P7/P8 |
| SA06-F01/F07, SA02-F12 | typed port/bind, health와 bounded generation 구분, unsupported/partial 결과 명시 | P3/P4/P8 |
| SA08-F02/F05 | skipped/NOT_RUN와 PASS 분리, 기존 명시 revision 회귀 성공과 원래 FAIL 보존 | P0.4 기존 CLOSED 범위 유지, P6 증거 체계 |
| SA09-F09 | registry unavailable ≠ empty; 22 Lane/29 target 정적 선언을 runtime authority로 사용하지 않음 | P3/P7 |

위 간접 표는 신규 위험 ID나 새로운 수용 책임을 만들지 않는다. 모든 기존 88개는 P0.8-2/3에서 전역 누락/충돌 및 실제 차단 여부를 분류한다.

## 5. 권리 게이트 — P1 직접 후보 9개

| 후보 | 기존 분류 / 적용 게이트 | P1 처리 |
|---|---|---|
| R01 | REUSE / G1/G6 | 기존 Alzeo Lane/installer/systemd 호환 의미·MIT 고지 유지. 변경 관련 회귀 필요. 실행권 확대 금지. |
| R05 | REUSE / G1/G2/G6 | Studio recipe_guard/Forge 비교 입력; 실제 파일 복사·의존성 채택 전 근거 필요. 미충족이면 독립 구현 경로. |
| I01/I02 | INDEPENDENT / 각 G1/G6 | 플랫폼 소유의 독립 Recipe/Adapter/합성 fixture를 우선 계획; 출처·작성 근거 및 계약 시험 필요. 권리 미확인 코드/표현/자산 복제 금지. |
| D02 | DEPENDENCY / G2/G3/G6 | 실제 엔진 package/image/model은 채택 전 resolved source/digest/SBOM·권리·시험 필요. fake engine family fixture는 실제 엔진 설치가 아님. |
| D05 | DEPENDENCY / G1/G2/G5/G6 | 실제 vendor/patch/asset 채택 전 개별 출처/권리 검증. P1 최소 slice에서 필수 의존성으로 가정하지 않음. |
| B01 | BLOCKED / G2/G8 | Enterprise/계약 미확인 proprietary 제외. |
| B03 | BLOCKED / G3/G8 | 실제 모델·draft·tokenizer·PLE 권리 미확인. 합성 identity와 테스트용 자체 생성 bytes만 사용, 실제 모델 다운로드 금지. |
| B08 | BLOCKED / G2/G8 | 미확인 image/binary/transitive/floating artifact 제외. |

F01/F03/F07의 다른 Phase 후보(예: R02, R03, R09, D01, D03, B02, B06)도 기능 추적표에 연결된 상태로 유지한다. 특히 R09/B02의 G7, 사용자 보고 MIT 허가의 원문/권리자/제3자 범위 미확인, G4/G5의 데이터/자산 제한을 면제하지 않는다. 직접 후보 9개와 기능상 연계 후보의 구분은 P1 최소 구현에 필요한 입력의 선별이지 실제 승인이나 불필요 후보 확정이 아니다. [P0.5-4 제한 수용](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-ACCEPTANCE.md), [P0.5-5 후보 분류](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-5.md) 유지.

## 6. 선행조건과 수용 게이트 (기존 조건 재사용)

| 시점 | 요구 / 현재 상태 |
|---|---|
| P0.7 문서 PR | 최신 exact head platform-ci, 문서/diff 검토, 충돌·차단 검토 없음 및 승인 범위. 입력 CI SUCCESS, 이 변경 head CI는 원격 확인. |
| P1 착수 | P0.7 수용·통합, P0.8 15/15 계획 수용 및 PR 통합/원격 검증. 현재 P0.7 IN_PROGRESS / P0.8 0/15, **P1 착수 미충족**. 실제 P1.1 브랜치/PR 생성 금지. |
| P1.1~P1.4 관련 검증 | L0/L1/L2/L3 중 변경 관련 시험 및 필수 CI, schema/digest·두 엔진 distinct fixture·unsupported/invalid·22 Lane/29 target 회귀. Fixture는 자체 합성·offline/fake; subprocess/network/host side effect를 차단. 상세 정상/부정 명세 P0.7-4, 기술 단위 P0.7-5, 실행 계획 P0.8-5.1. NOT_RUN. |
| Recipe 검증 수준 | V0 import, V1 schema, V2 compatible, V3 boot, V4 generation/stream, V5 functional, V6 benchmark, V7 stability, V8 certified. 합성 fixture는 그 시험 자체의 schema/adapter 동작만 증명하며 실제 recipe/engine/hardware 수준을 자동 부여하지 않는다. 증거 identity 연결 및 변경 시 무효화. |
| 실제 채택 | 후보별 G1~G8 중 적용 게이트 및 관련 계약·시험 충족, 미등록/UNKNOWN/BLOCKED는 거부; 본 문서는 권리 해제 아님. |
| 전체 CPU / GB10 / 운영 / Release | [CI 정책](../../workflow/CI-POLICY.md), [시험 규약](../../workflow/TESTING-STANDARD.md), [검증 게이트](../../workflow/VERIFICATION-GATES.md) 유지. 전체 CPU SKIPPED_BY_POLICY(이번 문서), 실기 NOT_RUN, 운영 NOT_CERTIFIED. 별도 지정 시점 및 승인, 일반 PR Merge와 구분. |

P1은 기존 서비스의 실행권한·boot·설치·클라이언트 설정을 변경하지 않는다. 후속 P2~P8에 필요한 공통 계약을 보존하고 실제 mutation·admission·activation·routing·배포는 원래 책임으로 유지한다. [ADR-0001](../../adr/ADR-0001-ALZEO-BASE.md), [ADR-0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0004](../../adr/ADR-0004-NATIVE-GATEWAY.md) 참고.

## 7. 검증 및 재개

GitHub connector 원격-only, 고정 SHA 본문 조회 및 JavaScript 표 행/정확 ID 대조(로컬 shell/exit code 해당 없음). 위험 88개 및 직접 4개, 후보 24개 및 직접 9개를 추출하고 계약·기존 책임·권리 제한·P0.8 착수 게이트를 정적으로 연결했다. 원본 등록부·권리·계약·정책을 수정하지 않는다. 신규 제품/fixture 시험 NOT_RUN, 운영 NOT_CERTIFIED. 단계 3은 선별·계획 범위 DONE, 다음 P0.7-4 두 distinct engine fixture 및 schema/adapter 수용시험 기술 명세. 실제 엔진 종류 선택은 다음 단계 책임으로 남긴다.
