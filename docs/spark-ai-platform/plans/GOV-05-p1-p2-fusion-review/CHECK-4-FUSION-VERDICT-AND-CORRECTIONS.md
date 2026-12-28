# GOV-05 체크 4 — 9축 누적 융합 판정과 보완 책임

상태: SOURCE_REVIEWED / SOURCE_ONLY / 2026-12-28 KST. [원 요구 분모](CHECK-1-ORIGINAL-REQUIREMENTS.md), [P1 실제 caller](CHECK-2-P1-PRODUCT-CALLERS.md), [P2 실제 caller](CHECK-3-P2-PRODUCT-CALLERS.md) 및 [필수 수용 규약](../../workflow/PHASE-FUSION-ACCEPTANCE.md)에 따른 정식 재평가. 제품 기준 develop `d0b1391aabd830c91482d37587d340a46cd484ad`, 최초 계획 P0.8 merge `c2dec65c7f8aafb47badaa0d9eb4407be21effdd`. R-01 `d4d82c196e378133670f1c8825537845974c0ce5`, R-02 `6062680394b43e487a175c55c877350929fad2b6`, R-03 `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`. 정성 비교 점수를 현재 기능/성능 수치로 재사용하지 않는다.

## 요구별 판정 및 정정 Task

| 원 child·due 요구 / 증거 | 제품 실제 단계와 이력 | 정식 판정 / 정정 책임·해소 기준 |
|---|---|---|
| P1.1 F01/F07, RC-01~11 | 기존 Alzeo recipe reader는 실제 호출; 신규 immutable identity/provider는 SOURCE_BACKED_TEST, native caller 연결 미입증. R-02 guard/normalize는 후보, R-03 import G7 차단. | **CHANGE_REQUIRED** → [P1.5](../P1-core/P1.5-native-fusion/implement_plan.md). 원 reader에 read-only identity/strict validation 연결 또는 동등한 native 설계·변경 승인, 값/기본값·digest 회귀, caller와 실패 처리 근거. |
| P1.2 F01/F03/F07, EA-01~12 | native Lane/engine registry와 신규 injected 계약이 병존; 실제 launch/health/metrics consumer로 신규 계약의 효과 미확인. | **CHANGE_REQUIRED** → P1.5. 중복 권한 없이 native 실행 경계에 typed read-only adapter 연결, 모든 기존 family·flags·환경/health/metrics의 최소 회귀. |
| P1.3 F01/F03, LG-01~05 | 22/29/8 선언 보존 및 synthetic observation은 확인; 실제 alias의 provider BLOCKED, native producer 연결 없음. | **CHANGE_REQUIRED** → P1.5. 기존 parser/collector 재사용, 실제 recipe·관측 입력의 안전한 read-only 연결, BLOCKED의 해소 증거와 기존 경로 회귀. |
| P1.4 LG-06 및 RC/EA/LG 29그룹 | 테스트 전용 harness와 source 이관, 기존 관련 시험 이력은 보존. 이번 새 제품/실기 시험 NOT_RUN. | **SOURCE_ASSET_SATISFIED**(기존 source 범위) / 기능 판정은 P1.1~1.3에 연동. P1.5에서 연결 범위 관련 필수 시험, P9.1/2에서 전체 변형 실행. |
| P2.1 F02/F11, RO-01~08 | native SMI/boxmem/preflight 생산·소비는 있으나 신규 strict typed/freshness/owner collector는 injected sample. | **CHANGE_REQUIRED** → [P2.5](../P2-resources/P2.5-observation-memory-fusion/implement_plan.md). raw probe의 coverage/clock/owner를 read-only 경계에서 연결하고 UNKNOWN/불일치 보수적 처리·관련 시험. |
| P2.2 F02/F11, MP-01~10 | 기존 정책/limit caller 일부 패치와 순수 estimator 있으나 fixed/adaptive/profiled·ledger·liability/actual proposal 부재; D1~D5 HOLD, MP 30 TEST_DEFERRED/33 BLOCKED. | **CHANGE_REQUIRED + BLOCKED 부분** → P2.5. 원 요구 그대로, 중복 관리자를 만들지 않고 원본 policy와 연결된 bounded 순수 proposal/회계; HOLD 해소 설계/권리/충돌 게이트 후 구현·시험. |
| P2.3 F02/F11, PS-01~08/RL-01~05 | ATS/PLE/registry 기존 소스 보호는 일부; actual capability/artifact/FS/reader proof와 composite 예약/반환 평가 없음. PS/RL 29 TEST_DEFERRED/48 BLOCKED. | **CHANGE_REQUIRED + BLOCKED 부분** → [P2.6](../P2-resources/P2.6-ple-reservation-fusion/implement_plan.md). 기존 writer/owner 유지, pure reservation/release/판독 검증, 정확한 증거와 실패/경합 회귀. |
| P2.4 RA-01~08, 39그룹/235변형 | Fake GB10 대표 source test와 147 TEST_DEFERRED/88 BLOCKED 이관 자산; 제품 delta 0. RA 8 TEST_DEFERRED/7 BLOCKED. | **SOURCE_ASSET_SATISFIED**(기존 source 범위) / 기능 판정 P2.1~2.3 연동. P2.5/6 필수 관련 회귀, 전체 원장 P9.1/2/3 수용 시 실행. |

P1/P2 8 child 중 시험 자산 2개의 기존 **source 범위**는 유지, 제품 기능 due 6개는 **0 SATISFIED / 6 CHANGE_REQUIRED**이며 일부 BLOCKED가 중첩된다. 이는 전체 시험 변형 수나 제품 기능의 정량 점수가 아니다. P1/P2 **Phase 융합 CHANGE_REQUIRED (일부 BLOCKED)**. 기존 P1/P2 source DONE/PR/CI는 당시 수용 범위 그대로. 결함 해소 전 Phase 융합 PASS 및 P3 의존 제품 구현 READY 선언 금지. 원래 due 기능은 P3/P5/P8/P9로 임의 이관하지 않았다.

