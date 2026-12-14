# SA-01 — 20개 Lane Installer 모드 및 실패 경계

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-01](SA-01-INSTALL-UPDATE.md), 분할 입력 commit daebf153fee8672aeb5c42922d8f9c9b6feb4397, 원본 blob 766fca877749273f1a84583edaeccd4f0082080a, 원래 줄 125–218. 현재 수용 판정은 대표 문서를 따른다. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 문서의 범위이며 전체 순서는 대표 인덱스에서 확인한다.

---

## 2026-12-12 / 단계 1 보완 C1: 7개 비텍스트 Lane Installer의 모드별 내부 흐름

기준 commit ae6169018272c3b738dedbe8d210bf114dc86d76, platform-ci 48931132991 SUCCESS. 사용자 지시: 이 세션은 P0.4-1 소스 분석 및 그 인수인계 문서만 수행한다. 단계 2~7의 수용, 위험 등록부 편집, 제품 수정, 신규 Task/외부 비교 연구, 운영 작업은 수행하지 않는다. 병행 작업의 기존 기록과 MERGE_HOLD는 보존한다.

범위: clipstral, embeddings, ocr, image, image-h3, video, speech의 실제 소스 및 선별 공통 helper. B의 parser/생성자 지도에서 mode 내부로 확장한다. 다음 표의 full은 기본 실행이며 no-smoke는 full 또는 해당 mode의 proof 생략 옵션이지 별도 read-only mode가 아니다. 아래는 정적 SOURCE_REVIEWED이며 실행 시험 NOT_RUN.

### 1. 모델·코드 설치형 3개: clipstral / embeddings / OCR

| 파일 / blob | 주요 줄 및 함수 | 실제 동작 및 실패 경계 |
|---|---|---|
| lanes/install-clipstral.sh / 561f3c13cc5486bb9e998b8f0cf2c20b6a84a5c5 | 130-164 put_code/drop_old_code/missing_gb/fetch_model; 166-182 uninstall; 190-226 render/install/stage; 233-259 fetch/units; 263-291 image/prepare/full; 296-327 proof | 코드 디렉터리명은 소스 연결 내용 SHA 앞 12자리. stage는 지정 파일 render 후 종료. fetch는 필요한 disk 검사와 gguf-fetch.py 호출. units는 code/unit 설치, 포트 변경 시 restart 가능, 오래된 code 삭제. prepare는 image inspect/pull/tag/unpin 후 model fetch, unit 미설치. full은 prepare 동작 후 service 설치; proof는 health 및 reference vectors 검사, 기존 active면 유지, 새로 시작한 경우 EXIT stop 시도. uninstall은 disable --now 실패 무시, unit 삭제/reload, pending clear, 이름 기반 Docker 삭제 실패 무시, untag 및 code 삭제. 모델 및 image 본체 보존 의도. |
| lanes/install-embeddings.sh / b90e91373066a6b18764596017aa3cafad864c2b | 130-164,166-182,190-226,233-262,266-294,299-330 | clipstral과 동일 구조로 별도 코드/model/port. 차이: units-only에도 256행 unpin_stale 호출(실패 무시), 즉 Docker tag 변경 가능. full/prepare는 279-280 tag/unpin. reference vectors proof는 329-330. |
| lanes/install-ocr.sh / a43d430eeb737d4f6c5621d5261f6c4d772ebe2f | 158-186 put_code/running_code_dir/drop_old_code; 187-222 model/PDF fetch; 224-243 uninstall; 251-289 service/stage; 294-320 fetch/units; 324-349 prepare/full; 353-384 proof | stage는 지정 파일 render만. fetch는 model과 PDF wheel을 함께 준비(단순 모델 fetch가 아님). wheel 기존 marker 존재 시 skip, 신규 curl/size/SHA256 확인/zip unpack/chmod 후 기존 PDF_LIB 삭제 및 mv. units는 code/preflight/cache와 unit 설치, 포트 restart/old code 정리 가능. prepare는 image/tag/unpin 및 model/PDF, full은 service 추가. proof health/known page 검사. 제거 시 code/cache 및 unit/pending/tag, 모델 유지; cache 권한 실패는 별도 안내. |

