# P0.7-6 — P1 설계 결정 및 P0.8 이관

상태: DESIGN_HANDOFF_SPECIFIED / SOURCE_ONLY. 입력 `bd7bd9d9ae362514cc58219f8878fead718b2112`, platform-ci 49376569661 SUCCESS, PR #8 OPEN Draft. 이 문서는 기존 ADR의 승인 상태, P0.7에서 정의한 기술 설계 및 미확정 실행 상세를 구분하는 인계 인덱스다. 신규 아키텍처 결정이나 실제 구현·시험·권리·운영 승인이 아니다. [P0.7 계획](implement_plan.md), [P1 계획](../P1-core/implement_plan.md), [P0.8 계획](../P0.8-phase-closure/implement_plan.md).

## 1. 기존 승인 설계 — 변경 없이 계승

| 원본 | 기존 상태 | P1 설계에서 유지할 내용 |
|---|---|---|
| [ADR-0001](../../adr/ADR-0001-ALZEO-BASE.md) | ACCEPTED_DESIGN | Alzeo 기준선 및 이력, 22 Lane/29 target/8 Adapter 군, 공개 ID 및 legacy 기본 동작, CPU/OCR 구분 |
| [ADR-0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) | ACCEPTED_DESIGN | 단일 Runtime 실행 권한, typed plan/observe/probe 분리, unknown/stale 차단, 실제 lifecycle·lease·admission은 후속 책임 |
| [ADR-0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md) | ACCEPTED_DESIGN | immutable revision/canonical digest, 공통 envelope 및 typed extension, evidence와 identity 분리, 실제 채택/활성화 게이트 |
| [ADR-0004](../../adr/ADR-0004-NATIVE-GATEWAY.md) | ACCEPTED_DESIGN | Native Gateway 기본, OpenAI/Anthropic/Ollama protocol 별도, optional LiteLLM의 독립 실행권 금지, 미지원 기능 명시 |

원본 ADR 4개를 현재 입력에서 직접 조회했다. 승인된 아키텍처를 변경하는 결정은 이번 단계에서 없다. 아래 기술 선택은 기존 ADR을 구체화한 최소 설계 범위이며 P0.7-7 수용 및 P0.8 검증의 입력이다. 추후 실제 계약 변경은 기존 ADR/Git 정책에 따른 근거·영향·검토를 남긴다.

## 2. P0.7 기술 결정 — 수용 범위 및 권위 있는 근거

| 설계 범위 | P0.7에서 정의한 내용 | 근거 |
|---|---|---|
| 기능 추적 | F01~F12 및 후보 24개, P1의 F01/F03/F07, 후속 Phase 재검토 배치 | [기능 추적표](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), P0.7-1 |
| 기존 구현 경계 | SA-03/07/11 기존 관측·계약 차이, side effect 분리, strict schema/immutable identity, legacy 의미 | [소스 분석 인덱스](../../audits/source-analysis/README.md), P0.7-2 |
| 위험/권리 | 직접 위험 4/88, 직접 후보 9/24, 간접 공통 경계; G1~G8, P0.8 통합 전 P1 착수 금지 | [게이트·위험](P1-GATES-AND-RISKS.md), P0.7-3 |
| 최소 엔진 fixture | vLLM CA02/llama.cpp CA03, FX-VLLM-01/FX-LLAMACPP-01 독립 합성 fixture; 실제 엔진/모델 미검증 | [Fixture 명세](P1-FIXTURE-ACCEPTANCE.md), P0.7-4 |
| 수용시험 | RC 11/EA 12/LG 6 = 29개 그룹, ENGINE 10개 연산, 정상/부정/회귀 기대 결과. 모두 NOT_RUN | 같은 명세, P0.7-4 |
| 기술 책임/입출력 | P1.1~P1.4 순차 의존, 논리 모듈 9개, 10개 연산, 7개 후속 Phase의 소비/책임, 신규 operational path 비활성 | [모듈 경계](P1-MODULE-BOUNDARIES.md), P0.7-5 |

실제 fixture 파일 및 소스 구현은 P1 책임이다. 이 표의 "정의"는 기술 명세 산출물의 존재를 뜻하며 세부 API/파일/실행 계획이나 제품 수용 완료가 아니다.

## 3. 미확정 실행 상세의 이관

아래 행은 이미 정의된 계획/미결정의 인계 체크포인트이며 새로운 Task/위험/시험 ID가 아니다. P0.8의 기존 15단계 및 P1 예약 child를 그대로 사용한다. 전역 차단 분류는 P0.8-3, 공통 계약은 -4, P1 child 상세는 -5.1, 후속 요구의 피드백은 -5.2~5.8 및 -6/7/8이 담당한다.

