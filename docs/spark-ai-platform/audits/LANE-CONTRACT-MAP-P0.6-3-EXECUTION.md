# P0.6-3 — Lane 실행·자원 계약 상세 및 수용

P0.6-3 DONE (정적 실행/자원 매핑 범위): 입력 45690edb075f013e617948ff8a19ef7eef2faaa6, platform-ci 49224057018 SUCCESS. 22개 Lane unit 본문 및 추가 template/launcher 4개 선별 조회, 29/29 switch target의 registry 지도·boxmem·switch parser 일치, 64GB 허용 Lane 3개 및 heavy target 2개 제한 확인. 실행 인자·preflight·stop·engine별 자원 계약 및 UNKNOWN 기록. P0.6 3/7, 다음 P0.6-4 호환 Adapter 및 중복 제어 경로. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 입력 및 검증 범위
[전체 Lane 지도](LANE-CONTRACT-MAP.md), [SA-03](source-analysis/SA-03-ENGINE-ADAPTERS.md), [SA-01 installer](source-analysis/SA-01-INSTALL-UPDATE-02-LANE-INSTALLERS.md), [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md), [RESOURCE](../contracts/RESOURCE.md), [ENGINE](../contracts/ENGINE.md). 고정 입력 45690edb075f013e617948ff8a19ef7eef2faaa6. 지도에 보존된 unit/installer blob과 동일 입력의 실제 unit 22개 및 SGLang 64/1m, Flash/Speech launcher 4개를 직접 조회했다. 모든 실행 인자의 완전한 render 결과나 실제 운영값을 검증한 것은 아니다. 아래 행 번호는 고정 입력 unit 또는 명시 launcher의 원본 기준이며, 선언된 cap은 호스트 cgroup 한도와 엔진 GPU 할당 목표를 구분한다.

## 실행·자원 지도
| Lane | 실행/중요 인자 | 자원 선언 및 종료 | 원본 행 |
|---|---|---|---|
| 27b | SGLang Docker, TP1, DFLASH draft/revision, FP8 KV 선택, qwen3 parser | 일반 100g/16g shm, static 0.50, requests 8; 64형 32g/8g shm, 0.65, requests 4; 1m형 100g/16g shm, context 1010000, 0.76; stop 20초 | 일반 48–81; 64형 52–85; 1m형 48–80 |
| flash | launcher→SGLang Docker, TP1, file PLE, quant 및 tier 변수 | 110g/16g shm, fraction placeholder, context 262144, sleep-on-idle; stop 20초 | unit 17–22; launcher 110–141 |
| image | native diffusion venv, model path, port, checkpoint 고지 | preflight, 별도 venv 및 GPU switch; TimeoutStopSec 60 | 31,74–86 |
| video | native diffusion venv, model variant | preflight, GPU switch; TimeoutStopSec 3600 | 35,80–100 |
| kolibri | vLLM Docker + Aleph Alpha plugin, revision, FP8 KV | 100g/16g shm, 262144 context, 16 seqs, GMU target별 0.80/0.55; stopping marker/20초 | 15–21,36–54 |
| nemotron | vLLM b12x, remote code, DFLASH draft 7 | 100g template/16g shm, 262144, 16 seqs, FP8 KV, GMU 변수; stopping marker/20초 | 15–21,53–86 |
| nemotron-super | vLLM b12x, remote code, DFLASH 7, 별도 model/draft | 110g/16g shm, 1048576, seqs/GMU 변수, batched 8192; marker/20초 | 15–21,49–77 |
| flash-local | vLLM b12x, file checker, MTP 4, PLE/table 선택 | 110g/16g shm, FP8 KV, context/seqs/GMU 변수, batched 4096; marker/20초 | 15–17,77–123 |
| ornith-122b | vLLM b12x, MTP 토큰 변수 | 110g/16g shm, 1048576, FP8 KV, seqs/GMU/KV bytes 변수; marker/20초 | 15–17,93–145 |
| flash-unsloth | llama.cpp GGUF/draft, -ngl 999, -c/slots/KV/YaRN/load 변수 | 110g, cache-ram 2048, draft max 7; checker, stop 20초 | 15–17,72–92 |
| image-h3 | native diffusion venv, 별도 text encoder | preflight, GPU switch; TimeoutStopSec 60 | 31,63–76 |
| transcribe | llama.cpp GGUF + 별도 audio 모델 입력, checker | 110g, GPU switch, 별도 port; stop 20초 | 18–20,52–66 |
| lfm25 | SGLang Docker, model/draft revision, DSpark block 9/draft 10 | 110g/16g shm, 131072, static 0.7, requests 48; stop 20초 | 15–20,60–84 |
| lfm3 | vLLM Docker, NVFP4, model/revision | 100g/16g shm, 262144, GMU 변수; marker/20초 | 15–22,56–78 |
| inkling | SGLang Docker, TP1/EP1, DSpark 8 | 100g/16g shm, 1048576, static 0.76, requests 48, Mamba 512; stop 20초 | 15–20,72–103 |
| qwen4-35b | SGLang Docker, model/draft/tokenizer 별도, remote code, DFLASH block 8, no PLE offload | 100g/16g shm, static 0.72, FP8 KV; stop 20초; context 명시 숫자 미확인 | 15–20,96–127 |
| qwen4-35b-fp8 | TensorFold native Docker, RO model/drafter view, file checker | 110g, context 524288, FP8 KV, parallel 16; stop 20초 | 15–17,56–84 |
| cyber-frost-35b | TensorFold native Docker, 별도 model/drafter view | 110g, context 524288, FP8 KV, parallel 16; stop 20초 | 15–17,59–87 |
| embeddings | CPU Docker Python embedding, snapshot revision, loopback | memory/cpuset 변수; 시작 조건 대기; stop 20초 | 14,37–61 |
| clipstral | CPU Docker Python multimodal embedding, snapshot revision | memory/cpuset 변수, Kolibri 0.80 조건 포함 기존 대기; stop 20초 | 14,40–65 |
| ocr | host Python front + SGLang GPU engine, PDF render 보조 | beside preflight, cap/fraction/tokens/context/parallel 변수, 2g shm; page container 이름 정리, stop 15초/timeout 40 | 16–22,60–108 |
| speech | host launcher, ASR/TTS 별도 포트 | CPUAffinity, MemoryHigh/Max 변수, TimeoutStopSec 20 | unit 27–37; launcher 15–22 |

