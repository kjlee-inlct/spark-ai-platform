# P0.5-4 D3a — Floating engine 및 빌드 출처

2026-12-14 P0.5-4 D3a: 입력 c5cfa4df0afcaabf347a9e21c0abd023c39657f1, platform-ci 49131942662 SUCCESS, 직전 diff Markdown 8개. Floating engine/build 선언 및 Go 고지 생성, SparkRun vendor pin, moby profile 원본 blob 일치, OCI Relay 원본 LICENSE 일치 확인. 다음 D3b bjk110/myllmbox 추가 출처. 3/8 유지, artifact-source 및 배포 보류, 제품/시험/운영 변경 없음.

[직전 D2c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2c.md), [기존 D3 pin](EXTERNAL-SOURCE-AUDIT-P0.5-3-D3.md), [manifest](external-dependency-pins-D3.json). 기존 root/하위 고지 근거를 유지하고 실제 선언 및 원본 연결을 선별 확인한다. 비교 SHA를 실제 설치 pin으로 변경하지 않는다.

## 고정 소스 선별 조회
| 파일 (고정 URL) | blob | 관측 |
|---|---|---|
| [mostlygeek/llama-swap/go.mod](https://github.com/mostlygeek/llama-swap/blob/8f8413de8d3e1ae71ea4c461dc7d638523e37fd9/go.mod) | 03010f4e84995deb700aa57535a6fdec04776b85 | Go direct/indirect dependencies; root MIT로 확대 금지 |
| [mostlygeek/llama-swap/.goreleaser.yaml](https://github.com/mostlygeek/llama-swap/blob/8f8413de8d3e1ae71ea4c461dc7d638523e37fd9/.goreleaser.yaml) | 40f1ae79f9443f994b23ca405d292704cb2f9a66 | embed_ui/embed_src, release tag/short commit, ARM64 archive |
| [ollama/ollama/go.mod](https://github.com/ollama/ollama/blob/1d3e7b7cc6b70af7816cf832f30f6901d66a06bb/go.mod) | f786c6a77c11ed1285a12811d41027587b8a90e8 | Go 및 native 관련 의존성 선언 |
| [ollama/ollama/cmake/generate_go_license.cmake](https://github.com/ollama/ollama/blob/1d3e7b7cc6b70af7816cf832f30f6901d66a06bb/cmake/generate_go_license.cmake) | 5bb4b8293f08babb334299d6a64885243adc0fce | go-licenses/v2 v2.0.1, GOOS/GOARCH별 수집, GO_LICENSE 생성 |
| [spark-arena/sparkrun/pyproject.toml](https://github.com/spark-arena/sparkrun/blob/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/pyproject.toml) | 25cd98082b5c33a5a8b1530d6cecf54529fd5511 | license-files 및 package-data, vendor 및 bundled binary 선언 |
| [spark-arena/sparkrun/src/sparkrun/plugins/oci_relay/COPYRIGHT](https://github.com/spark-arena/sparkrun/blob/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/src/sparkrun/plugins/oci_relay/COPYRIGHT) | ebf2252e081bb2f0975433f7328811e8eaca7da1 | 원저작자 고지 유지 |
| [spark-arena/sparkrun/src/sparkrun/plugins/oci_relay/VENDORED.toml](https://github.com/spark-arena/sparkrun/blob/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/src/sparkrun/plugins/oci_relay/VENDORED.toml) | c7745bd15f89a70d3b88c7efe3cf0b10d9aa443a | OCI Relay v0.1.4 고정 commit/tree/content hash 선언 |
| [spark-arena/sparkrun/src/sparkrun/orchestration/executors/seccomp/README.md](https://github.com/spark-arena/sparkrun/blob/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/src/sparkrun/orchestration/executors/seccomp/README.md) | 5fd46b16d71109624351fe23df4d8131837f0cd0 | moby/profiles 고정 출처 및 runtime 변경 설명 |
| [spark-arena/sparkrun/src/sparkrun/plugins/lil/bases.yaml](https://github.com/spark-arena/sparkrun/blob/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/src/sparkrun/plugins/lil/bases.yaml) | 28634059bd1d1be3b8ec80ae30d1a5a94f54d32b | lil contributors Apache-2.0 SPDX |
| [eugr/spark-vllm-docker/Dockerfile](https://github.com/eugr/spark-vllm-docker/blob/cac2c3a92d1f2077976f5f7dfe9b4d97becb9337/Dockerfile) | 176ec73a68cc56d63b7cf56ba9fd1b21b0ee8075 | CUDA 13.0.2, torch 2.14.0, CUTLASS DSL 4.7.0 defaults |
| [eugr/spark-vllm-docker/build-and-copy.sh](https://github.com/eugr/spark-vllm-docker/blob/cac2c3a92d1f2077976f5f7dfe9b4d97becb9337/build-and-copy.sh) | d1ff2fe1d8354fb21b175ae3517128ce99e457fc | floating main/latest/current 및 별도 b12x profile |
| [eugr/spark-vllm-docker/mods/inkling-sm12-paged-kv/vendor/inkling_sm120_fa4/AUTHORS](https://github.com/eugr/spark-vllm-docker/blob/cac2c3a92d1f2077976f5f7dfe9b4d97becb9337/mods/inkling-sm12-paged-kv/vendor/inkling_sm120_fa4/AUTHORS) | e35a781665eafa7421c30241962ef8e49588bffc | Tri Dao 저작자 기록, 기존 BSD-3-Clause와 함께 보존 |

llama-swap root Dockerfile 조회 404; .goreleaser.yaml은 정상 조회. release에 UI와 source가 embed된다는 선언은 별도 JS/package 고지 필요성을 나타내며 실제 archive 내용은 미검증. Ollama CMake는 go-licenses 도구를 설치하고 대상별 고지를 생성하는 코드이며 실행하지 않았다. 기존 manifest의 생성 스크립트 및 OCI COPYRIGHT blob 일치. 실제 GO_LICENSE 및 binary의 모듈 목록/고지 미확인.

## SparkRun 원본 연결
- seccomp README가 명시한 [moby/profiles 원본](https://github.com/moby/profiles/blob/61eaf32614c7c71b60bd8927d3e6a4ffc8ff1f31/seccomp/default.json)과 [vendored default.json](https://github.com/spark-arena/sparkrun/blob/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/src/sparkrun/orchestration/executors/seccomp/default.json)을 직접 조회: 양쪽 blob ea5a494afb8d64898fa0f4f47ae0c4f5ba9cbbc9 일치. 원본 LICENSE blob d645695673349e3947e8e5ae42332d0ac3164cd7도 기존 vendored manifest와 일치. README의 runtime 변경 설명은 별도 원본 주장으로 유지; _seccomp.py 실행/보안 수용 없음.
- OCI Relay VENDORED.toml의 선언: upstream spark-arena/oci-relay, commit f0718b1ba6653a9f465047d036123314aa20f529, tree ddf995aef664273439a85fb441899f77280258c2, version 0.1.4, content_sha256 06b406807947b2d90e407fbfdd07480c529aa15d820b49813befc50c4889cc43. [원본 LICENSE](https://github.com/spark-arena/oci-relay/blob/f0718b1ba6653a9f465047d036123314aa20f529/LICENSE) 직접 조회 blob d645695673349e3947e8e5ae42332d0ac3164cd7 일치. tree/content hash는 선언 관측이며 재계산하지 않았다. lil bases SPDX와 저작자 확인, 독립 upstream ref 미확정. SparkRun wheel 및 bundled nv-monitor/prom2json 권리 별도.
- recipe-registry MIT는 기존 pin 근거 재사용. Orchestration recipe_tool.py L32–36 ruamel.yaml 및 L386 변환 선언(기존 blob 814b1bf46c471aed36862f85a9b45036e7b7587c 재조회). 개별 recipe/모델 권리는 E, registry 전체 재사용 승인 아님.

## 실제 참조 대조
Orchestration 고정 eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd: llama-swap/llama-swap.Dockerfile blob b2958a63ea670dac03f20b1e4a7963a4bb00f430 L3 Ubuntu 22.04, L16–22 releases/latest ARM64 tar 다운로드 및 binary 이동; 실제 tag/hash/notice 미확정. docker-compose.yml blob 8b52da65a84956a9ae6972575cca2dd49a72fb3c L247 latest image, L293–317 Ollama 서비스 주석 처리, Ollama 모델 경로 참조는 설치 증거 아님. eugr build-and-copy.sh L10–11 latest runner, L25–47 vLLM/FlashInfer main 및 b12x dev/karmic-kraken, b12x FlashInfer 고정 9873d7a33f91aeb14c83286552e1f3d84efa2c2e, L72–74 prebuilt-current tags. eugr 비교 ref Dockerfile defaults는 Orchestration 별도 CUDA 13.1.0 및 vLLM nightly 선언과 동일 빌드로 간주하지 않는다. 실제 wheel/image/source binding 미확정.

## 다음
D3b: bjk110 patch 고정 비교 tree 및 고지 추가 확인, myllmbox/qwen4-35b-a3b-recipe 고정 ref와 recipe/image 선언 연결. D3c spark-arena-cli/gum/tool-eval-bench, D3d/e package 및 image 권리. E 모델/데이터/자산. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. P0.5-4 OPEN, 3/8.