공통 데이터 흐름: pinned repo/revision/file list → disk estimate(파일 크기 기반) → isolated Python fetch → cache; 소스 파일 → 버전별 code dir → rendered unit → unit_put → daemon-reload → 필요 시 restart. stage는 세 스크립트에서 install_service보다 앞서 종료하므로 해당 함수의 code 복사/권한 적용은 하지 않는다. 단, 호출자가 지정한 출력 경로를 쓰는 작업이며 일반 read-only 아님. 세 스크립트의 stage/fetch branch는 명시적 ARM64 gate보다 앞에 있다(clipstral/embeddings 224-250, OCR 287-311); 다른 선행 검사와 helper 동작은 별도. 공통 lanes.sh d75c47ba8ab76d76bab06bbda481a70a25d92814:629-635 beside_port_moved는 기존 port가 있고 바뀌며 active일 때 sudo restart, 실패는 안내만 한다. 따라서 units-only에도 서비스 재시작이 발생할 수 있다.

### 2. Native GPU Runtime형 3개: image / image-h3 / video

| 파일 / blob | 주요 줄 및 함수 | mode·부작용·오류 |
|---|---|---|
| lanes/install-image.sh / d1031bd5b9389fd3beb809d38b54abe897eb2a72 | 148-193 uninstall; 198-250 install_service; 291-315 room/units; 320-456 venv/source/patch/runtime; 464-485 prepare/full; 493-563 proof | units-only는 preflight 복사, unit 렌더/설치, 모델 변경 marker 제거 가능(222-225), same일 때 chmod 644. no-smoke 및 older-state이면 QWEN38_KEEPS_SERVING 미설정 시 restart(244-249), 실패 안내. prepare는 venv 생성/clear, pip upgrade/wheel, git clone/fetch/checkout/patch/overlay 및 runtime 검사 후 checkpoint 이전 종료. full은 ckpt-fetch로 weights 준비 후 service 설치. proof는 다른 active unit 이름을 기록, start/restart/health/PNG 형식·크기 확인, EXIT 복원 시도. 제거는 runtime 및 unit 정리, weights 보존. |
| lanes/install-image-h3.sh / 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4 | 181-210 uninstall; 214-246 install_service; 272-279 units; 287-417 runtime/disk/dependency; 425-467 registry/prepare/full; 472-537 proof | units-only는 runtime/weights 이전 종료, older-state 안내. prepare는 venv/pip/source/overlay 및 별도 FA4/FlashInfer 설치, 신규 FlashInfer wheel SHA 확인 및 cleanup, registry mapping 검사 후 종료. full은 model 및 text encoder fetch, unit 설치. proof는 1024 PNG 및 idle 관측, 다른 lane 재시작 시도. 제거는 runtime 및 unit, weights 유지. |
| lanes/install-video.sh / d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a | 159-197 uninstall; 207-242 install_service; 275-282 units; 289-417 runtime/disk/source/patch; 437-482 checkpoint/prepare/full; 488-585 proof | units-only는 outputs/config/preflight 및 unit 설치, runtime 전 종료. prepare는 main checkpoint를 건너뛰지만 fl2va이면 467-475 별도 Turbo adapter fetch를 시도하며 실패는 안내 후 계속. full은 variant별 allow 목록 또는 whole repo fetch, unit 설치. 모델/variant에 따라 smoke 강제 skip. proof는 health, video job poll, MP4 다운로드 및 size 검사; 생성 MP4는 남김. EXIT 다른 lane 복원 시도, 제거는 venv/source 및 pattern frame 제거, 생성 outputs/weights 보존. |

세 스크립트의 Runtime 변경은 기존 venv/source에 in-place 수행된다. venv --clear, pip upgrade, editable install, git checkout/patch 등이 개별 단계이며 실패 전 변경은 남을 수 있다. 기존 wheel/source/runtime marker 및 sanity 검사, pinned source, patch check/reverse-check, 단위별 retry는 재사용 후보이나 격리 build/promotion 및 정확한 이전 runtime 복구의 증거가 아니다. image/video의 patch reverse 실패 무시 후 fetch/checkout 분기를 포함한다. video의 adapter 선택적 실패는 base 준비와 adapter 준비를 별도 상태로 해석해야 한다.

### 3. Speech: 독립 CPU build/full install

