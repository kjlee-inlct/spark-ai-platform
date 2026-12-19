# SA-11 - 기존 문서·설계·계약

상태: REVIEWED (P0.6-2 기존 제품 문서·6개 계약·4개 ADR 입력 정합성 범위) / SOURCE_ONLY. 관련 Task: P0.2, P0.6, P0.7.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: ea5c0000e2b7f6640a74b95af758815eae53faa1.
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 초기 조사 범위 및 미확인 기록 (이력)
docs/, root Markdown

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-14 P0.6-2 — 계승 문서와 신규 계약의 정합성

입력 `ea5c0000e2b7f6640a74b95af758815eae53faa1`, platform-ci 49215657226 SUCCESS. 기존 [SA-03](SA-03-ENGINE-ADAPTERS.md), [SA-07](SA-07-REGISTRY-RECIPES.md), P0.4 SA-01/02/04/05/06/09 및 P0.5 SA-10 범위의 근거를 재사용한다. 신규 6개 계약(v0 draft)과 4개 ADR(PROPOSED)을 직접 조회하고 기존 제품 문서 12개에서 설계 경계와 관련된 부분을 대조하였다. 아래 line/blob은 입력 SHA 기준. 기존 원문·측정 및 실패 이력을 유지하며 제품 문서의 과거 측정값을 신규 플랫폼의 검증으로 승격하지 않는다. 초기 미확인 문단은 이전 상태 이력으로 보존한다.

### 1. 제품 문서의 계승 요구 및 차이

