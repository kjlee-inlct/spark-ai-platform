# P0.5-4 부분 A1 — Alzeo Benchmark/UI 파일별 권리

2026-12-13 P0.5-4 부분 A1: 입력 081b9e7d50b353ca425fc934e6e73853a2c5fc09, platform-ci 49060934810 SUCCESS, PR #6 Draft. Alzeo 계승 25개 경로 tree 대조(프로젝트 26/25 동일), 고지 8/8 manifest 및 비교 ref 일치, 12개 본문 직접 조회. SGLang MMLUEval 원본 구간 동일, HumanEval MIT 및 Ornith LICENSE/source asset pin 확인. Lobe 원본 버전/데이터셋/생성 이미지/상표/아바타 권리 미확정. 다음 A2 Lobe 및 simple-evals 원본 고지 대조. 3/8 유지, 제품/시험/운영 변경 없음.

[단계 3 수용](EXTERNAL-SOURCE-AUDIT-P0.5-3-ACCEPTANCE.md), [SA-10 C](source-analysis/SA-10-PROVENANCE-LICENSE-P0.5-2-C.md). 원본 hasso5703/alzeo@d4d82c196e378133670f1c8825537845974c0ce5, 비교 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 및 프로젝트 입력 tree 모두 비절단. 아래 25개 경로의 blob을 비교했다. 12개 텍스트 본문 직접 조회(LICENSE 및 고지 8개, README/mmlu/humaneval/credits 4개). SVG/PNG/WebP binary 재해시 또는 변환 재현 없음.

| 경로 | 계승 blob | 프로젝트 동일 | 비교 ref 동일 | 권리 검토 |
|---|---|---|---|---|
| LICENSE | 2caa5f9146b42ea44412061fe38c27d82fac6119 | YES | YES | ROOT_MIT_VERIFIED |
| bench/evals/LICENSE-SGLANG | 9c422689c8f5c317c7c65153b1209349ec57007e | YES | YES | NOTICE_OR_DOCUMENT_REVIEWED |
| bench/evals/LICENSE-SIMPLE-EVALS | 91ba98f3a21392ddd8c0e375f1f01e6d85d9e623 | YES | YES | NOTICE_OR_DOCUMENT_REVIEWED |
| bench/evals/README.md | f69522ec44683bf7ed0f8a185b950a9ba8ac2e75 | YES | YES | NOTICE_OR_DOCUMENT_REVIEWED |
| bench/evals/humaneval.py | cab7596110d7d057724e31fbbd1bd1a059840605 | YES | YES | ROOT_MIT_CANDIDATE / EXTERNAL_HARNESS_SEPARATE |
| bench/evals/mmlu.py | 7388244bb812990a3e87ef41356d9fdd146e1f0c | YES | YES | APACHE_MIT_MIXED / UPSTREAM_SEGMENT_VERIFIED |
| dashboard/static/img/NOTICE.md | d1c652acdf07002afa3ecd1036265b900af179e6 | YES | YES | NOTICE_OR_DOCUMENT_REVIEWED |
| dashboard/static/img/credits/miaai-lab.jpg | 757c52d1151cb988dec9416e9958f9f4588193c9 | YES | YES | BLOCKED_AVATAR_PERMISSION |
| dashboard/static/img/logos/LICENSE-lobe-icons.txt | 1dd53d2a9d99e5f91113831a850276ef530cb9d2 | YES | YES | NOTICE_OR_DOCUMENT_REVIEWED |
| dashboard/static/img/logos/LICENSE-ornith.txt | de7c6aef52bdb9971a992c20a61d0fb7a17ed6a5 | YES | YES | NOTICE_OR_DOCUMENT_REVIEWED |
| dashboard/static/img/logos/NOTICE.md | dd19167c3552b358ccbb31d82785e8c6a0223663 | YES | YES | NOTICE_OR_DOCUMENT_REVIEWED |
| dashboard/static/img/logos/alephalpha.svg | 9df85cb0d6fb5a03d9ac5bcc7c3821c148142403 | YES | YES | MIT_NOTICE_PRESENT / UPSTREAM_VERSION_UNVERIFIED / MARK_RESERVED |
| dashboard/static/img/logos/blackfrost.svg | 367083f2a21501150607f81827630382bf77f102 | YES | YES | INHERITED_SELF_DRAWN_REPORTED / NAME_RIGHTS_RESERVED |
| dashboard/static/img/logos/liquid.svg | f849e6054eabe4329d220ceb896a6c42991457dd | YES | YES | MIT_NOTICE_PRESENT / UPSTREAM_VERSION_UNVERIFIED / MARK_RESERVED |
| dashboard/static/img/logos/minimax.svg | 51ec9a643f653bde99aec6f4b0f63db9d2647dad | YES | YES | MIT_NOTICE_PRESENT / UPSTREAM_VERSION_UNVERIFIED / MARK_RESERVED |
| dashboard/static/img/logos/mistral.svg | a388dee23565b5094b39e6df10f2f0d841606244 | YES | YES | MIT_NOTICE_PRESENT / UPSTREAM_VERSION_UNVERIFIED / MARK_RESERVED |
| dashboard/static/img/logos/nvidia.svg | 8191ba1916ef06b34c161e334b0057e51fd09199 | YES | YES | MIT_NOTICE_PRESENT / UPSTREAM_VERSION_UNVERIFIED / MARK_RESERVED |
| dashboard/static/img/logos/ornith.svg | 257314fa78eb7ac43c40f8359f5323cf3777d17b | YES | YES | MIT_SOURCE_NOTICE_VERIFIED / TRANSFORM_UNVERIFIED / MARK_RESERVED |
| dashboard/static/img/logos/ovis.svg | 45acdda38c8401991be7a97162a4399e64a7e3ee | YES | YES | INHERITED_SELF_DRAWN_REPORTED / NAME_RIGHTS_RESERVED |
| dashboard/static/img/logos/perplexity.svg | cd107807eb3560227dc01b5f378d2444105468d3 | YES | YES | MIT_NOTICE_PRESENT / UPSTREAM_VERSION_UNVERIFIED / MARK_RESERVED |
| dashboard/static/img/logos/qwen.svg | 382cef0519a3c46d0a0aec8ea29af38004a5988d | YES | YES | MIT_NOTICE_PRESENT / UPSTREAM_VERSION_UNVERIFIED / MARK_RESERVED |
| dashboard/static/img/logos/thinkingmachines.svg | 8c1167e46b9337562048dd046835cfc38880c2d6 | YES | YES | INHERITED_SELF_DRAWN_REPORTED / NAME_RIGHTS_RESERVED |
| dashboard/static/img/logos/unsloth.svg | 383eb5651d5202429a7a494ecb71f0ef2adefcc3 | YES | YES | MIT_NOTICE_PRESENT / UPSTREAM_VERSION_UNVERIFIED / MARK_RESERVED |
| dashboard/static/img/qwen4-27b.webp | 46385d77ce198944c4e633f2555340453c4ac7bc | YES | YES | BLOCKED_OUTPUT_RIGHTS |
| docs/credits.md | fb9f5f6aa25b4f8cd2e8074c57f4e6ad62b04254 | YES | YES | NOTICE_OR_DOCUMENT_REVIEWED |
| docs/licenses.md | 5160b78205ac6cea0845903810d90c3e420b94cc | YES | YES | NOTICE_OR_DOCUMENT_REVIEWED |