lanes/install-speech.sh / cc87122b36745055b31595a2e0c8a0994d334783:
- 43-48 parser는 no-smoke/uninstall/help만 지원. 129-151 uninstall은 unit disable --now 실패 무시 후 삭제/reload, launcher와 unproved marker, venv/llama.cpp/server 삭제; models 보존.
- 155-183 ARM64/필수 패키지 확인, host_packages 호출 실패 무시 후 도구 재검사, disk 및 두 port 확인. host_packages 내부 변경 경계는 공통 helper 후속 확인 대상.
- 190-222 build stamp/실행 파일 존재 시 reuse; 아니면 pinned commit fetch, force checkout, 기존 build UI 삭제, CPU-only cmake build, 성공 후 stamp. 실패 전 소스/build 변경 가능.
- 225-254 venv clear/requirements SHA 기반 pip 설치 및 stamp, server 파일 교체; requirements stamp는 실제 환경 전체 무결성 증명이 아님.
- 256-291 pinned ASR/mmproj/Kokoro model/voices 다운로드, 기존 파일 SHA 검사, .part 이어받기 및 hash 검증 후 mv; HF_TOKEN은 지정 HF URL에 stdin header 사용. 279-283에서 선택하지 않은 ASR/mmproj 패턴 파일 제거가 voices fetch/voice validation보다 앞선다. 이전 model을 함께 보존하는 update 계약과 다름.
- 294-328 unit/launcher 렌더 및 적용, active/changed이면 restart, SPEECH_BOOT=1 enable --now 후 no-smoke 종료. 330-378 health, TTS/ASR round trip, EXIT 임시 파일 정리 및 필요 시 stop, unproved marker 제거. proof 실패는 설치 이전 상태로 전체 복구하지 않는다.

### 4. 관측된 위험 및 재사용 판단 (P0.4-1 소스 근거만)

- SA01-F11 (신규 소스 후보, OBSERVED_SOURCE): clipstral/embeddings:137-142 및 OCR:171-185의 old-code 정리. 전자는 installed/pending unit 문자열만 보호하며 OCR은 MainPID cmdline 기반 running dir을 추가 보호하지만 조회 실패를 빈 결과로 처리한다. grep 불일치와 읽기 실패가 동일 삭제 경로로 합쳐진다. unit 파일 교체와 실행 프로세스가 실제 사용하는 코드/공유 참조 사이의 identity 확인 필요. 실제 오삭제 재현 NOT_RUN.
- SA01-F12 (신규 소스 후보, OBSERVED_SOURCE): speech:197-220,227-253,275-291 및 image/image-h3/video in-place runtime 변경. speech의 force checkout/venv clear/기존 ASR 삭제 후 후속 다운로드 및 검증 실패 가능. 모델 보존형 uninstall과 update 중 기존 자원 제거를 구분. 단계별 실패, 기존 runtime/model 소유권, rollback 경계 추가 검토. 실제 장애 재현 NOT_RUN.
- SA01-F03/F05, SA02-F05 기존 후보 보강: proof EXIT에서 다른 lane 복원은 단일 마지막 active 이름 기록(image 493-513, H3 472-489, video 495-515), start 실패 안내, stop 실패 무시. 동시에 여러 active 또는 관측 실패 시 기존 상태 복원 보증이 아니다. no-smoke/units-only도 port 또는 older-state restart 가능. 기존 보호, pinned download, placeholder 검사, 실패 로그, 모델 및 사용자 출력 보존은 조건부 REUSE.
- SA04-F05 기존 공유 파일/삭제 경계에 old code 및 Speech 모델 교체 근거를 연결한다. OCR PDF wheel은 신규 archive hash/size 검증과 기존 marker skip을 구분하며 기존 PDF_LIB 제거 후 mv는 하나의 원자적 교체가 아니다.

이번 범위: 7/20 installer mode 내부 주요 흐름 분석. helper 전체, 환경변수 및 경로 신뢰/권한/모든 분기, 실제 시험은 미완료. 남은 13개 text engine installer 및 공통 helper, root 스크립트와 다른 SA 안전 범위를 계속 조사해야 한다. 신규 후보 ID는 상세 문서에만 보존하며 단계 6 위험 등록부는 이 세션에서 갱신하지 않는다. P0.4-1 OPEN / IN_PROGRESS.

## 2026-12-12 / P0.4-1 보완 C2: 나머지 13개 엔진 Lane Installer의 mode 내부 흐름
검토 입력 23604a99e945d5fcfda119813b6de7e437961ed0, CI 48931809717 SUCCESS. C1의 7개와 합쳐 20/20 installer의 주요 mode 내부 변경·실패·복구 경계 정적 검토. 모든 helper 및 모든 환경/예외 분기의 종결은 아님. 기존 C1의 사용자 범위 제한 유지: P0.4-1 상세 분석 및 인수인계만, 위험 등록부/단계 2~8 판정/제품/운영 변경 금지.