공통 Docker stop은 실제 자원 회수 완료를 증명하지 않는다. ExecStartPre 이름 기반 제거 및 OCR page container 정리는 기존 P0.4 ownership 위험을 그대로 유지한다. 비텍스트 native venv의 명시 ExecStop 부재는 종료 자체가 없다는 의미가 아니다. vLLM GMU, SGLang static fraction, Docker memory, TensorFold parallel 및 llama.cpp context/slots를 하나의 비율로 환산하지 않는다. placeholder는 실제 설치 profile로 해석 전 UNKNOWN. 실제 GB10 메모리, 동시 실행, 토큰 처리량 및 운영 권리 미검증.

## target 및 profile 대조
고정 boxmem.py blob 510af274be3da0048c212d9b0c6d81d41d958f26 L45–65/83–112 및 switch-model.sh blob 2bc44c0102b505e117d60dc056b3b7416575848f L85/98–102/2410–2419/2632–2636/2678–2682. JS로 지도 22행/29 target pairs를 추출하여 boxmem TARGETS와 switch parser 허용 목록 29/29 일치 확인. FITS_64와 지도 True 3/3 일치, HEAVY_64는 fp8/uncensored-fp8 두 target. 실제 mem_class 및 target_fits 실행은 하지 않았다.

| 다중 target 또는 독립 profile | 원본 선언과 차이 |
|---|---|
| 27b 6 target | install.sh L314–325 MODEL_CHOICE, switch L2411–2416 및 2632–2636 FP8 KV 전환; 64GB에서 두 FP8 제외 |
| flash 3 target | install.sh L322–324, switch L2417–2419/2678–2682 NVIDIA quant backend 선택; file PLE 및 ATS 조건 별도 |
| image / image-turbo | install-image.sh L90–100 별도 pinned revision, 기타 model revision 기본 main 허용; 실제 artifact gate 유지 |
| kolibri / kolibri-nvfp4 | install-kolibri.sh L93–101/117–130 FP8/NVFP4 model 및 GMU 0.80/0.55 |
| flash-unsloth / flash-unsloth-iq3 | install-flash-unsloth.sh L105–132/239–257/291–323 GGUF target, 별도 draft, native/1m context, slots/KV/load/YaRN 검증 |
| qwen4-35b / qwen4-35b-uncensored | install-qwen4-35b.sh L95–115/126–139 model pin 선택, draft/tokenizer 별도 |
| flash-local | install-flash-local.sh L102–133/211–244/316–420 MTP, PLE choice, native 262144/1m 1048576 조건; 1m 거부/기본 fallback 구분 |
| 나머지 단일 target 및 side-service | 전체 지도에 해당 ID와 unit/installer 연결; side-service 4개는 switch target 없음 |

64GB 허용 정책은 27b, nemotron, speech이며 27b FP8 두 target 제외. 128GB class 허용 선언은 실제 모든 서비스의 동시 구동 보증 아님. boxmem L86–90에는 memory class 강제 환경변수(시험용)도 존재하므로 관측/승인된 profile을 분리한다. install.sh L315–325는 root 두 text lane의 9 target만 다루며 29 target 전체를 하나의 MODEL_CHOICE 입력으로 지원하지 않는다.

## 계약 수용 및 다음
정적 Lane ID/target/실행 자원 특성 지도 22/22, target 교차 대조 29/29. 실제 rendered unit, 동적 profile/host memory, 각 모델 권리, 엔진 성능·protocol 기능 수용은 NOT_RUN/UNKNOWN 및 P0.5 G1~G8 유지. 실제 부작용 있는 install/fetch/prepare/proof/stop은 미실행. P0.6-3 DONE (정적 매핑 범위); 다음 P0.6-4에서 Adapter 경계와 중복 제어 경로를 기존 SA-01/02/03/05/06/07/11에 연결한다. 단계 5~7 미완료, P0.8 TODO. 제품·fixture·운영 변경 없음.

2026-12-19 P1.3 [최종 소스 검토](../evidence/P1.3/2026-12-19-SOURCE-REVIEW.md): 22 Lane/29 targets/8 CA, 18 GPU switch/1 OCR/3 CPU side, root/builtin 9/9 exact. 기존 CD01~12 및 권한 경로 변경 없음. CA01/02/03 제한된 합성 Recipe→typed Plan/관측만, CA03 audio 및 CA04~08 read-only/typed UNKNOWN/UNSUPPORTED. 실제 rendered unit/port/prepare/dispatch 및 운영 자원·권리 미검증. CI 50451501706 SUCCESS, SOURCE_VERIFIED/TEST_DEFERRED.