| 미확정/검토 항목 | 인계 위치와 책임 | 완료를 판단할 산출물/조건 |
|---|---|---|
| Phase 0 공통 게이트·미해결 차단 | P0.8-1~3 | 이전 수용/제한/FAIL/NOT_RUN 및 원래 위험 88개, 권리 후보 24개 등 기존 등록부 재사용. 실제 차단 여부/책임/해소 기준을 분류. Phase 0 종료 차단과 후속 채택/시험 차단을 구분 |
| 공통 자료/권한 계약 | P0.8-4 | 6개 계약 및 4 ADR, MG/RC 경계와 모듈간 I/O·버전/호환·권한/실패 의미 정합성. P1 기술 계약의 누락만 보완 |
| Recipe schema 및 identity의 정확한 필드·타입·단위·범위·버전 규칙 | P0.8-5.1 / P1.1 계획 | strict envelope, extension point, error semantics, absent/default·native의 표현, provenance/trust/manifest/evidence 관계, 실제 구현 파일과 책임. P1.2 역방향 의존 금지 |
| 정확한 canonicalization algorithm 및 golden vectors | P0.8-5.1 / P1.1 계획 | UTF-8 canonical bytes, key/array order, numeric/Unicode/default/duplicate key 정책, SHA-256 digest input/excluded self-reference/receipt, 독립 기대값 및 실패 사례. P1.1 구현에서 실제 시험 |
| Adapter API signature/자료형 및 extension 상세 | P0.8-5.1 / P1.2 계획 | 10개 연산의 명시 I/O, capability/estimate/observation/plan/health/generation/metrics/error, immutable snapshot과 scope, 두 family별 허용·미지원 차이, injected transport/executor/clock |
| 두 독립 합성 fixture의 구성과 시험 실행 계획 | P0.8-5.1 / P1.2 및 P1.4 계획 | 자체 생성 데이터/manifest/가짜 identity, 정상·부정 variant, fail-on-call side-effect spies, 실제 경로·명령·기대 결과 및 증거 기록. 신규 실제 fixture 생성/시험은 P1 |
| Legacy 호환의 실제 소스·모듈·자료형 | P0.8-5.1 / P1.3 계획 | 22 Lane/29 target/CA01~08 원본 기준, stable IDs/alias/port/kind/native/default/pin/boot/pending 의미, 2개 참조 engine 및 명시적 미지원, 기존 파일/신규 파일 구분. 실제 운영 설정 및 authority 변화 금지 |
| Core 수용 및 실패/복귀·증거 처리 | P0.8-5.1 / P1.4 계획 | 29개 기존 시험 그룹의 variant/실행 명령·환경/expected result/exit code/관련 시험 및 Phase 수용, 이전 FAIL/NOT_RUN 보존, child별 소유 변경 revert 범위. 실제 시험은 P1 |
| P1 child 실행 파일/경로·브랜치/PR·순서 | P0.8-5.1 | P1.1~1.4 각 독립 implement_plan.md, 기존/신규 파일 및 module 구분, 입출력·비목표·검증·rollback·추적, master/index/routing 동기화. 예약 ID/순서 유지; actual branch activation은 P0.8 통합 후 |
| 후속 Phase 요구에 따른 P1 보강 | P0.8-5.2~5.8, -6/-7 | P2 resource, P3 runtime/orchestration, P4 protocol, P5 registry, P6 evidence, P7 control/UI, P8 installation/recovery의 P1 계약 의존을 대조. 실제 누락/충돌은 영향받는 P1 child 계획·계약·시험에 반영하고 기록. P0.7 근거/수용 조건 보존 |
| 최종 구현 착수 | P0.8-8 | 모든 Phase 계획과 dependency/trace의 수용, 미해결 종료 차단 없음, 정확 head CI/검토 후 P0.8 통합 및 원격 검증. 아직 미충족 |

정확한 패키지 경로, API 서명, 기술 알고리즘, 파일별 테스트 명령은 이 인계에서 임의로 확정하지 않는다. 이는 계획 단계에서 의도적으로 분리한 상세 설계 책임이며 P0.7 완료를 위해 P0.8을 선행 실행하지 않는다. [P1 모듈 경계](P1-MODULE-BOUNDARIES.md)의 교차 Phase 피드백 원칙을 적용한다.

## 4. 승인/증거가 필요한 사항 — 미해결 상태 유지

