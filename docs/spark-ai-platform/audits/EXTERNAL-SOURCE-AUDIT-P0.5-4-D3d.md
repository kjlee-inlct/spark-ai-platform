# P0.5-4 D3d — Python package 출처 및 라이선스

2026-12-14 P0.5-4 D3d: 입력 d79a3985dfc83b64c1a53292e1a8ab47f56125e3, platform-ci 49132826569 SUCCESS. headroom-ai 0.37.0 tag/고지/SBOM 및 PyPI ARM64 hash 선언, gguf 0.19.0 비교 소스 MIT, ruamel.yaml 0.19.1 PyPI MIT metadata 확인. Source/실제 wheel 및 전이 권리 미수용. 다음 D3e Kolibri/Mamba/FlashInfer. 3/8 유지, 제품/시험/운영 변경 없음.

[직전 D3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3c.md), [D2c 실제 선언](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2c.md), [C2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2a.md), [D1 llama.cpp](EXTERNAL-SOURCE-AUDIT-P0.5-4-D1.md). SOURCE_ONLY. C2a/D2c의 headroom-ai==0.37.0 및 gguf/ruamel.yaml import 선언을 재사용. 후자 두 실제 설치 버전 UNKNOWN.

## 고정 비교 및 직접 조회
Headroom v0.37.0 tag resolve 32d7ca4577d599b8a5f811ada74cf31504302c9d, recursive tree 2581 항목 비절단. llama.cpp 기존 비교 ref 6c59c40076c00eab49754dc955d7652d93f9e125, recursive tree 4063 항목 비절단. 9개 본문 직접 조회, 반환 blob SHA와 tree 목록 9/9 수동 일치. 전체 파일 및 전이 의존성 검사 아님.

