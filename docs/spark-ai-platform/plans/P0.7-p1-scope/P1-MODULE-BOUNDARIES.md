# P0.7-5 — P1 기술 구현 단위 및 모듈 경계

상태: DESIGN_SPECIFIED / SOURCE_ONLY. 입력 `8c4d97cb1c977642ef9603ee3c8fce37fe859763`, platform-ci 49370342813 SUCCESS, PR #8 OPEN Draft. 실제 구현·시험·브랜치 활성화 아님. [P0.7 계획](implement_plan.md), [P1 상위 계획](../P1-core/implement_plan.md), [P1 위험 및 게이트](P1-GATES-AND-RISKS.md), [Fixture·기술 수용시험](P1-FIXTURE-ACCEPTANCE.md).

## 1. 목표 및 기존 계약

P1은 공통 Recipe/identity, typed Engine Adapter, 읽기 전용 계승 Lane 호환 및 격리 수용시험을 제공한다. [RECIPE](../../contracts/RECIPE.md), [ENGINE](../../contracts/ENGINE.md), [RESOURCE](../../contracts/RESOURCE.md), [RUNTIME](../../contracts/RUNTIME.md), [GATEWAY](../../contracts/GATEWAY.md), [ORCHESTRATION](../../contracts/ORCHESTRATION.md) v0 및 [ADR-0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md)의 기존 책임을 상속한다. 아래 명칭은 논리적 모듈/자료형을 설명하는 설계 표기이며 실제 파일명, package layout, API signature 확정 또는 기존 계약 변경이 아니다. 상세 구현 파일·자료형 필드·정확 canonicalization·명령·실패/rollback 절차는 P0.8-5.1의 child별 실행 계획에서 정한다.

## 2. 기존 예약 child 및 기술 의존성

[라우팅 원본](../../workflow/TASK-BRANCH-PR-MAP.md)의 ID, 순서, 예약 경로를 그대로 유지한다. 신규 child나 PR을 이 단계에서 생성하지 않는다.

| Child | 선행 | 기술 책임 | 입력 | 출력/산출물 | 제외 범위 |
|---|---|---|---|---|---|
| P1.1 Recipe schema/digest | P0.8 수용·통합 | strict envelope, immutable identity, engine extension 검증 경계, canonicalization, trust/provenance, artifact manifest, evidence binding | untrusted document/bytes, schema/version, 승인된 검증 정책 및 합성 artifact 확인 결과 | ValidatedRecipe 또는 typed validation errors; canonical bytes/digest; immutable descriptor 및 evidence identity | import fetch, registry persistence/activation, 실제 권리 승인, host mutation |
| P1.2 Engine contract/fixtures | P1.1 | ENGINE 10개 연산, CA02/CA03 서로 다른 typed extension/argv, injected observation/transport, pure plans, capability 및 estimate | ValidatedRecipe, engine descriptor, scoped validation context, fake observations/transport/clock | capability matrix, validation/estimate, launch/stop plan 또는 blocked/error, health/generation/metrics 독립 결과, FX-VLLM-01/FX-LLAMACPP-01 | 실제 launch/stop/prove/restore, admission/lease, 이미지·모델 다운로드, live probe |
| P1.3 Lane compatibility | P1.2 | 22 Lane/29 target/CA01~08 선언 및 공개 ID/alias/port/kind/profile/pin 보존, native/default/1m/64, boot/installed/pending/serving 구분; 읽기 전용 compatibility facade | frozen registry/installer/unit/target mapping, P1.1 identity/P1.2 interfaces, injected legacy observation | typed LegacyLaneDescriptor, explicit resolution/unsupported/unknown, 호환 선언 및 regression | 기존 CLI/installer/daemon/boot/client 설정 변경, 전체 8군 실행 구현, registry write, 두 번째 controller |
| P1.4 Core acceptance | P1.3 | RC/EA/LG 전체 관련 통합·부정·회귀, identity/evidence 검증, 실패·미실행 보존 및 Phase 수용 | P1.1~1.3 산출물, 두 synthetic fixtures, frozen legacy evidence, test environment/version | isolated test records 및 범위별 acceptance report; BLOCKED/FAIL/NOT_RUN 등 실제 상태 | 운영/실기 인증, 실제 artifact·권리 해제, 제품 배포, 전체 CPU 실행의 일반 PR 필수화 |

