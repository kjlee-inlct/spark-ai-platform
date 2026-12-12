# R-01 - Alzeo 상세 분석

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.5, P0.6, P1~P8
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 출처 및 조사 범위
[원본](https://github.com/hasso5703/alzeo), [프로젝트 계승 기준선](https://github.com/hasso5703/alzeo/tree/d4d82c196e378133670f1c8825537845974c0ce5). 최초 관측 v1.66.0, 2026-12-10 CHANGELOG, stars 296/forks 28, MIT; 이전 이름 dgx-spark-qwen38 (11월 1일 변경 기록). 이 초기 수치는 HISTORICAL_REVIEW. 이번 metadata snapshot은 [인덱스](../README.md). 실제 계승 SHA는 확정되었으나 최초 대화의 세부 소스 근거 모두가 그 SHA와 동일하다고 주장하지 않는다.

## 구조 및 운영 모델
- 설치 스크립트와 systemd/Docker를 통해 모델별 Lane 구성, 이미지 digest 및 checkpoint revision 고정, 실제 generation을 통한 설치 검증. 초기 문서에서 21개 Lane과 CPU 음성 보조 경로 관측. 텍스트 GPU 주 Lane은 한 번에 하나가 원칙이며 CPU/OCR 보조 서비스는 일부 별도 가능. 전체 weight 일괄 다운로드가 아닌 수요 기반 설치 경로가 존재.
- Native keepalive proxy 기본 포트 30001, OpenAI/Anthropic 인증; engine localhost:30000. Cockpit 30090 (1회 코드 또는 API key), relay 30091, OpenCode 4096. 실제 배포 값은 설치 설정에 따라 달라진다.
- 설정 ~/.config/qwen38, 설치 ~/dgx-spark-qwen38, PLE ~/flashnext-ple 및 ~/flash-local-ple. systemd /etc/systemd/system, sudoers 및 docker 그룹 변경 경로 존재. 이는 원본 설치 동작이지 신규 프로젝트 운영 승인 아님.
- README와 install 문서의 저장 공간 요구 합계 불일치: 초기 기록 1424 GB 대 1555 GB (외부 1588 GB). 동일 Lane/캐시/중복 및 단위 기준 검증 필요.

## 엔진 및 모델
SGLang, vLLM, llama.cpp, TensorFold 등 Lane별 런처. Qwen Flash Next SGLang 경로: RadixArk NVFP4 176B/FP8, 파일 기반 PLE sparse 약 47.7 GiB, NVMe ATS 필요. 초기 문서 플래그: `--ple-offload-embedding --ple-offload-backend file --ple-offload-dir /ple`, `SGLANG_QWEN4_PLE_FILE_RSS_BUDGET_GB=8`; 부팅 때 PLE 재작성 보고. 문서의 SGLang PR 37068 참조는 upstream 확인 필요. ATS 사전 검사로 다운로드/기존 Lane 중단 전에 차단, HMM/None은 해당 backend 부적합, N/A는 엔진 판정. 
vLLM NVIDIA FP4-Local: experts NVFP4, 기타 MXFP8, PLE NVFP4 약 26.8 GiB, 7 checkpoint files, b12x, MTP4. 다른 checkpoint/quantization으로 OrcaRouter 호환을 보장하지 않는다. GGUF Unsloth UD-IQ3_XXS 기본 또는 UD-Q4_K_XL, DFlash2 Q8_0, SHA 검증 다운로드/HF cache layout 보고.
초기 벤치 수치의 세부 비교는 [C-09](../comparisons/BENCHMARK-COMPARISON.md).

## GB10 메모리와 실패 경계
GB10 unified memory는 CPU/GPU 합산 자원이며 PLE file RSS와 page cache/allocator transient를 분리해야 한다. 원본 문서에서 SGLang autotuner/graph 등에 약 25~40 GB 비추적 일시 증가, cgroup host RSS cap은 일반 cudaMalloc 통제 불충분. 27B native .50, 1M .76 (autotuner off), .80 concurrent 3 crash, flash .85, FP4 local .80 사례 보고. 보편적인 안전값으로 전환 금지. [C-04](../comparisons/RESOURCE-MANAGEMENT-COMPARISON.md).

## 소스 후보 및 기능
| 경로 (최초 선별 검토) | 관찰 및 적용 후보 |
|---|---|
| `install.sh`, `switch-model.sh`, `get.sh`, `uninstall.sh` | 설치·전환·갱신·제거, 실행과 소유권 분리 필요 |
| `lanes/prepare-lane.sh`, `lanes/run.sh`, `lanes/lanes.sh` | 준비/런치/대상 선택 |
| `lanes/vllm-lane.sh`, `lanes/sglang-lane.sh`, `lanes/llamacpp-lane.sh`, `lanes/tensorfold-lane.sh` | 엔진별 호환 Adapter 후보 |
| `lanes/ckpt-fetch.py`, `lanes/gguf-fetch.py` | revision·무결성·캐시 |
| `lanes/engine-preflight.sh`, `lanes/flash-ats-check.sh`, `lanes/engine-inputs.py`, `lanes/engine-secrets.sh` | 사전검증/입력/비밀 처리 |
| `servers/keepalive-proxy.py` | auth before body, SSE, disconnect abort, prompt/KV guard, corruption marker, logprob ceiling |
| `dashboard/lifecycle.py` | 최초 관측 1786줄, boot marker, ready/degraded/orphan/wedged, pool shortfall, ETA, canary |
| `dashboard/sudoers-cockpit.template`, `systemd/` | 제한된 명령 권한, 실제 실행 권한 경계 |
| `tools/ci-local.sh`, `tests/test_sudoers_no_free_args.py` | 격리 시험 및 sudo argv 제약 |
| `docs/repo-map.md`, `docs/architecture.md`, `docs/install.md`, `docs/flash-lane.md`, `docs/flash-local-lane.md`, `docs/flash-unsloth-lane.md`, `docs/gb10-memory.md`, `docs/clients.md` | 운영 계약·측정·클라이언트 출처 후보 |

최초 상세 파일 길이/경로는 당시 관측이며 이 복원에서는 새 파일 단위 감사 미수행. 실제 현재 개발 저장소의 분석은 [SA 인덱스](../../audits/source-analysis/README.md)에 별도 기록한다.

## 장단점 및 선택
장점: GB10 전용 실행 레시피, pin/provenance, 실제 운영 측정, 서비스 제어·인증 및 recovery 단서, 성숙한 테스트. 제약: 모델별 하드코딩 Lane, 단일 텍스트 실행 중심, installer/updater 권한·경로 결합, 모델 자동 전환 및 공통 Recipe 추상화 부족, 원본 네트워크/설치 정책의 독립 프로젝트 검토 필요. 원본 기능을 삭제하지 않고 단일 Runtime Manager/adapter로 점진 분리하는 기반으로 채택. MIT 원문 보존. 실제 운영 수용 미완료.

## P0.4-8 재점검 C — 기존 관측 근거 복원 (2026-12-12)
이번 대조 revision: 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 (계승 기준선과 별개). 최초 분석 export의 4절과 선별 대조. 수치 자체는 UPSTREAM_REPORTED, 실행 시험 NOT_RUN.

| 원본 경로 | Blob SHA | 대조 범위 |
|---|---|---|
| [README.md](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/README.md) | 431563a0d8b2b5b234652539064a11b89c4e3ae5 | L68: 약 1424 GB |
| [docs/install.md](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/docs/install.md) | 1a8919bf11af56687c685441dd4208046b55fc28 | L38: 1555 GB, 외부 cache 1588 GB, decimal GB; L188 Cockpit 설치 및 sudoers |
| [docs/flash-local-lane.md](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/docs/flash-local-lane.md) | 2d1b52b305b78904766e06ac8fa22a68991b6430 | L5,30~50: QAD, checkpoint/PLE/weight/KV/boot/성능/품질 비교 |
| [dashboard/lifecycle.py](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/dashboard/lifecycle.py) | 39671d1ecb574593fca4513692d44f77fc282439 | 1786줄, 아래 함수 위치 확인 |

Lifecycle 기존 관측의 소스 식별자: parse_kolibri_boot_log L132, parse_nemotron_boot_log L189, parse_flash_local_boot_log L239, parse_llamacpp_boot_log L296, parse_tensorfold_boot_log L330, parse_boot_log L476, derive_state L547, blocked_reasons L654, warn_reasons L686, eta_for L740, record_boot L780, record_pool L851, pool_shortfall L863. 함수 선언 및 위치 확인이며 내부 전체 분기 수용이 아니다. 최초 부팅 단계 개념은 start → weight/draft loading → KV allocation → CUDA graph → warmup → ready; 엔진마다 다르고 공통 실제 상태 enum과 동일하다고 단정하지 않는다.

Flash-Next 비교에서 초기 기록과 원본 L30~43의 checkpoint 135.3/102.3 GB, PLE 47.7/26.8 GiB, weight 81.31/70.32 GiB, KV 467328/921090~984833 tokens, later boot 12~15분/약 5분30초, decode 43.8/47.4, 동시 8개 123.7/106.6, 32K prefill 1617/2141, 100K 1638/2079 tok/s, GSM8K 97.49/97.64%, HumanEval 96.95/98.17% 일치. 두 체크포인트와 KV dtype이 달라 순수 엔진 비교 아님. 최초 설치 경로 목록 중 /usr/local/bin 및 ~/.local/bin은 HISTORICAL_REVIEW로 보존, 이번 설치 부작용 재검증 범위 아님. 기존 Lane 수량 차이는 [인덱스](../README.md)의 재점검 A 참조. C-09 상세 비교/재현은 P6, 출처·라이선스 감사는 P0.5에 남긴다.
