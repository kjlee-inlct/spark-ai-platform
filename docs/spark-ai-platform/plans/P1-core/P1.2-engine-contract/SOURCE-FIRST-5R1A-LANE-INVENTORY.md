# 5R-1A — 기존 Lane/등록·호환 자산 및 최신 원본 변화

2026-12-18 KST / SOURCE_ONLY / 입력 8be8d2f9e15f5a400b28596a30b4a54f861aac22; Alzeo 계승 d4d82c196e378133670f1c8825537845974c0ce5. [5R](SOURCE-FIRST-REASSESSMENT.md), [CA 지도](../../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [SA-03](../../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md), [SA-07](../../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md), [D-03](../../../research/decisions/SOURCE-REUSE-CANDIDATES.md). 제품/시험 코드 변경 및 실행 없음. 5R-1 부분 A만 수행.

## 1. 계승된 실제 자산의 확인
GitHub recursive tree 두 개(현재와 계승 기준선), truncated=false. 대상 필터: lanes/lane_registry, boxmem, engine-inputs, ckpt-fetch, gguf-fetch, install-*, 4개 engine helper; dashboard/recipes, registry, engines, lifecycle; systemd/qwen38*; root install.sh, switch-model.sh; servers/keepalive-proxy, pplx-server, clipstral-server, ocr-server, speech-server; tests/test_lane_registry.py. 현재 tree 68개 해당 blob 모두 계승 기준선과 SAME_BLOB(68/68). 이는 선택된 파일 보존 확인이지 현재 실행/안전 인증 아님. 전체 Git 이력/원본 최신 delta/모든 caller의 동일성을 주장하지 않는다.

[lanes/lane_registry.py 고정 소스](https://github.com/kjlee-inlct/spark-ai-platform/blob/8be8d2f9e15f5a400b28596a30b4a54f861aac22/lanes/lane_registry.py) blob 2359d5456e19f589bab3fd5ccf46c2060ee0772a, L15~213. JS 정적 선언 추출: 22개 Lane, 29개 target, 중복 target 0. 실제 모듈 import/실행 없음. TEXT_PORT=30000(L18), Lane/target 순서 보존. 다음 표는 기존 CA 지도와 대조한 전수 선언이며 별도 신규 authoritative registry가 아니다.

| CA | Lane | family/kind | switch target | 선언 port | installer | unit |
|---|---|---|---|---|---|---|
| CA01 | 27b | sglang/text | stock, uncensored, fp8, uncensored-fp8, arete, daisyrose | 30000 | install.sh | qwen38-sglang.service |
| CA01 | flash | sglang/text | flash, flash-nvda, flash-uncensored | 30000 | install.sh | qwen38-flash.service |
| CA05 | image | diffusion/image | image, image-turbo | 30020 | lanes/install-image.sh | qwen38-image.service |
| CA05 | video | diffusion/video | video | 30022 | lanes/install-video.sh | qwen38-video.service |
| CA02 | kolibri | vllm/text | kolibri, kolibri-nvfp4 | 30000 | lanes/install-kolibri.sh | qwen38-kolibri.service |
| CA02 | nemotron | vllm/text | nemotron | 30000 | lanes/install-nemotron.sh | qwen38-nemotron.service |
| CA02 | nemotron-super | vllm/text | nemotron-super | 30000 | lanes/install-nemotron-super.sh | qwen38-nemotron-super.service |
| CA02 | flash-local | vllm/text | flash-local | 30000 | lanes/install-flash-local.sh | qwen38-flash-local.service |
| CA02 | ornith-122b | vllm/text | ornith-122b | 30000 | lanes/install-ornith-122b.sh | qwen38-ornith-122b.service |
| CA03 | flash-unsloth | llamacpp/text | flash-unsloth, flash-unsloth-iq3 | 30000 | lanes/install-flash-unsloth.sh | qwen38-flash-unsloth.service |
| CA05 | image-h3 | diffusion/image | image-h3 | 30026 | lanes/install-image-h3.sh | qwen38-image-h3.service |
| CA03 | transcribe | llamacpp/transcribe | transcribe | 30036 | lanes/install-transcribe.sh | qwen38-transcribe.service |
| CA01 | lfm25 | sglang/text | lfm25 | 30000 | lanes/install-lfm25.sh | qwen38-lfm25.service |
| CA02 | lfm3 | vllm/text | lfm3 | 30000 | lanes/install-lfm3.sh | qwen38-lfm3.service |
| CA01 | inkling | sglang/text | inkling | 30000 | lanes/install-inkling.sh | qwen38-inkling.service |
| CA01 | qwen4-35b | sglang/text | qwen4-35b, qwen4-35b-uncensored | 30000 | lanes/install-qwen4-35b.sh | qwen38-qwen4-35b.service |
| CA04 | qwen4-35b-fp8 | tensorfold/text | qwen4-35b-fp8 | 30000 | lanes/install-qwen4-35b-fp8.sh | qwen38-qwen4-35b-fp8.service |
| CA04 | cyber-frost-35b | tensorfold/text | cyber-frost-35b | 30000 | lanes/install-cyber-frost-35b.sh | qwen38-cyber-frost-35b.service |
| CA06 | embeddings | torch/embed | — | 30028 | lanes/install-embeddings.sh | qwen38-embed.service |
| CA06 | clipstral | torch/embed | — | 30030 | lanes/install-clipstral.sh | qwen38-clipstral.service |
| CA07 | ocr | sglang/ocr | — | 30032, 30034 | lanes/install-ocr.sh | qwen38-ocr.service |
| CA08 | speech | own/speech | — | 30024, 30025 | lanes/install-speech.sh | qwen38-speech.service |

4 side Lane은 switch target 없음(embeddings, clipstral, ocr, speech). transcribe는 GPU 교대 대상이지만 text가 아니며 30036. speech flags=False의 기존 의미는 유지. GPU OCR은 병행 가능성의 선언일 뿐 실제 admission 보증 아님. 모든 값은 선언이며 observed endpoint/readiness/pin/owner와 구분한다.

## 2. 기존 등록과 신규 구현의 책임 판단 (부분)
| 기능 | 직접 읽은 소스 / 범위 | 판정 및 최소 연결 |
|---|---|---|
| Lane/target 선언 | lanes/lane_registry.py L2~14, L18~47, L47~213: 단일 정적 표, runtime에서 읽지 않는 초기 factory 단계라고 명시 | KEEP/REUSE. 기존 공개 ID와 표를 원본으로 사용. 새 PluginCatalog를 Lane 목록/target 데이터의 두 번째 원천으로 만들지 않음. P1.3 read-only projection은 기존 선언을 직접 소비할 안전 경계를 검토. 정적 파서 신규 구현 필요성은 기존 테스트의 parser와 비교 후 결정. |
| 기존 drift 검사 | [tests/test_lane_registry.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/8be8d2f9e15f5a400b28596a30b4a54f861aac22/tests/test_lane_registry.py) blob 875251e11333786589b94d1f236deafc9a4a88c6 L2~23,42~59,480~596,1871~1904: source 기반 파생 표 및 빈/누락/예외 검증 | REUSE/EXTEND 후보. 기존 시험은 이미 install/switch/units/proxy/providers/cockpit/sudoers/CI 등 분산 표를 대조. 내부에 module load/선택 함수 실행이 있어 production parser로 무조건 복사 금지. 안전 격리/명령 검토 후 기존 시험 활용, 22/29 유지 및 신규 Lane delta 분리. |
| HW class/target | lanes/boxmem.py blob 510af274be3da0048c212d9b0c6d81d41d958f26 L46~74,83~114: LANES/TARGETS, fits/target_fits | REUSE/ADAPT 후보. 기존 64GB class/heavy-target 판단 보존, P2 measured admission과 구분. 새 자원 manager에 기존 표 중복 하드코딩 금지. |
| 기존 Recipe | dashboard/recipes.py blob 8b76892e26c1f36a56c33ddb992df54b184cc5cb L18~19,152~155,156~350,351~445,446~532: 2 Lane/1 family, 9 builtins, parse/validate/drift/presence/load | REUSE/EXTEND 후보. 원본 27b/flash recipe/profile/flag/pin을 변환/호환 입력으로 삼고 strict P1.1 schema/immutable evidence는 신뢰 경계 보강으로 검토. 기존 raw flag/trust-remote-code 허용을 신규 실행권한으로 승격 금지. 실제 caller/변환 및 원본 parser 재사용 가능성 5R-1B. |
| 기존 모델/이미지 registry | dashboard/registry.py blob 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 L113~307,637~696: pin/cache/image/safetensors/GGUF completeness/hash verdict | REUSE/REFACTOR 후보. 존재/partial/complete와 P1.1 strict manifest/stream hash 분리. 별도 format registry 필요성은 기존 ckpt-fetch/gguf-fetch 검토 후 판정; 삭제/실제 I/O는 P2/P5 및 권한. |
| 기존 Engine UI 및 이미지 pin | dashboard/engines.py blob c5350b68f5d2102b1e9faa10d7126a862c3a6746 L23~,146~: label/page_table/runs_pin | KEEP/EXTEND 후보. UI/public identity·기존 image pin 표 보존. Plugin catalog는 UI 목록/실제 installed 상태와 동일시 금지. |
| 신규 PluginCatalog | engines/registry.py blob b35f19841400042618d5f7e06995da8ad43adc45 L24~148: versioned factory/validator 및 lifecycle 선택 | REVIEW/CHANGE_REQUIRED. 역할 자체(등록된 typed adapter 선택)는 기존 Lane/recipe 선언과 다름. 기존 lane→engine descriptor 연결이 없어 실제 원본 확장성 미입증. catalog를 유지할지 최소화할지는 기존 실제 caller/소비자 대조 이후 결정. 기존 제품 호출 없음; 5B-1 CI FAIL. |
| 신규 Recipe/identity/Engine 계약 | core/contracts/recipe.py 1e7b261a588e4261365a96bed9dad07f28b023d7 L127~250; identity.py 07b111cb84d84f4f9052e59c50bb1d9c6f5c968d L75~239/306~392; engine_ports.py 354dc50b92df5e41e8ce68c296f0ae0852aeb31e L101~131 | REVIEW. strict immutable trust/typed result와 계획·실행 분리는 기존 결함 보강 후보. generation_probe, fixed capability/resource, format 및 synthetic-only shape가 non-text/composite/새 engine을 수용하는지 검토. 원본 재개발 대신 기존 구현 연결·최소 공통 계약을 우선. P1.1 과거 수용 이력 불변. |

위 판정은 기능별 부분 검토이며 전수 caller·제품 호환 판정 READY 아님. 기존 테스트 자산은 P1.3/P1.4와 P9의 회귀 후보. actual test 실행은 하지 않음.

## 3. 신규 원본 delta 발견 (별도 채택 경계)
R-01 main 실제 관측 9255180436e10c7d47d8da339d9e6f0e18f6e9c7; 이전 기록 403c88ea909ef70b83cfe1df20039c2a40acfd0b → 신규 8 commits ahead/0 behind, 변경 131 paths(비교 응답). R-02 main 6062680394b43e487a175c55c877350929fad2b6 동일, R-03 main HTTP 404 UNKNOWN. [UPSTREAM-SYNC-REGISTER](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 원본 baseline/검토/채택 경계는 이동하지 않음. 신규 원본 mirror/복원 확인 미실행. [delta 상세](UPSTREAM-DELTA-2026-12-18.md).
직접 최신 lane_registry.py blob 5951ddc2f8bcea8bad446e5ef481acfd71be9c61의 선언 추출은 23 Lane/30 target; 신규 deepseek-v41, engine=ds4, text, target=deepseek-v41, TEXT_PORT. 현재 프로젝트 22/29/CA01~08은 그대로 보존. 신규 ds4 요구를 기존 8 CA 이외의 **추가 원본 후보**로 분리; CA ID 부여/포팅/실제 지원은 아직 결정하지 않음. 사용자 문제 제기(새 Engine 등장)에 대한 실제 사례.

## 4. 다음 5R-1B
CA01~08 공통 helper와 각 유형의 실제 launcher/서비스/prepare/검증·probe·caller/시험을 선별 대조. 기존 68개 parity는 재사용 근거로 연결. 신규 ds4의 GGUF+Safetensors/Engram/vision/KV disk 및 변형 artifact 의미와 기존 downloader/registry/identity를 5R-1B에서 비교. R-02 runner/recipe/engine_images 및 R-03 기존 제한 확인은 이후 5R-1C. 실제 5R-1 완료·P1~P9 상세 변경·제품/시험 변경·전체 검증 아님. 4/6 유지, Merge 차단.
