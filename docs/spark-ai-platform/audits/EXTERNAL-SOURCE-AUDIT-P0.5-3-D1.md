# P0.5-3 부분 D1 — 계승 고정 upstream 원문 확인

입력 b5cb394bbcee366f6330899ad9993202a980aee4, PR #6 Draft, platform-ci 49052520411 SUCCESS. 이전 diff 9개 Markdown 확인. SOURCE_ONLY. [부분 C](EXTERNAL-SOURCE-AUDIT-P0.5-3-C.md), [고정 의존성 고지 인덱스](external-dependency-pins-D1.json). 실제 installer 선언의 4개 commit을 GitHub commit API 및 비절단 recursive tree로 직접 조회. 16개 (ref,path) 본문 직접 조회. 원문은 immutable URL/Blob에 결합하며 license 텍스트를 임의 변경하지 않는다. 이번에는 root 고지와 선택된 하위 고지만 읽었으며 나머지 후보는 단계 4 대상이다.

| upstream | 실제 선언 commit | root LICENSE blob | 확인 |
|---|---|---|---|
| sgl-project/sglang | e00930c5489053f26d86b179cee0d087f846acbb | 9c422689c8f5c317c7c65153b1209349ec57007e | Apache-2.0 원문 조회 |
| sgl-project/sglang | 49f1a44ee348373d29c9292ea36cd45f054ba18a | 9c422689c8f5c317c7c65153b1209349ec57007e | Apache-2.0 원문 조회 |
| ggml-org/llama.cpp | 6c59c40076c00eab49754dc955d7652d93f9e125 | e7dca554bcb802f98408383a864404e3aa4eacca | MIT 원문 조회 |
| MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark | 9d5ad0d9143afea23876a37e557eddc2b4670fc4 | d645695673349e3947e8e5ae42332d0ac3164cd7 | Apache-2.0 원문 조회 |

## 고지 관측
- SGLang 두 ref tree 각각 11362/14042 항목, 이름 기반 고지 후보 각각 6개 동일. root Apache-2.0, docs/LICENSE Apache-2.0 별도 blob, aot/LICENSE root와 동일 blob. deep_select/vendor/LICENSE MIT DeepSeek 2025 (5c48bdc9f6ef95f725096ff5434012da927b516f), flash_attn/cute/LICENSE BSD-3-Clause (5860e4b33f3d9d85fc636137c559331d51783a5b). gateway LICENSE tree 크기 10 bytes인데 fetch 본문은 Apache-2.0 202줄; 링크/해석 경계로 기록, 본문과 해당 blob의 byte 일치 미확인. 다음 파일별 감사에서 mode 및 raw blob 확인.
- llama.cpp tree 4063 항목, 이름 기반 11개 후보(root와 cmake/license.cmake 포함; 후자는 고지 자체로 단정하지 않음). root MIT, Copyright 2023–2026 The ggml authors. gguf-py/LICENSE MIT Georgi Gerganov 2023 (76f67efdc6470081b512a8db5bf2b1d4962d9c3c); sha256 vendor public-domain 표기 (950b19483ab03709fc810c59a76c24666b99dab2), xxhash BSD-2-Clause Yann Collet 2012–2021 (e4c5da7234eca7baad9a46f0b144e49ccad2e500). 나머지 고지 본문 미확인.
- MiaAI-Lab tree 16569 항목, 이름 기반 15개 후보(notice-accessibility.test.tsx false-positive 포함). root 및 TensorFold/LICENSE 동일 Apache-2.0 blob. root NOTICE 1b813c9ebfa20f0ac957969e4dc049e531821b4f L1–13: MiaAI-Lab 2026, modified TensorFold, DFlash2 adaptation, optional Looped-Qwen4 bridge 출처; 모델/drafter/adapter weights 미배포라는 원본 주장. TensorFold/NOTICE 50e45b9ac90ea00ca45ab7afbdf3590b696e53d1 L1–8: 0.6.0부터 Apache-2.0, 이전 MIT 코드 고지 LICENSES/MIT.txt 및 THIRD_PARTY_NOTICES.md 참조. 이 경로들은 basename 검색만으로 포괄되지 않는다. TensorFold/web/NOTICE e9836e0b3a1d1b36d0e073a7a5ee2b51579dfdb6 L3–6/20: TensorFold Studio b51b209cf2e338aa7c6e618e127e4cf1cee4b021 Apache-2.0 및 data licenses 별도. app/build/voice/NOTICE.txt 35fd94a3aff0503563efbedb279c9874d7b3b749 L3–29: Kokoro, ONNX Runtime, HeadTTS, CMU dictionary 및 별도 배포 고지. 각 권리의 실제 외부 원문/범위 검증 단계 4.

## 판정 및 다음
고정 source ref root LICENSE 4/4 직접 확인. image digest와 source commit 또는 wheel payload 동일성은 별도 증명 필요. Apache-2.0 고지·변경 표시·NOTICE 의무와 MIT/BSD 고지를 각각 보존한다. 기존 engine/운영/권리 미확인 상태 유지. 다음 D2: LiteLLM v1.108.0, vLLM v0.20.0/v0.29.0의 tag를 실제 commit으로 resolve하고 LICENSE/NOTICE를 고정 조회; 실패는 UNKNOWN. D3: llama-swap/Ollama/SparkRun 공식 비교 ref 및 필요 시 eugr build repo를 별도 기록; floating 사용 ref를 확정하지 않음. 단계 3 수용은 D2/D3 이후 검토. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 2/8 유지.
