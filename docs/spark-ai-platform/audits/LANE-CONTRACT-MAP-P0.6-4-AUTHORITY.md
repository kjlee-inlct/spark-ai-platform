# P0.6-4 — 호환 Adapter 및 중복 제어 경로

상태: DONE (정적 설계 입력 및 제어 경로 식별 범위), SOURCE_ONLY. 입력 `c99998eca7da86e390b4ef5636741a964e0fe995` / platform-ci 49224497604 SUCCESS. [Lane 지도](LANE-CONTRACT-MAP.md), [단계 3 실행·자원 상세](LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md). 기존 SA-01/02/03/05/06/09의 8개 상세 문서에서 명시된 원본 path/blob을 입력 tree와 대조하여 43개 고유 파일 일치, 불일치 0. cockpit.py, lifecycle.py, base.js, run.sh, vllm-lane.sh, lanes.sh 및 27b service template의 관련 줄을 추가 직접 확인하였다. 실제 실행 경로 전수 동적 시험을 뜻하지 않는다.

## 1. 호환 Adapter 지도

22개 기존 Lane의 public ID/target/port/alias 및 설치·업데이트 의미를 [Lane 지도](LANE-CONTRACT-MAP.md)의 선언과 연결한다. 아래 8개 Adapter 군은 설계 후보(제품 class/파일 신규 생성 아님). 그룹별 공통 계약 재사용과 개별 엔진 차이를 분리한다.

| Adapter 군 | 기존 Lane (중복 없이 22개) | 재사용할 해석·계획·관측 | 분리·제한할 실행 경계 |
|---|---|---|---|
| CA01 SGLang text | 27b, flash, lfm25, inkling, qwen4-35b (5) | 기존 pin·native/1m/64·tier·DFLASH/NEXTN/DSpark·PLE/ATS, YAML auth, launcher/template; SA-03/07 | root installer 및 slane helper의 download/patch/unit 배치/서비스 proof는 별도 준비·Runtime 권한; direct GPU 실행 금지 |
| CA02 vLLM text | kolibri, nemotron, nemotron-super, flash-local, ornith-122b, lfm3 (6) | vlane의 env/render/flags, plugin/b12x, model/draft/KV/PLE, middleware 및 health/metrics | unit_put/fetch/prove/uninstall 분리, 실행 중인 기존 서비스/공유 image identity 검증; restore 경고를 성공으로 간주 금지 |
| CA03 llama.cpp | flash-unsloth, transcribe (2) | GGUF parts/draft/mmproj, digest/size, alias/context/slots, text와 audio 구분 | llane fetch/template/file checker 분리, 같은 engine이라도 transcribe는 text port/flush/abort 호출 대상 아님 |
| CA04 TensorFold | qwen4-35b-fp8, cyber-frost-35b (2) | image digest, model/drafter/tokenizer view, RO blob mounts, native auth 및 distinct alias | view promotion에 generation/owner/경로 검증, 실제 image 권리 G2 유지, readlink/size를 완전한 integrity로 간주 금지 |
| CA05 Diffusion | image, image-h3, video (3) | venv/wheel/patch/model/variant, 이미지/영상 job/poll 및 별도 port | native process identity/lease, 장시간 video drain/stop, 무인증 backend 직접 접근 방지. Docker 전용 Adapter로 강제하지 않음 |
| CA06 CPU embedding | embeddings, clipstral (2) | CPU service/multimodal capability, checkpoint, CPUAffinity/cpuset/memory/ports | GPU exclusive와 분리하되 unified memory/host reserve/owner 검증, side-service install/proof 독립 실행 금지 |
| CA07 GPU OCR | ocr (1) | SGLang engine + host front + PDF page helper, 별도 30032/30034, beside budget | GPU 병행은 검증·승인된 예외 후보, 불가/unknown이면 단독 정책; front/engine/page child identity와 cleanup 범위 |
| CA08 CPU speech | speech (1) | CPU native ASR/TTS launcher, 30024/30025, memory/CPU/boot 선택 | process group 및 자원/권한 관리; CPU 독립 서비스 의미 보존, 별도 start/stop/enable도 공통 authority를 통과 |

Ollama engine은 기존 22개에 없음; 후속 engine 후보이며 CA ID 추가/지원 승격 아님. Ollama protocol adapter는 Gateway의 별개 항목. R09 orchestration 외부 코드, LiteLLM/llama-swap/Studio의 실제 복사/의존성 채택은 [P0.5-7](EXTERNAL-SOURCE-AUDIT-P0.5-7.md) G1~G8 조건을 유지한다. 모든 CA는 [ENGINE](../contracts/ENGINE.md)의 discover/capabilities/validate_recipe/estimate_resources/build_launch_plan/observe/health/generation_probe/stop_plan/collect_metrics를 적용하되 engine별 unsupported/UNKNOWN을 허용한다. Adapter는 실제 start/stop을 호출하지 않는다.

