# P0.5-4 D2c — LiteLLM/vLLM 실제 참조와 권리 경계

2026-12-14 P0.5-4 D2c: 입력 d0e31cd2afb9c3685205f6e2effc39e93455707e, platform-ci 49131473221 SUCCESS. LiteLLM 고정 ref 6개 및 Orchestration 선언/patch 6개 조회. Enterprise workspace/package 및 runtime COPY 확인, Terraform 고지 불완전, 외부 bjk110 patch 비교 ref/SPDX 및 root LICENSE 404 기록. 다음 D3 floating engine/추가 도구 및 package/image 권리. 3/8 유지, artifact-source 및 배포 보류, 제품/시험/운영 변경 없음.

[직전 D2b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2b.md), [기존 D2 source pin](EXTERNAL-SOURCE-AUDIT-P0.5-3-D2.md), [manifest](external-dependency-pins-D2.json), [C2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2a.md). SOURCE_ONLY. 조회한 소스/고지와 실제 설치/배포 산출물은 구분한다.

## LiteLLM v1.108.0
고정 ref b48077ff9ef6b14dd3f188d020ee7f40e2c5ebca. 6개 본문 직접 조회, 기존 manifest의 4개 고지 SHA와 4/4 일치.

| 경로 | blob | 관측 |
|---|---|---|
| [LICENSE](https://github.com/BerriAI/litellm/blob/b48077ff9ef6b14dd3f188d020ee7f40e2c5ebca/LICENSE) | 3bfef5bae9b48c334acf426d5b7f21bc1913aab9 | MIT/enterprise 제외 |
| [enterprise/LICENSE.md](https://github.com/BerriAI/litellm/blob/b48077ff9ef6b14dd3f188d020ee7f40e2c5ebca/enterprise/LICENSE.md) | c8607439adfe19df15cf78a04e5964237a89b9bc | 상용 계약/seat 및 수정·배포 제한 |
| [terraform/provider/LICENSE](https://github.com/BerriAI/litellm/blob/b48077ff9ef6b14dd3f188d020ee7f40e2c5ebca/terraform/provider/LICENSE) | 967d4ac9b42751c871b1295b3bcb12e54be82784 | 1610 bytes, Apache 형식의 정의 중간에서 종료; 완전 원문 아님 |
| [vscode-extension/LICENSE](https://github.com/BerriAI/litellm/blob/b48077ff9ef6b14dd3f188d020ee7f40e2c5ebca/vscode-extension/LICENSE) | dd11dc523500992ecbce9bffb20f532b884c094c | MIT |
| [pyproject.toml](https://github.com/BerriAI/litellm/blob/b48077ff9ef6b14dd3f188d020ee7f40e2c5ebca/pyproject.toml) | c26d9a7c6ec50eae053d5f9557a0bc570386f43c | L7–8 MIT metadata; L82 enterprise 0.1.79; L390–393 workspace |
| [Dockerfile](https://github.com/BerriAI/litellm/blob/b48077ff9ef6b14dd3f188d020ee7f40e2c5ebca/Dockerfile) | 4cef63c8d712c2c6dd7df2e0a7c43f49caaa1484 | L76–81 workspace metadata, L92 full source, L103–104 sync, L159–168 runtime copy |

Enterprise 라이선스는 개발/시험 예외와 생산 계약 및 적정 seat 조건을 구분하며 제3자 고지는 원래 권리 유지. 기본 채택은 MIT 범위 후보에 한정. Dockerfile은 enterprise 소스 경로를 runtime으로 복사하고 pyproject는 workspace package를 선언한다. 이는 해당 source build의 구성 근거이지 Orchestration의 litellm-database digest 이미지 내 실제 Enterprise 파일 존재 또는 사용 증명은 아니다. image SBOM/manifest/provenance 및 별도 권한 필요. Terraform LICENSE는 기존 단계 3의 Apache 형식 관측을 보완: 본문이 정의 중간에서 종료되므로 완전한 Apache-2.0 고지로 수용하지 않는다. 실제 채택 시 완전한 원문 및 권리 범위 확인.

## Orchestration 실제 선언
고정 ref eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. 6개 본문 조회. 기존 C2a의 3개 중복 SHA 일치, 나머지 신규 선별 3개. 기존 vLLM v0.20.0/v0.29.0 source pin 및 Apache-2.0, v0.29.0 flash_linear_attention MIT 고지 보존; wheel/image binding 없음.

| 경로 | blob | 관측 |
|---|---|---|
| [LiteLLM/litellm.Dockerfile](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/litellm.Dockerfile) | 7ee123e8d1163c561044b6ee391204d5f7df1845 | L3 digest 고정 v1.108.0, L9 headroom-ai 0.37.0 |
| [mamba_vllm.Dockerfile](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/mamba_vllm.Dockerfile) | c74be4648b277d95f31c9bd7ef8a1ea866c31ceb | L1 local base, L2 causal-conv1d/mamba_ssm, L3 vllm[audio] 0.20.0, torch/nvidia-cutlass-dsl floating, flashinfer 0.6.8.post1 |
| [vllm/kolibri/Dockerfile](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/vllm/kolibri/Dockerfile) | e9f8d56576515e07b704290a3eb8937918f92d81 | L5 vLLM 0.29.0 tag, L6 aleph-alpha-inference 1.0.0, L7 pip check &#124;&#124; true |
| [vllm/vllm.Dockerfile](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/vllm/vllm.Dockerfile) | 2c46a4d6ef4cec1dba42b8c78a934a8e0b0b76b7 | L3/L13 CUDA 13.1.0 Ubuntu 24.04; L10 nightly floating |
| [llama-swap/scripts/patch-qwen35-nvfp4-runtime.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/patch-qwen35-nvfp4-runtime.sh) | d7ea88a92071da1c1d098c591aa60ced658e006a | L15–18 external raw master download and overwrite; registry/qwen3_next changes |
| [scripts/update-vllm-upstream.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/scripts/update-vllm-upstream.sh) | c6e0e33a896166d89de4b824001fa37c3ba19f66 | L20–47 floating origin/main fetch and ff-only update |

Kolibri pip check 실패를 무시하는 기존 선언은 dependency compatibility 증거가 아니다. 변경 기능이 실제로 채택될 경우 관련 검증 게이트 필요. Dockerfile 실행이나 patch 적용 없음. 외부 package 및 image 권리는 D3 이후 추가 대조.

## 신규 외부 소스 후보
patch-qwen35-nvfp4-runtime.sh L15–18은 bjk110/SPARK_Qwen3.5-122B-A10B-NVFP4의 floating master raw 파일을 다운로드하여 vLLM에 덮어쓴다. 이번 공식 git ref 조회 결과 master 비교 SHA 1699b4c46c318a82d2c74f767f3dacaf2a65914f. [qwen3_5_vl_moe.py](https://github.com/bjk110/SPARK_Qwen3.5-122B-A10B-NVFP4/blob/1699b4c46c318a82d2c74f767f3dacaf2a65914f/qwen3_5_vl_moe.py) blob d3b6ce3457eaa2645dde33ca1a14520704c5212a, L1 Apache-2.0 SPDX. 해당 ref root LICENSE 조회 404; 다른 고지 이름 및 전체 tree 미조사. 실제 과거 다운로드 SHA UNKNOWN, 원본 vLLM 파일과 파생/변경 고지 및 저작권 귀속 미검증. SPDX 관측만으로 재배포 승인하지 않으며 Orchestration 개발자 MIT 허가를 제3자 파일에 확대하지 않는다. 신규 후보는 P0.5-5 분류 및 D3 추가 조사에 연결한다.

## 다음 및 제한
D3: 기존 단계 3 D3의 llama-swap/Ollama/SparkRun/recipe-registry/eugr 고지 재사용 및 하위/실제 선언 확인, 추가 bjk110 고지 및 myllmbox recipe, spark-arena-cli, gum, tool-eval-bench, headroom-ai, gguf, ruamel.yaml, Kolibri plugin, mamba/flashinfer 등 package/image 권리. E 모델/데이터/자산 별도. artifact-source UNVERIFIED, 실제 배포 보류. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. P0.5-4 OPEN, 3/8.
