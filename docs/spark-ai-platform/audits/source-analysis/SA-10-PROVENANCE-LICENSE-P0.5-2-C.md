# SA-10 / P0.5-2 부분 C — Benchmark/UI 고지 및 인벤토리

입력 d9dbfac4c0420fcffb6c58ec7541d17fdd89d62e, PR #6 Draft, platform-ci 49050684439 SUCCESS, 직전 diff 9개 문서. SOURCE_ONLY. [대표 SA-10](SA-10-PROVENANCE-LICENSE.md), [부분 A](SA-10-PROVENANCE-LICENSE-P0.5-2-A.md), [부분 B](SA-10-PROVENANCE-LICENSE-P0.5-2-B.md). 이번 9개 본문 직접 조회; 인벤토리/원격 tree 별도 대조. 외부 upstream 재조회, 모델/이미지 실행, 신규 시험 없음.

## 실제 고지 및 코드 근거
| 파일 | Blob SHA | 관측 |
|---|---|---|
| bench/evals/LICENSE-SGLANG | 9c422689c8f5c317c7c65153b1209349ec57007e | L1–5 Apache-2.0 원문 |
| bench/evals/LICENSE-SIMPLE-EVALS | 91ba98f3a21392ddd8c0e375f1f01e6d85d9e623 | L1–21 MIT, OpenAI 2024 |
| bench/evals/README.md | f69522ec44683bf7ed0f8a185b950a9ba8ac2e75 | L20–28 MMLU 및 HumanEval 출처, L48–55 human-eval 고정 6d43fb980f9fee3c892a914eda09951f772ad10d 및 실행 경계 |
| bench/evals/mmlu.py | 7388244bb812990a3e87ef41356d9fdd146e1f0c | L40–42 SGLang commit 0bcd822377da7b5718e674eaf9c870d349424dd1, Apache-2.0 및 OpenAI MIT 고지; L23–35 pandas/sglang 의존 |
| bench/evals/humaneval.py | cab7596110d7d057724e31fbbd1bd1a059840605 | L6–18 pinned human-eval 및 spawn, L27–28 SGLang imports, 생성 코드 실행 격리 별도 |
| dashboard/static/img/NOTICE.md | d1c652acdf07002afa3ecd1036265b900af179e6 | L3–15 생성 이미지와 연구 라이선스·상표, L17–22 외부 avatar 출처/고지 |
| dashboard/static/img/logos/LICENSE-lobe-icons.txt | 1dd53d2a9d99e5f91113831a850276ef530cb9d2 | L1–21 MIT LobeHub 2023 |
| dashboard/static/img/logos/LICENSE-ornith.txt | de7c6aef52bdb9971a992c20a61d0fb7a17ed6a5 | L1–21 MIT deepreinforce.ai 2026 |
| dashboard/static/img/logos/NOTICE.md | dd19167c3552b358ccbb31d82785e8c6a0223663 | L3–19/39–44 Lobe 8개, L21–29/46–49 자체 badge 3개, L31–37 Ornith 7ad11eb 및 수정 이력 |

외부 데이터셋/평가 harness, 패키지, 상표, avatar 및 생성 이미지 권리는 개별 확인 대상이다. 고지 존재를 재배포 권리 승인으로 보지 않는다. 생성 이미지의 모델 이용 조건과 결과물 권리 구분; 외부 원문 및 asset binary 재해시 미실행. 기존 원문 유지.

## 고정 인벤토리 대조
audits/source-inventory.json blob b10ec3d35c40a90efd64c57fed256f3fb2e62868, input 4f28c319bbb99d0d4b53984b3989f6851591208f, 828 files, truncated=false, 기존 PATH_ONLY 기록. 아래 47개 경로는 실제 입력 tree에서도 47개, blob 47/47 동일, 누락/차이 0. 범주는 root 1/bench 5/dashboard 18/docs 3/images 17/servers 1/tools 2. 인벤토리 자체 변경 없음.

