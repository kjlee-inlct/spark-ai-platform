# P0.5-4 E1b — Config 및 Launcher 모델 선언

2026-12-14 P0.5-4 E1b: 입력 9f76c2e239bd443946d3c641c820daae994abdca, platform-ci 49175684524 SUCCESS. Orchestration config 및 launcher 12개 본문/C1 blob 12/12 대조. config의 활성 alias와 주석 후보, local model/adapter/template, snapshot 및 파생 checkpoint를 구분. 다음 E1c A/B/D 모델·데이터·자산 후보 통합. 3/8 유지, 실제 권리/설치 미확인, 제품/시험/운영 변경 없음.

[E1a](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1a.md), [C1 inventory](orchestration-inventory-C1.json), [D3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3b.md). Orchestration ref eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. SOURCE_ONLY. 12개 고정 본문 직접 조회 후 C1 반환 blob 수동 대조 12/12. config 63,078 bytes (C1), 반환 62,663 JS characters/1360 split lines. 정규식으로 model/served alias/revision/template/mmproj/draft/launcher 관련 행 선별, YAML parser 및 전체 기능 해석 아님. 개별 launcher도 선언 위주 선별. 사용자 환경 경로/endpoint는 채택하지 않는다.

| 파일 | blob | 행/범위 | 관측 |
|---|---|---|---|
| [llama-swap/config.yaml.sample](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/config.yaml.sample) | 5dabadfa1a8848b4ea13e98abea5cbac81c725bc | 1360 | 선별 선언 추출; 활성/주석/경로 구분 |
| [launch-deepseek-0731.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-deepseek-0731.sh) | 24a02a034cff0270aedebf2d834598eea144e08b | 9–12 | E1a antirez filename 일치; local path |
| [launch-glm53-flash.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-glm53-flash.sh) | 3b1a350dbf97dca731f27d9d50b87ceebb1a4f2f | 47–48 | GLM-5.3-Flash-exl3-2.05bpw 및 GLM-5.3-Flash-DFlash2 local |
| [launch-qwen35-122b-hybrid.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen35-122b-hybrid.sh) | 7d088e65489252213897e61b1555cd1dbac6dd6f | 7–14,85,98 | AutoRound + Qwen/Qwen3.5-122B-A10B-FP8 및 MTP 파생 |
| [launch-qwen35-122b.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen35-122b.sh) | ab7ec5174abe97148ae45adc85ada498bc02fea4 | 60–62,77 | AutoRound local, custom template, z-lab/Qwen3.5-122B-A10B-DFlash |
| [launch-qwen38-dflash2.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen38-dflash2.sh) | 0b007c68c3591d8f69b1f5a53ab0a091f9ccce0e | 9–13,22 | RadixArk 및 z-lab E1a local |
| [launch-qwen38-hibana.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen38-hibana.sh) | 4c5c7ab91b85f719a23ad10f88a2633953952489 | 2–5,13,26–28 | UNTESTED/BENCHMARK-PENDING, local Flash-Next, offline cache |
| [launch-qwen38-huihui-fp8.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen38-huihui-fp8.sh) | 8e7bdf973e80d0818c8d0489f4e6125976d2312a | 3,14–16,39 | checkpoint comment revision 및 local munekazu/draft |
| [launch-qwen38-ssd.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen38-ssd.sh) | 68c68d4cdd0c15999c6a9130e139c891d9c19960 | 6–7,16–19 | RadixArk snapshot 경로 및 image digest |
| [launch-qwen38-uncensored-dflash2.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen38-uncensored-dflash2.sh) | c0fb6ee1a81f8f1cc5537e79aa0d3ec1efa82eeb | 11–15,22–23 | Vtuber-plan 및 z-lab local |
| [launch-qwen4-35b-a3b-fp8.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen4-35b-a3b-fp8.sh) | 961c2d4bc89a16838c28c00f9557b369946338d0 | 15,23,33–36 | Qwen4 FP8 local; tag default |
| [launch-qwen4-35b-a3b-nvfp4-dflash2.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen4-35b-a3b-nvfp4-dflash2.sh) | 7b2900ca7cef1c659c6ad52926b3383cae13c6c3 | 2–4,16,44–48,59 | D3b benthecarman/RadixArk repo credit 및 local weights/draft |

## Config의 비주석 alias 선별 목록
아래 18개는 반환 본문에서 비주석 alias 선언으로 선별한 후보이며 실제 서비스 enablement, model repo ID 또는 구동 검증이 아니다. E1a의 명시적 HF ID와 이름만으로 자동 결합하지 않는다.

