# P0.5-4 E1a — 모델 다운로드 및 Recipe 선언 인벤토리

2026-12-14 P0.5-4 E1a: 입력 05b93016e47ce66e4f057aa3813ee5717f342be3, platform-ci 49165572931 SUCCESS (직전 문서 CI 보정 확인). Orchestration 모델 다운로드 및 export recipe 8개 본문·C1 blob 대조 8/8, 모델 repo ID 20개 고유 직접 선언, 2개 model revision pin 선언. 실제 다운로드/권리 미확인. 다음 E1b config/launcher 및 기존 A/B/D 후보 통합. 3/8 유지, 제품/시험/운영 변경 없음.

[직전 D 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-D-ACCEPTANCE.md), [C1 인벤토리](orchestration-inventory-C1.json), [C 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md). 고정 Orchestration ref eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. SOURCE_ONLY. CI 보정 이전 실패 49165400441 및 수정 이력은 D 수용/세션 로그에 보존. 이번 입력 CI 49165572931 SUCCESS.

## 직접 파일 근거

8개 고정 파일 직접 조회, 반환 blob과 C1 인벤토리 수동 대조 8/8. 이전 C2b의 exported recipe 두 개 재조회 포함. 줄 범위는 반환 본문 기준. 실제 모델/토크나이저/데이터 파일 다운로드 및 실행 없음.

| 파일 | blob | 행 | 관측 |
|---|---|---|---|
| [download_models.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/download_models.sh) | aa2f4386d4f28448b56bb8b7bad7d44169679e4b | 15–17 | 3 repo ID, tier 목록과 중복 |
| [setup/download-models.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/setup/download-models.sh) | 2ad61916f1bd1d5f3bbe8dbf77e8bebbd3cd1b48 | 122–136,153–164,185–198,220–229 | tier 및 GGUF 목록; revision 미지정 |
| [setup/download-deepseek-0731.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/setup/download-deepseek-0731.py) | f4a9c3ec1dd967f69dff07d551295047687c2f2b | 2–9,44–50 | 고정 model revision 및 hash receipt 선언 |
| [setup/download-qwen38-uncensored.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/setup/download-qwen38-uncensored.py) | 48a879e70c317f50a9bdbf216e76858b8cf6972b | 3–7,53–58 | 고정 model revision 및 shard hash receipt 선언 |
| [setup/setup-flashnext.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/setup/setup-flashnext.sh) | bc6b31b14049f64ae604c0f4bf8af75c943c0a76 | 12–25 | floating git clone 및 RadixArk 모델/PLE artifact |
| [setup/setup-deepseek-0731.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/setup/setup-deepseek-0731.sh) | 05990491ba4c2852c2a636e16550cfd7bc3f073b | 5–13 | Entrpi/ds4 source pin (모델 pin과 구분) |
| [recipes/DeepSeek-V4-Flash-IQ2XXS-DS4.yaml](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/recipes/DeepSeek-V4-Flash-IQ2XXS-DS4.yaml) | a77e087876e8da9385e200cdda914ae046bb4312 | 1–9 | export, local proxy, 직접 model ID 없음 |
| [recipes/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-Q4_K_M.yaml](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/recipes/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-Q4_K_M.yaml) | d813fbcda7c0f9969dd2a8d169a2a15db5bcf134 | 5–22 | local GGUF 및 custom template; 원본 미확정 |

## 모델 repo ID 선언

다음은 setup/download-models.sh의 문자 그대로의 모델 ID. 실재 여부, 계정 권한, 라이선스, base model/quantization 관계 및 실제 설치 여부는 미검증. 버전 오기 가능성이 있는 ID도 임의 수정하지 않는다. S/M/L/GGUF tier는 원본 분류이며 제품 권장 사양 아님. 각 tier hf download 호출에는 revision 미지정(UNKNOWN). GGUF는 Q4_K_M filename filter일 뿐 모델 권리/해시 고정이 아니다.

