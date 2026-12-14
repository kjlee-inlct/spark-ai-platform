# P0.5-4 D — 외부 Engine/패키지/컨테이너 정적 범위 수용

2026-12-14 P0.5-4 D 수용: 입력 917ff308896b38f6a1af2aa85f13522fc160e20e, platform-ci 49165169759 SUCCESS. D1~D3e 문서 9/9 tree blob·감사 인덱스·계획 링크 일치, 감사 상대 링크 누락 0. D 정적 선별 범위 DONE_WITH_LIMITATIONS, SOURCE-PROVENANCE/THIRD-PARTY-LICENSES 통합 연결, 실제 채택/배포 미수용. 다음 E1 모델/recipe 인벤토리. 3/8 유지, 제품/시험/운영 변경 없음.

## 입력과 정합성 검증
고정 입력 917ff308896b38f6a1af2aa85f13522fc160e20e, [CI 49165169759](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/49165169759) SUCCESS. PR #6 Draft 유지. GitHub API recursive tree (truncated=false) 및 직접 파일 조회 반환 SHA를 JavaScript로 대조하였다. 다음 9개 경로의 blob SHA 9/9, 감사 인덱스 9/9, 계획 9/9 연결 확인. 9개 문서의 Markdown 상대 파일 링크를 입력 tree에 대조한 결과 누락 0(앵커/외부 URL 접근성 검사 아님). 외부 원문 전체를 재조회한 결과가 아니라 보존된 증거와 입력 문서의 정합성 검사이다.

| 상세 근거 | 입력 blob |
|---|---|
| [D1](EXTERNAL-SOURCE-AUDIT-P0.5-4-D1.md) | 41117c1c9ab30c3dd83d7fc14cdf058b2424984c |
| [D2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2a.md) | 9bb5fb5904607c9c98ea0919dd00b0602f062cd6 |
| [D2b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2b.md) | a1faaee804d16fcac5e75038545cc8a64712df58 |
| [D2c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2c.md) | d44201c6e6cb362a199eba9baa1fe3124bec8173 |
| [D3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3a.md) | c5275bc725dba6828e3ccf07678af71b01da5283 |
| [D3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3b.md) | ac0dfc90b1983bf6da2eec434c200779a3fc71ed |
| [D3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3c.md) | 0a200b1d9a918db22f7798a8e96a87961234175b |
| [D3d](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3d.md) | aa2c79ab209b97fc3c25f221ab68c3227992ba29 |
| [D3e](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3e.md) | 3b2a6442d36051660dad315804eb4b78b710703a |

[단계 3 수용](EXTERNAL-SOURCE-AUDIT-P0.5-3-ACCEPTANCE.md) 및 기존 [D1](external-dependency-pins-D1.json), [D2](external-dependency-pins-D2.json), [D3](external-dependency-pins-D3.json) JSON은 조사 당시 스냅샷으로 보존한다. 신규 상세 문서의 비교 ref를 기존 manifest의 실제 설치 pin으로 승격하지 않는다. [C 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md)의 31/120 선별·89 미조회 수치는 당시 스냅샷; 이후 D의 일부 추가 조회와 중복을 합산하여 전체 파일 감사 완료라고 주장하지 않는다.

## 권리·출처 경계와 후속 게이트
아래는 D의 정적 관측 및 제한을 통합한 인계이며 P0.5-5의 최종 후보 분류를 선행 완료하지 않는다.

| 그룹 | 확보 근거 | 잔여/차단 조건 |
|---|---|---|
| D1 SGLang/llama.cpp | gateway symlink 원본, 이름 기반 llama.cpp 11개 후보 | 실제 vendor 버전, 생성 고지 및 binary payload |
| D2a/b TensorFold | mobile/fixture 고지, LICENSES 14/14, 선택 고지 | 모델 조건, CC BY 데이터, tiny fixture, grammar/cubin/파생 코드 원본 |
| D2c LiteLLM/vLLM | Enterprise 제외, workspace/runtime COPY, FLA MIT, Dockerfile 선언 | Enterprise 계약/실제 image 구성, Terraform 불완전 고지, Nightly/wheel binding |
| D3a floating | llama-swap/Ollama/SparkRun/registry/eugr, moby 원본 blob 및 OCI LICENSE 일치 | actual installed ref, OCI content hash, bundled Go/Python/JS/native 고지 |
| D3b patch/recipe | bjk110 SPDX Apache-2.0, myllmbox image digest 선언 일치 | 전체 repo 권리 미확정, raw master, 실제 image/source, 파생 모델 |
| D3c CLI/benchmark | GPLv2 release tree README/LICENSE만, gum MIT, tool-eval-bench MIT 및 Typed Decisions Apache-2.0 | GPL 대응 소스/배포 조건, 실제 실행 버전, 업로드 승인, dataset/font 별도 |
| D3d Python | Headroom Apache-2.0/NOTICE/SBOM, gguf MIT, ruamel.yaml metadata only | resolved optional dependencies 및 Rust·Go·native closure, proprietary/UNKNOWN SBOM 항목, ruamel 원문 |
| D3e Engine | Aleph Alpha/FlashInfer 고정 tag, Mamba/causal 비교, CUTLASS C++ BSD vs DSL proprietary metadata | wheel/cubin source binding, license-files 제거 효과, NVIDIA EULA, actual package versions |