## 2. 기존 중복 제어 경로 및 목표 경계

기존 보호의 존재를 부정하지 않는다. 단일 Runtime 권한 기준으로 서로 다른 변경 주체/lock 범위/상태 의미를 정리한다. 동일 기능의 실제 소스 경로와 권한 문제에 한정하여 12개 경로군을 식별하였다. CD ID는 기존 P0.4 위험을 추적하는 설계 입력이지 신규 위험 등록/추가 Task가 아니다.

| ID / 기존 경로 | 실제 근거 (입력 SHA의 줄) | 기존 제약 및 중복/공백 | 목표 권한·호환 경계 / 위험 연결 |
|---|---|---|---|
| CD01 Root bootstrap/install/update | install.sh blob 392533e641cc49e04a7970b43ee2d03f89946a2a; [SA-01 root](source-analysis/SA-01-INSTALL-UPDATE-05-ROOT-INSTALL-REMOVE.md), [switch/extras](source-analysis/SA-01-INSTALL-UPDATE-06-SWITCH-EXTRAS-CLOSURE.md) | 단일 설치에서 image/model/unit/boot/start/proof/서비스 변경, pending·기존 boot 의도 보존. Cockpit job lock과 별도 | Install/Update의 준비·배치 승인과 실제 Runtime transition을 분리. 유지보수 lease, 이전 generation 및 boot 의도 보존. P1/P3/P8, SA05-F05/F08 |
| CD02 CLI switch | switch-model.sh 2bc44c0102b505e117d60dc056b3b7416575848f L85–122/199–226/289–346/383–391; [SA-01 E4](source-analysis/SA-01-INSTALL-UPDATE-06-SWITCH-EXTRAS-CLOSURE.md) | allowlist, fetch/patch/설치/enable·disable/client config; 일부 분기는 실제 엔진 전환 안내로 종료. switch queued와 serving은 다름 | 기존 CLI argv/ID 호환 facade→immutable target resolve→manager transaction; boot/serving/desired/installed를 독립 상태로. P3/P5, SA02-F01/F03 |
| CD03 Download/prepare/stage | prepare-lane.sh a788acea32b383f0d2af3d0e6ec357466a3862dd L66–83/144–157/241–271/281–308; [SA-01 installer](source-analysis/SA-01-INSTALL-UPDATE-02-LANE-INSTALLERS.md) | on-demand, pull/fetch/build/patch/cache write, mode별 실제 파일 변경. prepare는 read-only preflight 아님 | Artifact/Recipe 준비 요청과 자원/스토리지 mutation lease; 설치되지 않은 Lane과 승인 안 된 artifact 구분; 준비 실패는 source 서비스 drain 이전 거부. P1/P2/P3/P5, SA02-F03 |
| CD04 Foreground run | lanes/run.sh 78b89624a493a9bf4d19780db0be6f27c0b77b2f L120–150 | SGLang unit/name, port, nvidia-smi 앱 검사 후 직접 docker exec; nvidia-smi 조회 실패는 빈 결과 가능, check-to-launch 경쟁 | 관리 모드에서는 dev/maintenance 요청 및 manager lease만, 외부 unmanaged 프로세스는 보호하고 충돌 시 fail closed; 기존 standalone 경로를 자동 소유/제거하지 않음. P2/P3, SA02-F02 |
| CD05 Installer proof/restore | vllm-lane.sh 52c3ba9a792b9bd2194064e2a727e225669dfe6a L362–455; [SA-03](source-analysis/SA-03-ENGINE-ADAPTERS.md) 및 SA-01 20 installer | proof가 자체 start/restart 및 EXIT 복귀 수행, 복귀 실패는 경고 또는 stop 실패 무시 가능; 비텍스트 별도 proof | probe는 현재 승인 generation의 health/generation 검사만; 필요 launch/restore는 동일 manager job, 원래 recipe/owner/resource 및 실제 복귀 readiness 확인. P3/P6/P8, SA02-F05 |
| CD06 Direct systemd/start/restart/boot | systemd/qwen38-sglang.service.template 8def25df64d5b5d9a3f0b2c32ed69de98c0a6305 L10–23/81–89; [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md) | Conflicts/After 알려진 unit 목록, 이름 기반 docker rm, Restart=always/15s. 외부 foreground/타 daemon/side-service까지 권한 잠금 아님 | systemd는 manager가 승인한 owned backend; boot/restart는 generation 재확인·reconcile 후 실행하는 supervisor 경로. 기존 관리자 명령은 비관리/유지보수 경계로 명시, 무승인 제어 차단 목표. P2/P3/P8, SA05-F03/F04 |
| CD07 Browser Load journey | dashboard/static/js/base.js 9cbcfa809d7451f02ce48501f583d14989449cb4 L1325–1420/1601–1698; [SA-02 UI](source-analysis/SA-02-LIFECYCLE-CLEANUP-03-UI-DELETE-CLEANUP.md) | prepare/apply_pending/switch/stop/start 등 여러 job 연결; OCR beside/turn 및 boot 선택, 개별 job 사이 경쟁; 전체 자동 rollback 없음 | UI는 하나의 transition request/preview와 job progress 표시, 서버 durable transaction 실행; 기존 OCR/boot/clients 의미와 실패 안내 보존. P3/P7, SA09-F03 |
| CD08 Cockpit action/broker | dashboard/cockpit.py 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 L5574–5748/9078–9151; dashboard/lifecycle.py 39671d1ecb574593fca4513692d44f77fc282439 L654–721 | closed enum, lifecycle snapshot, JOB_LOCK, audit/thread, exact argv sudo. state 누락 stopped 기본, lock은 프로세스 내부; pending/타 CLI/daemon 비공유 | manager API로 action 변환, fresh observation과 global lease, UNKNOWN 거부, operation-specific deadline, broker payload/identity 검증. 기존 UI auth와 allowlist 유지·정비. P3/P7/P8, SA09-F03, SA05-F02/F10 |
| CD09 Autonomous recovery | cockpit.py L4456–4578/4525–4578/2170–2232/9055–9075; [SA-02 UI](source-analysis/SA-02-LIFECYCLE-CLEANUP-03-UI-DELETE-CLEANUP.md) | autoheal/zombie는 start_action; direct flush/abort와 clock/cleanup 경로는 별도. cooldown 및 state는 durable authority 아님 | 정책 actor가 recovery/cancel/flush 요청, manager가 bounded retry/lease/journal, gateway request cancel scope 및 operator emergency 정책 분리. P2/P3/P4/P7/P8, SA09-F04 |
| CD10 Pending apply/install marker | cockpit.py L4984–5104; lanes/lanes.sh d75c47ba8ab76d76bab06bbda481a70a25d92814 L331–358/533–540/1310–1403 | pending base/needs 검증, 일부 실패 후 상태 잔존. run_mark PID+start JSON, runs_beside 동일 UID/HOME 탐색 및 실패 skip, lock 아님 | staged generation digest + atomic/journaled commit, stale pending reject 및 recovery; marker는 관측 보조만. P3/P5/P8, SA05-F08/F10 |
| CD11 Removal/Library cleanup | uninstall.sh 87f22390a8bd451334c28477e94a1115a32b0cac L250–309/414–459; cockpit.py L8360–8585, registry.py L368–625; [SA-02 registry](source-analysis/SA-02-LIFECYCLE-CLEANUP-04-REGISTRY-CLOSURE.md) | stop/disable/remove, keep/ref/reader 검사와 별도 계획 실행, runtime/공유 blob/컨테이너 이름 기준 정리. 기존 위험 유지 | 명시 승인된 cleanup plan, ownership/active refs 재확인·스토리지 lease 및 Runtime stop 권한; 외부/미확정 대상 보호. P2/P3/P5/P8, SA02-F04, SA05-F03 |
| CD12 Gateway/client/외부 orchestrator | keepalive-proxy.py bc2de50ed1c94f623475da4e550037740924ba8d 및 [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md), [외부 비교](../research/README.md) | 기존 proxy hold·abort/direct routes 및 client 설정은 request/engine control 혼재 가능; 외부 llama-swap/LiteLLM/Studio 실행권은 채택 후보이지 현재 구현 아님 | Gateway는 protocol/auth/request lease/cancel; Orchestrator는 alias/policy/admission; Runtime만 실행. LiteLLM optional outer only, 독립 llama-swap/Studio runner 금지. P3/P4/P6/P7, SA06-F01/F02/F05 및 G2/G6/G7 |

