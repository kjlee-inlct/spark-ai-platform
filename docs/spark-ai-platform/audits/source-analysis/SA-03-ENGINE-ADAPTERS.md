# SA-03 - 엔진·Lane·모델 준비

상태: REVIEWED (P0.6-2 엔진 공통 helper 및 기존 준비 경계 범위) / SOURCE_ONLY. 관련 Task: P0.2, P0.6, P1.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: ebc3e4611b37dd28676297fe348ccae8e6984672.
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 초기 조사 범위 및 미확인 기록 (이력)
lanes/*-lane.sh, lanes/lane_registry.py, lanes/*-fetch.py

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-14 P0.6-2 — 엔진별 공통 계약 분석 (SOURCE_REVIEWED)

입력 `ebc3e4611b37dd28676297fe348ccae8e6984672`, platform-ci 49204640098 SUCCESS. 기존 P0.4-1 [20개 Installer](SA-01-INSTALL-UPDATE-02-LANE-INSTALLERS.md), [Fetch/Patch](SA-01-INSTALL-UPDATE-03-FETCH-PATCH-HELPERS.md), [PLE·실행·Registry](SA-01-INSTALL-UPDATE-04-PLE-RUN-REGISTRY.md)의 명시적 lanes/경로+blob 39개를 현재 recursive tree와 대조하여 39/39 동일, 변경 0 확인. Installer 20개는 기존 분석 재사용한다. 아래는 실제 추가 조회한 공통 helper/registry의 필요한 줄 범위와 [ENGINE](../../contracts/ENGINE.md), [RECIPE](../../contracts/RECIPE.md), [RUNTIME](../../contracts/RUNTIME.md), [RESOURCE](../../contracts/RESOURCE.md)의 차이다. 이전 미확인 문단은 초기 상태 이력으로 보존한다.

### 1. 엔진별 직접 검토 근거

| 파일 / blob SHA | 줄 및 함수 | 실제 흐름 / 계약 영향 |
|---|---|---|
| lanes/vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a | 23–47 vlane_text_cache/text_flag/bind/engine_env | 기존 unit/launcher 및 keepalive UPSTREAM에서 HF cache·port·bind 추출, 명시 포트 우선, 기본 30000/127.0.0.1. 포트 숫자 형식만 검사. 기존 설정 해석은 discover 후보이며 canonical identity 및 포트 충돌 확인은 별개. |
| 동일 | 175–209 service_files/template/template_if_cached | cache/preflight/secrets 및 vLLM auth middleware 파일 설치. template 수정은 env/option 배열로 구분하지만 임의 외부 recipe 입력용 API가 아님. pinned snapshot에 template 없는 units-only는 성공 skip. Render/prepare는 파일 쓰기이므로 observe와 분리. |
| 동일 | 215–276 vlane_put_unit | 미치환 placeholder 거부, boot enabled unit의 신규 bind source 누락 시 기존 unit 보존/pending. unit_put 결과에 따라 daemon-reload; engine input files 목록으로 구동 중인 이전 상태 안내. 실제 배치 변경·시스템 호출이 있어 순수 build_launch_plan과 분리 필요. |
| 동일 | 296–353 vlane_room/fetch | repo blobs 전체 apparent bytes 공제, GB→GiB 올림, Docker/HF device 동일 여부로 여유 합산, prepare는 weight 요구 제외, units는 room 검사 생략. fetch는 pinned repo/rev 및 선택 refs/allow/hash 옵션을 Docker 안 ckpt-fetch.py에 전달; cache RW, helper RO, HF_TOKEN 이름 전달. 실제 메모리 예약·모든 artifact 무결성 인증 아님. |
| 동일 | 362–455 vlane_prove/restore/ask | 기존 active GPU unit 후보 기록 후 start/restart, /health + NRestarts 감시, READY 응답·tool call JSON 및 journal key 노출 검사. EXIT stop/start 복원은 실패 무시 또는 경고 가능, 이전 lane generation/identity 재검증 없음. Probe와 lifecycle mutation 분리 필수; 실제 실행 안 함. |
| lanes/sglang-lane.sh / 2168737865e247b8d1fe946211b8799081131cc7 | 22–72 source/slane_service_files/start_file/uninstall_runtime | vLLM helper 공통 재사용. native auth YAML을 engine-secrets.sh로 생성, Qwen entrypoint patch 파일은 .new 후 mv, 실패 거부. 제거 시 지정 컨테이너 rm -f, tag unpin, cache rm/sudo fallback; 공통 YAML·weights 유지. Native SGLang auth·patch 특성은 별도 capability/prepare에 둔다. |
| lanes/llamacpp-lane.sh / ba299950062bf26e24872190610983a634eb3315 | 21–57 llane_blob/path/missing_gb/fetch; 64–104 template/service_files/uninstall_runtime | 공통 helper source, PATH=SHA256:SIZE 핀 기반 blob/스냅샷 경로, 기존 크기 일치로 누락량 계산, host python3 -I gguf-fetch.py; GGUF metadata template patch, file checker 설치, native auth. 제거 시 지정 컨테이너/tag, 공유 checker 참조 확인 후 제거, weights 유지. GGUF split/mmproj 및 alias를 safetensors 모델과 동일 인자로 강제 금지. |
| lanes/tensorfold-lane.sh / 4d1eb15a7150aca97403fdeea413c456ddee2949 | 34–84 image_published/or_die/blob/path/missing_gb/fetch | 명시 digest 형식 검사 및 recipe commit pin, host gguf-fetch.py는 GGUF 전용이 아니라 LFS SHA256/git blob ID 파일도 지원. 기존 blob 크기만 확인. 실제 image/source binding은 P0.5 G2 미통과 유지. |
| 동일 | 97–170 view_add/put/blobs/make_view/blob_dirs/render_unit | 모델·draft·tokenizer 개별 revision의 실제 파일에 symlink view 생성, readlink -f 및 크기 확인, .new/.old 두 rename과 삭제로 교체. source cache 직접 수정하지 않는 방향, blob 디렉터리 RO mount, 쉼표/공백 경로 거부. 다단계 교체는 crash-safe transaction 아님; resolved path의 승인 root/ownership 및 hash 재검증 필요. |
| 동일 | 173–196 missing_all_gb/fetch_all/service_files | tokenizer가 MODEL과 같으면 중복 계산/fetch 제외; 모델·draft·tokenizer 순차 fetch, 공통 preflight와 TensorFold checker 설치. 개별 준비 상태와 view generation을 Recipe/Resource 증거로 분리한다. |
| lanes/engine-inputs.py / c3a6c4b6889e4ca5281122efe0bb713f2a6f9ad1 | 30–109 _read/inputs; 112–133 _image_id/fingerprint; 135–176 running | unit/drop-in/script/config/ref/image/container regex 탐색. guard 5개, unit dependency/comment 제외. fingerprint는 파일 경로+내용 hash 및 현재 image ID; OSError는 unreadable, inspect 실패 absent. running은 active/start timestamp, whole-second mtime 및 Docker image membership 비교; image ID 집합이 비면 비교 생략, container 이름 없으면 no. 일부 파일 존재 조건 및 ref 해석/정규식 한계 때문에 완전한 launch provenance나 소유권 증명이 아님. |
| lanes/lane_registry.py / 2359d5456e19f589bab3fd5ccf46c2060ee0772a | 15–47,47–203 LANES; 206–213 lanes/targets | 정적 Lane/engine/kind/unit/installer/targets/port/served/provider/fits_64/b12x 속성. 22개 Lane, 20개 개별 installer + root install.sh 2개. 기존 선언의 분류는 vLLM 6, SGLang 6(비텍스트 OCR 포함), llama.cpp 2, TensorFold 2, diffusion 3, torch 2, own 1. Ollama 항목 없음. Lane 선언은 실제 capability·자원 수용이나 runtime readiness 보증 아님. 상세 registry/recipe는 SA-07. |

### 2. 엔진 Adapter 경계와 구현 입력

| 경계 | 계승 가능한 요소 | 신규 계약에서 분리해야 하는 요소 |
|---|---|---|
| discover / capabilities | lane_registry 정적 식별자, 기존 unit/launch argument 해석 | version/image/model/recipe identity; 지원·미지원·미확인 구분, configured와 verified 구분; text·image·video·audio·embedding·OCR별 capability |
| validate_recipe / estimate_resources | pinned input, file/size/disk/preflight 조건 및 엔진별 준비 | schema version/digest/typed fields, GGUF/safetensors/view/PLE의 실제 경로·hash, stale/unknown fail-closed, GB10 unified resource와 CPU/GPU 분리 |
| build_launch_plan | 기존 unit template 및 engine별 args/env/mount/port | immutable structured argv·secret reference·approved roots; render/fetch/unit install은 side-effect 없는 plan 생성과 별도 |
| observe / health / generation_probe | engine-inputs 변화 감지, health/reply/tool 증거 | process/container/lease identity binding, health와 generation 분리, error/cancel 분리, probe에 start/stop 권한 없음 |
| stop_plan / collect_metrics | 기존 unit 및 진단/bench 경로의 계약화 후보 | 실제 start/stop/switch/recover는 Runtime Manager만; release 안정화, ownership 및 durable journal; 측정 unavailable을 명시 |

직접 분석에서 확인한 공통화의 핵심: 엔진별 helper를 신규 Runtime API로 그대로 호출하면 설치·다운로드·unit 배치·proof·삭제의 부작용까지 전달된다. 호환 Adapter는 기존 해석·계획·검증 로직을 선별해 연결하고 실행 권한은 별도 경계로 옮긴다. 기존 [SA-01](SA-01-INSTALL-UPDATE.md), [SA-02](SA-02-LIFECYCLE-CLEANUP.md), [SA-04](SA-04-RESOURCES-STORAGE.md), [SA-05](SA-05-SERVICES-OWNERSHIP.md), [SA-06](SA-06-GATEWAY-PROTOCOLS.md)에서 기록한 위험/기존 SA08-F05 CLOSED/PASS_SOURCE_ONLY를 변경하지 않는다. 신규 위험 분류나 감사 반복 없이 계약 차이를 P0.6-3/4/5/6 및 P1/P2/P3에 연결한다.

### 3. 수용 범위 및 잔여

SA-03 REVIEWED (P0.6-2의 엔진 공통 helper와 기존 준비 경계). 실제 6개 파일의 관련 줄 조회, 기존 lanes/경로+blob 39개 동일 확인. 22개 Lane별 정확한 template/parameter/resource/capability 매핑은 P0.6-3 책임; SA-07에서 registry/recipe와 identity 상세, SA-11에서 계약/기존 문서 정합성 확인. 개별 엔진 버전의 streaming/tool/vision/speculation/PLE 수용 또는 외부 upstream 동작은 NOT_RUN/UNKNOWN, 실제 모델/이미지 권리 G1~G8 유지. 신규 제품·fixture·DGX/서비스 실행 없음; 운영 NOT_CERTIFIED.

## 2026-12-14 P0.6-7 종료 연결
[종료 검토](../P0.6-CLOSURE.md): 입력 c71db21b924d9d06ac6ae50e4be882c9bc9a432c 기준 기존 명시 원본 blob 일치 및 정적 설계 영향 확인. 기존 초기 미확인 기록과 단계별 실제 검토 SHA를 보존한다. 현재 REVIEWED는 명시된 범위만이며 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [Lane 지도](../LANE-CONTRACT-MAP.md), [제어권 지도](../LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [Migration/rollback](../../plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md). 후속 Task에서 변경된 관련 부분만 재검토.

## 2026-12-15 P0.7-2 — P1 최소 범위 입력

입력 `718212908c458bf3d8971e772689093e31bb1423`, platform-ci 49357545106 SUCCESS. 기존 SA-03 6개 원본 blob 일치(위 표의 SHA 그대로). vllm-lane.sh L362–385, sglang-lane.sh L22–49, llamacpp-lane.sh L21–57, tensorfold-lane.sh L97–128, engine-inputs.py L135–176, lane_registry.py L15–47 재조회. [ENGINE](../../contracts/ENGINE.md) 3b3730d7a2f769f0ff7e6131a43921cfdd606d4b 및 [ADR-0001/0002/0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md)의 ACCEPTED_DESIGN과 대조.

| 기존 경계 | P1 수용 입력 (계획, NOT_RUN) | 책임 |
|---|---|---|
| vlane_prove는 service step 이후 실제 restart 및 복귀 trap; slane_service_files는 mkdir/install/secret YAML 생성 | build_launch_plan/stop_plan은 구조화된 데이터만 반환; health/generation은 서로 다른 관측 결과; fake executor 호출 감시로 plan/validation의 side effect 0 확인 | P1.2/P1.3/P1.4; 실제 transition P3/P8 |
| GGUF PATH=SHA256:SIZE, 크기 관측 및 fetch; TensorFold model/draft/tokenizer view의 symlink·rename | typed engine extension과 모델 format별 artifact identity 보존; 단순 파일 크기·view 존재는 verified 아님; 누락/미지원/미확인은 명시 오류 또는 UNKNOWN | P1.1/P1.2/P1.3; 실제 storage/activation P2/P5 |
| running은 active/start timestamp, whole-second mtime, Docker image 검사; ids 공집합은 비교 생략 | legacy 관측 결과를 readiness 또는 ownership으로 승격하지 않음; fake observe에서 missing image/unknown identity/health-only를 구분 | P1.2/P1.4; actual owner/reconcile P3 |
| 정적 Lane registry | [22 Lane/29 target 및 CA01~08](../LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md)의 public identity/target/port/종류 보존, 두 distinct engine fixture와 전체 Lane 호환 목록을 별도 수용. OCR/CPU/native/비텍스트를 text Docker Adapter로 강제하지 않음 | P1.3/P1.4 |

기존 분석의 결함·위험 판단 및 권리 조건 불변. 실제 엔진 선택/fixture 명세는 P0.7-4, child 범위 확정은 P0.7-5. 새 제품 코드, fixture 실행, 실기 NOT_RUN. 운영 NOT_CERTIFIED.

## P0.7-7 마감 (2026-12-15)
입력 019b07134e18ffa035f156e8230775a97fe9053d, CI 49380889890 SUCCESS. 이전 P0.7-2 원본 대조 및 기존 GAP을 유지한다. 후속 수용 명세 연결: vLLM/llama.cpp 독립 합성 fixture, ENGINE 10개 연산/EA-01~12, typed plan/observe/probe 및 CA01~08 호환 경계. 실제 runtime·artifact 준비는 P2/P3/P5/P8. [종료 보고서](../P0.7-CLOSURE.md), [P1 기술 인계](../../plans/P0.7-p1-scope/P1-DESIGN-HANDOFF.md). 새 소스 결함/위험 해소/실행 검증을 주장하지 않는다. 실제 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 2026-12-18 P1.1 체크 5 — 구현 범위 검토

기존 vLLM unit L77–120 및 GGUF installer L99–139 고정 blob 직접 재조회 일치. identity.py의 model/auxiliary scope, GGUF split, safetensors index, exact revision 및 streamed hash 검증은 합성 범위. Reader cleanup RV01/02 정정 및 좁은 계약 시험 PASS. 실제 adapter 10개 연산, PLE/mmproj/non-text 지원, native/profile mapping은 P1.2/1.3/1.4, 실제 provider·runtime은 P2/P3/P5/P8 책임. 입력 8ea0fea6eb925451bcfa0beafa83a7d53384e795, CI 50089669007 SUCCESS / 48 tests OK. [소스 검토·원본·계약 근거](../../evidence/P1.1/2026-12-18-SOURCE-REVIEW.md), [P1.1 계획](../../plans/P1-core/P1.1-recipe-schema/implement_plan.md). 기존 정적 분석/권리/위험/실패 상태 유지, 운영 NOT_CERTIFIED. 상세 결과는 별도 근거에서 관리한다.

## 2026-12-18 P1.2 확장성 중간 검토
입력 adc88b76710159f027b81375f4b932c0eb1e70aa / CI 50177385991 SUCCESS. [ADR-0005](../../adr/ADR-0005-ENGINE-EXTENSIBILITY.md), [확장성 계획·소스 근거](../../plans/P1-core/P1.2-engine-contract/ENGINE-EXTENSIBILITY.md). 공통 10연산과 family validator 분리는 양호, registry/validator 이중 등록 및 format 분기·고정 capability/resource는 보강 대상. 5B-1 구현/CI 대기, 5B-2/3 및 제3 합성 검증 잔여. 원 분석·위험/권리 불변, 운영 NOT_CERTIFIED.

## 2026-12-18 5R-2A 원본 계승 계약 검토
[실제 계약/format/Engine 및 연결 gap](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md)에 상세 보존. 기존 helper/launcher 및 권한 유지, text synthetic 계약 제한, mmproj/derived/비텍스트 및 composite 보강·보류 구분. 5R-2B/3 선행, 기존 5B-1 CI FAIL/권리·위험 보존.

2026-12-19 P1.2 [최종 소스 검토](../../evidence/P1.2/2026-12-19-SOURCE-REVIEW.md): SOURCE_VERIFIED/TEST_DEFERRED, 기존 원본/위험·권리 유지.

2026-12-19 P1.3 [최종 소스 검토](../../evidence/P1.3/2026-12-19-SOURCE-REVIEW.md): CA01 조건부 SGLang synthetic/CA02 vLLM synthetic/CA03 llama.cpp synthetic 만; CA03 audio 및 CA04~08 실제 adapter/런타임 미지원, 18/1/3 선언 보존. SOURCE_VERIFIED + TEST_DEFERRED, CI 50451501706 SUCCESS(234 주요 methods). 원 위험/권리/FAIL 및 실제 운영 NOT_CERTIFIED 유지.

## 2026-12-19 P1.4 체크 5 — Phase 1 소스 종료 범위
고정 head `6a70f8fc60e196709b7c468fb45c1ca6e2b18c4a`, [CI 50474900028](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50474900028) SUCCESS, 체크 1 source 19/19 pin exact. EngineAdapter L101(354dc50b92df5e41e8ce68c296f0ae0852aeb31e) 10 ops, PluginCatalog L59(b35f19841400042618d5f7e06995da8ad43adc45), 기존 vLLM/llama.cpp 및 제3 synthetic adapter/format, 3 family distinct E2E/identity/plan receipt 및 injected no-effect. 기존 actual service/engine dispatch/pin·prepare 경계 변경 없음. P2 estimate와 actual P3/P4/P8 책임 유지. [종료 평가](../P1-CLOSURE.md), [Core E2E 및 LG-06](../../evidence/P1.4/2026-12-19-CORE-E2E.md), [정적 추적](../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md). REVIEWED(명시 범위), SOURCE_VERIFIED + TEST_DEFERRED 후보; 원 위험/권리/FAIL 및 P9 NOT_RUN, 운영 NOT_CERTIFIED. 최종 P1.4 통합 게이트 별도.