공통: 공용 저장소/metadata/tag/digest 선언/비교 SHA/사용자 보고 허가는 실제 채택 및 재배포 권한을 증명하지 않는다. P0.5-5에서 후보별 reuse/independent implementation/dependency/blocked 분류, P0.5-7에서 gate/matrix 반영. 이후 실제 통합 전 immutable source/path/blob, author/notice/변경 이력, package/image digest와 SBOM/라이선스, 계약/모델 조건 및 검증 기록을 확보해야 한다. UNKNOWN·METADATA_ONLY·DOC_REPORTED·USER_REPORTED_AUTHOR_PERMISSION·artifact-source UNVERIFIED를 권리 수용으로 승격하지 않는다.

## 명시적 미조사·제한
직접 참조 조사 범위에서 모든 OS/apt/container 계층과 전이 패키지, CUDA/NGC/NVIDIA 계약, Redis/Postgres/SGLang image 공급망, floating b12x 및 실제 launcher 전체 dependency closure까지 독립 원문/byte 검증하지 않았다. eugr/llama-benchy와 기존 비교 repository의 실제 artifact 동일성, SparkRun nv-monitor/prom2json, ruamel.yaml 원문, CUTLASS DSL EULA, Terraform 완전 고지, GPL 대응 소스는 후속 채택 전 확인 사항으로 유지. 미조회 후보는 기본 채택/배포 금지이며 조사 단계 완료로 해제하지 않는다. 실제 image/package/model 다운로드, build/install, engine 실행, GPU/운영 변경 없음. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 사용자 MIT 개별 허가의 원문·권리자·제3자 범위 미검증 상태 유지.

## D 판정 및 E 재개 순서
D 정적 선별 조사 DONE_WITH_LIMITATIONS. P0.5-4의 전체 체크박스는 E 완료 및 A~E 정합성 수용 전까지 OPEN, P0.5 3/8 유지. E는 기존 직접 후보에 한정하며 전체 upstream 생태계로 무한 확장하지 않는다.

| 부분 | 정확한 재개 범위 |
|---|---|
| E1 (NEXT) | A1/A2, B3 수용, C2b, D2a/b, D3b/c/e의 모델·recipe·tokenizer·benchmark·asset 후보를 고정 파일/행/권리 근거와 연결하는 인벤토리. Orchestration inventory의 recipes, config, launch/setup/download 관련 선언을 선별 조회하고 모델 ID 및 revision UNKNOWN을 구분. 실제 모델 다운로드 금지. |
| E2 | 직접 모델/quant/drafter 후보(특히 myllmbox Qwen4 4개, bjk110 Qwen3.5/MTP, C2b exported recipes 및 계승/Studio 직접 후보)별 원본 model card·license·revision과 파생 관계. 명시된 TensorFold 별도 모델 라이선스/fixture 제한은 기존 D2 근거 재사용, 실제 채택 후보 우선. |
| E3 | benchmark/scenario/fixture/dataset (Typed Decisions, HumanEval, simple-evals, GSM8K/MMLU-Pro/IFEval/MMLU 등 실제 참조), tokenizer/config/template, SQLite 및 결과 데이터 권리. 원문/metadata/출처 주장 구분, 데이터 다운로드/외부 업로드 금지. |
| E4 | UI/폰트/로고/비코드 자산 (Alzeo Lobe, Studio Font Awesome 불일치, tool-eval-bench OFL 등), 원본·상표·고지·파일별 미확인 권리 정리. 기존 A/B 근거 재사용. |
| E 수용 | 후보 인벤토리/근거/보류 및 A~E 연결 검증. 전체 단계 4 체크박스 수용 판단 후 P0.5-5. |

이 순서는 기존 체크리스트 범위의 작업 분할이며 수용 조건을 완화하지 않는다.

## CI 보정 이력
2026-12-14 CI 보정: 입력 02eb3c7127b0286d9844eaaad209a28ab6650963, platform-ci 49165400441 FAILURE, policy job 151243632577. 문서/경로 검사 PASS, 정책 회귀 6/6 PASS, test_layout.py 7/8 PASS (exit 1). D 수용 문서 33행의 Python 선택 의존성 설명에 포함된 경로형 문자열이 이동 경로 검사에 검출됨. 설명 표현만 수정, 정책/시험/제품 코드 변경 없음. 후속 검사 SKIPPED, 신규 CI 확인 필요. E1 재개 위치 및 3/8 유지.