### 1. vLLM 계열 6개
| 파일 / 실제 blob SHA | 주요 줄 및 호출 | mode별 실제 동작 |
|---|---|---|
| lanes/install-flash-local.sh / be99cb7a26c2a3953b51efa677df41952a338731 | 150-225 MTP/uninstall/PLE choice; 285-434 template/context/YaRN/table; 439-551 service/room/stage/full/proof | --room은 table room helper를 호출하지만 211-225의 explicit PLE choice 쓰기/삭제가 선행 가능. stage는 template, cache에 index가 있으면 MTP 누락 시 fetch, table copy, cache mkdir 및 helper/seccomp 설치 후 render. units는 table mounts 및 cached template, service 설치, prepare는 image pull/tag/unpin과 요청한 1m 확인/선택 기록 후 종료. full은 table room→model fetch→MTP→template→table copy→unit→선택 proof. uninstall은 unit/client/runtime 정리 및 pin untag, context/template/effort/PLE choice 제거, Ornith unit 존재 시 seccomp 유지, marker 기반 table 복사본 제거. |
| lanes/install-kolibri.sh / c9b88f9e8459c88b762b4b386a3d0954041c0cd9 | 109-120 variant/wheel name; 141-171 uninstall/service; 174-233 units/build/prepare/full/proof | units는 공통 service 파일과 unit 설치 후 lane_prune_images까지 호출(166). prepare는 local image inspect 또는 base pull, mktemp wheel download+SHA256, plugin entrypoint 검증을 포함한 Docker build 및 tmp cleanup; checkpoint 이전 종료. full은 model fetch/서비스/proof. uninstall은 unit/client/cache/local image 정리, base와 weights 보존 의도. |
| lanes/install-lfm3.sh / d8142443b9eb41e8369320ffd72cff5fd8932ab7 | 104-111 uninstall; 115-151 render/service/stage; 155-196 preflight/full | stage는 cache mkdir 및 지정 출력 render. units는 service 파일 및 engine-secrets.sh YAML 생성/실패 거부 후 unit 적용. prepare는 image/tag/unpin만, full은 pinned model fetch/service/proof. 제거는 공통 vLLM helper. |
| lanes/install-nemotron.sh / e9f40e5c7109a7ac0ac2e70a550dee18896f2667 | 103 wheel name; 128-135 uninstall; 140-159 service; 162-219 units/build/prepare/full/proof | units와 full의 service는 공유 qwen38-nemotron repository image prune 호출(154). prepare는 existing local tag inspect 또는 base pull, b12x wheel SHA 검증/Docker build와 version 검사, tmp cleanup. full은 model/draft fetch 및 service/proof. uninstall은 공유 image repo에 대해 helper 호출. |
| lanes/install-nemotron-super.sh / 72bda7a208e9f338c30ef0fd0d9add8700478fb5 | 93-114 eval/pin import; 119-126 uninstall; 131-145 service; 153-191 modes | sibling installer에서 grep한 assignment를 eval, 동일 local tag 산출. units도 공유 repo prune 호출. prepare에서 local tag 없으면 install-nemotron.sh --prepare 실행 후 기대 tag inspect 재확인. full은 별도 model/draft fetch, service/proof. uninstall은 같은 image repo를 정리하되 별도 cache와 모델. |
| lanes/install-ornith-122b.sh / b4b8d91786ab806ee402d184b3032453bd196185 | 95-119 sibling pin/uninstall; 123-182 render/template/stage; 186-228 units/full | Flash-Local에서 image assignment eval. stage는 template patch 및 cache/seccomp 생성 후 render. units는 cached template patch 후 service; prepare는 공유 digest pull/tag/unpin, full은 model fetch+template+service/proof. uninstall은 자체 unit/client/cache/tag 및 template 정리, Flash-Local unit이 존재하면 공유 seccomp 보존. |

Flash-Local 세부 오류 분류(동일 blob): 313-342 config.json 없음(stage rc1, 그 외 rc2), RoPE 불일치 rc3, 다른 실패 rc1; 성공 시 override .new 후 replace. 406-434 explicit 1m 요청과 과거 선택의 거부/기본 window fallback을 구분, render 후 keep_choice. 344-398 table copy 실패 die, mounts rc2는 비어 있음, 기타 오류는 named+installed unit 비교를 거쳐 기존 mount 유지 또는 cache disk 사용. 162-199 uninstall은 installed bind 목록/저장 choice/default dir에서 marker가 있는 디렉터리를 선택, 64 hex 파일명과 .part 삭제 후 marker/rmdir. 정적 path/marker 근거이지 실제 소유권 증명은 아님. ple-table.py/flash-local-files.sh 전체는 후속 단계 1 분석 대상.

