# P0.5-4 D2b — TensorFold 잔여 고지 및 파생 경계

2026-12-14 P0.5-4 D2b: 입력 b4ec77f73b232df1ed563029d65dbb1185d02869, platform-ci 49131251154 SUCCESS. TensorFold 잔여 LICENSES 8개 직접 조회 및 directory blob 8/8 일치, 누적 14/14 경로(13 unique blob). THIRD_PARTY_NOTICES 후반 선별 대조, 모델/fixture/파생 코드/빌드 권리 별도 보류. 다음 D2c LiteLLM/vLLM 하위 권리 및 실제 선언 대조. 3/8 유지, 제품/시험/운영 변경 없음.

[직전 D2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2a.md), [단계 3 manifest](external-dependency-pins-D1.json). 원본 MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark 고정 ref 9d5ad0d9143afea23876a37e557eddc2b4670fc4. SOURCE_ONLY. 실제 원저작자의 독립 원문 및 artifact 검증과 저장소 내 고지 사본을 구분한다.

## 직접 조회 및 대조
| 경로 (LICENSES/) | blob | 관측 |
|---|---|---|
| [AOTriton-MIT.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/AOTriton-MIT.txt) | 406ccdbb5e994269248362f9143c895ab3623108 | MIT / AMD 2024–2025 |
| [Apache-2.0.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/Apache-2.0.txt) | d645695673349e3947e8e5ae42332d0ac3164cd7 | Apache-2.0, root 동일 blob |
| [GigaChat4-MIT.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/GigaChat4-MIT.txt) | ce2b0fb3073e5598c938252c71033711ee9977e1 | MIT / Giga 2026 |
| [Mia-FlashNext-MIT.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/Mia-FlashNext-MIT.txt) | 2845716bf0ac6a2ac43ffa7f59fd7d17b1437fff | MIT / MiaAI-Lab 및 이전 TensorFold patch 고지 |
| [MiaAI-Lab-MIT.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/MiaAI-Lab-MIT.txt) | 2845716bf0ac6a2ac43ffa7f59fd7d17b1437fff | 위와 동일 blob, 별도 경로 |
| [Pillow-MIT-CMU.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/Pillow-MIT-CMU.txt) | c011511a4ab6bd2bc901608e6b4c0fad95fc410f | MIT-CMU, 지원 문서 고지 및 홍보 제한 |
| [PyTorch-BSD-3.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/PyTorch-BSD-3.txt) | c23172f7aff0254e4f0f163fb2e6e355cbaec5f4 | BSD-3-Clause / PyTorch 및 Caffe2 복수 저작권 |
| [avx_mathfun-zlib.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/avx_mathfun-zlib.txt) | 76ac694dc11604da2e06ee80430102610ea0ec0c | zlib / 원출처 왜곡 금지, 변경 표시, 소스 고지 유지 |

D2a directory 목록의 잔여 8개와 반환 SHA를 수동 대조하여 8/8 일치. D2a의 6개와 합계 14/14 경로, 13 unique blob. Mia 두 경로는 동일 본문이나 적용 대상은 구분한다. 과거 MIT patch 문구를 현재 TensorFold 전체 Apache-2.0 범위 또는 모든 파생 파일에 확대 적용하지 않는다.

## THIRD_PARTY_NOTICES 후반 선별 참조
[고정 고지](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/THIRD_PARTY_NOTICES.md) blob 7329d159752eb8f23e8719c752e67a1bd0b29f9a 재조회. 아래는 문서에 명시된 출처 주장(DOC_REPORTED)이며 독립 upstream 소스 대조/바이너리 검사 결과가 아니다.

| 행 범위 | 참조 및 권리 경계 | 후속 검증 |
|---|---|---|
| 178–255 | Python CUDA PyTorch/Triton 외부 공급, native captured cubin 경로; EXL3 MIT, EXLR8 CC BY 4.0 포맷/데이터, b12x Apache-2.0 RoCE 파생 | 실제 cubin 공급자/빌드 및 ref, CC BY attribution |
| 257–293 | Cloudflare Clef release code/fixture Apache-2.0 주장; z-lab/dflash MIT 및 ggml MIT 테이블; frozen Python 코드와 native 구분 | 실제 소스/fixture 및 모델 출처 |
| 295–319 | libtfgrammar archive는 xgrammar v0.2.8 Apache-2.0, dlpack Apache-2.0, picojson BSD-2-Clause를 빌드에 포함한다고 명시 | source pin, archive별 LICENSE/NOTICE, SBOM |
| 327–340 | LFM3 release 코드 LFM Open 1.0, Ripple release 및 DFlash2 config, transformers Apache-2.0 | 별도 모델 조건, 실제 파생/런타임 import |
| 372–399 | Flash Next vision patch MIT (a3aa89835022c55ca8e55008c37785954834e04f); Pillow MIT-CMU/PyTorch BSD-3-Clause 산술 및 libjpeg-turbo/libwebp 외부 runtime | patch 원본, native library 실제 배포 범위 |
| 462–481 | staging recipe e1f564eb915bb5272474b6c1c527aec3b9ed3de6 MIT, dual-Spark int4 patch 04f2b53826dca9a52893f2bce9d49bb3d1828e88 Apache-2.0 및 NOTICE | 별도 recipe 원문 및 파일별 수정 고지 |
| 488–506 | MOSS noise PyTorch/zlib 포트, DeepSeek 328건 encoder 출력 fixture MIT | 코드와 데이터 별도 원본 및 해시 |
| 508–523 | GLM, LFM, Qwen thinking-off template/토크나이저 설정은 각 모델 release 조건 | E에서 revision/license 및 파일 대조 |
| 525–556 | Unlimited-OCR-2 model card MIT 표기, LICENSE 없음이라는 원본 주장; IN22-Gen 22개 언어 문장 CC BY 4.0 | metadata-only를 원문 승인으로 승격 금지, 데이터 attribution |
| 558–598 | Inkling Small/Mini Apache-2.0 model card, tiny-random/inkling-2 및 hf-internal-testing/tiny-inkling2-mini 라이선스 미표기 주장 | 두 tiny fixture 재사용 보류, 축약 ref resolve |
| 600–666 | Inkling kernels transformers 및 vLLM 참조, Hy4 NVFP4 metadata Tencent Hy 1.0, ERNIE release config/tokenizer/header | 모델별 권리와 코드 참조 ref 구분 |
| 668–681 | GigaChat4 708B fixture MIT 주장, 37B FP8/BF16은 별도 개인 비상업 라이선스 명시 | 37B 상업 채택 보류, 원본 모델 조건 확인 |

## 판정 및 다음
TensorFold LICENSES 디렉터리 정적 고지 경로 조사 14/14 완료; 고지 전체의 파일별 출처 및 모델/바이너리 권리 미수용. 원본 주장인 no weights bundled 등을 실제 artifact 검사로 승격하지 않는다. 별도 모델/데이터 권리는 E, 실제 채택 후보별 source binding은 P0.5-5 및 후속 구현 게이트 유지. D2c: 단계 3 D2의 LiteLLM v1.108.0 및 vLLM v0.20.0/v0.29.0 고정 ref, Enterprise 제외 경계, flash-linear-attention 및 실제 Dockerfile/patch/이미지 참조를 대조한다. 이후 D3 floating/추가 도구/recipe. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED, P0.5-4 OPEN.
