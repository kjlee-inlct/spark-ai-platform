# ADR-0004 — Native Gateway 및 프로토콜 Adapter

상태: ACCEPTED_DESIGN / P0.6-5 (목표 설계 결정, 실제 구현·권리·운영 미승인). 결정 입력: 79dc365b641989690529f921fbfa1d48bf37af33, platform-ci 49235531259 SUCCESS. 이전 P0.6-1 입력 초안은 아래 이력으로 보존.
입력: cf8ab420f515d6fdd97f05a75ffa29dffa1731f5; 비교 C-02/C-06/C-08/C-10, D-02/D-04; 기능 F05/F06/F10.

## P0.6-1 비교 및 결정 입력 (이력)
Native Gateway 기본, OpenAI/Anthropic/Ollama 별도 계약, LiteLLM 선택적 outer gateway. Enterprise 및 별도 GPU 제어권 제외.

## 연결 근거
[통합 매트릭스](../INTEGRATION-MATRIX.md), [비교 인덱스](../research/README.md), [기능 추적표](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [P0.5 권리 게이트](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [GATEWAY 계약](../contracts/GATEWAY.md), [P0.6 계획](../plans/P0.6-lane-mapping/implement_plan.md).

## P0.6-1 후속 검토 (이력)
SA-03/07/11 및 Lane·제어 경로 매핑 결과를 대조한 후 대안, 결정 이유, 결과, 호환/검증 조건을 구체화한다. Migration 및 rollback 순서는 P0.6-6에서 확정한다. 권리 G1~G8 및 기존 위험/실패 상태 유지. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.


## 결정 (2026-12-14, P0.6-5)
Alzeo keepalive 동작을 호환 기반으로 하는 Native Gateway를 기본으로 한다. client-facing 안정 endpoint 및 alias를 backend port와 분리하고 OpenAI/Anthropic/Ollama의 endpoint/field/error/streaming 계약을 별도 Adapter로 정의한다. 현재 Lane·프로토콜에 없는 기능은 unsupported/UNKNOWN으로 명시한다. Ollama API 호환과 Ollama engine 지원은 별개다. LiteLLM은 공개 허용 범위·실제 권리/호환 검증 후 선택적으로 Native Gateway 앞단에 배치할 후보이며 직접 engine dispatch 또는 별도 GPU lifecycle 권한을 소유하지 않는다. llama-swap은 통제된 adapter 후보일 뿐 독립 manager가 아니다. 기본 native 경로는 optional 외부 dependency 부재에도 유지한다.

### 대안과 선택 이유
| 대안 | 판정 및 근거 |
|---|---|
| Native Gateway + 별도 protocol Adapter | 채택. 기존 keepalive/auth/client 호환 및 단일 execution authority와 일관된 request lease |
| LiteLLM 필수 단일 진입점으로 전면 교체 | 미채택. 기존 client 의미·streaming/guard 및 외부 의존성 위험, Enterprise 제외 |
| 프로토콜별 backend 직접 노출/별도 실행 manager | 미채택. 인증·lease·resource 및 취소 우회 위험 |
| OpenAI/Anthropic/Ollama를 같은 payload로 무조건 변환 | 미채택. SSE/NDJSON·tool/오류/field 의미가 다르며 미지원 동작을 감춤 |

### 요청 및 권한 경계
- 인증과 제한 검사(비용 큰 body 처리 전 가능한 범위), alias→immutable recipe 및 capability/limit 확인, Orchestrator admission/request lease, 승인된 ready generation으로 dispatch한다. backend direct bypass를 관리 모드에서 금지하고 loopback 기본. UI 관리 권한·CSRF 및 외부 데이터 접근은 별도.
- health/readiness/metrics 노출은 구분. /v1/models 또는 단순 TCP/HTTP health만으로 generation readiness를 승격하지 않는다. 엔진 교체/drain/recovery는 Runtime Manager 요청으로만 처리한다.
- 프로토콜별 framing/event ordering/error/finish/usage/tool semantics를 보존한다. OpenAI/Anthropic SSE와 Ollama NDJSON를 동일 keepalive 표현으로 가정하지 않는다. 긴 prefill keepalive는 해당 프로토콜에서 허용되는 형태만. backpressure/deadline/disconnect/cancel을 전파하고 lease는 정확히 한 번 회수하도록 idempotent completion을 설계한다. cancel/abort는 해당 요청 범위만, 전체 엔진 stop/flush 우회 금지.
- 미지원 field/capability는 명시 오류, token/logprob 의미를 묵시 변경하지 않는다. 비텍스트 image/video/audio/embedding/OCR은 실제 지원 계약·route 검증 후 노출하고 text 공통 경로로 강제하지 않는다.
- API keys/secret/prompt 등 민감 로그 redaction, 역할별 관리 API, backend bypass 방지 및 요청 본문/시간 제한. LiteLLM Enterprise 및 별도 계약 미확인 B01, 미확인 artifact B08은 차단; D01 실제 설치는 G2/G6 등 해당 게이트 이후.

### 영향 및 검증 계획
| 책임 | 수용 입력 (NOT_RUN) |
|---|---|
| P3 | ready generation binding, request lease, drain/cancel 및 경합 |
| P4 | protocol별 endpoint/field/error/stream contract, auth/limits, disconnect/backpressure, scoped cancel/중복 종료, long prefill, backend bypass |
| P4/P7 | 기존 client endpoint 및 API key/alias 설정 호환; OpenAI/Anthropic/Ollama 지원 표와 unsupported 명시 |
| P6/P8 | 측정·로그 민감정보 보호, 선택적 outer gateway 제거/복귀 및 권한 유지 |

실제 모든 protocol 호환 또는 엔진 기능 지원은 아직 검증하지 않았다. migration의 endpoint 전환/복귀 순서는 P0.6-6에서 작성한다.

## 결정 근거 및 제한
[Lane 실행·자원 지도](../audits/LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md), [호환 Adapter/제어권 지도](../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [SA-11](../audits/source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md), [위험 등록부](../audits/RISK-REGISTER.md). 기존 C/D 비교 원문, P0.5 후보/게이트 및 실패 상태 보존. 실제 코드·fixture·DGX 실행 없음. P0.6-5 설계 산출물 수용, 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## P0.6-6 migration 연결
[Migration/rollback 설계](../plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md): MG00~08 개발·검증 순서, RC00~06 운영 전환 후보 게이트 및 복귀 조건. 이 ADR의 ACCEPTED_DESIGN 및 기존 승인/제약을 변경하지 않는다. 실제 전환 NOT_RUN.
