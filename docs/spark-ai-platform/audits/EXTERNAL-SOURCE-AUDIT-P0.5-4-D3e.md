# P0.5-4 D3e — Engine package 출처 및 권리

2026-12-14 P0.5-4 D3e: 입력 88592045a1390a94ba000970e2314009879e89dd, platform-ci 49164906616 SUCCESS. Aleph Alpha 1.0.0 및 FlashInfer 0.6.8.post1 tag, Mamba/causal-conv1d 비교 ref, root/하위 고지 및 package 선언 조사. CUTLASS DSL 4.7.0 proprietary metadata와 CUTLASS BSD source 구분. PyPI 4개 wheel hash 선언 확보, 실제 artifact/source binding 미수용. 다음 D3 정합성 검토. 3/8 유지, 제품/시험/운영 변경 없음.

[직전 D3d](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3d.md), [D2c 실제 선언](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2c.md), [D3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3a.md). SOURCE_ONLY. 기존 mamba_vllm.Dockerfile, vllm/kolibri/Dockerfile 및 eugr Dockerfile의 직접 선언을 재사용한다.

## 비교 source 및 고지
Aleph Alpha v1.0.0 tag 049a6a7bd2405b27d6d280d256bd3d585191c7ae (25 tree 항목), FlashInfer v0.6.8.post1 8a49f9a242695fed9173cd5b19da45c9bd316503 (1391), v0.6.8 b9372aa23c5a01db36ea8b578521c9ce957d02ed (1391), Mamba default branch e9594ce1c732d97440f0332fdc43170a2294dbfa (134), causal-conv1d default branch cd81f0413cad2fc1e6f17e785ac39f59aae690cd (38). 모두 recursive tree 비절단. Mamba/causal-conv1d는 설치 버전 미고정이므로 비교 ref. 아래 12개 고유 경로의 반환 blob을 해당 tree와 대조; FlashInfer 하위 고지 4개는 v0.6.8에서 직접 조회하고 post1 tree의 동일 blob과 대조했다. 전체 source/전이 의존성 검증 아님.

