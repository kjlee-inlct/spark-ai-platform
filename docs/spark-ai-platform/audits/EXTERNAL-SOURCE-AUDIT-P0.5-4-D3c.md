# P0.5-4 D3c — 추가 benchmark 및 CLI 도구 권리

2026-12-14 P0.5-4 D3c: 입력 dc6309ef25476c1b55c7ce0163c8a572d7ca4d70, platform-ci 49132603889 SUCCESS. 추가 도구 3개 고정 tree 2/142/680 항목, 비절단. spark-arena-cli GPLv2 및 source 미포함 release, gum MIT, tool-eval-bench MIT/Typed Decisions Apache-2.0 별도 고지와 manifest 확인. 다음 D3d Python package. 3/8 유지, artifact-source 및 배포 보류, 제품/시험/운영 변경 없음.

[직전 D3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3b.md), [C2b](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md), [llama-benchy 기존 B3d2](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d2.md). SOURCE_ONLY.

## 비교 ref와 원문
공식 tag/ref 및 recursive tree 조회: spark-arena-cli v0.1.0 18652936466f0697f88afe5ff25be458bda80a23 (2 blobs/2 항목), gum main b4a8eceee6552a61d683934ff736b998e3d4c80b (115 blobs/142 항목), tool-eval-bench main bfc5d70ca6e0e397a45db8ad6f06ea7d8cd0e2b9 (621 blobs/680 항목). 모두 비절단. main 비교 ref는 실제 실행 버전 아님. 아래 11개 경로 직접 조회; 첫 10개는 tree 후보 SHA 일치, manifest는 별도 반환 SHA 기록.