### 2. SGLang 계열 3개
| 파일 / 실제 blob SHA | 주요 줄 | mode별 실제 동작 |
|---|---|---|
| lanes/install-inkling.sh / 440d5ace725a568670c6a8195d0d388bed6e93b1 | 102-107,111-152,156-197 | uninstall unit/client/slane runtime; stage cache mkdir+render; units slane service 파일+unit; prepare image/tag/unpin; full pinned model fetch(144), service, reply/tool proof. |
| lanes/install-lfm25.sh / 68062cf847b6d71e3c7598b944a5dc25a43aa6ca | 106-111,115-154,158-199 | 동일 mode 구조, full은 model/draft 각각 pin fetch(145-146). partial download는 남을 수 있음. |
| lanes/install-qwen4-35b.sh / 6c3be59143b9e2eb4c67b731ba46ec23bde557be | 134,149-154,158-204,208-249 | target 선택 검증, stage cache 생성 및 slane_start_file(202)로 공통 start script도 변경 후 render. units/full service helper와 start.sh/.py 의존성 추적. prepare image/tag/unpin; full model/draft pin fetch. uninstall 3 repo 보존 안내 및 slane cleanup. |

### 3. llama.cpp 계열 2개
| 파일 / 실제 blob SHA | 주요 줄 | mode별 실제 동작 |
|---|---|---|
| lanes/install-flash-unsloth.sh / 679fd52e4d775f73f0c9afb18c3fc5a1b885e236 | 243-305 target/context/uninstall; 310-357 render/service; 366-442 fetch/stage/units/prepare/full | render에서 slot/context/load/YaRN/KV 및 shared-window 거부, keep_choice. fetch는 model parts와 draft disk 검사 및 llane_fetch. stage는 chat template patch 및 공통 file checker 없으면 설치 후 render. units cached template, service; prepare image/tag/unpin 및 선택 기록. full fetch/model template/service/proof. uninstall unit/client/runtime/template/context choice, weights 보존. |
| lanes/install-transcribe.sh / 36f8b7e9c6952558993b0598a4966aae906fb7da | 113-140 bind/cache/uninstall; 145-200 service/fetch/stage; 204-319 units/prepare/full/proof | fetch GGUF/mmproj, stage checker 설치 가능 및 render, units 공통 파일+직접 unit_put/reload. prepare image/tag/unpin. full 두 파일 fetch/service; 자체 proof health/restart count, auth audio transcription, 응답 단어 검사 및 journal API key 검색. EXIT 다른 active lane 복원 시도/임시 파일 정리. 제거 공통 unit/runtime helper 및 모델 보존. |

### 4. TensorFold 계열 2개
| 파일 / 실제 blob SHA | 주요 줄 | mode별 실제 동작 |
|---|---|---|
| lanes/install-cyber-frost-35b.sh / 1ea5bf531b991a6b544932bcbf0fd8f256664dd4 | 171-194 uninstall/service; 197-215 fetch/stage; 219-264 units/prepare/full | fetch disk 검사+tlane_fetch_all(model/draft/tokenizer); stage는 view 교체+file checker 설치+render. units service files/unit 적용만; prepare published digest gate→pull/tag/unpin; full fetch/view/service/proof. uninstall unit/client/runtime view/공유 checker/tag 정리, weights 유지. |
| lanes/install-qwen4-35b-fp8.sh / 83768b343d0d7f99e26b1356e551259fdd23baf0 | 171-194,197-215,219-264 | 동일 flow, 별도 model/draft pins와 tokenizer 선택. full/view와 stage 모두 기존 view 변경. 제거는 지정 model/draft, tokenizer는 helper의 공통 참조 범위 추가 검토. |