| 행 | alias | 출처 분류 |
|---:|---|---|
| 87 | Qwen4-35B-A3B-FP8 | launcher local |
| 95 | Qwen4-35B-A3B-NVFP4-DFlash2 | D3b/launcher credit 및 local |
| 102 | Qwen3.8-27B-Uncensored-NVFP4-DFlash2 | E1a 모델/draft local |
| 110 | Qwen3.8-Flash-Next-NVFP4 | SSD launcher snapshot |
| 121 | Qwen3.8-Flash-Next-Hibana | UNTESTED 후보 |
| 140 | Qwen3.8-27B-NVFP4-DFlash2 | inline SGLang |
| 272 | Qwen3.5-4B-Q4_K_M | alias only |
| 283 | Qwen3.6-27B-Uncensored-Q4_K | alias only |
| 290 | Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-Q4_K_M | local GGUF/template |
| 315 | Qwen3.8-27B-TURBO-Fable-Cold-Fusion-MTP | DavidAU local GGUF/mmproj |
| 342 | Qwen3.8-27B-Uncensored-Q4_K_M | orcarouter local GGUF/mmproj |
| 406 | DeepSeek-V4-Flash-0731-IQ2XXS-DS4 | E1a filename |
| 687 | Qwen3-VL-30B-A3B-Instruct-FP8 | local/template |
| 812 | Qwen3-Coder-Next-int4-AutoRound | local/template |
| 843 | Nemotron-3-Nano-4B-FP8 | local/template |
| 944 | Nemotron-3-Nano-Omni-30B-A3B-Reasoning-NVFP4 | local/template |
| 982 | Nemotron-3-Super-120B-A12B-NVFP4 | local/template |
| 1124 | GPT-OSS-120B | local snapshot/template |

주석 후보는 별도 보존: L206–264 TheDrummer GLM-Steam, Nemotron GGUF, Qwen3.6 HauhauCS; L381 Dolphin Ollama tag; L416–670 Qwen3.5/3.6 FP8/AutoRound/PrismaSCOUT/PrismaQuant/uncensored DFlash; L718–790 Qwen3 Omni/Coder; L876–920 Nemotron 30B snapshot/Omni FP8; L1028–1118 bjk110/catplusplus/txn545 Qwen3.5 122B; L1166–1358 Mistral Small/MiniMax/GLM-4.6-V/AEON 및 draft. 주석은 현재 활성 모델로 계산하지 않음. 정확한 전체 alias 인벤토리가 아니라 위 행 추출 범위. L547/583 z-lab/Qwen3.6-27B-DFlash 및 L651/1313 z-lab/Qwen3.5-27B-DFlash는 주석/로컬 참조를 구분하고 현재 채택 제외.

## Revision 및 파생 경계
| 근거 | 선언 revision | 제한 |
|---|---|---|
| SSD launcher L17 RadixArk/Qwen3.8-Flash-Next-NVFP4 | 7b719225242aacd3dbd3f9407468c2ee9a9d2594 | local snapshot path; E1a download에는 revision 인자 없음 |
| Huihui launcher L3 및 L14 munekazu/Huihui-Qwen3.8-27B-abliterated-FP8 | badcb1961b646b3bdf1fc9ebdd9727826a55a48f | 주석 및 local path; runtime 검증 선언 아님 |
| config L1130–1131 openai/gpt-oss-120b | b5c939de8f754692c1647ca79fbf85e8c1e70f8a | local snapshot path, active alias |
| config L876–877 nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 | ab537beb128913d389306a4d0cc1a2097ac5a5af | 주석 snapshot, inactive |
| E1a antirez/Vtuber-plan | E1a의 2개 pin | download script 선언; launcher local bytes 미확인 |

4개 추가 revision 문자열 관측, 다운로드 강제 pin으로 합산하지 않는다. 실제 HF repo/revision 존재, hash 및 라이선스 UNKNOWN. Qwen3.5 hybrid INT4+FP8는 launcher 주석에 Qwen/Qwen3.5-122B-A10B-FP8 및 AutoRound local source, MTP 추가 선언; hybrid checkpoint를 원 모델과 동일 권리로 가정하지 않는다. z-lab/Qwen3.5-122B-A10B-DFlash는 직접 speculative model ID로 추가. myllmbox Qwen4 4개 후보는 D3b 연결, FP8 launcher local 이름만으로 HF repo 확정 금지. GLM EXL3 및 draft local, DavidAU/orcarouter mmproj, custom Jinja, Hibana offline cache, PLE 파생물은 별도 E2/E3 rights gate. trust-remote-code 선언은 별도 코드 출처/승인 대상. 이미지 digest와 모델 digest 혼동 금지.

## 다음 E1c
E1a/E1b 고정 근거를 A1/A2, B3 수용 및 D2a/b/D3b/c/e의 직접 모델·recipe·tokenizer·benchmark·asset 후보와 통합하고 E2/E3/E4 인계 목록 확정. 기존 C1의 기타 미조회 파일 및 신규 발견 미확인 repo ID는 채택 전 확인 대상으로 유지. 실제 모델/데이터 다운로드, 신규 시험, runtime 변경 없음. P0.5-4 OPEN 3/8, NOT_RUN/NOT_CERTIFIED.