| 항목 | 현재 판단 | 후속 책임 및 허용 조건 |
|---|---|---|
| 실제 외부 코드/의존성/이미지·모델·데이터·자산 채택 | NOT_RUN 또는 기존 UNKNOWN/BLOCKED. P0.5-4 DONE_WITH_LIMITATIONS 유지 | 해당 구현 Task가 [G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)의 적용 조건, immutable provenance/권리/고지/실제 artifact 및 기술 검증을 충족해야 채택 가능 |
| Orchestration Stack MIT 개별 허가 | 사용자 보고는 유지, 허가 원문·권리자·제3자 범위 미확인; R09 조건부 및 B02 차단 유지 | G7/G1/G6/G8 해당 조건; 권리 불명 상태에서 복사·배포 금지. P1 독립 합성 fixture는 별도이며 허가 승격 아님 |
| 실제 장비/모델·엔진·이미지 다운로드, 시스템·서비스·권한 변경 | 미승인 / 이번 NOT_RUN | 해당 후속 Task와 별도 명시 승인. 실제 설치/운영 전환은 기존 P8/RC 절차 및 검증 책임 |
| 실제 GB10, 운영/Release | NOT_CERTIFIED, 실기 NOT_RUN | 지정 검증 Task, 환경·복구·승인 및 실제 시험 증거. main release/tag/deploy는 별도 승인 |
| 기존 위험과 검증 | 87 REVIEW/NOT_RUN, SA08-F05 기존 CLOSED/PASS_SOURCE_ONLY 범위 유지. 직접 위험 4개도 REVIEW/NOT_RUN | 실제 책임 Task 검증 전 변경 금지. 기존 실패 및 제한, V0~V8 정의, 전체 CPU SKIPPED_BY_POLICY(이번 문서 범위) 유지 |
| P1 착수·브랜치/PR 생성 | 계획 TODO, 착수 조건 미충족 | P0.7 통합 이후 P0.8 15개 체크포인트 수용·통합 검증. G1~G8 및 실제 운영 게이트는 각 실행 시점 별도 |

위 표는 운영자 검토 필요 항목의 기록이며 승인 요청을 새로 발송하거나 권한을 추정한 것이 아니다. 일반 문서 PR merge의 mandatory platform-ci/문서 검토 조건은 [검증 게이트](../../workflow/VERIFICATION-GATES.md) 그대로다.

## 5. P0.8 입력 및 재개 규칙

P0.8의 입력은 [P0.7 계획](implement_plan.md)의 단계별 근거, [단계 7 최종 수용 보고서](../../audits/P0.7-CLOSURE.md), [P1 계획](../P1-core/implement_plan.md) 및 위 링크를 기준으로 한다. 기존 연구 복원 P0.4-8은 수행 이력/ID를 유지하되 [research 인덱스](../../research/README.md)의 Phase 0 공통 기초 연구로 재사용한다. P0.8-2에서 역할·참조 정합성을 확인하고 별도 전수 재감사나 Task 이동을 하지 않는다. 새 발견사항은 실제 근거와 영향에 따라 기존 ID에 연결하거나 필요한 경우 기존 정책에 따라 추적한다.

추가 사용자 요청(2026-12-15): [원본 갱신 절차](../../UPSTREAM-POLICY.md)의 원본 SHA별 선별 검토/포팅 및 추적, 활성 Task 보호, 검증·rollback을 P0.8 기존 단계의 공통 계획으로 연결한다. 원본 기준선 및 과거 판정 유지. 실제 원본 포팅과 자동화/운영은 미실행.

사용자 범위 확대: [UPSTREAM-POLICY](../../UPSTREAM-POLICY.md)의 R-01~03 원본·참고 저장소 지속 검토/권리/선별 반영 정책도 P0.8 공통 입력. 실제 외부 갱신 검토·포팅 미실행.

정적 검토 환경: GitHub connector, 입력 SHA의 4 ADR/검증 게이트/현 계획 및 P0.7-3/4/5 근거 대조. 본 문서의 기존 설계/정의/미결정/승인 경계는 서로 다른 범위다. 제품 코드/fixture/실제 시험/새 ADR/권리 변경 없음. 로컬 shell/exit code 해당 없음. 단계 6의 수용은 인계 기록의 작성에 한정한다. P0.7-7에서 실제 문서·분석/추적 인덱스 및 변경 영향·기존 조건 보존을 검토하고 P0.7 종료 수용을 판정한다. P0.8 0/15, P1 TODO.
