# P0.5-4 D2a — TensorFold 하위 및 모델 고지

2026-12-14 P0.5-4 D2a: 입력 26a450f126c3db935079c46b8d2fd1f22c48049b, platform-ci 49130971980 SUCCESS. TensorFold 고정 ref 고지 13개 본문 조회, 기존 mobile/fixture blob 6/6 일치, LICENSES 14개 및 THIRD_PARTY_NOTICES 42개 하위 제목 인덱스 조사. 별도 모델 라이선스 5개 사본 확인. 다음 D2b 잔여 LICENSES 및 상세 고지 대조, LiteLLM/vLLM 이후. 3/8 유지, 제품/시험/운영 변경 없음.

[기존 D1](EXTERNAL-SOURCE-AUDIT-P0.5-4-D1.md), [단계 3 manifest](external-dependency-pins-D1.json). MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark 고정 ref 9d5ad0d9143afea23876a37e557eddc2b4670fc4. 외부 고지의 관측이며 원저작자 전체 권리 및 배포 적합성 판정이 아니다.

## 직접 조회 근거
| 경로 | blob | 관측 |
|---|---|---|
| [LICENSES/MIT.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/MIT.txt) | a8e21673dd7b84698ff4a30cd5b8015771f2f367 | MIT 이전 코드 |
| [THIRD_PARTY_NOTICES.md](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/THIRD_PARTY_NOTICES.md) | 7329d159752eb8f23e8719c752e67a1bd0b29f9a | 복합 출처, 682 split lines, 제목 인덱스 조사 |
| [app/mobile/vendor/braces/LICENSE](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/app/mobile/vendor/braces/LICENSE) | 9af4a67d206f24ecdbb5fdff2839041ca0bbd346 | MIT |
| [app/mobile/vendor/decode-uri-component/LICENSE](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/app/mobile/vendor/decode-uri-component/LICENSE) | 8dbcd5316fa58e19e4ce1b736f0357c9a81d5279 | MIT |
| [app/mobile/vendor/node-forge/LICENSE](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/app/mobile/vendor/node-forge/LICENSE) | 2b48a95b25f7467d267257a7c3ba9ebd4f9fd8ed | BSD-3-Clause 또는 GPL version 2 |
| [app/mobile/vendor/sprintf-js/LICENSE](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/app/mobile/vendor/sprintf-js/LICENSE) | 663ac52e4d8cd9eaf2a25080f3d0545f798b877c | BSD-3-Clause |
| [app/mobile/vendor/tensorfold-kokoro-phonemizer/LICENSE](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/app/mobile/vendor/tensorfold-kokoro-phonemizer/LICENSE) | 814d6fdf8bc13feebd6f503bf1c3580c22d8af54 | MIT |
| [zig/src/server/fixtures/deepseek_v41_encoder/LICENSE](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/zig/src/server/fixtures/deepseek_v41_encoder/LICENSE) | c1f7a78e89e4e4dc7b86664c3b3c76eb5eee1785 | MIT DeepSeek |
| [LICENSES/Kimi-K3.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/Kimi-K3.txt) | 5c032baa6dcf2b147f32e6bb75a5f6246e406536 | 별도 Kimi 조건 |
| [LICENSES/Kimi-K3.1-Pro.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/Kimi-K3.1-Pro.txt) | c33f1d2b82911b6e8bb7dd4cb938bf0cc3e8fdf0 | 별도 Kimi 조건 |
| [LICENSES/LFM-Open-1.0.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/LFM-Open-1.0.txt) | 94dabacc2b472b7c31698c3e6beea7b2bef6aab0 | 상업 이용 제한 |
| [LICENSES/NVIDIA-OpenMDW-1.1.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/NVIDIA-OpenMDW-1.1.txt) | 3618e26f595c524d2aee87535e8ed4257cfd1adb | 별도 모델/코드 및 tokenizer 권리 |
| [LICENSES/Tencent-Hy-1.0.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/Tencent-Hy-1.0.txt) | 2be6f88597077cc42c495586eaf4fb6c6587e33c | MaaS 별도 계약 조건 |

