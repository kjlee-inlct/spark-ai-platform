# GOV-05 체크 1 — P1/P2 원 요구 분모와 출처 고정

상태: SOURCE_REVIEWED / SOURCE_ONLY / 2026-12-28 KST. 기준은 P0.8 종료 merge `c2dec65c7f8aafb47badaa0d9eb4407be21effdd`의 원 계획·D-02·시험 명세다. 비교 입력은 develop `d0b1391aabd830c91482d37587d340a46cd484ad`, GOV-05 시작 head `8004696c0010eeddbcea52ac4ec8aa592e49d2c9`. 이 문서는 **요구 분모와 변경 이력**을 고정한다. 개별 행의 현재 제품 caller/권리/검증 판정은 체크 2·3에서 수행하며 여기의 DUE는 SATISFIED가 아니다. 실제 장비·운영·신규 제품 시험 NOT_RUN.

## 원 계획의 판정 단위

[원 P1 상위](../P1-core/implement_plan.md), [원 P2 상위](../P2-resources/implement_plan.md), [P0.8 Phase 목표](../P0.8-phase-closure/PHASE-GOALS-AND-ACCEPTANCE.md), [원 D-02](../../research/decisions/FEATURE-ADOPTION-MATRIX.md)는 위 고정 merge의 blob으로 읽었다. 현재 같은 경로의 후속 상태가 원 분모를 덮지 않는다. 상위 목표와 8개 child 기능 행이 융합 판정의 분모이며 아래 RC/EA/LG·RO/MP/PS/RL/RA는 연결된 **시험 그룹**이다. 그룹 개수를 제품 기능 완료율로 해석하지 않는다. 상세 변형 및 수용 조건은 각 원 child 계획과 P0.7 명세에 그대로 남는다.

| 원 요구 / due | 최초 계획의 기대 기능 및 분모 | F/시험 원 ID 및 범위 | 현재 판정 단계 |
|---|---|---|---|
| P1.1 / P1 | strict Recipe schema, canonical digest, artifact trust, evidence, 읽기 전용 provider | F01/F07; RC-01~11 | 체크 2에서 실제 caller/효과 판정 |
| P1.2 / P1 | vLLM·llama.cpp 독립 validator/plan, 10 ENGINE 연산, capability/resource/identity | F01/F03/F07; EA-01~12 | 체크 2 |
| P1.3 / P1 | 기존 22 Lane/29 target/8 CA와 9 builtin의 ID·pin·기본값·권한 호환, read-only projection | F01/F03; LG-01~05 | 체크 2 |
| P1.4 / P1 | 두 family·9 모듈·29 그룹 manifest/receipt/실패 보존 및 P2 계획 평가 | F01/F03/F07; LG-06, RC/EA/LG 전수 | 체크 2 |
| P2.1 / P2 | GB10 typed read-only memory/GPU/ATS/PLE/FS 관측, 출처·freshness·exact ownership·Fake reader | F02/F11; RO-01~08 | 체크 3 |
| P2.2 / P2 | Fixed/Adaptive/Profiled, 단일 UMA 수요/회계, 압박·외부 작업·예약 proposal 경계 | F01/F02; MP-01~10 | 체크 3, D1~D5 HOLD 보존 |
| P2.3 / P2 | ATS/PLE artifact·FS identity/공간, 합성 admission, 순수 예약 CAS·반환 evidence | F01/F02/F11; PS-01~08, RL-01~05 | 체크 3, PS/RL 차단 보존 |
| P2.4 / P2 | Fake GB10 횡단 수용·이관·P3 계획 평가 | F01/F02/F11; RA-01~08 및 RO/MP/PS/RL 전수 | 체크 3 |

P1 시험 분모는 RC 11 + EA 12 + LG 6 = **29 고유 그룹**([P0.8 당시 추적](../P1-core/P1-PLAN-ACCEPTANCE.md), [P0.7 원 명세](../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md)). P2 시험 분모는 RO 8 + MP 10 + PS 8 + RL 5 + RA 8 = **39 고유 그룹**([P0.8 당시 추적](../P2-resources/P2-PLAN-ACCEPTANCE.md)). 각 ID는 원 child 계획의 정상·부정·회귀 변형을 포함한다. 실제 P2 이관 39/235(147 TEST_DEFERRED, 88 BLOCKED)는 원 39그룹과 별개의 변형 상태이며 PASS 집계가 아니다.

## DUE / NOT_DUE 경계

- P1 DUE: F01 기존 Lane/Engine 호환과 P1 Recipe/Adapter slice, F07 schema/digest/trust slice; F03은 P1.2/1.3의 단일 제어권·관측 계약 및 기존 호환 slice만 due. 실제 영속 Runtime journal/소유권은 원 D-02에서 P3이므로 NOT_DUE(P1).
- P2 DUE: F02 fixed/adaptive/profiled·관측·ATS/PLE/storage·자원 proposal, F01 엔진별 resource/PLE 연계, F11 읽기 전용 ownership/recovery 경계 중 원 P2.1/2.3에 명시된 부분. F07 Forge/Registry·SparkRun import/activation은 원 D-02의 P5 책임이므로 NOT_DUE(P1/P2 중 P1 schema slice 제외). F11 실제 복구·cleanup/설치 rollback은 P8 책임이며 P2 원 계획은 실제 삭제/영속 mutation을 비목표로 적었다. P3 단일 durable authority/실제 launch·lease 및 P9 전체·실기·운영 인증 역시 P1/P2에서는 NOT_DUE.
- 위 NOT_DUE는 해당 Phase의 원 계획에 근거한 기능 경계다. 원 P2.2의 순수 proposal, P2.3의 순수 CAS/release, P2.4 Fake GB10 요구를 삭제하거나 전부 P3/P9로 이동시키지 않는다. 당시 사용자 승인된 [구현 우선·P9 집중 검증](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md)은 상세 시험 **실행 시점** 변경이지 due 제품 기능 삭제 승인이 아니다.

