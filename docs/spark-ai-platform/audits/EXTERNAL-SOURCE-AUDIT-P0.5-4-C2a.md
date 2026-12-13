# P0.5-4 C2a — Orchestration 구성, Runtime Patch 및 recipe 권리 경계

2026-12-13 P0.5-4 C2a: 입력 6784694375d3ba988a0e41bf8840f532f2e5f427, platform-ci 49111503149 SUCCESS, PR #6 Draft. Orchestration 구성/patch/recipe/HANDOFF 10개 고정 본문 조회 및 C1 blob 대조 10/10. LiteLLM digest·Headroom 0.37.0, CUDA/OS/floating engine 및 vLLM patch·GGUF·ruamel.yaml 권리 경계 기록. 다음 C2b 테스트/launch/recipe 선별 및 C 수용. 3/8 유지, 제품/시험/운영 변경 없음.

[C1](EXTERNAL-SOURCE-AUDIT-P0.5-4-C1.md), [고정 인벤토리](orchestration-inventory-C1.json). 고정 upstream eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. 본문 직접 조회 10개, C1 인벤토리의 blob SHA와 10/10 일치. 검색 범위는 출처/권리/외부 의존성 문자열과 파일 역할 중심; 완전한 소스 유사성/저작권 귀속 검사 아님.

| 파일 | blob | 줄 수(split) | 권리 경계 |
|---|---|---:|---|
| [HANDOFF.md](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/HANDOFF.md) | b0df503f6cd22b5376e052e31ec889912d8e47b4 | 146 | 운영 관측 및 benchmark 주장; 독립 검증 아님, E 데이터 |
| [docker-compose.yml](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/docker-compose.yml) | 8b52da65a84956a9ae6972575cca2dd49a72fb3c | 479 | image 선언/외부 권리 D |
| [LiteLLM/litellm.Dockerfile](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/litellm.Dockerfile) | 7ee123e8d1163c561044b6ee391204d5f7df1845 | 10 | LiteLLM digest 및 Headroom pin |
| [llama-swap/llama-swap.Dockerfile](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/llama-swap.Dockerfile) | b2958a63ea670dac03f20b1e4a7963a4bb00f430 | 32 | Ubuntu/apt 및 외부 배포 binary |
| [llama-cpp/llama-cpp.Dockerfile](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-cpp/llama-cpp.Dockerfile) | 9ae2c24936b63b4892bcbafaff4bd747b2c72c3e | 49 | CUDA base 및 floating git clone |
| [vllm/vllm.Dockerfile](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/vllm/vllm.Dockerfile) | 2c46a4d6ef4cec1dba42b8c78a934a8e0b0b76b7 | 23 | CUDA base 및 nightly index |
| [llama-swap/scripts/patch-qwen35-nvfp4-runtime.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/patch-qwen35-nvfp4-runtime.sh) | d7ea88a92071da1c1d098c591aa60ced658e006a | 195 | vLLM runtime 수정, 원본 파일 권리 별도 |
| [patch_binary.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/patch_binary.py) | b7acdeb4d009b55390723235d1dad99b3992011e | 36 | GGUF metadata 직접 수정; weights 권리 E |
| [patch_gguf.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/patch_gguf.py) | f3e7cc47a353066c215d28044ab8355b64514aee | 30 | gguf Python API, weights 권리 E |
| [scripts/recipe_tool.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/scripts/recipe_tool.py) | 814b1bf46c471aed36862f85a9b45036e7b7587c | 413 | ruamel.yaml, SparkRun/spark-arena 변환 |

## D/E 연결
- docker-compose.yml L77/136/192/247: 사용자 registry/namespace의 llama-cpp-spark 및 llama-swap-spark latest; L329 local/workbench/litellm-spark:1.108.0; L394 redis:7-alpine; L415 postgres:15-alpine; L434 scitrera/dgx-spark-sglang:0.5.9-t5. tag 선언은 실제 image digest 및 전체 구성 권리 증명 아님.
- LiteLLM/litellm.Dockerfile L3: ghcr.io/berriai/litellm-database:v1.108.0@sha256:80c91fd00cc039e8880474f539544b919f14cd258a22f22ce4218b864c4ff14a; L9 headroom-ai==0.37.0. 서명 관련 주석은 INHERITED_REPORTED, registry/서명 직접 검증 없음. LiteLLM 기존 D2 source 및 enterprise 경계 유지; Headroom pin의 실제 package 고지 D.
- llama-swap Dockerfile L3 ubuntu:22.04, apt 및 외부 binary 권리 별도. llama-cpp Dockerfile L3/30 CUDA 13.1.0 devel/runtime Ubuntu 24.04, L18 git clone ggml-org/llama.cpp (해당 줄에 commit pin 없음). vLLM Dockerfile L3/13 동일 CUDA 계열, L10 pip vllm nightly index(해당 줄 버전 미지정); 기존 비교 ref를 실제 build pin으로 승격하지 않음.
- Runtime patch는 vLLM model_executor 소스에 변경을 가하는 별도 스크립트. 사용자 보고 MIT 허가는 원 개발자 소유 patch 부분에만 적용 가능; 기존 vLLM Apache 및 추가 고지/변경 표시, 대상 버전·patch 적용 후 산출물 별도. patch 적용/실행 없음.
- patch_binary.py 및 patch_gguf.py: 모델 metadata 변경 도구의 권리와 입력/출력 GGUF weights 권리 분리, gguf 라이브러리 D 및 모델 E. 원본 환경의 절대경로·모델 설정을 신규 기본값으로 채택하지 않음.
- recipe_tool.py L32–36 ruamel.yaml import, L386 upstream sparkrun/spark-arena recipe 변환. 도구 자체와 가져온 recipe의 출처/권리 분리. ruamel.yaml D, 실제 recipe 및 모델 E. 기존 SparkRun 근거 재사용.
- HANDOFF.md 운영 기록은 원 개발 환경의 보고이며 본 프로젝트 실기 검증/수용 근거 아님. Benchmark 결과 및 sqlite 데이터 E.

## 판정 및 재개
위 10개 본문의 선택적 문자열 검사에서 명시적 license/SPDX/copyright/복사 출처 고지가 확인되지 않았으나, 외부 참조 및 upstream 수정 범위가 존재한다. 개발자 MIT 허가 USER_REPORTED_AUTHOR_PERMISSION 유지; 원본 권리 보유/허가 원문 미검증, 외부 구성 권리는 별도. 실제 재사용·배포 승인 아님. C1 본문 10개(README/VERSION 포함)와 C2a 10개 서로 다른 경로, 누적 20개 선별 본문 관측. C1 JSON은 당시 관측 스냅샷으로 유지. 다음 C2b는 테스트, launch, recipe 및 나머지 우선 후보를 선별 검토하고 미조회 범위를 명시하여 C 정적 범위 수용. D/E 권리 조회 중복 방지. 제품·시험·운영 변경 없음.