| 기존 문서 / blob SHA | 관련 줄 | 계승해야 할 동작 / 신규 계약 차이 |
|---|---|---|
| [architecture.md](../../../architecture.md) / 2712c15b1689cd14c29933aca0043a4fe9cb987d | 6–83 | pinned images/checkpoints, on-demand Lane, 공통 client endpoint, proxy keepalive, cockpit·generation canary. 18개 교대 GPU Lane과 OCR 동시 운용, CPU 서비스. 21개 전체 Lane이라는 설명은 현재 registry 22개 선언과 불일치; 아래 GAP01. |
| [repo-map.md](../../../repo-map.md) / 9d9bded899f66237714edff78fe984fa2b303474 | 9–94 | proxy/engine/cockpit 분리, state files 및 systemd, exact argv sudo, recipe·registry·lifecycle 역할. vLLM/llama.cpp의 health/metrics가 generation과 다른 관측임을 명시. 신규 Engine contract의 실제 generation readiness로 확장. |
| [install.md](../../../install.md) / 34d51eed928cfa4a688d2dbfdbb490039865d54c | 63–72,121–145 | 기존 설치·업데이트 및 boot 의도 보존, 첫 Load 준비, 필요한 artifact가 없으면 pending unit, 중지된 boot Lane 또는 boot 없음 유지. Speech 별도 CPU 설치. 신규 Recipe/Runtime 활성화 및 migration에서도 이 의미를 회귀 조건으로 유지. |
| [operations.md](../../../operations.md) / 903974857ee5941edcf9bf1fb03ba96c93c7f223 | 5–82 | 기존 systemctl 직접 start/stop/restart, bench, inventory, 삭제/metrics 등의 운용 경로. 기존 CLI 명령을 삭제하지 않고 호환 단계에서 Runtime 요청 경로로 이관; 동일 GPU의 독립 실행 권한 유지 금지. |
| [gb10-memory.md](../../../gb10-memory.md) / 93362b28c9d3aad6091b0c7af4789a8e90b523ad | 5–65 | unified memory, host cgroup과 GPU allocation 구분, reference box의 native/1m/flash fraction 및 transient 관측, 단일/동시 요청 조건 차이. 설정값은 engine/model/image/context/workload 종속 reference evidence; fixed/adaptive/profiled 및 stale/unknown 정책으로 확장. |
| [engine-restarts.md](../../../engine-restarts.md) / 2b57fb9c35abb0acab27bf3e4178a046304c378d | 31–156 | preflight의 과거 잔여 GPU memory/driver guard, retry 및 ATS/file refusal. 다른 프로그램의 GPU 메모리만으로는 start 차단하지 않는 기존 정책. proxy bounded hold/keepalive/InvocationID cache invalidation, 제한된 zombie restart와 general autoheal off. 신규 ownership/admission/journal/retry/lease와 차이. |
| [cockpit.md](../../../cockpit.md) / 8a277675991ea4bf2a35247e67639fb3095b44ce | 5–19,88–110 | 기존 Load/Library/traffic/diagnostic/Agent/비텍스트 서비스 등의 UI 기능, local dashboard 및 engine action. 관리 UI 역할과 실제 실행 승인 분리, Recipe/registry 표시의 의미 유지. 전체 Lane 21개라는 문구는 registry 22개 기준과 구분. |
| [clients.md](../../../clients.md) / aee379d33e43d5da2df229f20c55d184d733ee6f | 11–104,255–322,382–443 | client 기본 proxy 30001(엔진 30000 loopback), OpenAI/Anthropic endpoint 차이, keepalive/limits, optional TLS/client identity. upstream에서 측정된 client와 구성만 제시한 client 구분. Ollama route는 engine-restarts 90–128의 NDJSON 경계로 추가 연결; Ollama 엔진 자체가 존재한다는 의미 아님. |
| [SECURITY.md](../../../../SECURITY.md) / b0d295b42be5f4ca40849cdf43da682b3f78aa90 | 5–45,55–174,254–266 | 단일 운영자 trust realm, exact argv sudo, session/HMAC/CSRF, body 전 auth 및 기본 loopback. image/video 무인증 HTTP 경계, 선택적 외부 client/provider. 신규 role/lease/auth-before-dispatch와 direct backend bypass 금지로 구체화; 현재 다중 tenant 보장 아님. |
| [tensorfold-lanes.md](../../../tensorfold-lanes.md) / 4ab50aff91b98a4eac75c597d4e6b70dbe808d47 | 1–19,35–85,102–135 | optional beta/비default, model/draft/tokenizer 개별 pin, read-only view와 native auth/alias, reference measurements. 원문 라이선스 설명은 P0.5 실제 권리/배포 artifact gate를 대체하지 않음. |
| [flash-local-lane.md](../../../flash-local-lane.md) / 2d1b52b305b78904766e06ac8fa22a68991b6430 | 26–88,100–106,146–211,225–263 | PLE table 위치/복사·hash, vLLM/B12X/NVFP4 MTP 및 메모리/컨텍스트 차이. 엔진별 resource profile·file provenance·recipe extension 입력, 성능/안전값을 다른 엔진에 전용하지 않음. |
| [TESTING.md](../../../TESTING.md) / 2702c9f3f6fc4b1112636c1027b5f74a5221f0f0 | 1–3,15–95,150–185,218–238,338–390,484–521 | static/CPU/fake/fixture/실측 및 mutation/coverage의 역할 분리. 상단 현재 CI 정책이 기존 자동 full-run 설명보다 우선. 일반 PR은 platform-ci, 관련 범위 정적/회귀 근거; 전체 CPU SKIPPED_BY_POLICY 및 운영 NOT_CERTIFIED 유지. |

### 2. 신규 계약 6종 및 ADR 4종 — 확인된 연결

