# SA-10 / P0.5-2 부분 A — 계승 고지·이미지·Pin 관리

상태: SOURCE_REVIEWED_PARTIAL / SOURCE_ONLY. 입력 39a791779dfb589afa770bad5fcfffa0d4b5566a, 계승 d4d82c196e378133670f1c8825537845974c0ce5, PR #6 Draft, platform-ci 49006246709 SUCCESS. [SA-10 대표](SA-10-PROVENANCE-LICENSE.md), [외부 감사 인덱스](../EXTERNAL-SOURCE-AUDIT.md). 기존 P0.5-1 A–D 및 라이선스 근거 보존. 이번에는 원격 tree 2개(truncated=false) 및 선별 10개 파일 실제 본문을 조회했다. 외부 원본 재검증, 이미지 실행/빌드, mirror 쓰기, 신규 fixture/시험은 수행하지 않았다.

## 1. 계승 파일 동일성
선별 규칙: root LICENSE, docs/credits.md, docs/licenses.md, images/ 전체, basename의 pins/requirements/lock.json·toml·yaml/package.json/pyproject.toml/Dockerfile/.gitmodules/license/attribution/notice 후보(신규 플랫폼 문서 제외). 이 규칙은 완전한 의존성 목록이 아니다. 35/35 기준선 blob 동일.

| 경로 | Blob SHA | bytes |
|---|---|---:|
| LICENSE | 2caa5f9146b42ea44412061fe38c27d82fac6119 | 1066 |
| bench/evals/LICENSE-SGLANG | 9c422689c8f5c317c7c65153b1209349ec57007e | 11346 |
| bench/evals/LICENSE-SIMPLE-EVALS | 91ba98f3a21392ddd8c0e375f1f01e6d85d9e623 | 1063 |
| dashboard/static/img/NOTICE.md | d1c652acdf07002afa3ecd1036265b900af179e6 | 1821 |
| dashboard/static/img/logos/LICENSE-lobe-icons.txt | 1dd53d2a9d99e5f91113831a850276ef530cb9d2 | 1064 |
| dashboard/static/img/logos/LICENSE-ornith.txt | de7c6aef52bdb9971a992c20a61d0fb7a17ed6a5 | 1073 |
| dashboard/static/img/logos/NOTICE.md | dd19167c3552b358ccbb31d82785e8c6a0223663 | 3985 |
| docs/credits.md | fb9f5f6aa25b4f8cd2e8074c57f4e6ad62b04254 | 3839 |
| docs/licenses.md | 5160b78205ac6cea0845903810d90c3e420b94cc | 24553 |
| images/flash-sglang/ATTRIBUTION.md | 9be254501ce9036cde675994080f052649fa40bb | 17511 |
| images/flash-sglang/MANIFEST.sha256 | 7a56749fcde84f753757a8c9bb84dc7e3f1d1cf7 | 557 |
| images/flash-sglang/build-image.sh | 1569e2c8dbb3cd916c7ee1d93bee8252b7613db0 | 3690 |
| images/flash-sglang/kda_kernels/__init__.py | 6eafe9e27109bd0ad3048226d1150c688e372152 | 57 |
| images/flash-sglang/kda_kernels/qwen38_qsa_sm121/README.md | 2659868b8f795b4ae789f756dfde2d8b6f2c4796 | 3046 |
| images/flash-sglang/kda_kernels/qwen38_qsa_sm121/__init__.py | 15bc622f75867e82b2a4e6fbff4e9123e5d73524 | 3021 |
| images/flash-sglang/kda_kernels/qwen38_qsa_sm121/kernel.py | 1b067bca727a68aee587e0fbc2a6d6c05718bdd1 | 9697 |
| images/flash-sglang/qwen4_exp.py | c49ec280246720ba9f4a027cc5224dce123150cc | 90040 |
| images/flash-sglang/qwen_sparse_attn_backend.py | eab604dbad0dd22d07b4a64ccd5813a41e0c295a | 81883 |
| images/flash-sglang/sm121_varlen.py | ee67ef687b52b77caee738bd2a38c711224a6c35 | 6622 |
| images/image-sglang/http-graceful-timeout.patch | bac107993eab2d6563a408adf9e39df396e8780c | 654 |
| images/image-sglang/qwen-image21-turbo-sigma-config.patch | bef1bba7597f7223b8660ed49a7ee85fec844801 | 1583 |
| images/image-sglang/qwen-image21-turbo-sigma-pipeline.patch | 1d6b16e38b3d70478f57bea2c0ca3f8f925a89f7 | 885 |
| images/image-sglang/qwen-image21-turbo-sigma-stage.patch | 0776fe8120cab872c405f56e1fdc1eaed9410718 | 1132 |
| images/image-sglang/scheduler-idle-poll.patch | 3b3b1734d2d8aaab5875f9c87ac67657d011b2ff | 931 |
| images/image-sglang/scheduler-loopback.patch | 2f4c8235fe403f7ec4a367000580edf78c78b6ac | 944 |
| images/image-sglang/turbo-grid-check.py | 6bf678b82dbc0f8c2e2ff8b665754a8b85668a55 | 2342 |
| servers/speech-requirements.txt | 87837a3398b7b9fd5d2f2bb21e95eceba5fb0e0d | 512 |
| tests/test_check_pins.py | 238dab9fb3a57f159845e4bfacb590a0c853f09c | 60946 |
| tests/test_install_draft_pins_kept.py | 6a853d982044b9483a693015eb94a412e8f861be | 5131 |
| tests/test_kolibri_pins_one_place.py | 60a5217535cd1f48ab0f23a44e89c8bd08988d37 | 4373 |
| tests/test_licenses_doc.py | 0f9a7c592fdfc345e12d53e8773367a250fb8c4b | 5826 |
| tests/test_mirror_pins.py | 1b3ba1cb864f17a017de776f7e2a47235ea83a95 | 10996 |
| tests/test_nemotron_pins_one_place.py | 7b8f828d8daf8bd3bb417dff77c73b6fdc4f55a1 | 13840 |
| tools/check-pins.sh | 1bef47f017adad9e1d08286224f83a481fbf368e | 40287 |
| tools/mirror-pins.sh | 940fd1294cc26225566c2f4aca71f19a743f80f0 | 10336 |

