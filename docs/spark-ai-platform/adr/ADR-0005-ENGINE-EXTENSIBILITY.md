# ADR-0005 — 명시적 Engine 확장 및 지원 수명주기

상태: ACCEPTED_DESIGN (2026-12-18 사용자 승인), 실제 구현 검증 진행 중. P1.2 입력 adc88b76710159f027b81375f4b932c0eb1e70aa. [ADR-0003](ADR-0003-UNIVERSAL-RECIPE.md), [ADR-0002](ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ENGINE](../contracts/ENGINE.md), [계획](../plans/P1-core/P1.2-engine-contract/ENGINE-EXTENSIBILITY.md). 기존 ADR을 대체하지 않는다.

## 배경 및 대안
Engine의 등장·지원 종료 빈도가 높다. family별 분기가 상위 Runtime/Gateway/Registry/CLI에 확산되면 다른 Engine까지 영향을 받는다. 현재 immutable contract와 독립 adapter는 유지하되 등록/검증/형식 경계를 보강한다. 중앙 if/elif 확장 및 임의 plugin 자동 import/install은 미채택(변경 확산 및 신뢰 경계 훼손). Python entry-point 탐색/hot reload/외부 SDK 자동 채택도 이번 범위 제외.

## 결정
- trusted composition root가 명시적으로 등록한 immutable EnginePlugin metadata: family, adapter_version, extension_schema_version, contract_version, state, concrete validator/factory. 정확 descriptor를 받아 factory 결과의 descriptor/10연산 확인; 새 선택에서 ABI/version/지원 상태 확인. 기존 low-level AdapterRegistry 및 API는 호환 유지하되 상위 신규 선택은 catalog를 사용한다. 등록은 실제 엔진·image·artifact 실행권한 아님.
- EXPERIMENTAL은 명시적 합성 허용 시만 선택, ACTIVE는 신규 합성 선택 가능, DEPRECATED/DISABLED/RETIRED는 신규 선택 차단. 이전 선택/plan/runtime은 자동 정지하지 않는다. 현재 Workload의 stop/drain/rollback은 단일 Runtime authority가 정확한 기존 identity/owner로 처리. RETIRED는 factory 제거 및 metadata 유지, retained validator가 있으면 역사적 read-only revalidation 가능, 없으면 재검증 UNSUPPORTED/거부; 원 Recipe/Plan/Receipt bytes 및 digest/history는 별도 저장 책임으로 보존. 이 catalog는 durable history 또는 동시 활성화 정책 구현이 아니다.
- 모델 형식은 engine과 독립적인 trusted validator registry로 보강. 공통 identity/hash/pin/경로/권리 검증은 우회 불가. 고정 공통 capability/resource 의미와 namespaced engine-specific 확장 구분, 공통 의미 변경은 버전/영향 검토. 실제 지원하지 않는 기능 UNKNOWN/UNSUPPORTED, silent fallback 금지.
- P1.2 5B/5C에서 제3 자체 합성 engine으로 추가/제거 및 새로운 format 시험, 5D 원 시험 및 확장성 이관. 실제 새 vendor 채택, 자동 설치, 실행, 권리 승인 없음. P2/P3/P4/P5/P7/P8은 catalog/contract 소비, 신규 family별 분기 확산 금지. 신규 계약으로 표현 불가한 기능은 명시적인 버전 관리/ADR 및 회귀 검증.

## 결과 및 제한
5B-1 구현은 명시 catalog/factory/validator 연결 및 lifecycle 차단 범위. 5B-2/3 및 5C 실제 검증까지 확장성 완료 아님. 모든 후속 변경은 기존 92 method 및 신규 최소 검사 exact CI, 원 EA/RC/P9 이관, 권리/안전 게이트를 유지한다. 운영 NOT_CERTIFIED.

## 2026-12-18 원본 계승 기반 재평가 (CHANGE_REQUIRED)
확장성 목표는 유지하되 [ADR-0001](ADR-0001-ALZEO-BASE.md) 및 [5R](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)에서 실제 CA01~08/기존 registry·launcher·artifact·서비스 책임과의 연결/중복을 먼저 검토한다. 5B-2/3·5C 구체 구현/선정은 판정 전 보류. SGLang은 유력한 원본 후보이지 단독 검토 또는 즉시 구현 확정 아님. 5B-1 실제 CI 실패/기존 EA와 확장 수용 조건 보존. 기존 권리/운영 승인 불변.

### 5R-2A 계획 보강 (2026-12-18)
[실제 계약 대조](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md)의 P1G-01~06. 기존 strict v1 identity/common guards 유지, format handler는 trusted 등록·모든 reparse/verify policy 동일, service kind와 family 및 실제 실행 권한 분리, 기존 helper/registry/authority 재사용 우선. CA01 SGLang 자체 합성 후보 및 별도 synthetic-only format을 원 5C 목표에 연결. non-text/복합 실제 실행 및 schema 수정은 기존 승인/버전·정정 절차. 5R-3 전 보류, 설계 변경 실제 수용 아님.

### 5B-2 구체 구현 결정
[실제 근거](../evidence/P1.2/2026-12-18-TRUSTED-FORMAT-HANDLERS.md). 기존 형식 분기 제거를 위해 immutable exact scope/format handler registry를 trusted ValidationPolicy의 trailing optional 필드로 주입. v1 built-ins 동일, 동일 이름 교체 차단, 미등록/metadata bound fail closed. 공통 identity/stream/hash/close 유지. 명시 registry snapshot은 manifest 및 ArtifactCheck에 transient 참조로 연결하고 재parse/verify/revision/plan 동일 정책 검증; digest/schema 불변. 신규 format의 실제 제3 engine 및 기존 engine 수정 없는 추가/폐기 검증은 5C. 실제 R-01/02/03 추가 채택과 composite schema 변경 없음.

### 5B-3 구체 구현 결정
[근거](../evidence/P1.2/2026-12-18-NAMESPACED-CAPABILITY-RESOURCE.md). 기존 core 9 capability/14 unit 및 10 operations/Recipe v1 유지. 선택적 schema는 CapabilityMatrix의 trailing immutable extensions, exact descriptor/kind/version과 bounded typed fields(공통 이름 충돌 금지). optional declaration profile 별도 타입 및 exact identity; 불명/미등록/누락 fail closed, 측정·운영 권한 아님. 실제 동일한 두 adapter profile 비교만 engines/base.py에 공유(독립 validator·기존 오류 code 유지). 실제 제3 adapter/format 통합 5C, 비텍스트/복합/새 공통 의미 및 운영 근거 후속 계약/검증.

### 5C 통합 예제
[구현 근거](../evidence/P1.2/2026-12-18-SGLANG-SYNTHETIC-EXTENSION.md). 원 P1G-05 선정 근거를 자체 합성 `sglang-synthetic` native text 및 독립 toy format에 한해 적용; 명시 catalog/format policy와 optional profile을 함께 사용. 기존 Core·두 Engine·Fixture 소스 수정 없이 신규 추가, 두 버전 선택/수명주기/identity 및 10연산 검증. 실제 CA01와 별도 이름, toy artifact/논리 token만 사용. 로컬 및 exact CI 50249128524 PASS, 5C DONE. 운영 또는 공급자 계약 수용 아님.