## 9축 누적 평가

| 축 / 원본 강점 | P1/P2까지 실제 제품 증가·보존 | 현재 부족 / 이후 책임과 due 판정 |
|---|---|---|
| 자동 전환 / R-03 요청 기반 + Alzeo lifecycle | 기존 native switch/lifecycle 보존; P1 typed 계약은 소비 미확인. | P3/P4 요청·queue·pin/TTL **NOT_DUE**; 단 P1 adapter와 P2 proposal 선행 미달 P1.5/P2.5/6. R-03 G7. |
| API 통합 / R-03 routing + Alzeo API | 기존 native API/endpoint 보존, 이번 신규 연결 없음. | P4 **NOT_DUE**. P1/P2 기능 미달을 API 진행으로 가리지 않음. |
| 레시피 / R-02 Forge·R-03 import + Alzeo Lane/pin | native reader/pin 보존, 신규 recipe identity는 synthetic/source-only. | P1.1/1.2/1.3 **CHANGE_REQUIRED → P1.5**; P5 Forge/import **NOT_DUE**, R-03 G7. |
| 오류 분석 / R-02 doctor + Alzeo 진단 | native preflight/diagnostic 보존, RO strict owner/UNKNOWN·PS reader proof 미연결. | P2 F11 **CHANGE_REQUIRED → P2.5/6**; P6/7/8 Auto-Fix/UI/설치 **NOT_DUE**. |
| 최적화 / R-02 optimizer + 참조 adaptive·Alzeo fit | native boxmem/limit patch 보존, bounded proposal/MP 모드 미연결. | P2 F02 **CHANGE_REQUIRED/BLOCKED → P2.5/6**; P6 benchmark/optimizer **NOT_DUE**. |
| GB10 운영 / Alzeo ATS·PLE·preflight/Lane | 원 native 기능 유지 및 국소 안전 패치, typed 관측/순수 reservation은 fixture 또는 미구현. | P1/P2 해당 due **CHANGE_REQUIRED/BLOCKED → P1.5/P2.5/6**; P3 runtime/P8 설치/실기 **NOT_DUE**, P9 실제 GB10 NOT_RUN. |
| 재현성 / Alzeo pin + R-02 recipe | 원 pin/설치 경로 유지, 신규 identity/digest 제품 경로 미입증. | P1 F01 **CHANGE_REQUIRED → P1.5**; P5/6/8 증거/Forge/동일 workload **NOT_DUE**. |
| 보안 / Alzeo auth/권한 + 참조 격리 | native auth/owner 경로 보존, 신규 런타임 권한 승격 없음. strict owner/proof가 실제 경로에는 미입증. | P2 F11 **CHANGE_REQUIRED/BLOCKED → P2.5/6**; P3/4/6/7/8의 독립 기능 **NOT_DUE**. G7 권리 차단 유지. |
| Flash-Next / Alzeo Lane·pin·ATS/PLE | 원 Flash 경로와 국소 보호 보존, 실제 ATS/PLE 판정과 메모리 proposal을 새 제품 계약으로 연결 못함. | P1/P2 due **CHANGE_REQUIRED/BLOCKED → P1.5/P2.5/6**; P6 성능/P8 실기 **NOT_DUE**, P9 NOT_RUN. |

누적 표는 P1/P2의 due와 후속 Phase NOT_DUE를 한 축에서 분리한다. R-02 후보의 제품 채택은 G1/G2/G6 파일별 출처·전이 권리·호환성 확인 후, R-03은 권리자/제3자 범위 G7와 exact source 복원 전 **BLOCKED**. 역사 blob/고정 pin/사용자 허가 보고를 현재 공개 원문 및 복사 권한으로 간주하지 않는다. 선택적 참조 기능을 채택하지 않을 경우 해당 원 요구 행에서 이유·동등 기능·승인/검증을 기록해야 한다. NEW로 권리 차단을 우회하지 않는다.

## 후속 게이트

1. P1.5 → P2.5 → P2.6은 신규 correction leaf의 예약 순서다. 실제 착수 전에 최신 develop, 기존/native/참고 source·권리, P3 #18 충돌/선행 및 관련 test baseline을 다시 확인한다. 각 Task는 제품 diff, 실제 native caller, 기존 동작 회귀, 최소 관련 시험·경량 CI, 코드 검토·Git 조건을 충족해야 한다. 전체 CPU/coverage/fuzz/실기/운영 인증은 P9/별도 승인.
2. P2 D1~D5, PS/RL BLOCKED는 기능별 해소 증거 없이는 체크 불가. R-03 복사·실기·서비스 전환·삭제/배포는 이 Task의 승인 범위가 아니다. 실패·UNKNOWN은 FAIL CLOSED. 기존 API/포트·설치·Lane 기본값 보존.
3. P3.1 #18은 독립적인 2-G source review와 안전한 국소 정정은 진행 가능하나 실제 single-writer/admission을 P1/P2 미달의 우회 수단으로 완료 판정하지 않는다. P3 영향 구현 READY는 후속 correction 수용 또는 정식 승인된 원 요구 책임 변경 뒤 재판정한다.
4. 본 문서/등록만으로 위 기능을 구현하거나 검사하지 않았다. 이번 재평가의 새 local unit/GB10 시험 **NOT_RUN**, 이전 시험/CI 이력 및 정확 #21 문서 head의 경량 CI는 구분한다.