## 2. 실제 본문 관측
| 파일 | 줄 범위 | 근거 및 제한 |
|---|---|---|
| LICENSE | 1–21 | MIT, hasso5703 2026, 복사/배포 시 고지 유지. 전체 외부 자산에 일괄 적용하지 않음. |
| docs/credits.md | 5–7, 19–24 | 엔진/이미지/모델/양자화·draft 기여자와 라이선스 안내. attribution은 권리 승인 자체가 아니다. |
| docs/licenses.md | 3–12, 14–148, 150–183, 185–215 | 기존 원본 작성자의 pinned model/engine/package 라이선스 조사, 미확인 표기, 배포 제한 및 pin 변경 재조회. 이번에는 계승 문서만 직접 조회했으며 외부 원문 최신 재검증은 아니다. |
| images/flash-sglang/ATTRIBUTION.md | 3–6, 13–50, 184–208 | 역사 Overlay, hashd1ve MIT patch + SGLang Apache-2.0 기반이라고 기존 작성자가 기록. v1.18.7부터 overlay 경로 retired, upstream 대체 기록. 해당 외부 원문 및 PR 실제 상태는 후속 확인 대상. |
| images/flash-sglang/MANIFEST.sha256 | 1–6 | 6개 경로별 SHA256 목록. Git blob SHA 대조와 실제 SHA256 계산을 구별한다. 이번에는 파일 해시 재계산 NOT_RUN. |
| images/flash-sglang/build-image.sh | 8–25, 26–68 | BASE_IMAGE/TAG 필수, 로컬 image inspect, manifest 검사 후 검증 파일만 stage에 복사, AST/import/gate 검사 및 Docker build. digest 형식 강제 여부와 실제 실행 권한 별도 확인; 수동 build 미실행. |
| tests/test_licenses_doc.py | 25–59, 61–77, 79–105 | registry lane row/unknown key, HF revision prefix 및 repo 근접 검사, Qwen4 후보, speech 버전 및 image digest prefix 대조. 문서 일관성 시험이지 실제 라이선스 승인 검증이 아니다. 신규 실행 NOT_RUN. |
| tools/check-pins.sh | 27–40, 139–164, 225–308, 318–334 | 응답 실패와 gone 구분, HF/GitHub/registry 조회 및 arm64 확인 후보. pin resolve는 권리 또는 payload 무결성 인증과 다름. 네트워크 도구 실행 NOT_RUN. |
| tools/mirror-pins.sh | 3–32, 61–78, 139 이후 | 기본 plan, 명시 모델/이미지 실행 모드, MIRROR.md 결론 조회, 외부 복제 가능. 내부 판정/실제 copy 경계 후속 검토. 실행 NOT_RUN. |
| servers/speech-requirements.txt | 4–16 | 13개 정확 버전. package version pin과 wheel hash·전이 권리·배포 의무는 별도. |

## 3. 권리 경계 — 계승 문서의 주장과 이번 검증 구분
docs/licenses.md L25–46/69–72/86–121/181–215에는 Qwen Community 조건, 연구 전용 Qwen-Image, MiniMax 지역/사업 조건(한국 포함), LFM 매출 조건, speech GPL 및 미확인 파생 모델 등이 기록되어 있다. 이들은 INHERITED_REPORTED, 외부 라이선스 원문 재검증 전 배포 승인 아님. SGLang/vLLM 엔진의 Apache-2.0 등 상위 프로젝트 라이선스와 컨테이너 구성 패키지·CUDA/NVIDIA·모델을 구별한다. Orchestration 사용자 보고 MIT 허가의 범위는 권리자 소유분, 실제 원문/제3자 권리 검토 유지. 기존 고지 파일을 변경하지 않는다.

## 4. 정확한 다음 재개 위치
P0.5-2 부분 B: MIRROR.md 실제 경로 확인 및 tools/mirror-pins.sh L61–195, tools/check-pins.sh L164–662의 검사·실패·pin 추출 경계 선별 확인; images/image-sglang 7개 patch/helper 및 flash-sglang 6개 manifest 대상 헤더/고지·ATTRIBUTION 중간 구간 L78–183, 커널 README. 이후 부분 C: bench/evals/LICENSE-SGLANG, bench/evals/LICENSE-SIMPLE-EVALS, dashboard/static/img/NOTICE.md, dashboard/static/img/logos/LICENSE-lobe-icons.txt, LICENSE-ornith.txt, NOTICE.md 및 소스 인벤토리와 대조. 새 상세 파일로 보존. 전체 file-level license/dependency/model/asset 판정은 단계 4, 고정 외부 원문 수집은 단계 3의 별도 수용 조건. 단계 2 미완료, 1/8 유지, 운영 NOT_CERTIFIED.