| 계약 (v0 draft) / blob | 현재 요구 및 SA 근거 | 예정 ADR / 검증 책임 |
|---|---|---|
| [ENGINE](../../contracts/ENGINE.md) / 3b3730d7a2f769f0ff7e6131a43921cfdd606d4b | Adapter discover/capabilities/validate/estimate/plan/observe/health/generation/stop_plan/metrics. SA-03 기존 helper는 설치·실행 부작용 혼재; 계획·관측과 실행 분리. | ADR-0001/0003, P0.6-3/4/5, P1 |
| [RECIPE](../../contracts/RECIPE.md) / 2af5c5dc347e84b7877a006097eb44e5e5d3d1d5 | immutable schema/digest/model/engine/resource/trust, V0–V8. SA-07 2 Lane/1 engine/9 builtin 및 GAP01–05. | ADR-0003, P1/P5/P6 |
| [RUNTIME](../../contracts/RUNTIME.md) / 9ea25c46ade7af94607b918b54b4a4aa469a3193 | durable state/journal/owner identity, idempotency, bounded switch/recovery. SA-03 proof·systemd와 기존 SA-02/05, startup retry. | ADR-0002, P0.6-4/6, P3 |
| [RESOURCE](../../contracts/RESOURCE.md) / 86f43c54e25689238af52f85dd2d4efbedd0f014 | measured/estimated/unavailable, stale block, per-recipe release checks, owned/external resources, fixed/adaptive/profiled. 기존 SA-04 및 SA-03 PLE/preflight. | ADR-0002/0003, P2 |
| [GATEWAY](../../contracts/GATEWAY.md) / a988df1ceabe3b824ade8eda47f4e2afb05fa00c | stable endpoint/auth/protocol adapter/lease/stream cancel, no bypass. 기존 SA-06/09 proxy/UI와 clients/security/restarts. | ADR-0004/0002, P4 |
| [ORCHESTRATION](../../contracts/ORCHESTRATION.md) / cc2caec5b2645e3104eb097ee22c4c4d51734972 | manual/exclusive default, queue/fairness/pin/TTL/cancel/lease, single Runtime execution. 기존 Load/direct CLI/proof와 SA-02/03. | ADR-0002, P3 |

4개 ADR의 상태와 입력 본문 직접 대조: [0001](../../adr/ADR-0001-ALZEO-BASE.md) 997d935a8fe997a0c6ec901c3476e8e809fe3257, [0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) 356da4c6327bb5a4c6b1911b1971a8fe6b97b6b6, [0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md) 170ba7a2c68acd7b06fe4dcbe57ce7c8ad0cb915, [0004](../../adr/ADR-0004-NATIVE-GATEWAY.md) 30b0f4fa76321ce3b33acec36ec889a8faa99997. 단일 실행 권한/호환 계승/immutable Recipe/native Gateway 방향은 계약과 일치한다. 모든 ADR은 PROPOSED, 상세 대안·결과·수용은 단계 5. 문서·계약 사이 실제 동작 차이는 아래와 같이 후속 기존 단계에 연결한다.

### 3. 후속 설계에 전달할 차이 (신규 감사 단계 아님)

| ID | 관측 및 처리 | 책임 |
|---|---|---|
| SA11-GAP01 | 제품 architecture/cockpit 문구 21 Lane vs 실제 registry 22. 18개 교대 GPU, 별도 GPU OCR 1, CPU 3으로 정적 기준을 분리한다. 실제 map은 모든 22개와 target/port/resource를 확인한 P0.6-3에서 확정; 문서의 과거 수치나 신규 실행 인증으로 일반화하지 않음. | P0.6-3/7, P0.7 |
| SA11-GAP02 | 6개 계약의 exclusive GPU 기본과 기존 OCR 동시 사용/CPU side service 보존 요구. CPU와 GPU resource class 분리, OCR 동시 사용은 명시적 승인·measured compatibility가 필요한 예외 후보이며 기존 지원 이력은 보존; 승인 전 신규 managed mode 동시 실행 보장 금지. | P0.6-3/5/6, P2/P3 |
| SA11-GAP03 | 기존 직접 systemctl/install/proof/cockpit/autoheal/start guard의 여러 실행 경로 vs 단일 Runtime authority. 외부 GPU 관측과 소유권 검증, restart policy를 묶고 pending/boot/stop semantics 및 recovery를 보존하는 migration 필요. 기존 경로 실제 전환 없음. | P0.6-4/5/6, P1/P3/P8 |
| SA11-GAP04 | 기존 client-facing alias/ports/hold semantics 및 protocol 지원과 신규 gateway lease/role/auth. 실제 endpoint별 capability map 필요. Ollama API adapter와 Ollama engine은 별개; 이미지/video/OCR/audio/typed decisions 등의 기존 특수 route를 누락하지 않는다. | P0.6-3/5/6, P4/P7 |
| SA11-GAP05 | 원본 pin/benchmark/coverage/security 표현과 신규 V0–V8 및 G1–G8. exact source/artifact/recipe/환경·시험 묶음, 기존 PASS/FAIL/NOT_RUN 분리, 운영 인증 미부여. [CI 정책](../../workflow/CI-POLICY.md) 및 [검증 게이트](../../workflow/VERIFICATION-GATES.md) 우선. | P0.6-7, P0.7/P0.8, P1–P8 |