기술 의존성 P0.8 → P1.1 → P1.2 → P1.3 → P1.4; 역방향 의존성은 만들지 않는다. P1.1은 engine-specific extension 검증의 명시적 확장 포인트 및 strict 기본 거부를 제공하되 P1.2 concrete adapter를 import하지 않는다. P1.2가 지원 family의 validator를 연결한다. P1.3 legacy translation은 P1.1/P1.2 계약만 사용하고 기존 shell 실행을 validator/plan으로 감싸지 않는다. P1.4는 검증 소비자이며 production contract가 test fixture에 의존하지 않는다. 각 선행 child가 해당 단계의 수용·통합을 마쳐야 후속 child 착수 가능. P1 umbrella PR을 별도로 만들지 않는다.

## 3. 논리 모듈, 경계 및 자료 흐름

| 모듈 (논리명) | 책임 Child | 입력 → 출력 | 불변조건/실패 경계 |
|---|---|---|---|
| Recipe parser/validator | P1.1 | untrusted bytes + versioned policy → typed candidate/errors | duplicate/unknown key, coercion, 비유한 수, invalid path/secret/hook 등 거부. 검증 중 실행·fetch 없음 |
| Identity/canonicalization | P1.1 | validated identity body → versioned canonical bytes + digest | 동일 body 동일 digest; alias/관측/receipt 별도, 변경은 새 revision; algorithm/golden bytes는 상세 계획 |
| Artifact/trust boundary | P1.1 | manifest/immutable descriptor + injected validation evidence → verified-for-scope/invalid/unknown/blocked | declared ≠ resolved ≠ verified; wrong hash/revision, missing/partial/unknown 및 권리 미확인으로 실제 채택 금지 |
| Evidence binding | P1.1, P1.4 | recipe/engine/model/environment/test identity + receipt → matched/stale/invalid/unknown | V0~V8 의미 유지. evidence 변경만으로 recipe digest 변경 금지; upstream-reported ≠ locally verified |
| Adapter interface/dispatch | P1.2 | validated recipe + engine/kind descriptor + capability policy → family-specific validation/typed plan/result | explicit unsupported/unknown. family 문자열만 바꾼 generic fake 금지. untrusted raw command 통과 금지 |
| Engine-specific typed plans | P1.2 | recipe + resolved identity + scoped inputs → immutable launch/stop plan 또는 blocked/error | argv token 배열, allowlisted extension, secret ref, approved mount/port scope. 이름/포트만으로 stop 승인 금지; 실행자 없음 |
| Observation/probe/estimate boundary | P1.2 | injected clock, transport, observations, expected identity → typed estimate/health/generation/metrics | estimated/measured/unavailable, PRESENT/ABSENT/UNKNOWN, stale 및 error 구분. health ≠ generation ≠ Runtime READY. 실제 ownership/admission 결정 없음 |
| Legacy mapping/facade | P1.3 | frozen source-derived Lane/target descriptors + legacy declaration/read-only observation → explicit mapped/ambiguous/unsupported/unknown | 공개 ID/variant/default/port/kind/authority 보존, root 9 target ≠ 전체 29. 실제 render/prepare/fetch/proof/boot 변경 없음 |
| Acceptance harness | P1.4 | isolated fixtures + contract/test IDs + results → evidence report | fail-on-call spies, exact scope/result/exit code. 단위 성공을 전체 engine/GB10/V3~V8/운영으로 승격 금지 |

자료 흐름(논리):

    untrusted document + policy
            |
      parse / strict validation -- invalid --> typed errors
            |
      canonical identity + manifest/trust descriptor
            |
            +-- legacy alias/target resolution (immutable target 후보, 승인 아님)
            |
      family-specific validation / capability
            |
      pure plan / estimate ---------> P2 resource/accounting (후속)
            |
      scoped expected identity ----> P3 Runtime authority (후속)
            |
      injected observation / health / generation / metrics
            |
      identity-bound test evidence -> P1.4 / P5 / P6 (후속)