| 경로 | blob | 관측 |
|---|---|---|
| [spark-arena/spark-arena-cli/LICENSE](https://github.com/spark-arena/spark-arena-cli/blob/18652936466f0697f88afe5ff25be458bda80a23/LICENSE) | d159169d1050894d3ea3b98e1c965c4058208fe1 | GPL version 2 원문; only/or-later 범위 별도 |
| [spark-arena/spark-arena-cli/README.md](https://github.com/spark-arena/spark-arena-cli/blob/18652936466f0697f88afe5ff25be458bda80a23/README.md) | c7120a7d7f6ebc24c34e6aca43f888ee944a93f0 | release binary, Google login, 자동 benchmark 업로드 선언 |
| [charmbracelet/gum/LICENSE](https://github.com/charmbracelet/gum/blob/b4a8eceee6552a61d683934ff736b998e3d4c80b/LICENSE) | 7da14f83cd17c3359cdfdfd24e616d54cfcd20cb | MIT Charmbracelet 2022–2024 |
| [charmbracelet/gum/go.mod](https://github.com/charmbracelet/gum/blob/b4a8eceee6552a61d683934ff736b998e3d4c80b/go.mod) | b56b248ca48de6b15675712dcf582f781baa3e41 | Go 1.26.7, 직접/전이 module |
| [charmbracelet/gum/.goreleaser.yml](https://github.com/charmbracelet/gum/blob/b4a8eceee6552a61d683934ff736b998e3d4c80b/.goreleaser.yml) | e136df94c3570fa3f53dc7bbc68a20b704420b33 | 공통 release config floating main |
| [SeraphimSerapis/tool-eval-bench/LICENSE](https://github.com/SeraphimSerapis/tool-eval-bench/blob/bfc5d70ca6e0e397a45db8ad6f06ea7d8cd0e2b9/LICENSE) | 412972cb2d909500f80c7d1e3065e5576d4a6c6c | MIT SeraphimSerapis 2026 |
| [SeraphimSerapis/tool-eval-bench/README.md](https://github.com/SeraphimSerapis/tool-eval-bench/blob/bfc5d70ca6e0e397a45db8ad6f06ea7d8cd0e2b9/README.md) | eb47ec38eb8441f913574c75f6d146eb232185a8 | ToolCall-15 MIT methodology 및 Typed Decisions 별도 권리 |
| [SeraphimSerapis/tool-eval-bench/pyproject.toml](https://github.com/SeraphimSerapis/tool-eval-bench/blob/bfc5d70ca6e0e397a45db8ad6f06ea7d8cd0e2b9/pyproject.toml) | aaaf4f818de70c0409b3fe9cad29ed8a3702da19 | dynamic version, extras, 데이터/폰트 package-data |
| [SeraphimSerapis/tool-eval-bench/src/tool_eval_bench/plugins/decision/vendor/typed_decisions/LICENSE](https://github.com/SeraphimSerapis/tool-eval-bench/blob/bfc5d70ca6e0e397a45db8ad6f06ea7d8cd0e2b9/src/tool_eval_bench/plugins/decision/vendor/typed_decisions/LICENSE) | d645695673349e3947e8e5ae42332d0ac3164cd7 | Apache-2.0 |
| [SeraphimSerapis/tool-eval-bench/src/tool_eval_bench/plugins/decision/vendor/typed_decisions/NOTICE](https://github.com/SeraphimSerapis/tool-eval-bench/blob/bfc5d70ca6e0e397a45db8ad6f06ea7d8cd0e2b9/src/tool_eval_bench/plugins/decision/vendor/typed_decisions/NOTICE) | b34cc290711ef5587d459d7b99ee4c6cbc33d30c | 원본 revision/변환/400건 고지 |
| [SeraphimSerapis/tool-eval-bench/src/tool_eval_bench/plugins/decision/vendor/typed_decisions/manifest.json](https://github.com/SeraphimSerapis/tool-eval-bench/blob/bfc5d70ca6e0e397a45db8ad6f06ea7d8cd0e2b9/src/tool_eval_bench/plugins/decision/vendor/typed_decisions/manifest.json) | ddb746303e75bba9a3ce0e2a3f90f8bf452f4585 | 원본/변환 digest 선언 |

## 실제 사용 선언과 권리
Orchestration [benchmark-models.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/benchmark-models.sh) blob 4745ab0f8599d1c547e5ad3c325e81d83294b77c 직접 재조회. L345 gum 설치 안내, L923 llama-benchy 또는 uvx, L1270 tool-eval-bench 또는 uvx, L1404 PATH 우선, L1415–1417 spark-arena-cli v0.1.0 Linux arm64/amd64 release. 고정 release API는 7개 asset과 digest를 반환. linux-arm64 sha256:801c4e91d2f61afe8e81bc9b22fdf1ac82aae1c650ddc1d9be45ffa573ba0c46, linux-amd64 sha256:e29ebd5789b7a2a129232ff92efb1ebd106d3b61a084f583976312ba9fe41a7b, checksums.txt sha256:3344aca589fd817c7f990f200ac8796ee066488b1ca0f507703dce6b2e6c0c40. [release](https://github.com/spark-arena/spark-arena-cli/releases/tag/v0.1.0). 실제 binary/checksums 다운로드 및 byte 검증 없음. PATH 우선 실제 버전 UNKNOWN.

- Spark Arena CLI: GPLv2 원문 확인, tag tree는 README/LICENSE만 포함하고 프로그램 대응 소스는 관측되지 않음. GPL-2.0-only/or-later 및 binary 대응 소스 제공 경로, 재배포 의무 충족 여부 별도 확인. GPL 도구 독립 실행과 제품 결합/복사/재배포를 구분하며 무조건 제품 전체 GPL 전환 또는 위반으로 단정하지 않는다. 기본 채택/재배포 보류. README에 benchmark 결과 자동 업로드와 Google 인증 명시; 명시 승인 없이 login/upload/실행하지 않는다.
- gum: MIT root, Go 직접/전이 module 및 floating release build include. 현재 비교 ref와 설치된 binary 연결 미확인.
- tool-eval-bench: MIT root, README의 ToolCall-15 방법론 MIT credit, Typed Decisions 데이터 별도 Apache-2.0. pyproject package-data는 vendor data/LICENSE/NOTICE/manifest 및 폰트 ttf/txt 포함 선언. 실제 wheel 구성, 폰트 OFL 원문 및 SOURCES, 외부 GSM8K/MMLU-Pro/IFEval/MMLU 데이터 권리는 E에서 확인. llama-benchy perf extra >=0.4.0은 기존 B3d2 비교 근거와 구분하며 실제 resolved package 미확정. Orchestration의 eugr/llama-benchy credit과 기존 비교 repo가 동일 artifact인지 추가 확인 필요.

## Typed Decisions 데이터 인계 E
NOTICE와 manifest는 LocalLLaMA/typed-decisions revision e039ebffcc280174dd354227424fb2b249f191de, Apache-2.0, test split 400건, parquet→gzipped JSONL 및 열 축소/JSON decode 변환을 명시. 원본 all/test-00000-of-00001.parquet SHA256 4f294f218ea1da27f3efef936359389c62ea4d3973a41457732990f1d31b647c, 변환 JSONL SHA256 78a228c8be4244389a9977f8bafa8068cadac20ba8879c94116c963e0902831f (DOC_REPORTED). 독립 원본 데이터/해시 검증 및 실제 배포 데이터 검사는 미수행. 코드 MIT를 데이터에 적용하지 않는다.

## 다음
D3d: headroom-ai==0.37.0, gguf, ruamel.yaml 선언과 공식 package/source 고지 비교. 이후 D3e Kolibri/Mamba/FlashInfer 및 D3 정합성, E 데이터/폰트/모델. 정적 관측 완료, 채택/배포 보류, 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED, P0.5-4 OPEN, 3/8.