## 3. 목표 소유권 및 인터페이스 경계 (P0.6-5 입력)

| 역할 | 권한 | 금지/유지 |
|---|---|---|
| Cockpit / CLI / Lab / automation | 인증된 operation request, plan preview, job ID/progress | 직접 sudo/docker launch, 독립 recovery/cleanup 금지; 기존 사용자 기능 의미 보존 |
| Native Gateway | protocol adapter, 인증, capability/limit 및 request lease, scoped cancel/stream | 독립 model switch/start/stop, backend direct bypass 금지; stable endpoint 유지 |
| Orchestrator | resolve immutable recipe, policy/admission/queue/pin/TTL, lifecycle 요청 | 실제 engine launch/stop 금지; manual/exclusive 초기 |
| Resource Manager | timestamped observation, estimate/reservation accounting, release verification, owned/external distinction | 관측만으로 삭제/kill 또는 물리 GPU reservation 보증 금지 |
| Runtime Manager | owned workload lifecycle의 단일 실행 승인·job/lease/journal, start/stop/switch/reconcile/recover/rollback | stale/unknown owner·generation mutation 거부, unrelated external workload 보호 |
| Engine Adapter | typed plan, validation, observe, capability, scoped probe | 직접 launch/stop/cleanup, 임의 shell/secret 실행 금지 |
| Backend/broker (systemd/Docker/native) | 검증된 manager plan의 제한 실행, 결과와 identity 반환 | 독립 policy 또는 이름만으로 ownership 판정 금지 |
| Registry/Artifact/Installer | immutable revision·pins·provenance, 승인된 preparation/staging/cleanup request | presence/complete를 readiness로 승격하거나 lifecycle/공유 자원 변경을 우회하지 않음 |