### 5. 공통 helper 실제 경계 및 실패·복구
- vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a:39-46 port/cache/bind 상속 및 숫자 검사; 51-64 unit 제거/boot 복원; 70-142 provider 제거/default 변경/compaction/Pi·OMP 생성 및 config 변화 시 agent restart, 일부 실패는 안내; 146-168 container 이름 제거 실패 무시, image prune/cache rm(필요 시 sudo), 다른 installed vLLM unit 존재 시 auth 공유 파일 보존, model 보존; 175-208 preflight/secrets/auth 복사 및 template patch; 278-329 ARM64/docker/key/file 검사 및 disk estimate, units disk 검사 우회, prepare weights need=0, Docker inspect 기반 image need; 339-352 host-network fetch, HF token env, user mapping, cache writable; 362-455 proof 및 복원. 기존 B의 215-275 unit 적용 근거와 연결.
- lanes.sh / d75c47ba8ab76d76bab06bbda481a70a25d92814:661-672 lane_prune_images는 installed unit 문자열 일치로 image 보호, 그 외 docker rmi; Docker 목록/grep 오류와 참조 부재 구별 없음. 718-787 pin_tag/ unpin_stale/ pin_untag: digest tag, active/existing container ancestor 체크 및 다른 installed unit digest 기반 재태깅 보호. 관측 실패는 일부 empty와 동일 처리. tag 제거와 대체 tag 생성은 별개 단계. 실제 참조/소유권 경쟁 확인 필요.
- tensorfold-lane.sh / 4d1eb15a7150aca97403fdeea413c456ddee2949:39-46 digest 형식 gate; 51-83 blob/path, size 기반 missing, gguf-fetch; 97-131 view symlink는 readlink -f/size 확인 후 new 디렉터리에 생성, 기존 view→.old, .new→view, .old 삭제; 135-144 blob dirs는 view 또는 repo blob 경로; 180-195 model/draft/tokenizer fetch/service 파일; 201-217 제거/공유 checker 검색. B의 render/mount 근거와 연결.
- 공통 proof는 installed LANE_FILES 존재를 요구하고 이전 active lane 마지막 하나를 기록, sudo start/restart, health/NRestarts, reply/tool parse, journal key 검사. EXIT는 이전 lane start 시도, 실패 안내, stop 실패 무시. 건강성/소유권/이전 generation 복원 수용은 별도. Transcribe 자체 proof도 같은 복원 구조.

### 6. 신규 소스 후보 및 기존 근거 보강 (P0.4-1 한정)
- SA01-F13 (OBSERVED_SOURCE / 후보): Flash-Local 211-225,473-492에서 --room에도 choice 변경 가능, --stage가 MTP fetch/PLE copy/helper 생성 및 context 기록까지 수행한다. Qwen4 start script 및 TensorFold view 변경과 함께 staging을 read-only 또는 독립 transaction으로 분류할 수 없다. 실제 변경 재현 NOT_RUN.
- SA01-F14 (OBSERVED_SOURCE / 후보): TensorFold helper 107-131의 view swap에서 기존 view가 .old로 이동한 후 .new 승격 실패/중단 시 기존 canonical path가 없을 수 있다. .old는 다음 호출에서 먼저 제거된다. 고정 staging 이름, symlink target size만 확인하는 view_add 및 다중 파일 교체의 identity/회수/복구 경계를 분리. 기존 digest 기반 fetch 및 완전한 .new 구성 후 교체 시도는 조건부 REUSE. 실제 장애/경합 NOT_RUN.
- SA04-F05/SA05-F03 기존 근거 보강: 공유 seccomp/auth/checker 및 image/tag 삭제 보호는 installed unit 문자열/존재와 일부 container 조회에 의존, pending/실제 실행/외부 소유자 및 조회 UNKNOWN의 전수 확인은 미완료. Kolibri/Nemotron/Super units-only도 prune 호출. Flash-Local marker 기반 table 삭제의 실제 root/owner/참조 확인 필요. 기존 shared protection 보존.
- SA02-F05/SA01-F03 기존 근거 보강: proof 및 uninstall에서 이전 boot/active 복원과 실패 처리가 실제 serving recovery를 보장하지 않으며 agent config 재생성/restart와 서비스 변경도 별개 결과. no-smoke는 proof만 생략. 
- SA05-F02/F08 기존 권한/변경 경계 보강: sibling assignment eval(Nemotron-Super:93, Ornith:95), stage file render와 shared script 변경, YAML credential 생성 및 sudo install/reload/agent restart가 연결된다. 신뢰된 checkout 전제와 실제 입력 검증을 분리한다.

C1+C2 합계 20/20 주요 installer mode 내부 경계 기록 완료(정적 분석 하위 체크포인트만). 전체 SA-01/02 REVIEWED 아님. 다음은 공통 helper/patch/fetch/PLE/file-checker 내부 전수 및 root install/get/uninstall/switch 전체 분기, SA-04/05/06/09 누락 안전 범위. 신규 후보는 상세 문서만 기록하고 위험 등록부 미변경. 실제 build/fetch/install/delete/서비스/부하 NOT_RUN. P0.4-1 OPEN.