GAP ID는 설계 입력 식별이며 추가 Task나 승인 조건을 새로 만드는 것이 아니다. 실제 운영/제품 변경 및 시험 없이 문서의 역사적 주장과 현재 계약 요구를 구분하였다. 기존 [통합 매트릭스](../../INTEGRATION-MATRIX.md), [권리 게이트](../EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [위험 등록부](../RISK-REGISTER.md)의 조건을 보존한다.

### 4. P0.6-2 수용

SA-11 REVIEWED (필요 제품 문서 12개, 계약 6종, ADR 입력 4종의 선별 정합성 및 차이). SA-03/07/11 세 파트의 정의된 소스 체크포인트 완료: 각 상세 근거·blob·줄 범위·제약·후속 책임을 보존하고 인덱스와 계획을 동기화한다. P0.6-2 DONE (정적 분석 범위). 실제 Lane별 map, 중복 실행 경로, ADR 확정, migration 및 최종 소스 영향 마감은 각각 단계 3–7에서 수행한다. 모든 개별 upstream 문서·소스·운영 안전을 전수 검증한 것은 아니다. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED; 제품 변경 없음.

## 2026-12-14 P0.6-7 종료 연결
[종료 검토](../P0.6-CLOSURE.md): 입력 c71db21b924d9d06ac6ae50e4be882c9bc9a432c 기준 기존 명시 원본 blob 일치 및 정적 설계 영향 확인. 기존 초기 미확인 기록과 단계별 실제 검토 SHA를 보존한다. 현재 REVIEWED는 명시된 범위만이며 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [Lane 지도](../LANE-CONTRACT-MAP.md), [제어권 지도](../LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [Migration/rollback](../../plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md). 후속 Task에서 변경된 관련 부분만 재검토.

## 2026-12-15 P0.7-2 — P1 최소 범위 입력

입력 `718212908c458bf3d8971e772689093e31bb1423`, platform-ci 49357545106 SUCCESS. 기존 제품 문서 12/12 blob 일치(위 1절), 계약 6/6 blob 일치(위 2절). 기존 ADR 초안은 P0.6-5에서 ACCEPTED_DESIGN으로 변경된 최신 4개 원문을 재조회했다: 0001 6762e9d4144a9215740a8341da5b022ead6dfb2a, 0002 98a03f26c70289828513593984bd69c472a9f7b4, 0003 9b0230bcb4be1622dd5a2ef4fed70398b745f1c8, 0004 e001e6ff824eaa154043ec238a41fef66152bcb2. 초안 기록은 이력이며 최신 수용 상태가 우선한다.

| 기존 GAP | P1 반영 범위 / 이후 책임 |
|---|---|
| SA11-GAP01 | 22 Lane/29 target, CA01~08 기준으로 정적 호환성 시험 P1.3/P1.4. 기존 문서 21은 역사적 표현; 지원 인증 아님. |
| SA11-GAP02 | CPU/GPU side-service와 비텍스트 kind 구분을 선언/fixture에 유지; OCR 병행 및 unified memory 판단 P2/P3. |
| SA11-GAP03 | P1 plan/observe/probe와 execution 분리, 기존 설치·boot/pending 의미 보존. 실제 단일 Runtime 전환/rollback P3/P8. |
| SA11-GAP04 | alias/port/protocol capability 선언 보존; Ollama API와 engine 별개. protocol/lease/인증 구현 P4/P7. |
| SA11-GAP05 | V0~V8 증거와 G1~G8 권리, 실제 시험/설계 상태 분리. P1 관련 CPU fixture 및 기존 Lane 회귀 계획, P0.7-3 전체 P0 게이트 검토, P0.8 종합 수용. |

[로드맵](../../PROJECT-ROADMAP.md)의 두 distinct engine fixture/invalid recipe 거부/기존 Lane 회귀 조건 유지. [P1 계획](../../plans/P1-core/implement_plan.md)에 세 파트 결과를 반영한다. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. 기존 감사/실패/ADR 판단 변경 없음.

## P0.7-7 마감 (2026-12-15)
입력 019b07134e18ffa035f156e8230775a97fe9053d, CI 49380889890 SUCCESS. 이전 P0.7-2 원본 대조 및 기존 GAP을 유지한다. 후속 수용 명세 연결: 4 ADR ACCEPTED_DESIGN, P1.1~1.4 및 9개 논리 모듈/29개 시험 그룹, P2~P8 계약 소비와 P0.8 전체 정합성. 원본/참고 갱신 정책도 후속 변경 영향 검토의 입력. [종료 보고서](../P0.7-CLOSURE.md), [P1 기술 인계](../../plans/P0.7-p1-scope/P1-DESIGN-HANDOFF.md). 새 소스 결함/위험 해소/실행 검증을 주장하지 않는다. 실제 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 2026-12-18 P1.1 체크 5 — 구현 범위 검토

RECIPE/ENGINE/ADR-0003 고정 3/3 blob 일치. GAP05 evidence identity 및 provenance 분리와 GAP03 plan/effect 경계의 P1.1 입력 부분만 구현. 기존 Lane/target/API/비텍스트 범위는 미축소, 실제 호환성 및 운영은 후속 책임. 원 11 그룹/64 semantic variant TEST_DEFERRED, 48 method PASS는 해당 head의 좁은 증거만. 입력 8ea0fea6eb925451bcfa0beafa83a7d53384e795, CI 50089669007 SUCCESS / 48 tests OK. [소스 검토·원본·계약 근거](../../evidence/P1.1/2026-12-18-SOURCE-REVIEW.md), [P1.1 계획](../../plans/P1-core/P1.1-recipe-schema/implement_plan.md). 기존 정적 분석/권리/위험/실패 상태 유지, 운영 NOT_CERTIFIED. 상세 결과는 별도 근거에서 관리한다.

2026-12-19 P1.2 [최종 소스 검토](../../evidence/P1.2/2026-12-19-SOURCE-REVIEW.md): SOURCE_VERIFIED/TEST_DEFERRED, 기존 원본/위험·권리 유지.

2026-12-19 P1.3 [최종 소스 검토](../../evidence/P1.3/2026-12-19-SOURCE-REVIEW.md): strict Recipe/Engine/observation identity, display/declaration과 실제 endpoint 및 plan/authority 분리; LG 5/47 TEST_DEFERRED, LG-06/P1.4와 P9 실제 검증 책임 유지. SOURCE_VERIFIED + TEST_DEFERRED, CI 50451501706 SUCCESS(234 주요 methods). 원 위험/권리/FAIL 및 실제 운영 NOT_CERTIFIED 유지.

## 2026-12-19 P1.4 체크 5 — Phase 1 소스 종료 범위
고정 head `6a70f8fc60e196709b7c468fb45c1ca6e2b18c4a`, [CI 50474900028](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50474900028) SUCCESS, 체크 1 source 19/19 pin exact. GAP01 정적 22/29/8/9 및 18+1+3, GAP02 resource/side-service 선언 분리(P2/P3 actual), GAP03 plan/read-only observe≠execution authority(P3/P8), GAP04 alias/port/kind 보존(P4/P7), GAP05 evidence identity L104/L186(d026de4c9efb85220bded97f4582d20aed1736aa) 및 prior FAIL/NOT_RUN/SKIP 불변. 9 모듈/29그룹/242 의미 Variant 정적 대조, 별도 실제 시험 및 운영·권리 상태 유지. [종료 평가](../P1-CLOSURE.md), [Core E2E 및 LG-06](../../evidence/P1.4/2026-12-19-CORE-E2E.md), [정적 추적](../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md). REVIEWED(명시 범위), SOURCE_VERIFIED + TEST_DEFERRED 후보; 원 위험/권리/FAIL 및 P9 NOT_RUN, 운영 NOT_CERTIFIED. 최종 P1.4 통합 게이트 별도.