| 고정 경로 | blob | 관측 |
|---|---|---|
| [headroomlabs-ai/headroom/LICENSE](https://github.com/headroomlabs-ai/headroom/blob/32d7ca4577d599b8a5f811ada74cf31504302c9d/LICENSE) | 6ee2620b190c4340d3f18e4ccc5ee111847b1ee3 | Apache-2.0 |
| [headroomlabs-ai/headroom/NOTICE](https://github.com/headroomlabs-ai/headroom/blob/32d7ca4577d599b8a5f811ada74cf31504302c9d/NOTICE) | 67d8975deda714f550614f6120722e3796a09dcc | Python 및 vendored dashboard 별도 고지 |
| [headroomlabs-ai/headroom/plugins/headroom-oauth2/LICENSE](https://github.com/headroomlabs-ai/headroom/blob/32d7ca4577d599b8a5f811ada74cf31504302c9d/plugins/headroom-oauth2/LICENSE) | ee9f7af71d8656e564b5f57f6f6849222f154dcf | Apache-2.0 SPDX/원문 링크; publish 때 원문 포함 주장 |
| [headroomlabs-ai/headroom/pyproject.toml](https://github.com/headroomlabs-ai/headroom/blob/32d7ca4577d599b8a5f811ada74cf31504302c9d/pyproject.toml) | 09a9cedfa53fa32848b477f079d160f2398d05b2 | 0.37.0, maturin, license metadata 및 sdist include |
| [headroomlabs-ai/headroom/Cargo.toml](https://github.com/headroomlabs-ai/headroom/blob/32d7ca4577d599b8a5f811ada74cf31504302c9d/Cargo.toml) | 32fd4aed41d3f1c00d51523cc266989b31a57a9b | Rust workspace Apache-2.0 및 crate 선언 |
| [headroomlabs-ai/headroom/sbom/headroom-python-licenses.csv](https://github.com/headroomlabs-ai/headroom/blob/32d7ca4577d599b8a5f811ada74cf31504302c9d/sbom/headroom-python-licenses.csv) | 680c664ef24a2f739e9ae2b730606aec5a848139 | 330 data lines (332 split lines including header/trailing newline), license metadata |
| [ggml-org/llama.cpp/gguf-py/LICENSE](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/gguf-py/LICENSE) | 76f67efdc6470081b512a8db5bf2b1d4962d9c3c | MIT Georgi Gerganov |
| [ggml-org/llama.cpp/gguf-py/pyproject.toml](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/gguf-py/pyproject.toml) | 07e6f7fee82d3da7f870c2ad44969842a54131c2 | 0.19.0, MIT metadata, numpy/tqdm/pyyaml/requests 및 GUI PySide6 |
| [ggml-org/llama.cpp/gguf-py/README.md](https://github.com/ggml-org/llama.cpp/blob/6c59c40076c00eab49754dc955d7652d93f9e125/gguf-py/README.md) | ca7e09c68184f28b23a35ec7d611ff6ca117433c | package release tag 형식 및 설치 선언 |

## Headroom 0.37.0
[PyPI 고정 release](https://pypi.org/project/headroom-ai/0.37.0/) 2026-08-27, ARM64 Linux cp310-abi3-manylinux_2_28_aarch64 wheel sha256 bc30d31a6b9336155d62bbdd99f3c2f6c5a1ed3882a8730ea0cd8ede4c40fa19; sdist sha256 7ffdecba91ce44dd02f1601499f6c935c47374b7cb6ec61e569b816a4bb78a26. PyPI는 Trusted Publishing Yes와 wheel Without provenance를 표시한다. 이는 registry 선언이며 다운로드/byte hash 검증, tag-to-wheel build attestation 또는 현재 설치 증명 아님.

NOTICE의 tiktoken/Pydantic/FastAPI/Tailwind/Alpine MIT, NumPy BSD-3-Clause, htmx Zero-Clause BSD, sentence-transformers Apache-2.0 및 모델별 권리 경고를 유지. OAuth2 plugin 고지는 원문 링크이며 배포 시 원문 포함 주장은 독립 검증 없음. Maturin Python+Rust wheel, Cargo workspace 및 crate 전이 권리 별도. Python SBOM CSV의 metadata는 실제 default wheel closure가 아니다. 예: chardet LGPLv2+, docutils 복수 분류, tld MPL/GPL/LGPL 대안, fastembed Other/Proprietary, headroom-security Proprietary, aurelio-sdk/hnswlib 등 UNKNOWN. 해당 표기만으로 실제 라이선스/포함 여부/금지 판정을 확정하지 않는다. 채택 시 실제 extras 및 resolved dependencies, Rust crate, vendored assets, wheel LICENSE/NOTICE 검증 후 분류. 외부 model/provider 처리 권리와 운영 승인 별도.

## gguf / ruamel.yaml
[gguf 0.19.0 PyPI](https://pypi.org/project/gguf/0.19.0/) MIT metadata와 비교 llama.cpp gguf-py 0.19.0 및 MIT 원문 일치. 실제 Orchestration 설치 버전, wheel-source binding, optional GUI PySide6 및 기타 resolved dependency 권리 미확정. GGUF reader/writer 권리는 변환 대상 model/weights 권리와 분리(E).

[ruamel.yaml 0.19.1 PyPI](https://pypi.org/project/ruamel.yaml/0.19.1/) 2026-01-02 MIT metadata, [공식 문서](https://yaml.dev/doc/ruamel-yaml/)와 [SourceForge](https://sourceforge.net/projects/ruamel-yaml/) 원본 위치 확인. 공식 문서는 0.19.1부터 clib/clibz 기본 의존성 제거를 설명한다; 실제 버전 미고정이므로 이전 버전/optional extras를 제외하지 않는다. SourceForge 고정 source revision 및 LICENSE 원문/배포 파일은 미확보, METADATA_ONLY. 비교 버전을 설치 pin으로 승격하지 않음.

## 판정/다음
D3d 직접 package 정적 관측 완료(제한 포함), 실제 채택 및 배포 보류. D3e: aleph-alpha-inference==1.0.0, causal-conv1d, mamba_ssm, flashinfer-python/cubin==0.6.8.post1 등 직접 선언의 package/source 권리 및 NVIDIA CUTLASS DSL 경계. 이후 D3 정합성 및 E 모델/데이터/자산. 제품/시험/운영 변경 없음, NOT_RUN/NOT_CERTIFIED, P0.5-4 OPEN 3/8.