| 경로 | 고정 Blob SHA |
|---|---|
| LICENSE | 2caa5f9146b42ea44412061fe38c27d82fac6119 |
| bench/evals/LICENSE-SGLANG | 9c422689c8f5c317c7c65153b1209349ec57007e |
| bench/evals/LICENSE-SIMPLE-EVALS | 91ba98f3a21392ddd8c0e375f1f01e6d85d9e623 |
| bench/evals/README.md | f69522ec44683bf7ed0f8a185b950a9ba8ac2e75 |
| bench/evals/humaneval.py | cab7596110d7d057724e31fbbd1bd1a059840605 |
| bench/evals/mmlu.py | 7388244bb812990a3e87ef41356d9fdd146e1f0c |
| dashboard/static/img/NOTICE.md | d1c652acdf07002afa3ecd1036265b900af179e6 |
| dashboard/static/img/credits/miaai-lab.jpg | 757c52d1151cb988dec9416e9958f9f4588193c9 |
| dashboard/static/img/logos/LICENSE-lobe-icons.txt | 1dd53d2a9d99e5f91113831a850276ef530cb9d2 |
| dashboard/static/img/logos/LICENSE-ornith.txt | de7c6aef52bdb9971a992c20a61d0fb7a17ed6a5 |
| dashboard/static/img/logos/NOTICE.md | dd19167c3552b358ccbb31d82785e8c6a0223663 |
| dashboard/static/img/logos/alephalpha.svg | 9df85cb0d6fb5a03d9ac5bcc7c3821c148142403 |
| dashboard/static/img/logos/blackfrost.svg | 367083f2a21501150607f81827630382bf77f102 |
| dashboard/static/img/logos/liquid.svg | f849e6054eabe4329d220ceb896a6c42991457dd |
| dashboard/static/img/logos/minimax.svg | 51ec9a643f653bde99aec6f4b0f63db9d2647dad |
| dashboard/static/img/logos/mistral.svg | a388dee23565b5094b39e6df10f2f0d841606244 |
| dashboard/static/img/logos/nvidia.svg | 8191ba1916ef06b34c161e334b0057e51fd09199 |
| dashboard/static/img/logos/ornith.svg | 257314fa78eb7ac43c40f8359f5323cf3777d17b |
| dashboard/static/img/logos/ovis.svg | 45acdda38c8401991be7a97162a4399e64a7e3ee |
| dashboard/static/img/logos/perplexity.svg | cd107807eb3560227dc01b5f378d2444105468d3 |
| dashboard/static/img/logos/qwen.svg | 382cef0519a3c46d0a0aec8ea29af38004a5988d |
| dashboard/static/img/logos/thinkingmachines.svg | 8c1167e46b9337562048dd046835cfc38880c2d6 |
| dashboard/static/img/logos/unsloth.svg | 383eb5651d5202429a7a494ecb71f0ef2adefcc3 |
| dashboard/static/img/qwen4-27b.webp | 46385d77ce198944c4e633f2555340453c4ac7bc |
| docs/MIRROR.md | 307bb61396a221aa170cee2d8501e83f3fc69ca1 |
| docs/credits.md | fb9f5f6aa25b4f8cd2e8074c57f4e6ad62b04254 |
| docs/licenses.md | 5160b78205ac6cea0845903810d90c3e420b94cc |
| images/flash-sglang/ATTRIBUTION.md | 9be254501ce9036cde675994080f052649fa40bb |
| images/flash-sglang/MANIFEST.sha256 | 7a56749fcde84f753757a8c9bb84dc7e3f1d1cf7 |
| images/flash-sglang/build-image.sh | 1569e2c8dbb3cd916c7ee1d93bee8252b7613db0 |
| images/flash-sglang/kda_kernels/__init__.py | 6eafe9e27109bd0ad3048226d1150c688e372152 |
| images/flash-sglang/kda_kernels/qwen38_qsa_sm121/README.md | 2659868b8f795b4ae789f756dfde2d8b6f2c4796 |
| images/flash-sglang/kda_kernels/qwen38_qsa_sm121/__init__.py | 15bc622f75867e82b2a4e6fbff4e9123e5d73524 |
| images/flash-sglang/kda_kernels/qwen38_qsa_sm121/kernel.py | 1b067bca727a68aee587e0fbc2a6d6c05718bdd1 |
| images/flash-sglang/qwen4_exp.py | c49ec280246720ba9f4a027cc5224dce123150cc |
| images/flash-sglang/qwen_sparse_attn_backend.py | eab604dbad0dd22d07b4a64ccd5813a41e0c295a |
| images/flash-sglang/sm121_varlen.py | ee67ef687b52b77caee738bd2a38c711224a6c35 |
| images/image-sglang/http-graceful-timeout.patch | bac107993eab2d6563a408adf9e39df396e8780c |
| images/image-sglang/qwen-image21-turbo-sigma-config.patch | bef1bba7597f7223b8660ed49a7ee85fec844801 |
| images/image-sglang/qwen-image21-turbo-sigma-pipeline.patch | 1d6b16e38b3d70478f57bea2c0ca3f8f925a89f7 |
| images/image-sglang/qwen-image21-turbo-sigma-stage.patch | 0776fe8120cab872c405f56e1fdc1eaed9410718 |
| images/image-sglang/scheduler-idle-poll.patch | 3b3b1734d2d8aaab5875f9c87ac67657d011b2ff |
| images/image-sglang/scheduler-loopback.patch | 2f4c8235fe403f7ec4a367000580edf78c78b6ac |
| images/image-sglang/turbo-grid-check.py | 6bf678b82dbc0f8c2e2ff8b665754a8b85668a55 |
| servers/speech-requirements.txt | 87837a3398b7b9fd5d2f2bb21e95eceba5fb0e0d |
| tools/check-pins.sh | 1bef47f017adad9e1d08286224f83a481fbf368e |
| tools/mirror-pins.sh | 940fd1294cc26225566c2f4aca71f19a743f80f0 |

## 단계 2 수용
SA-10의 출처/immutable revision/라이선스 분석 체크포인트를 A–C의 실제 본문 및 고정 근거 범위에서 REVIEWED / DONE으로 수용한다. A 10개 + B 18개(그중 A 중복 3개) + C 9개 = 34개 고유 본문 경로. 47개 인벤토리 동일성은 전수 본문 검토와 다르다. 이전 P0.5-1의 외부 비교, 고지 및 사용자 보고 MIT 권한 근거 연결 유지. Mirror 날짜 기반 gate 제한 및 이미지 별도 권리 조건, retired overlay, benchmark/UI 자산 미확인 범위 보존. 실제 외부 원문 및 pin 확정은 단계 3, 파일별·전이 의존성·자산·모델 권리와 배포 판단은 단계 4/5; 미확인 권리를 PASS로 승격하지 않는다. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

다음 정확한 위치: P0.5-3. SOURCE-PROVENANCE.md, THIRD-PARTY-LICENSES.md 및 P0.5-1 A–D/SA-10 A–C에서 확인한 3개 원본 고정 revision·LICENSE 원문 근거를 정식 pin/notice manifest로 정리하고 공식 upstream 후보 LiteLLM/llama-swap/SparkRun/engines의 실제 사용 참조 및 immutable revision 확인 범위를 구분한다. 부분별 체크포인트 유지. 2/8.
