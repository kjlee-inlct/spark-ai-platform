# P0.5-7 — 라이선스 게이트 및 통합 추적

2026-12-14 P0.5-7: 입력 16e3745705c2ee53a3a418434602732498ad6dd7, platform-ci 49202225422 SUCCESS. 단계 5 후보 24개, D-02 F01~F12 및 역사적 분기 2개를 채택 전 권리 게이트 8종과 후속 Task에 연결. 통합/재사용 매트릭스 및 라이선스·검증 정책 갱신. 정적 게이트 정의 DONE, 실제 게이트 통과/채택 승인 아님. P0.5 7/8, 다음 P0.5-8 최종 정합성 검증 및 마감. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 기준
[단계 4 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-ACCEPTANCE.md), [단계 5 등록부](EXTERNAL-SOURCE-AUDIT-P0.5-5.md), [단계 6 분기 감사](EXTERNAL-SOURCE-AUDIT-P0.5-6.md), [통합 매트릭스](../INTEGRATION-MATRIX.md), [D-02 기능 추적표](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [검증 게이트](../workflow/VERIFICATION-GATES.md). 기존 기능 및 Task 범위를 유지하고 실제 채택 전 검증 조건을 연결한다. G1~G8은 권리 게이트 식별자이며 신규 Task 또는 감사 하위 단계가 아니다.

## 실제 채택 전 게이트

| ID | 조건 | 필수 근거 |
|---|---|---|
| G1 | 소스 재사용/독립 구현 출처 | immutable revision, path/blob, 권리 원문, copyright/NOTICE, 변경 이력; 독립 구현은 요구/공식 API 및 작성 근거 |
| G2 | 외부 의존성 및 배포 artifact | resolved 버전, source binding, image/package digest, SBOM 및 고지, 계약/전이/native 권리; Enterprise 제외 |
| G3 | 모델·파생물 | 정확 ID/revision, 원문 라이선스와 이용 조건, base/quant/draft/PLE/tokenizer/remote code 권리, 실제 hash |
| G4 | 데이터·benchmark | 원본 권리/revision/split, 변환 재현·hash, attribution, 외부 업로드 별도 승인 |
| G5 | UI·폰트·이미지 | 원본과 실제 asset 비교, 변환 출처, 고지, 상표/이미지 이용 범위 |
| G6 | 기술·안전 수용 | 해당 Task 계약, 관련 CPU/보안/회귀 증거 및 별도 승인된 GPU/운영 검증; 권리 확인과 구분 |
| G7 | Orchestration 개별 허가 | 보존된 허가 원문, 권리자/범위 확인, MIT 고지, 제3자 파생 코드·자산 별도 |
| G8 | 차단/예외 해제 | UNKNOWN/BLOCKED 원인별 근거 확보, 해당 G1~G7 충족, 재분류 및 검토 기록; 근거 없으면 제외 |

모든 신규 후보는 기본 미승인. REUSE/DEPENDENCY는 조건부 경로이며 실제 복사·설치·배포 승인이 아니다. BLOCKED 우선, 미등록 후보 기본 차단. 기존 계승 코드의 현 상태에 신규 인증을 부여하지 않는다. 채택 검토 기록에는 후보 ID, 정확한 component/ref/path/blob, 증거 링크, 적용 게이트별 결과(PASS/BLOCKED/NOT_RUN/N/A 및 근거), 적용/배포 범위, 검토자, 변경 및 관련 시험을 남긴다. G8 해제는 사용자의 감사 간소화 승인만으로 불가능하다. 현재 모든 실제 채택 게이트는 NOT_RUN 또는 기존 BLOCKED 유지.

## 후보 ID와 후속 Task 연결

| 단계 5 ID | D-02 기능 | 관련 구현 Task | 적용 게이트 |
|---|---|---|---|
| R01 | F01/F12 | P1/P8 | G1/G6 |
| R02 | F03/F05 | P3/P4 | G1/G6 |
| R03 | F01/F02/F07 | P2/P5 | G1/G3/G6 |
| R04 | F08/F10/F11/F12 | P6/P7/P8 | G1/G4/G5/G6 |
| R05 | F07 | P1/P5 | G1/G2/G6 |
| R06 | F08 | P6 | G1/G2/G4/G6 |
| R07 | F08/F09 | P6 | G1/G2/G6 |
| R08 | F11 | P2/P8 | G1/G6 |
| R09 | F02/F04/F07 | P2/P3/P5 | G1/G7/G6 |
| I01 | F01/F03/F04/F07 | P1/P3/P5 | G1/G6 |
| I02 | F01~F12 (해당 기능) | P1~P8 (해당 Task) | G1/G6 |
| D01 | F06/F07 | P3/P4/P5 | G2/G6 |
| D02 | F01/F02 | P1/P2 | G2/G3/G6 |
| D03 | F07/F08/F09/F10 | P5/P6/P7 | G2/G6 |
| D04 | F08 | P6 | G2/G4/G6 |
| D05 | F01/F08/F10 | P1/P6/P7 | G1/G2/G5/G6 |
| B01 | F01/F06 | P1/P3/P4 | G2/G8 |
| B02 | F02/F04/F07 | P2/P3/P5 | G1/G7/G8 |
| B03 | F01/F02/F07 | P1/P2/P5 | G3/G8 |
| B04 | F08 | P6 | G4/G8 |
| B05 | F10 | P7 | G5/G8 |
| B06 | F07/F08/F09/F10 | P5/P6/P7 | G2/G8 |
| B07 | F08 | P6 | G2/G4/G8 |
| B08 | F01/F06/F07/F08/F10/F12 | P1/P3/P4/P5/P6/P7/P8 | G2/G8 |

P0.6에서 기술 채택/ADR 결정, P0.7에서 기존 Task/시험 추적에 본 연결 반영. 표의 Task는 기존 범위 내 책임 후보이며 신규 구현 요구/일정 승인 아님. G6은 실제 관련 Task의 수용 조건을 변경하지 않는다.

## 역사적 분기 연결
| branch | 후보 및 기능 | 관련 Task | 조건 |
|---|---|---|---|
| claude/epic-mccarthy-evpuhg | I01/I02, F12 | P0.6/P0.7/P8 | REVIEW_ONLY; G1/G6. 기존 정책과 비교, 자동 hook/patch 적용 및 전체 merge 금지 |
| feat/platform-doctor | R04/R01/R02, F11/F12 | P0.6/P2/P8 | CONDITIONAL_REUSE; G1/G6 및 외부 의존성 G2. 권한/부작용 검토, selftest 실제 요청 별도 승인, 전체 merge 금지 |

## 수용
단계 5 등록부 24개 ID 및 F01~F12 연결, 분기 2개, 권리 게이트 8종을 정의했다. 기존 권리 제한, 감사 실패, 원문 미확인 상태 유지. 실제 source/artifact/모델 권리 확인은 채택 시점에 수행하며 본 문서는 구현·실행·배포 승인 또는 법률 감사 인증이 아니다. P0.5-7 DONE (정적 정의 범위). 다음 P0.5-8에서 문서/링크/체크리스트/원격 CI 및 PR 정합성을 검증한다.