공통 경합 축은 lifecycle transition, artifact preparation/cleanup, request lease이며 하나의 무제한 lock을 새로 정한 것이 아니다. 실제 lock granularity/order, nonce, journal schema, crash recovery, privilege boundary 및 migration은 ADR-0002와 P3/P8 계획에서 확정한다. 승인 전 실제 기존 권한 변경 또는 service disable 없음. 관리 모드로 전환한 뒤에도 root 운영자 자체를 기술적으로 제한할 수 있다는 주장 아님; 외부 관리자 변경은 reconcile 후 unknown/conflict로 다룬다.

## 4. 기존 위험 및 검증 연결

[위험 등록부](RISK-REGISTER.md) 88개 및 기존 판정은 그대로 유지(신규 상태 변경 없음). [SA-07](source-analysis/SA-07-REGISTRY-RECIPES.md) GAP01~05와 [SA-11](source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md) GAP01~05를 CA/CD 지도에 연결한다. 다음 [ADR-0001](../adr/ADR-0001-ALZEO-BASE.md)은 CA01~08 및 CD01~06, [ADR-0002](../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md)는 CD01~12 및 자원/lease, [ADR-0003](../adr/ADR-0003-UNIVERSAL-RECIPE.md)는 CA01~08 및 CD02/03/10/11, [ADR-0004](../adr/ADR-0004-NATIVE-GATEWAY.md)는 CD07/09/12와 protocol/capability를 입력으로 사용한다. 단계 5에서 대안·결정 이유·영향/검증 조건, 단계 6에서 migration/rollback 순서를 작성한다.

후속 수용 시험 입력: 경쟁 start/switch 및 동시 request, stale ownership/UNKNOWN, prepare 실패 시 source 보존, pending mismatch·중간 실패, cancel 및 manager 재시작 reconciliation, 복귀 실패 no-ready, OCR/CPU 자원 분리, 외부 workload 보호, 프로토콜/stream cancel 및 backend bypass 거부. 실제 Fixture/CPU/GPU 시험은 본 단계 미수행. P0.6-4 DONE은 22/22 Lane의 호환 Adapter 분류와 12개 주요 중복 제어 경로군·현재 보호·목표 권한·후속 책임의 정적 식별 범위에 한정한다. 간접 caller 전수/실제 외부 관리자 경쟁/구동 backend 수용은 NOT_RUN/UNKNOWN. 기존 P0.4 범위 및 P0.5 권리 게이트 보존, 운영 NOT_CERTIFIED.

2026-12-19 P1.3 [최종 소스 검토](../evidence/P1.3/2026-12-19-SOURCE-REVIEW.md): 22 Lane/29 targets/8 CA, 18 GPU switch/1 OCR/3 CPU side, root/builtin 9/9 exact. 기존 CD01~12 및 권한 경로 변경 없음. CA01/02/03 제한된 합성 Recipe→typed Plan/관측만, CA03 audio 및 CA04~08 read-only/typed UNKNOWN/UNSUPPORTED. 실제 rendered unit/port/prepare/dispatch 및 운영 자원·권리 미검증. CI 50451501706 SUCCESS, SOURCE_VERIFIED/TEST_DEFERRED.
