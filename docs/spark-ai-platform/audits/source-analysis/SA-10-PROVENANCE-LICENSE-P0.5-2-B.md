# SA-10 / P0.5-2 부분 B — Pin/Mirror 및 이미지 출처

상태: SOURCE_REVIEWED_PARTIAL / SOURCE_ONLY. 입력 62f000b46c08f4a3178d2625b7e20f1e3c362107, PR #6 Draft, CI 49006672599 SUCCESS, 이전 부분 A 원격 diff 문서 9개 확인. [대표 SA-10](SA-10-PROVENANCE-LICENSE.md), [부분 A](SA-10-PROVENANCE-LICENSE-P0.5-2-A.md). 기존 A의 35개 동일 blob 근거 유지. 이번 본문 조회 18개 고유 경로(5개 관리/고지/README, 7개 image patch/helper, 6개 overlay 대상); 중복 조회 제외. 외부 원본 재검증·빌드·시험·네트워크 pin 검사·복제 미실행.

## Pin 및 Mirror 실제 경계
| 경로 / Blob | 실제 줄 | 관측 |
|---|---|---|
| docs/MIRROR.md / 307bb61396a221aa170cee2d8501e83f3fc69ca1 | 10–42, 44–55, 69–84 | 사람이 권리 판정, 모델 16개 행 모두 not yet checked, 이미지 2개 별도 기술. 일부 lane 미포함. 모델 tag는 원본 commit과 다름. |
| tools/mirror-pins.sh / 940fd1294cc26225566c2f4aca71f19a743f80f0 | 61–69, 78–101, 102–136, 139–194 | label 기반 판정 및 날짜 검사; 모델 다운로드/upload/tag, 원격 file metadata tuple 비교; image digest inspect/create/inspect. 모델 16개 호출, 이미지 2개 호출. |
| tools/check-pins.sh / 1bef47f017adad9e1d08286224f83a481fbf368e | 164–220, 225–308, 318–369, 378–476, 478–648, 652–661 | HF 파일 존재 및 선택 LFS hash, registry arch, GitHub commit/asset, PyPI wheel 및 CUDA wheel 확인, lane별 목록, 실패/미응답 분리. TensorFold digest 미고정이면 skip. 존재 확인은 권리 확인 또는 전체 payload hash 검증 아님. |

### 재사용 조건 및 관측된 제한 (새 위험 ID/Task를 임의 생성하지 않음)
- mirror-pins.sh L62–69,83–92: label만으로 첫 번째 row를 읽고 빈 문자열/접두어 not yet checked만 거부하며 날짜 패턴을 요구한다. 날짜가 붙은 부정 판정도 통과할 수 있는 정적 조건이다. 정확한 repo/revision/허용 행위·지역·배포 대상과 명시적 ALLOW 판정을 결합하고 부정/불명/중복/만료를 거부하는 계약이 후속 채택 조건이다. 실제 복제 또는 결함 재현 NOT_RUN.
- L139–167 이미지 경로에는 모델의 license_concluded 호출이 없다. 이미지 digest 존재와 전체 구성요소 재배포 권리를 분리한다. 기존 docs/MIRROR.md L40의 Apache 고지 설명은 image 전체 권리 증명이 아니다.
- L111–135: 원격 metadata name/size/LFS sha256 또는 blob_id 비교; payload 재해시와 동일하지 않다. L107의 단일 파일 allow filter는 고지 파일 포함 여부를 별도 검토해야 한다. Tag 생성 후 비교 실패시 자동 롤백은 이 구간에 없다. Tag는 immutable commit 자체가 아니므로 향후 대상 commit 및 권리 근거 고정 필요.
- docs/MIRROR.md L86–94의 과거 용량 추정/13개 checkpoint 기술과 현행 16개 모델 호출을 구분한다. 실제 복제 현황·권한·비용은 미검증. 기존 P0.4 위험/수용 이력을 변경하지 않는다.