이 흐름은 실행 호출 순서나 state machine이 아니다. Legacy alias 해석은 Recipe 후보를 제공할 수 있으며 strict validation/identity 확인 이전에는 실행 가능한 plan을 만들지 않는다. 관측의 mutable 값은 별도 데이터로 관리하며 recipe identity로 재해석하지 않는다. P1에서 plan 생성은 승인 token/lease 발급과 다르다. 실제 Runtime은 P3에서 최신 소유권·자원·generation·권리·승인 및 plan identity를 재검증한 후만 실행한다.

## 4. 입력/출력 계약의 최소 의미

[ENGINE](../../contracts/ENGINE.md) 및 [수용시험 명세](P1-FIXTURE-ACCEPTANCE.md)의 10개 연산을 보존한다.

| 연산 | 입력 의미 | 출력 의미 | P1 경계 |
|---|---|---|---|
| discover | family/platform 선언 + fake inventory | declared descriptor + presence/error | 실제 package scan/fetch 없음 |
| capabilities | engine/kind/version/extension descriptor | typed capability SUPPORTED/UNSUPPORTED/UNKNOWN | 실제 vendor feature 인증 아님 |
| validate_recipe | validated envelope + engine extension/policy | engine-valid candidate/errors | strict extension, unknown/blocked 거부 |
| estimate_resources | typed settings + synthetic profile/observations | estimate with units/source/age/unknown | P2 예약·admission 아님 |
| build_launch_plan | validated recipe, exact artifact/engine identity, scoped mount/port inputs | structured immutable plan 또는 blocked/error | 실행 금지, 실제 artifact 미검증을 ready로 취급하지 않음 |
| observe | expected identity + injected inventory/time | observation with identity/age/presence/errors | 이름/mtime/active만으로 ownership 입증 금지 |
| health | expected generation identity + fake transport/deadline | health evidence 또는 error/unknown | ready 판정 아님 |
| generation_probe | expected identity, bounded synthetic request + fake transport | generation evidence/timeout/cancel/error | launch/restart/restore 없음 |
| stop_plan | expected workload identity + scoped observation | structured stop request candidate 또는 blocked | stop/kill 실행 없음; P3 authority 필요 |
| collect_metrics | expected identity + injected metrics/time | typed values/unit/age/unknown/error | 실제 benchmark/운영 수용 아님 |

공통 오류는 최소 invalid, unsupported, unknown/unavailable, stale/mismatch, blocked, execution/probe error의 의미를 구분한다. 구체 enum 및 serialization은 후속 상세 계획에서 확정한다. 예외를 성공/빈 값/zero로 변환하지 않는다. Plan은 mutable input을 참조하여 사후 변경되지 않도록 snapshot/immutable data로 구성하고 receipt에는 plan/recipe/engine/model identity와 test context를 연결한다. secret 원문은 입력 envelope/plan/evidence/log에 포함하지 않는다.

## 5. 후속 Phase가 소비할 P1 결과 및 실제 책임

| Phase | P1에서 제공하는 기술 경계 | 해당 Phase에서 구현·검증할 책임 (P0.8 상세 계획) |
|---|---|---|
| P2 | typed resource estimate/profile, observation freshness, artifact/engine identity | GB10 actual/Fake observation, unified memory·ATS/PLE, storage reservation/admission/release, external protection |
| P3 | immutable launch/stop plan, expected identity, capability/health/generation/error, legacy control-path descriptor | single Runtime authority, journal/lease, orchestrator alias resolve/policy/queue/pin/TTL, reconcile/crash/rollback; 승인된 실행 |
| P4 | capability, kind/model/alias 및 health/generation evidence | endpoint/protocol/auth/SSE/cancel/request lease/route enforcement. 실제 ready generation은 P3가 승인 |
| P5 | immutable Recipe/digest, provenance/trust/manifest, strict validation/evidence binding | durable revision registry, import/Forge, actual artifact resolution/rights, staging/atomic activation/rollback |
| P6 | identity-linked metrics/receipt, capability/validation/verification plan | benchmark/tool/agent evaluation, workload 비교, proposal-only optimizer, 실제 evidence level 판정 |
| P7 | typed Recipe/descriptor/observation/error, stable legacy public IDs | management API/role/CSRF, UI/CLI/profile, 상태/로그·권한 일관성; 직접 실행 없음 |
| P8 | engine/native runtime identity, manifest, legacy compatibility, immutable plan/revision | 설치/업데이트/backup/restore/cleanup/release, 별도 승인 및 실제 GB10 검증 |