| 고정 경로 | blob | 관측 |
|---|---|---|
| [Aleph-Alpha/aleph-alpha-inference/LICENSE](https://github.com/Aleph-Alpha/aleph-alpha-inference/blob/049a6a7bd2405b27d6d280d256bd3d585191c7ae/LICENSE) | d645695673349e3947e8e5ae42332d0ac3164cd7 | Apache-2.0 |
| [Aleph-Alpha/aleph-alpha-inference/pyproject.toml](https://github.com/Aleph-Alpha/aleph-alpha-inference/blob/049a6a7bd2405b27d6d280d256bd3d585191c7ae/pyproject.toml) | 4cffe7cf5fcf0b2c786cce4ca034b31861f95a0d | 1.0.0, vLLM >=0.29,<0.30, torch/transformers |
| [state-spaces/mamba/LICENSE](https://github.com/state-spaces/mamba/blob/e9594ce1c732d97440f0332fdc43170a2294dbfa/LICENSE) | f4abe24eb520fbb077753ae4f34bfaa43cb3b83f | Apache-2.0 |
| [Dao-AILab/causal-conv1d/LICENSE](https://github.com/Dao-AILab/causal-conv1d/blob/cd81f0413cad2fc1e6f17e785ac39f59aae690cd/LICENSE) | 5860e4b33f3d9d85fc636137c559331d51783a5b | BSD-3-Clause |
| [flashinfer-ai/flashinfer/LICENSE](https://github.com/flashinfer-ai/flashinfer/blob/8a49f9a242695fed9173cd5b19da45c9bd316503/LICENSE) | ba557f2bb968c1334057e4c0c567bd4a4fe76380 | Apache-2.0 및 하위 파일별 권리 요약 |
| [flashinfer-ai/flashinfer/NOTICE](https://github.com/flashinfer-ai/flashinfer/blob/8a49f9a242695fed9173cd5b19da45c9bd316503/NOTICE) | f7a1d2da45a48f2da466f0450fa2dc5a50b08c1a | NVIDIA/FlashInfer community 및 하위 고지 |
| [flashinfer-ai/flashinfer/licenses/LICENSE.cutlass.txt](https://github.com/flashinfer-ai/flashinfer/blob/b9372aa23c5a01db36ea8b578521c9ce957d02ed/licenses/LICENSE.cutlass.txt) | 525500841ed2f46dbe5e60adf5245f1b59bbb621 | BSD-3-Clause |
| [flashinfer-ai/flashinfer/licenses/LICENSE.flashattention3.txt](https://github.com/flashinfer-ai/flashinfer/blob/b9372aa23c5a01db36ea8b578521c9ce957d02ed/licenses/LICENSE.flashattention3.txt) | 5860e4b33f3d9d85fc636137c559331d51783a5b | BSD-3-Clause |
| [flashinfer-ai/flashinfer/licenses/LICENSE.fmt.txt](https://github.com/flashinfer-ai/flashinfer/blob/b9372aa23c5a01db36ea8b578521c9ce957d02ed/licenses/LICENSE.fmt.txt) | f0ec3db4d2a03368a9f1357b38e79486bdf41076 | MIT + optional object embedding exception |
| [flashinfer-ai/flashinfer/licenses/LICENSE.spdlog.txt](https://github.com/flashinfer-ai/flashinfer/blob/b9372aa23c5a01db36ea8b578521c9ce957d02ed/licenses/LICENSE.spdlog.txt) | c46826e51e3ab354d1da95a6295886f1f3e44b63 | MIT 및 fmt 조건 |
| [flashinfer-ai/flashinfer/pyproject.toml](https://github.com/flashinfer-ai/flashinfer/blob/8a49f9a242695fed9173cd5b19da45c9bd316503/pyproject.toml) | 0c85cbe13d599388c0645e80063e04cf37d2f33e | license-files 및 CUTLASS/spdlog headers packaging, DSL extras |
| [flashinfer-ai/flashinfer/flashinfer-cubin/pyproject.toml](https://github.com/flashinfer-ai/flashinfer/blob/8a49f9a242695fed9173cd5b19da45c9bd316503/flashinfer-cubin/pyproject.toml) | 2bc526a4b3ba89dda478185bbf99a4b7980c016e | Apache-2.0 metadata, artifactory cubins, dynamic version |

## 배포 metadata 및 SHA256 선언
| 고정 PyPI release | wheel | SHA256 (registry-reported) |
|---|---|---|
| [aleph-alpha-inference 1.0.0](https://pypi.org/project/aleph-alpha-inference/1.0.0/) | py3-none-any | 5a0ca118e67924f10c4f9c04dd64bef117007a17dd820233a8841b9cb8d6f211 |
| [flashinfer-python 0.6.8.post1](https://pypi.org/project/flashinfer-python/0.6.8.post1/) | py3-none-any | 818f9b8cc2fe66c42a1f6264be4841ac8821ada703685a02cfccb2b5124a710b |
| [flashinfer-cubin 0.6.8.post1](https://pypi.org/project/flashinfer-cubin/0.6.8.post1/) | py3-none-any, 295.2 MB | 43636d4cd39e694a83d76a89f87fefcdf4cecb4c4f7dd22dac25ec368c1e901f |
| [nvidia-cutlass-dsl 4.7.0](https://pypi.org/project/nvidia-cutlass-dsl/4.7.0/) | py3-none-any | f96e35c1393a8afa9a20cada1aa08fdca16d673852f3274144e3e81693f13a14 |

위 4개 wheel 모두 PyPI Without provenance 표시. 해시는 다운로드/검증 결과가 아니며 tag→wheel/cubin build binding이나 설치 증명이 아니다. 실제 산출물은 취득하지 않음.

## 권리 경계
- Kolibri: 1.0.0 source Apache-2.0 및 PyPI metadata 일치, vLLM >=0.29.0,<0.30.0 선언과 기존 kolibri Dockerfile v0.29.0 일치. pip check 실패 무시 경로는 검증 근거 아님. Kolibri checkpoint/tokenizer 권리 E 별도.
- Mamba 및 causal-conv1d: root Apache-2.0 / BSD-3-Clause 원문 확인. 실제 설치 버전, CUDA extension binary 및 AUTHORS/전이 의존성, PyTorch/CUDA 조건 미확인. 비교 ref를 설치 pin으로 승격하지 않음.
- FlashInfer: post1 root Apache-2.0 및 NOTICE에 별도 BSD-3-Clause/MIT 파일, fmt 예외, spdlog 및 CUTLASS/FA3 고지. Python packaging은 headers/source를 포함할 수 있고 cu12/cu13 extras에 CUTLASS DSL 의존성. cubin packaging은 artifactory에서 받는 사전컴파일 kernel을 포함하는 별도 산출물. root Apache-2.0만으로 실제 binary/하위 고지 전체를 단정하지 않음. D3a/D3b의 license-files 제거 선언과 연결하며 실제 누락은 미검증. post1 tag 고지 일치가 wheel build provenance 아님.
- NVIDIA CUTLASS DSL: PyPI 4.7.0은 Other/Proprietary License 및 NVIDIA license 링크를 명시. CUTLASS C++ BSD-3-Clause 고지와 구분. cu13 extra 및 libs-base 등 실제 native dependency와 해당 EULA/재배포 조건 별도 검증 필요. 이번 범위에서 EULA 원문 분석/권리 승인 없음. eugr 4.7.0 pin과 mamba Dockerfile의 floating DSL 선언 구분.

## 판정 및 다음
D3e 직접 패키지 정적 조사 완료(제한 포함). 실제 source/배포 artifact 결합, 설치 closure 및 재배포 권리 미수용. 다음 D3 정합성: D1–D3e 인덱스, 직접 후보/고지 및 미확인 권리의 후속 gate 연결, 중복/누락 범위와 제한을 기록한 후 E로 진행. 실제 artifact 다운로드/설치/신규 시험 없음. NOT_RUN, NOT_CERTIFIED, P0.5-4 OPEN 3/8.
