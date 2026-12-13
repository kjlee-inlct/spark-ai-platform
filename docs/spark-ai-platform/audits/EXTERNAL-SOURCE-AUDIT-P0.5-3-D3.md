# P0.5-3 부분 D3 — Floating 공식 비교 ref 및 고지

입력 8be5aece0ebea382fc0daa82b81c0ea51b6df17e, PR #6 Draft, platform-ci 49057692793 SUCCESS. SOURCE_ONLY. [D2](EXTERNAL-SOURCE-AUDIT-P0.5-3-D2.md), [D3 manifest](external-dependency-pins-D3.json). 공식 repo metadata/default branch 및 commit API 조회 후 고정 revision의 recursive tree와 고지 본문을 직접 조회했다. 이전 llama-swap LICENSE 404는 실제 파일명이 LICENSE.md임을 확인하여 해결했다.

| 원본 | 조회 시점 main commit | root 라이선스 | root blob | tree 항목 |
|---|---|---|---|---:|
| mostlygeek/llama-swap | 8f8413de8d3e1ae71ea4c461dc7d638523e37fd9 | MIT | 6dbacecf76aeb0b0006d4841932983c9944ecab8 | 1351 |
| ollama/ollama | 1d3e7b7cc6b70af7816cf832f30f6901d66a06bb | MIT | 8e3dc978a7ca8c53f56bbedc5b558116140fc02e | 2150 |
| spark-arena/sparkrun | 593e3920ca2f74b8aa1cd59446ccbc4eeb307307 | Apache-2.0 | 0811bcca04752935b5624041d8caca0c3ae4a93d | 1246 |
| spark-arena/recipe-registry | 2fa1e7e17c9549d50738156b0ad09198c1a342a8 | MIT | 6b269484c470a40fde22db3de7ef9974e1077bbf | 138 |
| eugr/spark-vllm-docker | cac2c3a92d1f2077976f5f7dfe9b4d97becb9337 | MIT | 025ec78b7b83679234e075ea047bc955b2eb7f4a | 383 |

## 원문 및 별도 고지
- llama-swap: LICENSE.md, MIT, Copyright (c) 2024 Benson Wong.
- Ollama: root MIT, Copyright (c) Ollama. app/dialog/LICENSE ISC (2018 dialog authors), cmd/bench/prompts/LICENSE MIT (OpenAI). cmake/generate_go_license.cmake는 이름 후보이며 고지 자체가 아님; 본문 미조회, 생성되는 Go 의존성 고지는 단계 4 확인.
- SparkRun: root Apache-2.0, Copyright 2026 Spark Arena. sparkrun-openclaw-plugin/LICENSE 동일 blob. seccomp, lil, oci_relay의 개별 Apache-2.0 LICENSE와 OCI Relay COPYRIGHT 원문 확인; OCI Relay는 제3자 원래 고지를 유지한다고 명시. 해당 파일별 원저작자와 패키지 권리는 단계 4.
- Recipe Registry: MIT, Copyright (c) 2026 Spark-Arena.com. recipe가 참조하는 모델 및 외부 자산은 별도 권리 확인 필요.
- eugr/spark-vllm-docker: MIT, Copyright (c) 2026 Eugene Rakhmatulin. mods/inkling-sm12-paged-kv/vendor/inkling_sm120_fa4/LICENSE BSD-3-Clause (2022 respective contributors, AUTHORS 참조), tests/fixtures/b12x-cache-integrity/LICENSE Apache-2.0. root MIT를 vendor/fixture에 확대 적용하지 않는다.

## 판정 및 다음
5/5 공식 비교 commit, 5/5 비절단 tree, 5/5 root 고지, 총 tree 5268항목, 이름 후보 15개 및 본문 14개 ref/path의 tree blob 일치. 이름 기반 검색은 전체 저작권/의존성 검사 아님. 비교 SHA는 실제 floating 설치 버전, image digest 또는 wheel의 source binding이 아니며 채택 pin으로 확정하지 않는다. D3 부분 기록 완료, 단계 3 수용은 아직 미판정. 다음: A–D3 manifest/고지/선언 대조, 누락 및 제한사항 확인 후 P0.5-3 수용 판단; 단계 4 파일별 권리, 하위 고지, 자산/모델 및 artifact-source 결합은 별도. 2/8 유지. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 제품 변경 없음.