## Image SGLang 7개 파일 — 직접 본문
| 경로 (images/image-sglang/) | Blob SHA | 대상 및 관측 |
|---|---|---|
| http-graceful-timeout.patch | bac107993eab2d6563a408adf9e39df396e8780c | launch_server.py hunk 491, shutdown 5초 |
| qwen-image21-turbo-sigma-config.patch | bef1bba7597f7223b8660ed49a7ee85fec844801 | qwen_image21 config hunk 26/97, sample_sigmas 및 Turbo 등록 |
| qwen-image21-turbo-sigma-pipeline.patch | 1d6b16e38b3d70478f57bea2c0ca3f8f925a89f7 | pipeline hunk 22, model_index grid 전달 |
| qwen-image21-turbo-sigma-stage.patch | 0776fe8120cab872c405f56e1fdc1eaed9410718 | input stage hunk 55, 빈 grid 거부 및 step count |
| scheduler-idle-poll.patch | 3b3b1734d2d8aaab5875f9c87ac67657d011b2ff | scheduler hunk 1301, idle poll 1000ms |
| scheduler-loopback.patch | 2f4c8235fe403f7ec4a367000580edf78c78b6ac | server_args hunk 3112, scheduler loopback |
| turbo-grid-check.py | 6bf678b82dbc0f8c2e2ff8b665754a8b85668a55 | docstring SGLang PR #43391 연결, missing()의 config/inspect 검사, exit 0/1 |

패치에 별도 라이선스 표시는 확인되지 않았다. 3개 sigma patch는 helper docstring이 #43391과 연결하며 그 PR 원문/권리/정확한 commit은 이번에 외부 검증하지 않았다. 나머지 patch의 upstream hunk index는 full commit이 아니다. 로컬 수정과 원본 SGLang 권리 분리; installer의 적용 revision과 실제 적용 성공 검증은 후속 단계. 실행 NOT_RUN.

## Flash SGLang 6개 manifest 대상 — 직접 본문 및 헤더
| 경로 (images/flash-sglang/) | Blob SHA | 고지/출처 관측 |
|---|---|---|
| qwen4_exp.py | c49ec280246720ba9f4a027cc5224dce123150cc | 2263 split-lines, torch/triton/sglang, SPDX/copyright/license 문자열 미검출; ATTRIBUTION 연결 |
| qwen_sparse_attn_backend.py | eab604dbad0dd22d07b4a64ccd5813a41e0c295a | 1940 split-lines, torch/sglang, 동일 문자열 미검출 |
| sm121_varlen.py | ee67ef687b52b77caee738bd2a38c711224a6c35 | L1–3 SGLang #36845 BBuf 2026-08-28 verbatim 주장 |
| kda_kernels/__init__.py | 6eafe9e27109bd0ad3048226d1150c688e372152 | L1 KDA docstring, 별도 SPDX 없음 |
| kda_kernels/qwen38_qsa_sm121/__init__.py | 15bc622f75867e82b2a4e6fbff4e9123e5d73524 | L1 Apache-2.0 SPDX, L3–6 KDA provenance |
| kda_kernels/qwen38_qsa_sm121/kernel.py | 1b067bca727a68aee587e0fbc2a6d6c05718bdd1 | L1 Apache-2.0 SPDX, L3–8 KDA task/submission/hash |

ATTRIBUTION.md blob 9be254501ce9036cde675994080f052649fa40bb L78–123: 초기 widened gate 오류 및 Triton fallback 기록, upstream #36845 merge 78c5024e 주장. L125–157: hashd1ve 4f425ca5와 KDA 채택 기록. L159–179: 기존 120k 11/11 및 quality 4/4, 190k/210k 미측정·queue 장애 기록을 구분한다. 이는 계승 작성자 보고이며 본 작업의 실측이 아니다. README blob 2659868b8f795b4ae789f756dfde2d8b6f2c4796 L3–8: radixark/KDA-1.5 PR #4, task commit 414ce456e14ae8546f77d9356d2c4d955c5bb7f1, submission b4181149c8884ddb, 제출 원문 SHA256 4f9977f88abfea4393a2add3a2c9255699f7e13b981dbc1a976b024b3b00e909. 제출 원문 hash와 adapted kernel/manifest hash는 동일시하지 않는다. L13–18 계약 및 L30–51 기존 성능 보고는 INHERITED_REPORTED. 실제 외부 원문/PR/권리 및 SHA256 재계산 미실행. retired overlay를 재활성화하지 않는다.

## 다음 정확한 재개 위치
부분 C: bench/evals/LICENSE-SGLANG, bench/evals/LICENSE-SIMPLE-EVALS, dashboard/static/img/NOTICE.md, dashboard/static/img/logos/LICENSE-lobe-icons.txt, dashboard/static/img/logos/LICENSE-ornith.txt, dashboard/static/img/logos/NOTICE.md 및 source-inventory.json 대조. 기존 SA/부분 A,B와 연결한 뒤 단계 2 범위 수용 판단. 단계 3 외부 원문·pin 고정 및 단계 4 파일별/전이 권리/자산/모델 감사 별도. 1/8 유지, 운영 NOT_CERTIFIED.
