# P0.5-3 부분 C — 계승 Alzeo Engine 및 Dependency Pin

입력 85c06096e71c66801f0e63d837a5ddb739229cfb, PR #6 Draft, platform-ci 49052169499 SUCCESS. 이전 diff 9개 Markdown 확인. SOURCE_ONLY. [부분 B](EXTERNAL-SOURCE-AUDIT-P0.5-3-B.md). 원격 tree 비절단 및 root install.sh, lanes/install*.sh 20개, lanes/tensorfold-lane.sh, tools/check-pins.sh, docs/licenses.md 총 24개 고유 본문 직접 조회. 선별 선언 근거이며 실제 다운로드·빌드·registry/서명/라이선스 원문 확인 아님. 기존 사용자 설정이나 기본값을 변경하지 않는다.

## Engine Image full digest 선언

| 원본 image 및 sha256 digest | 선언 파일:행 | 계승 고지 docs/licenses.md |
|---|---|---|
| lmsysorg/sglang@sha256:02dea624d027bf1ecd8bbab4638b7c8481f8bb90a882c5b187e609c6b7110c97 | install.sh:210, install-lfm25.sh:81, install-embeddings.sh:87, install-clipstral.sh:88, install-ocr.sh:99 | L154,158 |
| lmsysorg/sglang@sha256:3e79541d1e2a6818979c4aa9ca1fa63d6961d7bc50120867953ea6baaf1d8f62 | install.sh:302 | L155 |
| lmsysorg/sglang@sha256:bc811ac7ac68c6fca116a49750baca817b8613a30abface8a347682b55d132e3 | install-inkling.sh:84 | L156 |
| lmsysorg/sglang@sha256:ee7b5f2e97a68a122f172f26bbb6bc76f7f3e505999f302059364fd4d44eefaf | install-qwen4-35b.sh:91 | L157 |
| vllm/vllm-openai@sha256:18372a7224938643461b846fb64c5c9d3d6e9727e82caf2dc3043e620c9d4d7a | install-kolibri.sh:89 | L160 |
| vllm/vllm-openai@sha256:1ee85ca80e0fc110017d79ea2081a0cbef9a208a05d7f22724801bcf6a956620 | install-nemotron.sh:79 | L161 |
| vllm/vllm-openai@sha256:19cfbac06cfed28a2eb2c08950e62b4b07fd6e20685ad6e10f9422236d39e519 | install-lfm3.sh:81 | L162 |
| eugr/spark-vllm-b12x@sha256:03a956544e9f9b4b7ba91690469fbe7848bdbef29a7d2e0f5788368467bb3595 | install-flash-local.sh:104 | L163 (image 자체 권리 미확인) |
| ghcr.io/ggml-org/llama.cpp@sha256:a5600a59c704208491adbb96505454a8d3d4cd3a9db48b03cf2760b660b7fd16 | install-flash-unsloth.sh:139, install-transcribe.sh:98 | L165 |
| ghcr.io/hasso5703/tensorfold-miaai@sha256:8239a5702aed8df406eae51b2043484c0d7257064a6b22f9fbdeffe7e7715cd5 | tensorfold-lane.sh:34 | L164 (recipe 권리와 image 분리) |

위 10개 고유 digest 선언. lanes/ 접두사 생략한 installer는 모두 lanes/ 하위. install.sh L210/302 환경 override, L521–522 serve image override 가능; 고정 기본값은 실제 운영 image 증명이 아니다. install-nemotron-super.sh:98, install-ornith-122b.sh:97, install-qwen4-35b-fp8.sh:163, install-cyber-frost-35b.sh:163은 공유 image 변수/파생 tag 사용. tools/check-pins.sh L622–648은 digest 확인 호출 및 공유 image 동일성 확인을 포함한다. TensorFold 조건부 skip 주석과 실제 digest 선언을 구별한다. docs/licenses.md L154–166의 engine 권리/버전 표기는 INHERITED_REPORTED이며 container 전체 권리 보증 아님. L164는 발행 후 digest 고정 설명이지만 실제 코드에는 full digest 있음. 기존 문서 수정 없이 관측 기록.

