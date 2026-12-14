# P0.5-4 D3b — 추가 runtime patch 및 recipe 출처

2026-12-14 P0.5-4 D3b: 입력 f422328891e9122b120a07cc59a2809ab8daacfd, platform-ci 49132334238 SUCCESS. bjk110/myllmbox 고정 recursive tree 26/7 항목, 비절단, 고지 이름 후보 없음 및 metadata license null. 7개 선별 본문과 tree/기존 launcher SHA 대조, bjk110 파일 SPDX Apache-2.0 및 myllmbox recipe/image/model 권리 분리. 다음 D3c 추가 도구. 3/8 유지, 채택/배포 보류, 제품/시험/운영 변경 없음.

[직전 D3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3a.md), [D2c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2c.md), [C2b](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md). SOURCE_ONLY. 신규 비교 ref는 실제 설치/역사적 다운로드 ref가 아니다.

## 고정 비교 인벤토리
| 저장소 | 비교 ref | tree | blob | 고지 |
|---|---|---:|---:|---|
| [bjk110](https://github.com/bjk110/SPARK_Qwen3.5-122B-A10B-NVFP4/tree/1699b4c46c318a82d2c74f767f3dacaf2a65914f) | 1699b4c46c318a82d2c74f767f3dacaf2a65914f | 26 | 25 | 이름 기반 LICENSE/NOTICE/COPYRIGHT 후보 없음; metadata license null; D2c LICENSE 404 |
| [myllmbox](https://github.com/myllmbox/qwen4-35B-A3B-recipe/tree/ff349d51e83eb0388dbd83855e91b5ad45795b17) | ff349d51e83eb0388dbd83855e91b5ad45795b17 | 7 | 7 | 이름 기반 고지 후보 없음; metadata license null |

두 recursive tree 모두 truncated=false. bjk110은 기존 D2c 비교 ref 사용, myllmbox는 main git ref에서 resolve. 이름 기반 조사에 한정하며 모든 본문의 권리 부재를 증명하지 않는다. .env 본문은 조회하지 않았다. 실제 재사용/배포 기본 판정 보류.

## 직접 조회
| 고정 경로 | blob | 관측 |
|---|---|---|
| [bjk110/SPARK_Qwen3.5-122B-A10B-NVFP4/README.md](https://github.com/bjk110/SPARK_Qwen3.5-122B-A10B-NVFP4/blob/1699b4c46c318a82d2c74f767f3dacaf2a65914f/README.md) | b9af08597717927f63def24c7ba15de2b8f905b5 | archive/consolidation 안내, 모델 및 upstream 출처 |
| [bjk110/SPARK_Qwen3.5-122B-A10B-NVFP4/Dockerfile](https://github.com/bjk110/SPARK_Qwen3.5-122B-A10B-NVFP4/blob/1699b4c46c318a82d2c74f767f3dacaf2a65914f/Dockerfile) | 3f8e6f183bea8b7136ef8c442d7d3c7db48ac533 | L25/130 NVIDIA pytorch 26.01-py3, L64/83 floating FlashInfer/CUTLASS, L112–113 license-files 제거, L240 runtime 파일 COPY |
| [bjk110/SPARK_Qwen3.5-122B-A10B-NVFP4/qwen3_5_vl_moe.py](https://github.com/bjk110/SPARK_Qwen3.5-122B-A10B-NVFP4/blob/1699b4c46c318a82d2c74f767f3dacaf2a65914f/qwen3_5_vl_moe.py) | d3b6ce3457eaa2645dde33ca1a14520704c5212a | L1 Apache-2.0 SPDX, vLLM 모델 클래스 import |
| [myllmbox/qwen4-35B-A3B-recipe/README.md](https://github.com/myllmbox/qwen4-35B-A3B-recipe/blob/ff349d51e83eb0388dbd83855e91b5ad45795b17/README.md) | fbc10523563bb6a0751e31f440a0d6df7faf1574 | L26 image digest 및 vLLM 축약 ref, 모델 credit |
| [myllmbox/qwen4-35B-A3B-recipe/recipe.yaml](https://github.com/myllmbox/qwen4-35B-A3B-recipe/blob/ff349d51e83eb0388dbd83855e91b5ad45795b17/recipe.yaml) | 66b0ca9906765f43086d4bb967e694d1dbaa0c93 | L5 tag, L10 default model, L13–17 alternatives/drafter |
| [myllmbox/qwen4-35B-A3B-recipe/run.sh](https://github.com/myllmbox/qwen4-35B-A3B-recipe/blob/ff349d51e83eb0388dbd83855e91b5ad45795b17/run.sh) | 526b11cecfd98e1f83b05239b3222b7a330dd637 | L79 config main, L102 snapshot_download revision 미지정 |
| [mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/llama-swap/scripts/launch-qwen4-35b-a3b-nvfp4-dflash2.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen4-35b-a3b-nvfp4-dflash2.sh) | 7b2900ca7cef1c659c6ad52926b3383cae13c6c3 | L16 digest, 외부 recipe/model/drafter 선언 |

외부 6개 반환 SHA는 위 tree 목록과 수동 대조하여 6/6 일치. Orchestration launcher는 기존 C2b 조회 대상 재조회(동일 고정 ref); 현재 반환 SHA를 기록하며 C2b 기록과 독립 자동 대조는 하지 않았다. 두 외부 repo blob 32개 중 본문 선별 조회 6개, 미조회 26개. Dockerfile 및 run.sh는 외부 참조/권리 문자열 위주 조사.

## bjk110 권리 경계
README는 저장소 archive 및 JungkwanBan/spark_vllm_docker 통합을 보고한다. 해당 후속 repo를 동일 source로 치환하지 않는다. README는 Qwen3Next/GDN, vLLM, FlashInfer 등 credit 및 NVFP4 checkpoint와 원본 Qwen BF16 MTP 추출/병합을 명시한다(DOC_REPORTED). 파일 L1 SPDX Apache-2.0는 해당 파일의 라이선스 선언 근거이며 repo 전체 라이선스/저작권 또는 파생 코드 원본 검증이 아니다. Dockerfile L240은 이 파일을 vLLM 내부에 복사하며 기존 Orchestration의 floating raw master 다운로드와 역할이 일치한다. 실제 과거 다운로드 ref, 원본 vLLM과의 차이/NOTICE, redistribution 및 CUDA/NGC 이미지 권리 미확정. FlashInfer license-files 제거는 실제 wheel 고지 검사 항목이며 누락 단정 금지. tokenizer encoding 파일 다운로드 및 모델/benchmark 권리는 E 연결. README의 MTP 추출은 실제 재사용 승인이나 시험 결과가 아니다.

## myllmbox 권리 경계
README v1.1 image sha256:1165ebc90b8e0b4aadcf381649a51fc00723a58168e7f31b7bd1373b69ee9e6b 및 vLLM main f247de72b(축약) 선언은 Orchestration launcher L16 default digest와 문자열 일치. recipe.yaml L5는 tag v1.1만 사용; 실제 registry manifest digest, platform, SBOM, patch source, 전체 vLLM commit 및 image-source binding은 미검증. repo는 recipe와 shell scripts만 포함하고 이 tree에서 Dockerfile/patch 원문은 관측되지 않는다. README의 credit은 재사용 라이선스가 아니다. Orchestration 저자의 MIT 허가는 myllmbox 소유 recipe/script 및 외부 image에 확대하지 않는다.

recipe L10 benthecarman/Qwen4-35B-A3B-uncensored-NVFP4, L13 RadixArk/Qwen4-35B-A3B-NVFP4, L14 Qwen/Qwen4-35B-A3B-FP8, L17 RadixArk/Qwen4-35B-A3B-Dflash2. run.sh L102 snapshot_download에 revision 인자 없음. 모델 및 draft checkpoint, 변경/양자화 및 tokenizer 권리/원본 revision은 E에서 별도 확인; image digest 일치가 모델 고정 또는 recipe 권리 증명이 아니다. 실행/다운로드 없음.

## 판정 및 다음
D3b 정적 선별 조사 완료, 재사용/재배포 미승인. 다음 D3c: spark-arena/spark-arena-cli v0.1.0, charmbracelet/gum, SeraphimSerapis/tool-eval-bench의 실제 선언, 고정 비교 ref, root/하위 고지 및 artifact-source 경계. 기존 llama-benchy 근거 재사용. 이후 D3d/e package 및 D3 정합성, E 모델/데이터/자산. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED, P0.5-4 OPEN, 3/8.