## 세 원본의 고정 입력과 권리·시험 범위

| 연구 ID | P0.8에서 사용한 immutable pin / 실제 비교 근거 | 권리 및 기존 시험의 증거 수준 |
|---|---|---|
| R-01 Alzeo | 계승 `d4d82c196e378133670f1c8825537845974c0ce5`, 비교 `56c3b64d7d5c8728bbc2ee8361f7553fef3658d4`; [P1 source refs](../P1-core/SOURCE-REFERENCES.md)의 unit·installer·registry·switch 및 [P2 source refs](../P2-resources/SOURCE-REFERENCES.md)의 boxmem/preflight/ATS/PLE/registry/test_boxmem 등 path/blob 표. | 기존 MIT 고지·계승 소스와 시험 존재. SAME_BLOB은 동일성만; 현재 제품 기능·GB10 PASS 아님. 현재 기준선은 원본 이력으로 보존. |
| R-02 Spark Studio | `6062680394b43e487a175c55c877350929fad2b6`; P1 `recipe_guard.py` `9c456d049c6d5433087a1841afff50ec49357f18`, `forge.py` `ef4442817c5f14d0ded166f18f68f28bec253fd9`, `docker_recipe.py` `4dd7e5a602ca44b32bba41fc9f481e631a9e5d48`; P2 `hostinfo.py` `25597ffc87aa8ea5b8a352f4e248d8efd6577c2a`, `vitals.py` `c45328b8bfada16e54db0249f006029f3b9485ff`, `oomguard.py` `f2481cf3508b61e2f3d4a4fe0dc44043aecbfec5`. | 기존 MIT metadata/파일별 G1/G2/G6 확인 조건. 지정 줄 SOURCE_REVIEWED/REFERENCE; 원본 시험 변형 및 현 제품 ADAPT·PASS는 아직 UNKNOWN. |
| R-03 Orchestration Stack | `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`; 역사적 `scripts/recipe_tool.py` blob `814b1bf46c471aed36862f85a9b45036e7b7587c`, `llama-swap/scripts/launch-vllm-auto.sh` blob `59fc57b56de991d621ef7a046221bd71f2273620`; [기존 분석](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md) 및 위 source refs. | 사용자 보고 개별 MIT 허가와 공개 LICENSE 404를 구분. 허가 원문/권리자·제3자 범위 G7, 복원 UNKNOWN, 공개 원문 404 이력. 원본 시험/현재 ADAPT는 검증 전 UNKNOWN/BLOCKED; 복사·포팅 없음. |

P0.8 원 source refs와 [P0.8 trace](../P0.8-phase-closure/SOURCE-TRACE-INDEX.md)는 path/blob·비교 범위의 계획 근거이며 실제 참고 소스의 모든 함수/시험 검증 또는 현 제품 연결 완료가 아니다. R-01 B 및 보존 mirror의 이후 HEAD는 원 P0.8 pin을 교체하지 않는다. 각 요구별 원본 함수·시험과 develop caller의 정식 비교는 다음 체크의 책임이다.

## 변경 이력과 미완료 판정

| 시점/근거 | 승인되거나 관측된 변경 | 이번 평가에서 보존할 경계 |
|---|---|---|
| 2026-12-16 원 child 계획 및 [검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) | P1~P8 최소 핵심·관련 필수 검사로 SOURCE_VERIFIED, 상세 변형/광범위/실기 P9로 이관 | 원 기능/시험 ID와 합격 조건, FAIL·권리·별도 승인을 유지. |
| 2026-12-20 [P1 패치 재점검](../../audits/P1-PATCH-REASSESSMENT.md) | P1 source PR #10~13 통합 이력 보존, 신규 31개 Python·기존 실행 경로 source 변경 0 및 실제 core caller 부족 관측 | 과거 source DONE 유지, 제품 융합은 재판정. |
| 2026-12-20 [P2.2 원본 우선 보류](../P2-resources/P2.2-memory-policy/SOURCE-FIRST-ARCHITECTURE-HOLD.md) | 기존 Alzeo memory/preflight/pool/pressure caller 우선; D1~D5 합성 신규 구조 HOLD | DUE 수요/회계 기능을 임의 완료·제외하지 않음. 안전한 정정/책임 재결정 필요. |
| 2026-12-27 [P2 최종 평가](../P2-resources/P2.4-resource-acceptance/FINAL-EVALUATION.md), #17 MERGED | 4 child source DONE, P2.4 제품 delta 0, 39/235 중 88 BLOCKED | 실제 fixed/adaptive/profiled/ledger/CAS/안정 release 미구현·차단 구분. |
| 2026-12-28 [GOV-03 예비 재점검](../../audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md) | 세 프로젝트 융합 목표에 대해 P1/P2 CHANGE_REQUIRED, 정식 평가 GOV-05 | CI 성공/과거 source DONE을 Phase 융합 PASS로 승격하지 않음. |

## 다음 판정 입력

체크 2는 위 P1 네 행의 R-01 실제 함수/consumer, R-02/R-03 관련 함수·시험·권리, develop target/caller 및 관련 최소 시험을 요구별로 연결한다. 체크 3은 P2 네 행과 D1~D5/PS/RL·39/235 변형 원장을 같은 방식으로 판정한다. 직접 읽지 못한 원문·시험·동적 caller는 UNKNOWN으로 기록하며 근거 없이 `NOT_DUE`나 `SATISFIED`로 바꾸지 않는다. [GOV-05 계획](implement_plan.md), [CURRENT](../../workflow/CURRENT.md).