## Source revision 및 패키지 선별 pin
| 참조 | 값 | 파일:행 |
|---|---|---|
| SGLang Diffusion source | e00930c5489053f26d86b179cee0d087f846acbb | install-image.sh:118, install-video.sh:124 |
| SGLang Diffusion wheel | 0.5.21 | install-image.sh:121, install-video.sh:126 |
| SGLang H3 source | 49f1a44ee348373d29c9292ea36cd45f054ba18a | install-image-h3.sh:130 |
| SGLang H3 wheel | 0.5.23 | install-image-h3.sh:134 |
| llama.cpp speech | 6c59c40076c00eab49754dc955d7652d93f9e125 | install-speech.sh:75 |
| TensorFold recipe (MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark) | 9d5ad0d9143afea23876a37e557eddc2b4670fc4 | tensorfold-lane.sh:35–36 |
| aleph-alpha-inference 1.0.0 wheel SHA256 | 5a0ca118e67924f10c4f9c04dd64bef117007a17dd820233a8841b9cb8d6f211 | install-kolibri.sh:90–92 |
| b12x 1.5.1 wheel SHA256 | 8731e23571d8d45db26d78e7699ec0b23e7ba20b52487adf8c1063c8d8b53a3d | install-nemotron.sh:81–83 |
| pypdfium2 5.15.2 aarch64 wheel SHA256 | dd46e93c0c3a73f6cea8489baff6d77a5d0759dd53fbbce0aeb49c91830176fc | install-ocr.sh:103–106 |
| flashinfer-cubin 0.7.2 SHA256 | 31704fa5b2562d459d34c67cee9e80e0abb96c82f89943d542276d5a92c88079 | install-image-h3.sh:147–148 |
| flashinfer-jit-cache 0.7.2+cu130 aarch64 SHA256 | 157e74a786c84df49c59cf1d7568a531a8833ec47a58e9fd52de52737705cc21 | install-image-h3.sh:149–155 |
| flash-attn-4 | 4.0.0b38 | install-image-h3.sh:141 |
| OpenCode 1.19.6 asset SHA256 | 5b68c1f4c5e75b4134e664cc8f36d634d64208d4fcfe5bcf3b48bab699c2dbac | install.sh:543–544 |
| OpenCode 2.4.3 asset SHA256 | 6c7390a391917b0c241a1530b2efb40ac7255d9a2c49dd363f5c7dc8178adaeb | install.sh:564–565 |

Source commit와 wheel version은 동일 산출물임을 증명하지 않는다. 환경 override 가능한 PIN도 기본 선언만 기록. 모델/draft/tokenizer/LFS와 전체 전이 package 및 실제 asset 해시 검증은 단계 4; 기존 docs/licenses.md L168–183 및 SA-10과 연결. 단계 3의 scope를 runtime lock 구축으로 확장하지 않는다.

## 입력 파일 식별자
| path | blob SHA |
|---|---|
| docs/licenses.md | 5160b78205ac6cea0845903810d90c3e420b94cc |
| install.sh | 392533e641cc49e04a7970b43ee2d03f89946a2a |
| lanes/install-clipstral.sh | 561f3c13cc5486bb9e998b8f0cf2c20b6a84a5c5 |
| lanes/install-cyber-frost-35b.sh | 1ea5bf531b991a6b544932bcbf0fd8f256664dd4 |
| lanes/install-embeddings.sh | b90e91373066a6b18764596017aa3cafad864c2b |
| lanes/install-flash-local.sh | be99cb7a26c2a3953b51efa677df41952a338731 |
| lanes/install-flash-unsloth.sh | 679fd52e4d775f73f0c9afb18c3fc5a1b885e236 |
| lanes/install-image-h3.sh | 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4 |
| lanes/install-image.sh | d1031bd5b9389fd3beb809d38b54abe897eb2a72 |
| lanes/install-inkling.sh | 440d5ace725a568670c6a8195d0d388bed6e93b1 |
| lanes/install-kolibri.sh | c9b88f9e8459c88b762b4b386a3d0954041c0cd9 |
| lanes/install-lfm25.sh | 68062cf847b6d71e3c7598b944a5dc25a43aa6ca |
| lanes/install-lfm3.sh | d8142443b9eb41e8369320ffd72cff5fd8932ab7 |
| lanes/install-nemotron-super.sh | 72bda7a208e9f338c30ef0fd0d9add8700478fb5 |
| lanes/install-nemotron.sh | e9f40e5c7109a7ac0ac2e70a550dee18896f2667 |
| lanes/install-ocr.sh | a43d430eeb737d4f6c5621d5261f6c4d772ebe2f |
| lanes/install-ornith-122b.sh | b4b8d91786ab806ee402d184b3032453bd196185 |
| lanes/install-qwen4-35b-fp8.sh | 83768b343d0d7f99e26b1356e551259fdd23baf0 |
| lanes/install-qwen4-35b.sh | 6c3be59143b9e2eb4c67b731ba46ec23bde557be |
| lanes/install-speech.sh | cc87122b36745055b31595a2e0c8a0994d334783 |
| lanes/install-transcribe.sh | 36f8b7e9c6952558993b0598a4966aae906fb7da |
| lanes/install-video.sh | d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a |
| lanes/tensorfold-lane.sh | 4d1eb15a7150aca97403fdeea413c456ddee2949 |
| tools/check-pins.sh | 1bef47f017adad9e1d08286224f83a481fbf368e |

## 다음 정확한 재개 위치
P0.5-3 부분 D: 공식 upstream 고정 LICENSE 직접 조회. 우선 sgl-project/sglang e00930c5489053f26d86b179cee0d087f846acbb 및 49f1a44ee348373d29c9292ea36cd45f054ba18a, ggml-org/llama.cpp 6c59c40076c00eab49754dc955d7652d93f9e125, MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark 9d5ad0d9143afea23876a37e557eddc2b4670fc4의 실제 LICENSE/고지. 이어 LiteLLM v1.108.0, vLLM 0.20.0/0.29.0 및 확인 가능한 기존 참조, llama-swap/Ollama/SparkRun 등 미고정 후보의 공식 비교 ref를 구분하여 조사한다. tag resolve 실패/불명확하면 UNKNOWN, 미채택은 UNSELECTED; image digest를 source SHA로 추정하지 않는다. 단계 3 미완료, 2/8 유지. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.
