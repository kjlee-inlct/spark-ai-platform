# 세 프로젝트 융합 목표 및 Phase 종료 수용 기준

상태: ACTIVE / GOV-03 / 2026-12-28 KST / SOURCE_ONLY. 사용자 명시 요구: **Alzeo의 누적 패치 형태로 세 프로젝트의 장점을 융합한 플랫폼**. 입력 develop `4fb10dc7a777b7f33892d9266e8a72e372459cd5`, Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5`. [제품 비전](../PROJECT-VISION.md), [로드맵](../PROJECT-ROADMAP.md), [기능 채택표 D-02](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [원본·참고 재사용 규약](REFERENCE-REUSE-STANDARD.md), [자율 Phase 전환](AUTONOMOUS-DEVELOPMENT.md), [검증 게이트](VERIFICATION-GATES.md)와 함께 적용하는 필수 규범이다.

## 1. 제품 목표: 세 원본의 강점 외곽선을 포괄

- Alzeo를 실제 제품 코드·기능·Git 이력의 기준선으로 삼는다. 기존 설치·Lane·엔진·Cockpit·API/기본값·운영 경로를 유지하고 필요한 차이를 누적 패치한다. 매 공개 개발 체크포인트에서도 기존 운용 가능성을 훼손하지 않는다. 실제 장비 운용 검증 여부와 소스 호환성을 구분한다. 새 플랫폼을 처음부터 만들거나 병렬 관리자/중복 권한을 만드는 것은 목표가 아니다.
- Spark Studio 및 Orchestration Stack의 장점을 실제 제품에서 이용 가능하게 선택적으로 융합한다. 실제 참조 소스·함수·호출 구조·시험을 먼저 분석하고 REUSE/ADAPT/EXTEND를 우선한다. NEW는 실제 기능 격차·호환/안전·권리·유지보수상의 근거가 있을 때만 선택한다. NEW로 권리 차단을 회피하지 않는다. 세 프로젝트의 단순 병합·별도 실행 스택·코드 복사량 목표가 아니다. G1~G8 및 G7, 제3자 권리/출처/저작권, 단일 실행 권한과 별도 운영 승인 유지.
- 최초 비교의 9개 축에서 각 원본의 유용한 강점을 유지·보완해 전체적으로 큰 외곽선(사용자 레이더 차트의 큰 원)을 지향한다. 특정 원본의 약점을 그대로 답습하거나, 참조 기능을 문서/fixture에만 남겨 목표를 축소하지 않는다. 동일 목표 기능을 더 안전한 호환 구조로 구현할 수 있으나 채택 제외·대체의 근거와 수용 기준을 남겨야 한다.

## 2. 9축 누적 평가 (전 Phase 공통)

[최초 정성 비교 C-02](../research/comparisons/FEATURE-COMPARISON.md)의 원 점수는 HISTORICAL_REVIEW이며 객관적 측정·현재 지원 점수·5점 달성 의무가 아니다. 아래는 기존 [통합 매트릭스](../INTEGRATION-MATRIX.md) 및 로드맵을 따라 검토할 축/강점/책임 Phase의 안내이다. 개별 기능의 책임/수용 기준은 고정된 D-02, 계약, 원 계획·승인된 변경이 우선한다. 새 Phase나 기능 범위를 자동 추가하지 않는다. 축의 F ID는 [D-02](../research/decisions/FEATURE-ADOPTION-MATRIX.md)의 관련 추적 안내이며 1:N 대응, due는 실제 원 요구가 기준이다. P9는 전체 축을 재검증하고 P0는 계획·보존/권리만 수용한다.

| 축 | 주된 원본 강점 및 융합 방향 | 기존 책임 Phase (검토 연결) |
|---|---|---|
| 자동 전환 (F03/F04/F06) | Orchestration 요청 기반 전환·admission·queue·pin·TTL + Alzeo 단일 native lifecycle | P3/P4 |
| API 통합 (F05/F06) | Orchestration routing + Alzeo native API 보호·일관된 endpoint | P4 |
| 레시피 (F01/F07) | Studio Forge/registry + Orchestration SparkRun 등 참조 + Alzeo Lane/pin | P1/P5 |
| 오류 분석 (F03/F09/F10/F11) | Studio doctor/Auto-Fix + Alzeo 진단·안전한 복구 | P2/P6/P7/P8 |
| 최적화 (F02/F08/F09) | Studio 벤치/optimizer + Orchestration adaptive 정책 및 Alzeo 실제 조건 | P2/P6 |
| GB10 운영 (F01/F02/F03/F04/F11/F12) | Alzeo preflight/ATS/PLE/Lane + 참조 자원·orchestration 보강 | P1/P2/P3/P8 |
| 재현성 (F01/F07/F08/F12) | Alzeo pin/설치·증거 + recipe digest/registry/동일 workload | P1/P5/P6/P8 |
| 보안 (F03/F04/F05/F09/F10/F11/F12) | Alzeo auth/소유권/보호 + 안전한 격리·실행·gateway | P0/P3/P4/P6/P7/P8 |
| Flash-Next (F01/F02/F08) | Alzeo 기존 Lane/모델 pin/ATS·PLE와 관련 참조 성능·지원 | P1/P2/P6/P8 |

P0는 계획·기준선·권리/채택 추적의 수용, P1~P8은 해당 계획의 실제 제품 소스 기능 수용 및 범위에 맞는 필수 최소 검증, P9는 전체 축의 통합 실제 시험·성능·실기·운영 수용(별도 승인)으로 구분한다. 매 Phase에 9축 전부 구현/실기 시험을 요구하지 않는다. 해당 Phase에서 예정된 도입과 이전 Phase 보존 여부를 평가하고 아직 예정되지 않은 축은 NOT_DUE로 표시한다.

## 3. Phase 종료 필수 수용 절차

마지막 수용 child의 기존 종료 보고서/상세 평가에서 다음을 명시한다. 계획 작성 당시 SHA, 실제 종료 head/tree, 비교 원본별 immutable revision, 이전 Phase 수용·미해결 원장을 먼저 고정한다.

1. **원래 계획 대비 전수 추적**: Phase의 상위/child 목표, F/요구/Test ID, 승인된 기술 선정 및 참고 코드 후보를 기준으로 당초 예정 기능 목록을 만든다. 원본별 강점·예상 재사용 대상을 실제 개발 결과와 대조한다. 사후 작성된 더 좁은 체크리스트나 구현된 목록만으로 분모를 바꾸지 않는다. 요구 변경은 원래 행·사유·ADR/승인·대체 목표 및 영향·검증을 보존한다. 중대한 목표 축소/이관은 기존 사용자 승인 규약을 적용한다.
2. **실제 계승 및 통합 증거**: 각 행마다 R-01/R-02/R-03 실소스·시험 비교 및 관련된 repo@SHA/path/blob/함수, 기존 Alzeo 기능/consumer, 선택(KEEP/REUSE/ADAPT/EXTEND/NEW/DEFER/REJECT/UNKNOWN), 선택 근거와 권리, 실제 target 파일·함수·native caller/호환 경로·diff, 필요한 회귀/실행 증거를 기록한다. 참조가 제공하던 기능이 현재 제품의 정상 사용 경로로 연결됐는지와 계획한 효과가 보존되었는지를 판정한다. 해당 기능을 실제 제품에 도입하도록 계획했다면 독립 모듈, 선언, schema, synthetic adapter, fixture, test-only harness, 분석/후보 또는 CI 성공만으로 수용하지 않는다. 해당 Phase가 P0 계획 또는 test asset 자체를 산출물로 명시한 경우 그 범위는 별도 수용 가능하되 실제 융합 기능의 달성으로 계산하지 않는다.
3. **축별 누적 평가**: 9축 전부에 대해 기존 기준선/참고 강점, 이전 수용 및 현 단계 실제 증분, 아직 없는 기능, 후속 책임을 요약하고 관련 요구 행을 링크한다. 기능별 실제 증거를 비교하며 숫자 점수, LOC/복사 비율/테스트 개수로 융합을 추정하지 않는다. 미래 계획은 달성으로 계산하지 않는다. 이전에 확보한 기능의 회귀/퇴행, 독립 관리자 중복, 외부 권리 차단은 명시한다.
4. **판정·인계**: 현재 Phase에 due인 모든 요구 행이 SATISFIED일 때에만 해당 Phase의 융합 수용 PASS. 불일치/미구현/실제 제품 연결 부족은 CHANGE_REQUIRED, 권리·안전·승인·선행 부족은 BLOCKED. NOT_DUE는 당초 후속 Phase 책임임이 입증된 경우에만 허용, N/A는 적용 불가 근거 필수. 계획 변경으로 요구를 이동/제외한 경우 원래 목표·정정 전후·승인 근거를 보존하고 임의 PASS 금지. 남은 각 행에 책임 Task/정정 PR·해소 기준/선행조건을 등록한다. 이전 Phase의 미수용 항목을 무시하지 않고 누적 이관·재검토한다.

### 기록 서식 (기존 종료 평가에 포함)

| 요구 ID / 축 / due Phase | 원래 기대 기능 및 원본 repo@SHA:path:function/blob·시험 | 기준선/실제 선택·권리 및 근거 | 현 제품 target/caller·diff 및 필수 검증 실제 결과 | 판정 / 남은 차이 / 책임·해소 조건 |
|---|---|---|---|---|
| 실제 ID | 원 요구/계획 기준 SHA 링크 | KEEP/REUSE/ADAPT/EXTEND/NEW/DEFER/REJECT/UNKNOWN | 링크 및 증거 단계/명령·결과·한계 | SATISFIED/CHANGE_REQUIRED/BLOCKED/NOT_DUE/N/A |

증거 단계: PLAN / ANALYZED / SYNTHETIC_ONLY / SOURCE_BACKED_TEST / PRODUCT_CALLER_CONNECTED / VERIFIED(실제 해당 범위). 복수 증거 및 검증 시점(TEST_DEFERRED/NOT_RUN/FAIL 등) 병기. PRODUCT_CALLER_CONNECTED만으로 미실행 관련 필수 시험을 대체할 수 없다. Phase 전체 판정과 필요 시 due 요구 수 대비 SATISFIED 건수(차단·N/A·NOT_DUE 별도)를 기록한다. 이는 추적성 지표일 뿐 제품의 점수 또는 성능 인증이 아니다.

## 4. 기존 수용과 Git 게이트의 관계

일반 Task PR Merge(경량 CI, 관련 필수 검사, Git/검토), SOURCE_VERIFIED/TEST_DEFERRED, **Phase 융합 수용**, P9 VERIFIED/CERTIFIED 및 운영/Release 승인을 각각 기록한다. 일반 Task 검증 목록과 전체 시험/P9 이관 시점은 변경하지 않는다. 독립적으로 합격한 소스 범위의 일반 PR은 정상 통합 가능하나 현재 Phase의 융합 미달을 숨기거나 Phase 융합 완료/다음 의존 Phase READY를 선언해서는 안 된다. 마감 평가에 현 Phase의 미달을 공개하고 보완/승인된 책임 재배치가 확인될 때까지 영향을 받는 다음 제품 구현을 보류한다. 독립적이고 안전한 승인 범위의 검토·문서·정정은 계속할 수 있다. 기존 실제 결함/관련 필수 시험 실패/권리·보안 차단을 완화하지 않으며 G7 차단 상태에서 소스 복사 금지.

기존 P1/P2의 당시 SOURCE_VERIFIED/TEST_DEFERRED 체크와 실제 시험/PR 이력은 보존한다. 신규 융합 기준으로는 [P1/P2 초기 재점검](../audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md)의 미달·미확인을 남기고 정식 요구별 재평가와 해소 전에 융합 PASS를 선언하지 않는다. 이후 Phase부터 기존 마지막 수용 child에 이 기준을 직접 적용한다. 별도 고정 Phase 종료 PR 추가가 아니라 기존 평가의 필수 항목 보강이다.