이 표는 후속 Phase 설계를 선완료하거나 모든 인터페이스를 불변으로 고정하는 것이 아니다. P0.8-4에서 공통 경계를 재확인하고 P0.8-5.1의 P1 child 계획을 구체화한 후 P2~P8 상세 계획에서 발견한 P1 입력·계약 누락/충돌을 추적하여 필요 시 P1 계획에 되돌려 반영한다. P0.8-6/7의 전체 추적/의존성 검토와 P0.8-8 수용 전에 관련 P1~P8 계획을 함께 재대조한다. 기존 P0.7 수용 조건을 약화하거나 중복 감사하지 않고 실제 변경/누락만 근거와 함께 정정한다. P1 착수 전까지 계획 단계이며 실제 P1 구현 시 영향받은 계약 변경은 Git/ADR 정책에 따라 검토한다.

## 6. 기술 수용 연결 및 불변조건

| Child | 기본 시험 그룹 | 주요 관련 시험/근거 |
|---|---|---|
| P1.1 | RC-01~11 (11) | strict schema, digest, identity, manifest, trust, evidence; SA01-F16/F25, SA04-F10/F14 |
| P1.2 | EA-01~12 (12) | 두 독립 합성 fixture, ENGINE 10개 연산; 관련 RC engine validation, failure/side-effect spies |
| P1.3 | LG-01~05 (5) | 22 Lane/29 target/CA01~08, RC-07/10 및 EA-05/12, legacy identity/authority |
| P1.4 | RC/EA/LG 전체 관련 범위 및 LG-06 (6 LG 전체 포함) | 29개 고유 시험 그룹, negative/regression, evidence mismatch, FAIL/NOT_RUN/SKIP 보존 |

총 29개 고유 그룹은 기존 명세 그대로이며 중복 참조는 새로운 시험 ID가 아니다. 실제 case variant/명령/파일/실행 환경은 P0.8-5.1의 child 계획에 구체화한다. 원래 위험 및 권리 게이트, 변경 관련 단위/통합 시험·platform-ci, 별도 전체 CPU/GB10/운영 수용을 유지한다. 실제 engine/fixture 제작 및 시험 NOT_RUN. P1 기술 slice에서 신규 operational control path, 실제 artifact download, installer/boot/client/config 변경, service transition, 외부 의존성 신규 채택 없음. legacy 기본 동작 유지, 신규 managed path disabled default.

## 7. 수용 및 P0.8 강화 범위

정적 검토: 고정 SHA의 P1/P0.8 계획, 예약 child 4개, 6개 계약 및 ADR-0002/0003, CA/CD 지도, P0.7-3/4 근거 조회. 기존 예약 child의 의존 순서와 29개 시험 그룹, 10개 Engine 연산, P2~P8 책임을 연결했다. 로컬 shell/exit code 및 실제 시험 없음. P0.7-5 산출물 수용은 기술 단위/모듈 경계/입출력/의존성/제외 범위에 한정한다. 상세 package/file 구성, 실제 API signature/자료형, canonical algorithm/golden vectors, 정확 test commands 및 실행 순서, child별 rollback/acceptance, cross-phase contract feedback은 P0.8-5.1 및 -4/-6/-7에서 강화한다. 다음 P0.7-6에서 승인된 결정 및 미결정/이관을 정리한다. P0.8 미착수 0/15, P1 착수 미충족.
