# P0.8-4 — 공통 구현 경계 및 Phase 의존성

상태: DESIGN_BOUNDARIES_SPECIFIED / SOURCE_ONLY. 2026-12-15 KST. 입력 PR #9 Draft head `9188b40255caa07b359d54d694cd69f0b23d67f7`, [platform-ci 49486081026](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/49486081026) SUCCESS, develop 4c59987b62eb156a2bba320f8767c4088ffc1c35. [상위 계획](implement_plan.md), [공통 계획 규칙](PLANNING-RULES.md), [단계 3 차단 판정](../../audits/P0.8-BLOCKER-DISPOSITION.md), [P1 모듈 경계](../P0.7-p1-scope/P1-MODULE-BOUNDARIES.md), [P1 설계 인계](../P0.7-p1-scope/P1-DESIGN-HANDOFF.md), [목표 구조](../../ARCHITECTURE.md), [migration/rollback](../P0.6-lane-mapping/MIGRATION-ROLLBACK.md).
기존 6 계약/4 ACCEPTED_DESIGN ADR의 실행 경계를 구체화한다. 이 문서에서 확정하는 것은 공통 설계의 책임·방향·불변조건이며 개별 함수·wire schema·파일의 실제 구현은 -5.n. 기존 ADR을 대체하거나 실제 운영 전환을 승인하지 않는다. 구현 범위를 바꾸는 결정이 필요하면 관련 ADR/계약에 근거·대안·영향 및 검토를 기록한다.

## 1. 범위 및 실제 소스 구조

고정 입력 Git commit/tree fc5a5ce96dab51547e0317f60d1cb6303e423ad3, recursive tree 1,065 entries, truncated=false. root의 core, engines, gateway, registry, development, integrations, deploy 및 tests/{unit,contract,integration,fake_gb10,hardware} 목표 디렉터리는 아직 없음. 기존 제품 root: bench(11 blobs), clients(19), dashboard(202), lanes(49), servers(15), systemd(27), tests(314), tools(29); root install.sh/get.sh/switch-model.sh/uninstall.sh 존재. 이는 경로/객체 목록 확인이지 소스 안전성 인증이 아니다. 기존 [Lane 지도](../../audits/LANE-CONTRACT-MAP.md), [CA/CD 지도](../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md)의 내용 재사용.
목표는 Alzeo 22 Lane/29 target/CA01~08의 의미·공개 ID 및 legacy 기본을 보존하면서 새로운 관리 경계를 단계별 도입하는 것. 세 저장소 blind merge, 일괄 파일 이동/삭제, 운영 권한 전환, 전체 8군 실제 엔진 구현 선행, 외부 의존성 자동 도입은 비목표. 초기 최소 P1 slice는 vLLM/llama.cpp 두 독립 합성 fixture와 모든 기존 Lane 선언 호환. 미지원은 명시.

### 1.1 Package 및 책임/의존 방향 (목표 경로, 아직 미생성)