| tier | 행 | 모델 repo ID |
|---|---:|---|
| S | 123 | nvidia/NVIDIA-Nemotron-3-Nano-4B-FP8 |
| S | 124 | unsloth/Qwen2-7B |
| S | 125 | unsloth/Qwen3-Coder-Next-FP8-Dynamic |
| S | 126 | HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive |
| S | 127 | RadixArk/Qwen3.8-27B-NVFP4 |
| S | 128 | z-lab/Qwen3.8-27B-DFlash2 |
| M | 154 | microsoft/Phi-4 |
| M | 155 | meta-llama/Llama-3.1-34B-Instruct |
| M | 157 | Intel/Qwen3.6-35B-A3B-int4-mixed-AutoRound |
| M | 158 | rdtand/Qwen3.6-35B-A3B-PrismaQuant-4.75bit-vllm |
| L | 186 | meta-llama/Llama-3.3-70B-Instruct |
| L | 187 | meta-llama/Llama-3.1-405B-Instruct |
| L | 188 | Intel/Qwen3.5-122B-A10B-int4-AutoRound |
| L | 189 | sjug/Qwen3.5-122B-A10B-NVFP4-resharded |
| L | 190 | rdtand/Qwen3.6-35B-A3B-PrismaQuant-4.75bit-vllm |
| GGUF | 221 | lmstudio-community/Meta-Llama-3-8B-Instruct-GGUF |
| GGUF | 222 | lmstudio-community/Meta-Llama-3.1-70B-Instruct-GGUF |
| GGUF | 223 | lmstudio-community/phi-4-GGUF |

18개 tier 선언, 중복 rdtand 1개, 고유 17개. root download_models.sh L15–17의 Intel/Qwen3.5-122B-A10B-int4-AutoRound, sjug/Qwen3.5-122B-A10B-NVFP4-resharded, rdtand/Qwen3.6-35B-A3B-PrismaQuant-4.75bit-vllm은 위와 중복이며 revision 미지정. 추가 독립 repo ID 3개 아래 연결, 누적 고유 직접 모델 ID 20개.

| 모델 repo ID | 선언 revision | 근거/제한 |
|---|---|---|
| antirez/deepseek-v4-gguf | f71f23d552d664e523b422157b2befbf74040380 | download-deepseek-0731.py L2–9, 파일 DeepSeek-V4-Flash-IQ2XXS-w2Q2K-AProjQ8-SExpQ8-OutQ8-chat-v2-imatrix-0731.gguf |
| Vtuber-plan/Qwen3.8-27B-Uncensored-NVFP4 | b0f5a99384f9db15e22d028a98d8302284e3748d | download-qwen38-uncensored.py L3–4, range download 및 shard receipt 선언 |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | UNKNOWN | setup-flashnext.sh L16–17, PLE HashK artifact 생성 선언 |

두 model pin은 source 내 선언이며 HF revision 존재/실제 weights hash/receipt 생성은 확인하지 않았다. Entrpi/ds4 코드 pin 76d51ef82a81b70b78e51a3a6ea11946286de976은 model pin과 별도; deathbyorderfill/flashnext-one-spark는 floating clone. PLE artifact ple_hashk_R4.pt의 파생권리/생성 근거 별도. 두 export recipe는 내부 config와 local proxy/path에 의존; DeepSeek export 자체는 repo ID 없음. HauhauCS GGUF 경로 및 custom_chat_template-tool-strict.jinja는 local 경로일 뿐 원본 repo/변환 권리의 증거 아님. 실제 사용자 경로를 플랫폼 기본값으로 채택하지 않는다.

## E1b 재개 및 잔여
다음 고정 C1 후보의 선언 선별 조회: llama-swap/config.yaml.sample, launcher launch-deepseek-0731.sh, launch-glm53-flash.sh, launch-qwen35-122b-hybrid.sh, launch-qwen35-122b.sh, launch-qwen38-dflash2.sh, launch-qwen38-hibana.sh, launch-qwen38-huihui-fp8.sh, launch-qwen38-ssd.sh, launch-qwen38-uncensored-dflash2.sh, launch-qwen4-35b-a3b-fp8.sh, launch-qwen4-35b-a3b-nvfp4-dflash2.sh. config는 63 KB 원본으로 선언 위주 분리 검토. 기존 D3b myllmbox/bjk110 및 D2a/b TensorFold, A/B 후보와 E3/E4 데이터/자산 인계 통합. 필요 시 E1b를 추가 부분으로 나누되 이번 조사 기록을 보존한다. E1 전체 OPEN, P0.5-4 OPEN 3/8. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED, 모든 실제 채택/배포 보류.
