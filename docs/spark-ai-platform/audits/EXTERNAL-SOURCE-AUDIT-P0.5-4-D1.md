# P0.5-4 D1 — SGLang 및 llama.cpp 하위 고지

2026-12-14 P0.5-4 D1: 입력 c417da129b6e678c33241920c7d97053818cbabf, platform-ci 49117188883 SUCCESS, PR #6 Draft. SGLang gateway LICENSE symlink raw blob ../LICENSE 확인(두 고정 ref 동일 mode/blob), llama.cpp 잔여 7개 고지/생성 스크립트 직접 조회 및 기존 manifest blob 7/7 대조. 다음 D2 TensorFold 하위 고지 및 LiteLLM/vLLM 권리 경계. 3/8 유지, artifact-source 및 배포 권리 미확정, 제품/시험/운영 변경 없음.

## 입력 및 범위
[기존 D1 manifest](external-dependency-pins-D1.json), [단계 3 조사](EXTERNAL-SOURCE-AUDIT-P0.5-3-D1.md), [C 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md). 기존 고정 ref의 미해결 고지 후보만 조회하며 실제 빌드/다운로드/설치 없음.

## SGLang
두 고정 ref e00930c5489053f26d86b179cee0d087f846acbb 및 49f1a44ee348373d29c9292ea36cd45f054ba18a의 기존 manifest에서 sgl-model-gateway/LICENSE는 mode 120000, 10 bytes, 동일 blob ea5b60640b01f74e295037aa8a6b7d4ea278a739. 이번 [raw blob](https://api.github.com/repos/sgl-project/sglang/git/blobs/ea5b60640b01f74e295037aa8a6b7d4ea278a739) 조회 결과 정확히 ../LICENSE. 두 ref의 root Apache-2.0 LICENSE blob 9c422689c8f5c317c7c65153b1209349ec57007e와 연결되는 상대 symlink임을 확인. 기존 파일 조회에서 202줄이 반환된 이유는 링크 대상 해석과 일치한다. 링크 자체를 Apache 원문 bytes로 간주하지 않는다. root/docs/aot/deep_select/flash_attn 고지의 기존 근거 보존. Rust/Python 패키지 및 실제 image 구성은 별도 미검증.

## llama.cpp
고정 ref 6c59c40076c00eab49754dc955d7652d93f9e125. 아래 7개 본문과 반환 SHA를 기존 manifest에 대조하여 7/7 일치 확인(수동 대조).

| 경로 | Blob SHA | 판정 |
|---|---|---|
| [cmake/license.cmake](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/cmake/license.cmake) | de066603ba5e99d0ae4633647e69ef435f6824fd | 고지 생성 코드, 라이선스 문서 자체 아님 |
| [licenses/LICENSE-jsonhpp](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/licenses/LICENSE-jsonhpp) | b5a10275c1cdff6d2d1b4d84f51922d42499dec5 | MIT / Niels Lohmann 2013–2025 |
| [tools/ui/src/lib/vendors/big-integer/LICENSE](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/tools/ui/src/lib/vendors/big-integer/LICENSE) | 3ce22da38ff6f4c76047a72094eb431619df2b72 | Unlicense 원문 |
| [tools/ui/src/lib/vendors/decimal.js/LICENCE.md](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/tools/ui/src/lib/vendors/decimal.js/LICENCE.md) | 57740b9d4d86aedf5d518f2f363d5cf192c54127 | MIT / Michael Mclaughlin 2025 |
| [tools/ui/src/lib/vendors/nerdamer-prime/LICENSE](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/tools/ui/src/lib/vendors/nerdamer-prime/LICENSE) | 1a62b421bd34fcdfad484de50d955e3065230787 | MIT / together-science 2023 |
| [vendor/cpp-httplib/LICENSE](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/vendor/cpp-httplib/LICENSE) | 3e5ed359a2bb16f52c383745c25f14bb7a81c9e4 | MIT / yhirose 2017 |
| [vendor/hash/rotate-bits/LICENSE.md](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/vendor/hash/rotate-bits/LICENSE.md) | 4a07c57f26755bfe13453ad4a23f8ebb8b3d3d92 | MIT / William Casarin 2021 |

cmake/license.cmake는 license_add_file에서 고지 본문을 누적하며 파일 누락 시 warning, license_generate에서 license.cpp를 생성하여 대상에 추가한다. 대상이 없으면 fatal error. 따라서 해당 스크립트 존재만으로 모든 고지가 binary에 포함된다고 판단할 수 없다. 실제 호출자/빌드 대상/패키징 대조 필요. 기존 root MIT, gguf-py MIT, sha256 public-domain 표기, xxhash BSD-2-Clause 근거와 합쳐 이름 기반 11개 후보의 본문 조사 완료(고지 10개 및 생성 코드 1개). 실제 vendor 코드 버전/산출물 포함 범위/법적 적용은 미확정. Unlicense 문구는 원문 관측이며 모든 관할에서의 권리 포기를 단정하지 않는다.

## 다음 및 제한
D2: MiaAI-Lab 고정 ref 9d5ad0d9143afea23876a37e557eddc2b4670fc4의 TensorFold/LICENSES/MIT.txt, THIRD_PARTY_NOTICES.md, app/mobile/vendor 5개 및 zig fixture 고지 확인. 이어 LiteLLM Enterprise/vLLM 별도 고지와 실제 참조 대조. 이후 D3 floating 의존성, 추가 외부 recipe/도구 및 image/패키지 권리, E 모델/자산. P0.5-4 OPEN, 3/8. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 기존 manifest와 이력 변경 없음.