| 소유 영역 | 기존 연결 대상 | 최초 제공 및 소비 경계 |
|---|---|---|
| core/contracts, core/verification | contracts/*.md, 기존 registry/Lane 선언과 시험 근거 | P1.1~1.2 공통 값·추상 계약·identity/evidence; P1.3 resolver/호환; 나머지 모든 Phase 소비. concrete backend, UI, Registry DB, 시험 fixture를 import하지 않음. |
| engines/{base,vllm,sglang,llama_cpp,ollama,tensorfold} | lanes/, systemd/, servers/ | P1.2~1.3 typed Adapter 및 선언. family별 capability 및 plan/observe/probe, core/contracts 의존. 실행권 없음. 실제 지원 family/경로는 각 child 검증 범위에 맞게 도입. |
| core/resources, core/storage | lanes/PLE/ATS, tools/, 기존 진단 | P2 관측·estimate/accounting·storage/외부 소유권 보호. 공통 계약·주입된 관측 provider 의존, Runtime/queue 구현을 import하지 않음. |
| core/journal, core/lifecycle, core/orchestration | switch-model.sh, lanes/, dashboard/lifecycle.py, systemd | P3 journal/ownership/lease·Runtime 단일 실행·policy/queue/pin. contract, Adapter, resource port 소비. 정책과 실행의 양방향 concrete import 금지. |
| gateway/{native,openai,anthropic,ollama,litellm} | servers/keepalive-proxy.py, clients/ | P4 protocol/auth/limits, ready generation 및 request lease 소비. 직접 backend lifecycle 금지. optional LiteLLM은 별도 외부 후보. |
| registry/{models,engines,recipes}, integrations/{sparkrun,huggingface} | 기존 dashboard registry 및 fetch helpers | P5 durable identity/조회/stage/activation, P1 provider 계약 구현. integration은 untrusted import/외부 공급 경계, runtime launch 금지. |
| development/{forge,auto_fix,optimizer,evaluators} | bench/, tools/ 및 기존 Agent 기능 | P5 Forge/P6 Lab·evaluator·proposal. 계약·Registry/Control port 소비; 실제 activation·실행·외부 전송 승인 우회 금지. |
| 관리 API, UI/CLI facade | dashboard/, clients/, 기존 CLI | P7 관리 API 및 auth/role, typed command/status/evidence 소비. 표시·요청만, backend 직접 mutation 금지. 목표 신규 package의 정확 경로는 -5.7에서 기존 구조와 대조하여 결정. |
| deploy/{systemd,docker} 및 기존 installer | install.sh/get.sh/uninstall.sh, systemd/, tools/ | P8 설치/Migration/복구·승인된 실제 운영. composition/entrypoint에서 concrete provider 주입. 기존 루트 layout/호환 보호, 정책 test 변경 필요 여부는 해당 child에서 검토. |
| tests/{unit,contract,integration,fake_gb10,hardware} | 기존 tests/, tools/ci-local.sh | 변경 관련 독립 합성/회귀, 테스트가 production을 소비. production에서 fixture/시험 harness import 금지; 실기는 별도 승인. |

목표 import 방향: leaf 값/계약 → (이를 소비하는) Adapter/Resource/Provider → Runtime/Orchestrator → Gateway/관리 facade/Registry activation/Lab → 승인된 composition/deploy의 순서로 제공한다. 실제 호출은 계약 port를 통해 역방향 의존성을 제거한다. Registry persistence는 P5에서 P1 provider interface를 구현하여 composition에 주입하고 core가 Registry concrete를 import하지 않는다. Runtime이 Orchestrator concrete를 import하거나 Orchestrator가 직접 engine executor를 소유하지 않는다. 공유 모듈은 계약 정의/순수 값 또는 명확한 소유 port로 제한하며 순환 해결을 위한 전역 mutable singleton 금지. 상세 import graph/실제 파일명/packaging은 -5.n 및 -7에서 검사한다.

## 2. 공통 데이터·설정·실패 의미

| 항목 | 불변조건 및 책임 | 구체화/검증 책임 |
|---|---|---|
| Recipe/Artifact/Engine identity | schema version, canonical digest, immutable revision, model/draft/tokenizer/PLE/view·engine/image/native runtime provenance와 trust. alias/표시명/경로 존재는 identity의 증명 아님. 명시 revision 실패의 silent fallback 금지. 변경 후 새 revision, evidence는 분리. | P1.1 canonicalization/golden bytes/strict types; P1.2 extension, P1.3 legacy; P5 immutable Registry 및 실제 artifact 승인. |
| Plan/Observation | plan은 immutable snapshot/structured argv·scoped env/mount/port·secret reference. mutable observation은 expected identity, source/time/freshness 및 실제 availability 분리. estimate와 measurement 및 reservation accounting 구분. | P1.2, P2.1~2.3, P3.1~3.2. P08-C02의 fallback은 표시값만, UNKNOWN identity 승격 금지. |
| Resource 단위/시간 | 값과 단위 필수; storage/memory는 bytes를 내부 교환 기준 후보로 고정하고 외부 GiB/GB 단위의 변환 및 반올림을 명시. UTC timestamp는 지속 기록, deadline/age는 주입된 monotonic clock으로 계산; 재부팅 전 monotonic 값으로 신선함 증명 금지. token/concurrency/slots, ATS/PLE 단위는 typed 의미 유지. | P1.2/P2.1~2.4에서 실제 정수 범위·schema·정밀도 및 stale 기준 결정. 기존 engine별 GMU/slots 등 강제 환산 금지. |
| 오류/상태 | invalid(입력), unsupported(capability), unknown/unavailable(증거 부재), stale/mismatch(불일치), blocked(권리/승인/정책), failed(실제 실패)를 구분. zero/empty/absent ≠ unknown. 상태 판정과 시험 결과를 혼합하지 않음. | P1 공통 오류 의미, P2 observation, P3 Runtime 상태, P4/7 protocol/HTTP/UI mapping은 각각 명시. |
| 준비·실행·ready | declared/validated/prepared/installed/desired/boot/pending/serving 구분. health 또는 /v1/models 단독 READY 금지. Runtime만 actual generation과 bounded 기능 probe 및 승인 상태를 결합. P08-C03의 note 누락은 미준비/손상/UNKNOWN 구분. | P1.3, P3.1~3.2, P7.2, P8.1~8.2. |
| 설정 우선순위 | 승인된 schema 기본값 → 선택한 검증된 profile → 명시 허용 override 순으로 typed merge; safety/ownership/trust/capability policy가 항상 제한. missing/explicit native/default/zero/null 구분, 유효하지 않은 override는 거부하고 기본값으로 은폐하지 않음. 활성 revision 변경은 새 identity. | P1.1~1.3에서 정확 merge/precedence·legacy 기본 호환, P5/P7.3 관리, P8 설치 migration. |
| Secret/신뢰 | untrusted Recipe/log/Agent/HTTP/외부 artifact에서 shell/hook/임의 mount/env 실행 금지. secret 값은 좁은 실행 경계에서만 reference resolve; canonical bytes, plan, evidence, client response, 로그에 원문 금지. | P1 strict validation, P3 executor, P4/7 auth/role/CSRF/egress, P8 secret migration. P08-C04 artifact/권한 검증 전 신규 OpenCode 금지. |

정확한 자료형·serialization/error code·limits·native profile mapping 및 호환 정책은 상세 child 계획에서 기존 계약과 대조한다. 위 원칙은 새로운 실제 지원 인증이나 계약 v1 발표가 아니다.

## 3. 실행 권한·저장·복구·관측

| 책임 | 공통 흐름/보호 경계 | 상세 책임 |
|---|---|---|
| Runtime journal | job/actor/reason/recipe·artifact/plan digest, owner/container/service/PID-start/port 및 lease generation, transition/evidence를 durable하게 기록. 실제 side effect와 journal 사이 중단을 reconcile하고 unknown이면 mutation 차단. | P3.1/3.2/3.5; schema/storage backend·commit order·crash recovery 상세는 -5.3. |
| Resource/Storage | source/target의 stable release 및 reservation은 accounting, 실제 물리 보장 아님. 외부 owner 및 공유 artifact를 protected, stale/unknown 시 고위험 launch/delete 금지. | P2.1~2.4, P3.2/3.3, P8.2. |
| Registry/Snapshot | immutable revision·artifact manifest 및 별도 active pointer, staged validation 후 journaled activation; active recipe ≠ serving generation. Registry는 persistence owner, Runtime만 launch. 기존 pointer/backup 보존 및 실패 rollback. | P5.1~5.4, P8.1/8.2. |
| Evidence/Event | 측정·검증 receipt를 exact identity/test/env/version 및 scope/result/exit와 연결; V0~V8 기존 의미, 증거 변경이 recipe identity를 바꾸지 않음. event는 correlation/job/request/generation/time/severity/actor/reason/typed outcome, 최소 공개·redaction; raw prompts/keys 금지. | P1.1/1.4 evidence binding, P3 durable event, P4 request metrics, P6 evidence store, P7 read-only projection, P8 보존/복구. 저장소/retention 세부는 해당 child. |
| Versioning | schema/API/journal/registry/evidence 버전을 별도로 명시하고 unknown newer version 무단 downgrade/auto migrate 금지. 변경 범위 및 필요한 이전 artifact·schema 복원 가능성 확인, atomic publish/검증된 rollback. | P1 schema, P3/P5 storage, P4/P7 API, P8 migration; schema별 세부 algorithm/format은 -5.n. |
| Lock/lease | Resource accounting reservation, lifecycle lease, request lease를 목적별 구분. single Runtime mutation authority; stale generation/owner 차단, bounded deadline/cancel, idempotent completion 및 release exactly-once의 외부 효과. 실제 lock 순서/transaction은 P3에서 설계하고 교차 경쟁 시험. | P2/P3.1~3.5/P4.5; exclusive default, multi-resident 비활성. |
| Rollback | source preflight 보호 → drain → stop → stable release → target launch → identity-bound health/function → route. 실패 시 새 owned 범위만 정리, 이전 identity/resource/권한 및 새 readiness 재검증 후 복귀. 데이터/이전 evidence 손실 금지, 실패는 failed/blocked. | MG00~08/RC00~06 기존 절차 유지, 실제 이전은 P8 및 별도 승인. |

Gateway/Control/Lab의 명령은 authentication·authorization·input validation 후 approved policy/request → Runtime job/lease로 전달한다. backend execution은 manager-approved plan만 실행한다. 운영 모드 전환 전 legacy 직접 실행 경로는 기존 동작 보존 대상으로 남으며 신규 managed mutation path는 비활성이다. 비텍스트/CPU 및 GPU OCR은 별도 자원·kind·route·owner; GPU OCR beside는 승인된 예외 후보, CPU도 unified memory/host reserve 적용.

## 4. Phase 교차 의존성 — 선행 계약 먼저, 구현 역방향 금지

| 소비자 / 제공자 | 결정된 공통 경계 | 상세 계획의 필수 확인 |
|---|---|---|
| P1→P2 | P1 estimate/observation 공통 contract, P2는 actual/fake resource provider/accounting. P1이 P2 implementation을 import하지 않는다. | P1.2와 P2.1/2.2 단위·freshness·unknown·capacity/measurement 구분, P2.4 failure case. |
| P2→P3.1→P3.2→P3.3 | P2에서 reservation/release observation 의미 제공, P3.1에서 durable identity/lease 및 reservation port 책임을 정의, P3.2는 검증된 최소 admission/reservation/release interface와 fail-closed isolated fake로 lifecycle 구현. P3.3에서 실제 queue/admission 정책을 연결. | -5.2/-5.3에서 P2.2/2.4와 P3.1/3.2 input/output 및 실패 계약 확정; P3.2가 P3.3 concrete에 의존하거나 fake 성공으로 운영 승인하지 않음. P3.5 전체 회귀. |
| P3→P4 | P3가 ready generation 및 request lease/cancel/complete port를 제공. P4는 인증·protocol·capability 및 scoped lease 소비, engine direct dispatch 금지. | P3.1/3.3~3.5에서 request lease contract를 미리 제공, P4.1/4.2/4.5 SSE/NDJSON/stream/cancel/backpressure/lease replay. P08-C01 구조적 text transform 및 opaque field 보호. |
| P1→P3/P4→P5 | P1.1에서 읽기 전용 Recipe Provider 추상 경계, P1.3 legacy/fake resolver가 alias→immutable validated recipe 또는 error 제공. P3/P4는 provider를 주입받으며 persistent Registry의 선행 구현을 요구하지 않음. P5에서 durable provider/activation으로 확장. | -5.1에서 read-only lookup/identity/error/ownership 및 no-fetch/no-write, -5.3/5.4 소비, -5.5 provider contract regression과 pointer/serving 분리. |
| P1~5→P6 | exact identity/evidence/metrics/event를 선행 Phase가 제공. P6는 검증 소비자, proposal-only 및 독립 workload. | P1.1/1.4, P2 metrics, P3/P4 events, P5 revision, P6.1~6.5 측정 비교·격리·실패. |
| P1~6→P7 | typed status/error/event/command port와 stable IDs를 UI/CLI가 소비. 실제 실행권 없음. | P7.1~7.4 role/CSRF, 상태 갱신, P08-C02/C04, stale/unknown 표시 및 legacy 회귀. |
| P1~7→P8 | 모든 version/identity/ownership/rollback 및 실제 관련 시험 결과를 installer/migration/recovery가 소비. Git source sync와 실제 장치 update 분리. | P8.1~8.4 RC00~06, restore/ownership/실기/릴리스 별도 승인, source provenance. |

위 두 선행 인터페이스(Recipe Provider와 최소 reservation/admission/release port)는 P0.7/P0.8 준비 규칙에 제시된 후보를 기존 ADR의 실행 경계 내에서 채택한 **계획 방향**이다. 별도 child/PR/권한 확대 또는 구체 signature 확정 없음. 실제 새 요구가 기존 계약/ADR을 변경한다면 상세 -5.n에서 변경 근거와 영향받는 선행 계획을 함께 보완한다. 후속 Phase가 선행 계획에 피드백하는 것은 문서 수정이며 구현 의존 cycle이 아니다.

예약 [Task 라우팅](../../workflow/TASK-BRANCH-PR-MAP.md) 35행을 실제 파싱하여 ID 35/35 고유, Phase 수량 4+4+5+5+4+5+4+4, 선행 edge 35/35(직전 Phase 마지막 수용 child로 해석, P1.1은 P0.8 acceptance/integration), 순서 대조/위상 순회 통과. 이는 기존 예약 DAG의 정적 검증이며 43개 상세 계획과 실제 package import의 무순환 시험은 -7에서 별도 수행한다.

## 5. 검증·호환 및 다음 단계

기존 [검증 게이트](../../workflow/VERIFICATION-GATES.md), [CI 정책](../../workflow/CI-POLICY.md), [자율 개발](../../workflow/AUTONOMOUS-DEVELOPMENT.md). unit/contract/integration/fake GB10/legacy regression은 변경 관련 단계별 수용, 운영 실기/전체 CPU/릴리스와 분리. 기존 P1 RC/EA/LG 29 그룹, 10 Engine 연산, 9 논리 모듈 그대로. G1~G8, 위험 88/24 후보 및 P08-C01~04 책임 유지. 각 Phase의 마지막 child는 실제 수용과 다음 계획 READY 평가를 구분. 신규 권한/의존성/포팅/fixture/제품 변경 없음.

공통 경계 9개 영역 및 교차 의존성 7개 관계를 문서로 확정 또는 상세 책임에 이관. 실제 package/자료형 signature/serialization/lock 순서/저장 backend/retention·시험 명령은 해당 -5.n의 세부 책임; 외부 갱신과 보존 영역 결정/차단은 [보존·갱신 경계](SOURCE-SYNC-BOUNDARIES.md). -6에서 요구·계약·파일/시험 의미 정합성, -7에서 실제 계획/경로/DAG 검증. P0.8-4의 수용은 이 두 상세 문서의 공통 계획 범위이며 제품 구현/시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 시험 시점 및 P8→P9 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용. 위 기존 35/35 및 7개 관계 대조는 당시 정적 결과로 보존. 기존 P1~P8 구조/ownership/권리/시험 명세 유지; 소스 수용은 필수 최소 시험 및 정확 CI, 상세 통합·실기 및 릴리스 수용은 P9. P8은 install/migration/rollback 코드와 절차/후보 준비, actual 운영 승인 및 시험 P9. P8→P9는 최종 통합 SHA, 전체 원 시험 manifest, 환경/승인/복구·실패 제한 제공. P9는 production에 역방향 의존 추가 금지, 원 요구·계약/evidence binding으로 재검증. -5.9/-6/-7에서 41 child/50계획/16 checkpoint 점검.