## 원본 코드·고지 대조
- SGLang [고정 source](https://github.com/sgl-project/sglang/blob/0bcd822377da7b5718e674eaf9c870d349424dd1/python/sglang/test/simple_eval_mmlu.py) blob 281da9e802f0a03cf4b459b56306540115a86bc7, LICENSE blob 9c422689c8f5c317c7c65153b1209349ec57007e (계승 LICENSE-SGLANG 동일). 비절단 tree 10007항목. JavaScript 문자열 대조에서 upstream subject2category부터 MMLUEval 마지막까지 trim한 구간이 계승 mmlu.py에 그대로 포함됨. 전체 파일은 driver/import/docstring 변경으로 다름. Apache-2.0 및 OpenAI MIT 고지/변경 표시 유지. simple-evals 최초 exact revision 미확인; CSV 데이터 권리 별도.
- HumanEval [고정 LICENSE](https://github.com/openai/human-eval/blob/6d43fb980f9fee3c892a914eda09951f772ad10d/LICENSE) blob 4f14854c3243516f3de1487a60f14882874d7e3a MIT OpenAI, 비절단 tree 14항목. human_eval/data.py ed497942668840b4d6d010bfab2d1798bc81eff6에서 data/HumanEval.jsonl.gz 참조 확인. 계승 driver는 외부 harness를 호출; 데이터 권리 및 실행 격리 검증은 별도, 실행 없음.
- Ornith [고정 LICENSE](https://github.com/ornith-ai/Ornith-1/blob/7ad11eb9ea871255fcf78006077a12a9843cf57a/LICENSE) blob de7c6aef52bdb9971a992c20a61d0fb7a17ed6a5, 계승 고지 동일. 원본 assets/ornith_logo.png blob 4812e895f7cfcfb32657397727e157a22754a064 (962441 bytes), tree 10항목. crop/scale 변환 동일성 미검증; MIT 고지와 상표권 구분.
- Lobe 8개 SVG: qwen/unsloth/liquid 1.102.0, minimax 1.95.1, perplexity/mistral 1.106.0, alephalpha/nvidia 버전 미명시. 원본 NOTICE의 width/height/style 제거 및 일부 SHA256 선언은 INHERITED_REPORTED. 자체 badge 3개는 원본 주장, 상표/명칭 권리는 별도.
- qwen4-27b.webp: 원본 NOTICE는 Qwen Research License의 비상업 모델 사용 제한 및 출력 권리 불명확성을 명시. 생성물 소유권/상업 이용을 추정하지 않음. miaai-lab.jpg는 GitHub avatar 복제 고지만 있고 별도 허가 미확인. 신규 배포 승인 아님. docs/licenses.md의 모델 및 지역 제한은 E에서 직접 원문 검토; 상속 기록을 현재 법적 확인으로 승격하지 않음.

## 다음 정확한 재개 위치
A2: lobehub/lobe-icons의 1.95.1/1.102.0/1.106.0 tag 또는 package provenance 확인 및 원문 LICENSE/아이콘 경로 대조, openai/simple-evals의 공식 고정 비교 ref 및 LICENSE 대조(최초 source SHA 추정 금지). MMLU CSV 및 HumanEval dataset 권리는 E로 연결. 확인 실패는 명시적 UNKNOWN/BLOCKED로 보존. 이후 B Studio xterm 및 의존성. 단계 4 IN_PROGRESS, 3/8 유지.
