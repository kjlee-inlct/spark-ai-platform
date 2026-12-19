# Lane contract map — P0.6-3

P0.6-3 부분 진행: 입력 7d1641e1ad38e40a623d27856b189173b46e2e52, platform-ci 49216349585 SUCCESS. Registry 22/22 Lane의 unit/installer 경로 존재 및 blob, 29개 고유 switch target, engine/kind/port/served/provider/b12x/fits_64 선언을 LANE-CONTRACT-MAP에 연결했다. GPU switch 18, GPU side-service 1, CPU side-service 3. 실제 template/target별 세부 실행 인자 및 resource 계약 대조 남음. P0.6 2/7 유지, 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 입력 및 범위
고정 head 7d1641e1ad38e40a623d27856b189173b46e2e52; registry blob 2359d5456e19f589bab3fd5ccf46c2060ee0772a. [registry 원본](https://github.com/kjlee-inlct/spark-ai-platform/blob/7d1641e1ad38e40a623d27856b189173b46e2e52/lanes/lane_registry.py). Registry는 런타임 권위가 아니라 선언 인벤토리이다. JavaScript로 정적 dictionary 선언을 추출해 22개 고유 ID, 29개 고유 target 및 각 unit/installer 존재를 비절단 tree와 대조했다. Python import 및 설치/실행 없음. [SA-03](source-analysis/SA-03-ENGINE-ADAPTERS.md), [SA-07](source-analysis/SA-07-REGISTRY-RECIPES.md), [SA-11](source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md), [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md), [20개 installer 분석](source-analysis/SA-01-INSTALL-UPDATE-02-LANE-INSTALLERS.md). 문서의 21개 Lane 표기는 역사적 설명이며 현재 registry 22개와 동일 집계로 취급하지 않는다.

## 전체 Lane 선언 지도

| Lane ID | engine | kind | 실행 그룹 | port | switch targets | 64GB 선언 | b12x |
|---|---|---|---|---|---|---|---|
| 27b | sglang | text | GPU switch | 30000 | stock, uncensored, fp8, uncensored-fp8, arete, daisyrose | True (제외: fp8, uncensored-fp8) | False |
| flash | sglang | text | GPU switch | 30000 | flash, flash-nvda, flash-uncensored | False | False |
| image | diffusion | image | GPU switch | 30020 | image, image-turbo | False | False |
| video | diffusion | video | GPU switch | 30022 | video | False | False |
| kolibri | vllm | text | GPU switch | 30000 | kolibri, kolibri-nvfp4 | False | False |
| nemotron | vllm | text | GPU switch | 30000 | nemotron | True | True |
| nemotron-super | vllm | text | GPU switch | 30000 | nemotron-super | False | True |
| flash-local | vllm | text | GPU switch | 30000 | flash-local | False | True |
| ornith-122b | vllm | text | GPU switch | 30000 | ornith-122b | False | True |
| flash-unsloth | llamacpp | text | GPU switch | 30000 | flash-unsloth, flash-unsloth-iq3 | False | False |
| image-h3 | diffusion | image | GPU switch | 30026 | image-h3 | False | False |
| transcribe | llamacpp | transcribe | GPU switch | 30036 | transcribe | False | False |
| lfm25 | sglang | text | GPU switch | 30000 | lfm25 | False | False |
| lfm3 | vllm | text | GPU switch | 30000 | lfm3 | False | False |
| inkling | sglang | text | GPU switch | 30000 | inkling | False | False |
| qwen4-35b | sglang | text | GPU switch | 30000 | qwen4-35b, qwen4-35b-uncensored | False | False |
| qwen4-35b-fp8 | tensorfold | text | GPU switch | 30000 | qwen4-35b-fp8 | False | False |
| cyber-frost-35b | tensorfold | text | GPU switch | 30000 | cyber-frost-35b | False | False |
| embeddings | torch | embed | CPU side-service | 30028 | 없음 | False | False |
| clipstral | torch | embed | CPU side-service | 30030 | 없음 | False | False |
| ocr | sglang | ocr | GPU side-service | 30032, 30034 | 없음 | False | False |
| speech | own | speech | CPU side-service | 30024, 30025 | 없음 | True | False |

fits_64는 기존 boxmem 선언이며 실제 메모리 수용 보증이 아니다. False도 물리적으로 실행 불가능이라는 뜻으로 승격하지 않는다. 30000 공유 텍스트 port는 동시에 모든 Lane을 실행할 수 있다는 뜻이 아니다. GPU side-service OCR은 별도 resource share 및 front/engine port를 사용하며 switch target 없음. CPU side-service도 자원과 소유권 계약 적용 대상. speech flags=False는 별도 설치 경로이지 서비스 비활성 보증 아님.

## 실행·설치 출처 연결

| Lane ID | unit template (systemd/) | blob | installer | blob |
|---|---|---|---|---|
| 27b | qwen38-sglang.service.template | 8def25df64d5b5d9a3f0b2c32ed69de98c0a6305 | install.sh | 392533e641cc49e04a7970b43ee2d03f89946a2a |
| flash | qwen38-flash.service.template | b4fc6c695ac07c0d2141a51fa8ab772beff2d928 | install.sh | 392533e641cc49e04a7970b43ee2d03f89946a2a |
| image | qwen38-image.service.template | 190e5e1184097ade8c7d4b312f3252eae27be99d | lanes/install-image.sh | d1031bd5b9389fd3beb809d38b54abe897eb2a72 |
| video | qwen38-video.service.template | 234bcbd6b1631034d8aac7ba9e707349c477a63d | lanes/install-video.sh | d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a |
| kolibri | qwen38-kolibri.service.template | f698036762ea7cf7dfb7d8b3095c54e5ed1db59e | lanes/install-kolibri.sh | c9b88f9e8459c88b762b4b386a3d0954041c0cd9 |
| nemotron | qwen38-nemotron.service.template | 956cef503e58d0ce96811477c06e371326aa4d76 | lanes/install-nemotron.sh | e9f40e5c7109a7ac0ac2e70a550dee18896f2667 |
| nemotron-super | qwen38-nemotron-super.service.template | 6e7923f6bc08fe8328c2c7688fa0970313e45789 | lanes/install-nemotron-super.sh | 72bda7a208e9f338c30ef0fd0d9add8700478fb5 |
| flash-local | qwen38-flash-local.service.template | b99527a37efde5ff4ab83863289b876ca0ed0b90 | lanes/install-flash-local.sh | be99cb7a26c2a3953b51efa677df41952a338731 |
| ornith-122b | qwen38-ornith-122b.service.template | 05d5bd59cfbd8a02048006f30fa290e059f7f707 | lanes/install-ornith-122b.sh | b4b8d91786ab806ee402d184b3032453bd196185 |
| flash-unsloth | qwen38-flash-unsloth.service.template | b9303893feb06e2b84dc6e76bb8b1c58f04a0115 | lanes/install-flash-unsloth.sh | 679fd52e4d775f73f0c9afb18c3fc5a1b885e236 |
| image-h3 | qwen38-image-h3.service.template | 46f84116588c998567ba1e2069d72d93b6392c42 | lanes/install-image-h3.sh | 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4 |
| transcribe | qwen38-transcribe.service.template | 2fdc634cb6a58e0d4e580a6394ca1705c338f987 | lanes/install-transcribe.sh | 36f8b7e9c6952558993b0598a4966aae906fb7da |
| lfm25 | qwen38-lfm25.service.template | 4c678025d17b63623206ada21ce7a714fdf66629 | lanes/install-lfm25.sh | 68062cf847b6d71e3c7598b944a5dc25a43aa6ca |
| lfm3 | qwen38-lfm3.service.template | 31e4366bc058d0587da18f5481615b11adf1e866 | lanes/install-lfm3.sh | d8142443b9eb41e8369320ffd72cff5fd8932ab7 |
| inkling | qwen38-inkling.service.template | 6c2b84d970ecb5ea48a41d5b5e8f418aecba9b86 | lanes/install-inkling.sh | 440d5ace725a568670c6a8195d0d388bed6e93b1 |
| qwen4-35b | qwen38-qwen4-35b.service.template | e4ffd2233dff465e2cfbdb111779a11b992d8ab5 | lanes/install-qwen4-35b.sh | 6c3be59143b9e2eb4c67b731ba46ec23bde557be |
| qwen4-35b-fp8 | qwen38-qwen4-35b-fp8.service.template | 7360c4fafec086abb89311ed579783d6f186620f | lanes/install-qwen4-35b-fp8.sh | 83768b343d0d7f99e26b1356e551259fdd23baf0 |
| cyber-frost-35b | qwen38-cyber-frost-35b.service.template | b3b54dd1c24aed57ddec231b805f1d2ec1cb425e | lanes/install-cyber-frost-35b.sh | 1ea5bf531b991a6b544932bcbf0fd8f256664dd4 |
| embeddings | qwen38-embed.service.template | bcdecb07a32ee27391dbda9c4e435902135e7eef | lanes/install-embeddings.sh | b90e91373066a6b18764596017aa3cafad864c2b |
| clipstral | qwen38-clipstral.service.template | 9c45d33a6186c72b8ef9512ca92fde601ede96c7 | lanes/install-clipstral.sh | 561f3c13cc5486bb9e998b8f0cf2c20b6a84a5c5 |
| ocr | qwen38-ocr.service.template | a6dd18a4ad53901448e69246982d6fe2d8be97e2 | lanes/install-ocr.sh | a43d430eeb737d4f6c5621d5261f6c4d772ebe2f |
| speech | qwen38-speech.service.template | ec2efc7b8f8cb74dcf78bd929e17499ee2fcf49c | lanes/install-speech.sh | cc87122b36745055b31595a2e0c8a0994d334783 |

22/22 선언의 unit 및 installer tree 경로 존재. 20개 개별 installer와 2개 root 설치 Lane. SGLang 27B 추가 1m/64 template, Flash 및 Speech launcher, keepalive는 별도 보조 template이며 추가 Lane ID로 세지 않는다. 실제 unit 내용/target 설정은 다음 대조에서 검증한다.

## 클라이언트 및 기능 식별자

| Lane ID | served (registry) | provider (registry) | flags |
|---|---|---|---|
| 27b | qwen3.8-27b | qwen38 | True |
| flash | qwen3.8-flash-next | flashnext | True |
| image | — | — | True |
| video | — | — | True |
| kolibri | kolibri-1 | kolibri | True |
| nemotron | nemotron-3.5-bolt | nemotron | True |
| nemotron-super | nemotron-3.5-super-vl | nemotron-super | True |
| flash-local | qwen3.8-flash-next-fp4 | flash-local | True |
| ornith-122b | ornith-1.5-122b | ornith-122b | True |
| flash-unsloth | qwen3.8-flash-next-unsloth | flash-unsloth | True |
| image-h3 | — | — | True |
| transcribe | — | — | True |
| lfm25 | lfm2.5-24b-a2b | lfm25 | True |
| lfm3 | lfm3-1.7b | lfm3 | True |
| inkling | inkling-2-mini | inkling | True |
| qwen4-35b | qwen4-35b-a3b | qwen4-35b | True |
| qwen4-35b-fp8 | qwen4-35b-a3b-fp8 | qwen4-35b-fp8 | True |
| cyber-frost-35b | cyber-frost-35b-fp8 | cyber-frost-35b | True |
| embeddings | — | — | True |
| clipstral | — | — | True |
| ocr | — | — | True |
| speech | — | — | False |

—는 선언 None이며 endpoint 미지원 또는 실제 served alias 부재를 단정하지 않는다. embedding/OCR/transcribe/speech는 별도 protocol capability로 모델링한다. Recipe의 immutable identity, model/draft/tokenizer revision 및 실제 artifact는 별도 G1~G8 게이트 유지.

## 엔진별 기존 계약 입력 (SA-03 및 installer 근거)

| engine | 기존 실행/준비 경계 | Adapter 입력 |
|---|---|---|
| sglang | Docker, native auth, root 설치/별도 patch, OCR front | structured plan, model/draft/tokenizer 및 side-service 구분 |
| vllm | Docker, engine secrets, plugin/b12x, Flash-Local PLE/table | image identity, typed resource/PLE, auth, prepare와 observe 분리 |
| llamacpp | Docker, GGUF parts/mmproj, alias 및 context | quant/file pins, audio와 text capability 구분 |
| tensorfold | Docker, model/draft/tokenizer symlink view | view generation, RO blob mounts, source/hash/ownership |
| diffusion | lane별 venv, image/video 별도 port | wheel/venv/model identity, GPU lease 및 종료 timeout |
| torch | CPU embedding 서비스 | CPU/memory/port 및 service identity |
| own | CPU speech launcher, ASR/TTS 구성 | 프로세스 그룹/별도 ports 및 side-service ownership |

## 이전 재개 위치 (이력 보존)
P0.6-3 OPEN, 2/7 유지. 다음은 이 표를 기준으로 실제 unit template 및 target별 root/installer 설정의 실행 인자, preflight/stop, model/draft/PLE·resource 특성을 대조한다. 이전 SA-01/05 근거를 재사용하고 누락·UNKNOWN을 명시한다. 단계 4~7 및 P0.8 TODO 유지. 신규 코드·fixture·실제 DGX 실행 없음.

## 최신 수용
P0.6-3 DONE (정적 실행/자원 매핑 범위): 입력 45690edb075f013e617948ff8a19ef7eef2faaa6, platform-ci 49224057018 SUCCESS. 22개 Lane unit 본문 및 추가 template/launcher 4개 선별 조회, 29/29 switch target의 registry 지도·boxmem·switch parser 일치, 64GB 허용 Lane 3개 및 heavy target 2개 제한 확인. 실행 인자·preflight·stop·engine별 자원 계약 및 UNKNOWN 기록. P0.6 3/7, 다음 P0.6-4 호환 Adapter 및 중복 제어 경로. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.
[실행·자원 상세 및 정적 수용](LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md). 위 부분 진행 기록은 조사 이력으로 보존한다.

## P0.6-4 연계
P0.6-4 DONE (정적 호환 Adapter·중복 제어 경로 식별): 입력 c99998eca7da86e390b4ef5636741a964e0fe995, platform-ci 49224497604 SUCCESS. 22/22 Lane을 8개 Adapter 군에 연결, 12개 주요 제어 경로군 및 목표 권한·위험·후속 책임 기록. 기존 명시 path/blob 43/43 일치. P0.6 4/7, 다음 P0.6-5 ADR 4종 상세 작성·수용. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.
[호환 Adapter 및 중복 제어 경로 상세](LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md). 단계 3 지도와 정적 수용 근거 유지.

## P0.6-6 연계
[Migration/rollback 설계](../plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md): 22 Lane/29 target, CA/CD 및 기존 동작을 단계별 이관·복귀 조건으로 연결. 실제 전환 NOT_RUN; 기존 지도/권리/위험 판정 유지.

2026-12-19 P1.3 [최종 소스 검토](../evidence/P1.3/2026-12-19-SOURCE-REVIEW.md): 22 Lane/29 targets/8 CA, 18 GPU switch/1 OCR/3 CPU side, root/builtin 9/9 exact. 기존 CD01~12 및 권한 경로 변경 없음. CA01/02/03 제한된 합성 Recipe→typed Plan/관측만, CA03 audio 및 CA04~08 read-only/typed UNKNOWN/UNSUPPORTED. 실제 rendered unit/port/prepare/dispatch 및 운영 자원·권리 미검증. CI 50451501706 SUCCESS, SOURCE_VERIFIED/TEST_DEFERRED.
