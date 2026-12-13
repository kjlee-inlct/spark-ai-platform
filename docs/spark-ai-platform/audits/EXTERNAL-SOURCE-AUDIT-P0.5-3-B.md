# P0.5-3 부분 B — Studio/Orchestration 실제 의존성 참조

입력 2e0576e96b83c4a453665124a077a57da18b6e77, PR #6 Draft, platform-ci 49051917838 SUCCESS. 이전 변경 10개 감사 문서/manifest 확인. SOURCE_ONLY. [부분 A](EXTERNAL-SOURCE-AUDIT-P0.5-3-A.md). 원본 ref Orchestration eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd, Studio 6062680394b43e487a175c55c877350929fad2b6. 총 12개 고유 파일 본문 직접 조회. 아래는 원본의 선언이며 현재 플랫폼 설치/채택 버전이 아니다.

| 원본 경로 | Blob SHA | 실제 참조 / 줄 | 고정 수준 |
|---|---|---|---|
| docker-compose.yml | 8b52da65a84956a9ae6972575cca2dd49a72fb3c | L77/136/192 llama-cpp-spark:latest; L247 llama-swap-spark:latest; L329 local/workbench/litellm-spark:1.108.0; L394 redis:7-alpine; L415 postgres:15-alpine; L434 scitrera/dgx-spark-sglang:0.5.9-t5 | mutable tags; L53/294/328 commented, not active |
| docker-compose.yml.sample | 1e872eb4c27012fd2446119904271f32bc3eafa2 | L47/71/131/177/214 latest vllm/llama-cpp/llama-swap/ollama/litellm, L253/271 redis/postgres | sample only, mutable |
| LiteLLM/litellm.Dockerfile | 7ee123e8d1163c561044b6ee391204d5f7df1845 | L3 ghcr.io/berriai/litellm-database:v1.108.0@sha256:80c91fd00cc039e8880474f539544b919f14cd258a22f22ce4218b864c4ff14a; L9 headroom-ai==0.37.0 | declared image digest, package version only; digest/signature/contents not independently verified |
| llama-swap/llama-swap.Dockerfile | b2958a63ea670dac03f20b1e4a7963a4bb00f430 | L3 ubuntu:22.04; L14–24 mostlygeek/llama-swap releases/latest ARM64 tar | floating release, no explicit checksum |
| llama-cpp/llama-cpp.Dockerfile | 9ae2c24936b63b4892bcbafaff4bd747b2c72c3e | L3/30 nvidia/cuda:13.1.0 devel/runtime Ubuntu24.04; L18 git clone ggml-org/llama.cpp; L21–27 build SM121 | no checkout SHA, mutable base tags |
| ollama/ollama.Dockerfile | f8ca3ecca6a7dbe81bf4394380019f95a536c5a1 | L2 ollama/ollama:latest | floating image |
| vllm/vllm.Dockerfile | 2c46a4d6ef4cec1dba42b8c78a934a8e0b0b76b7 | L3/13 CUDA tags; L10 unversioned vllm with nightly extra index; L23 API server entrypoint | floating package/base; no assertion that nightly always selected |
| mamba_vllm.Dockerfile | c74be4648b277d95f31c9bd7ef8a1ea866c31ceb | L1 spark-vllm:Version_1; L2 causal-conv1d/mamba_ssm; L3 vllm[audio]==0.20.0, flashinfer-cubin/python==0.6.8.post1, torch/nvidia-cutlass-dsl unversioned | mixed exact version/floating, no wheel hashes |
| scripts/recipe_tool.py | 814b1bf46c471aed36862f85a9b45036e7b7587c | L14 sparkrun.dev recipe format; L32–36 ruamel.yaml unversioned; L146/159–173 vllm/llama-cpp importer | schema reference, not installed SparkRun pin |
| Studio requirements.txt | ce58058c8c2de11561368a74fac3e77e0fc758df | L1–18 18 package constraints | no exact version or hashes |
| Studio sparkrun_service.py | 9fb19dc4dd6baefa325e48bcc5cede2dd9bfd951 | L46–70 PATH CLI, version observation, update channels; L223/297–316/416/464 list/status/cache/export | runtime observation, examples not pins |
| Studio README.md | d6c58b18aa4417d32d9e89285ffbc652cb5caef4 | L65/100/159–161/547 auto-update, github.com/spark-arena/sparkrun and recipe-registry shallow clone | floating registry and CLI |

## Studio Python 선언 원문 범위
fastapi>=0.115; uvicorn[standard]>=0.32; sse-starlette>=2.1; pydantic>=2.12.5,<3; httpx>=0.28; huggingface_hub>=1.25.1; mcp>=1.28.1,<2; python-multipart>=0.0.20; hf_transfer>=0.1.9; psutil>=6.1; pyyaml>=6.0; pypdf>=5.4; openpyxl>=3.1; python-docx>=1.1; llama-benchy>=0.3.8; ddgs>=9.0; scipy; lxml>=5.0. 직접 의존성 선언이지 해결된 transitive lock이 아니다.

## 판정
LiteLLM base digest 선언은 고정 비교 근거이며 실제 빌드 결과 local tag와 동일하다고 증명되지 않았다. Dockerfile의 signed release 주석은 원본 작성자의 주장이지 서명 검증 근거가 아니다. llama-swap latest, llama.cpp clone, vLLM nightly, Ollama latest, SparkRun 자동 업데이트는 그대로 재사용할 경우 재현성 제약이다. 현재 플랫폼의 선택/설치 pin을 임의로 확정하지 않는다. 공식 upstream source/license와 exact ref가 일치하는지 부분 C/D에서 확인하며, 불명확한 경우 UNKNOWN 또는 UNSELECTED 유지. CUDA/image/package 권리 및 제3자 자산은 단계 4에서 별도. 신규 build, install, update, service/engine execution NOT_RUN.

## 정확한 다음 재개 위치
P0.5-3 부분 C: 현재 계승 Alzeo의 lanes/install*.sh 및 root install.sh, lanes/tensorfold-lane.sh, tools/check-pins.sh, docs/licenses.md에서 엔진 image full digest/commit/version 참조를 추출하고 공식 upstream과 연결한다. 부분 D: LiteLLM/llama-swap/SparkRun/vLLM/llama.cpp/Ollama/SGLang 등 실제 식별된 공식 upstream의 공개 라이선스 원문을 고정 source ref에서 확인; 사용 ref와 별도의 비교 ref를 구분, 미선정/미해결 pin을 명시. 세부 파일/패키지 전수 권리는 단계 4. 단계 3 미완료, 2/8 유지.