Mobile 5개 및 Zig fixture 1개는 기존 manifest와 6/6 일치. LICENSES 하위 6개 직접 조회 SHA는 directory API와 6/6 일치. THIRD_PARTY_NOTICES 전체 본문 반환 및 제목/참조 추출, 내용은 선별 검토(전체 682행 세부 권리 감사 아님). node-forge는 BSD 선택 후보로만 기록하고 GPL 선택 및 실제 payload 고지는 미확정.

## 복합 권리 경계
- Kimi K3/K3.1-Pro: 사본 §2의 MaaS 및 12개월 합산 매출 2천만 USD 초과 조건에서 별도 계약, §3 대규모 제품/서비스 표시 조건, §4 내부 이용 등 예외. 모델뿐 아니라 release code/config 범위도 명시. 원본 모델 revision 및 실제 파생 경계 E에서 확인.
- LFM Open 1.0: 연매출 1천만 USD 기준 정의와 §5 상업 이용 제한. 경계값 및 실제 적용은 원문/법적 검토 필요. Apache-2.0과 동일시 금지.
- NVIDIA OpenMDW 1.1: 모델 자료 배포 시 계약 및 출처 고지 보존, 해당 사본 서두 tokenizer MIT 별도 표기. 실제 tokenizer 원본 및 권리 미검증.
- Tencent Hy 1.0: Apache-2.0 변형이며 동일 라이선스 아님. §10 MaaS 추가 조건 및 내부 이용 예외. 실제 대상/조건 충족 미검증.
- THIRD_PARTY_NOTICES 선별 관측: L3 ByteHinge codec, L9 Kimi release fixture 및 native adapter, L44 Nemotron, L70 MLX, L80 Flash Next, L96 GLM, L139 Gemma, L178 CUDA. 후반 L272 vendored code/weights, L295 grammar, L430 DeepSeek checkpoint, L499 chat fixture, L629 Hy4 및 L668 GigaChat fixture 제목 확인. 코드/가중치/데이터별 권리 원문과 실제 파생 범위는 별도. 이 고지 사본만으로 전체 TensorFold를 단일 Apache/MIT로 재배포 승인하지 않는다.

## D2b 정확한 재개 목록
LICENSES directory 14개 중 이번 직접 조회 6개, 남은 8개 아래 기록. 동일 blob은 재사용 가능하나 경로별 범위는 별도. Apache-2.0은 기존 root 동일 blob.

| 경로 (LICENSES/) | blob |
|---|---|
| [AOTriton-MIT.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/AOTriton-MIT.txt) | 406ccdbb5e994269248362f9143c895ab3623108 |
| [Apache-2.0.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/Apache-2.0.txt) | d645695673349e3947e8e5ae42332d0ac3164cd7 |
| [GigaChat4-MIT.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/GigaChat4-MIT.txt) | ce2b0fb3073e5598c938252c71033711ee9977e1 |
| [Mia-FlashNext-MIT.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/Mia-FlashNext-MIT.txt) | 2845716bf0ac6a2ac43ffa7f59fd7d17b1437fff |
| [MiaAI-Lab-MIT.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/MiaAI-Lab-MIT.txt) | 2845716bf0ac6a2ac43ffa7f59fd7d17b1437fff |
| [Pillow-MIT-CMU.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/Pillow-MIT-CMU.txt) | c011511a4ab6bd2bc901608e6b4c0fad95fc410f |
| [PyTorch-BSD-3.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/PyTorch-BSD-3.txt) | c23172f7aff0254e4f0f163fb2e6e355cbaec5f4 |
| [avx_mathfun-zlib.txt](https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark/blob/9d5ad0d9143afea23876a37e557eddc2b4670fc4/TensorFold/LICENSES/avx_mathfun-zlib.txt) | 76ac694dc11604da2e06ee80430102610ea0ec0c |

다음 D2b: 남은 8개 및 THIRD_PARTY_NOTICES 후반/실제 참조 선별 대조, 이후 LiteLLM/vLLM 별도 고지. D3 floating 및 추가 외부 도구/recipe, E 모델/자산. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 기존 manifest 보존, 실제 채택/배포 보류.
