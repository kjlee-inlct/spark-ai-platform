# R-03 - LiteLLM / llama-swap 오케스트레이션 상세 분석

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.5, P2, P3, P4, P5
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 출처 및 조사 범위
[원본](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama). 최초 관측 v0.19.0, 48 stars/12 forks, 2026-12-10 push 기록, license metadata null. 이번 HEAD는 [인덱스](../README.md). 라이선스 미확인 상태에서 코드/테스트/고유 표현/자산 복사 금지. 다음은 초기 기능 관측의 독립적인 요약이다.

## 구성과 포트
Docker Compose로 LiteLLM(14000), llama-swap(28080), Ollama(11434), README상 persistent vLLM(18000), llama.cpp(19000), PostgreSQL(15432), Redis. 실제 compose에 llama-server, llama-qwen35-4b, llama-qwen36-27b, llama-swap(Docker socket 접근), LiteLLM, Redis, DB, SGLang 서비스 관측. 선언과 실제 실행이 같다는 뜻은 아니다. S/M/L tier, L exclusive, 요청 기반 on-demand container 구성이 핵심. 대형 모델 동시 실행을 보장하지 않는다.

## Admission 및 정책
`LiteLLM/gpu_admission.py` 최초 약 191줄, GPUAdmission, GPULease 및 오류 타입 관측. 관련 gpu_priority_hook, headroom_hook, priority_hook, pin_guard. 요청 입장 시 GPU headroom, 우선순위, lease/해제, pin 보호 개념. 단일 권한·TTL·경합·오류 및 gateway 취소 시 exactly-once 반환은 신규 설계의 검증 대상이다. LiteLLM과 llama-swap 두 제어기가 동시에 start/stop을 결정하지 않도록 한다.

## Adaptive vLLM launcher
`llama-swap/scripts/launch-vllm-auto.sh` 최초 약 318줄. safetensors 크기, config의 head/layer, /proc/meminfo, CUDA overhead, 상하한 추정. 초기 관측 기본값: GMEM_MIN .55, GMEM_MAX .92, safety 4 GiB, CUDA overhead 6.3, ceiling 117.81, realistic batch 4, maxlen 131072, maxseq 10, wait 90 s/3 s. 수치 단위·적용 조건은 재감사 대상. `docker --rm --gpus all --ipc host`, network container:llama-swap 사용 관측. 실측 부족/오래된 관측/PLE/UMA/공유 상태를 처리하는 신규 Resource Manager 필요. 계산식/구현은 독립 작성한다.

## Recipe import
`scripts/recipe.sh import-sparkrun ... --apply`: dry-run 기본, 두 config 갱신, 포착된 실패 rollback(프로세스 crash atomic 보장 아님), 자동 restart 없음. single-node vLLM/llama.cpp 대상, hooks/mods/custom mounts/local paths/shell ops 등의 거부 관측. 신규 플랫폼에 schema/immutable digest, staging + atomic activation, 권한 분리, crash recovery 및 거부 테스트로 개념 적용.

## 모델 관련 초기 조사
`QWEN38-UNCENSORED-SETUP.md`의 27B Vtuber-plan은 OrcaRouter 176B가 아님. 2026-09-21 문서 기준 checkpoint 확인, 실기 미실행 보고. 보호 프로파일에서 available 44 GiB guard 및 10 GiB 미만 stop/lock 조건 관측. 실제 적합성 및 현재 값 미검증.

## 장단점 및 채택
장점: API 중심 모델 라우팅, on-demand swapping, priority/pin/lease, adapter-aware 메모리 추정. 제약: Docker socket/host IPC 권한, 여러 제어층의 중복 가능성, 저장소 재사용 라이선스 미확인, 운영/품질 검증 부족, 추정값 일반화 위험. 설계 참조만 채택. LiteLLM/llama-swap 자체는 공식 upstream 및 독립 라이선스 확인 후 선택적 adapter로 검토. 원본 구현 직접 복사하지 않는다.

## P0.4-8 재점검 C — 기존 관측 근거 복원 (2026-12-12)
이번 대조 revision: eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. 최초 export 2절의 기능 및 한계만 선별 재조회. 라이선스 미확인; 원본 코드 복사 없음.

| 원본 경로 | Blob SHA | 대조 범위 |
|---|---|---|
| [README.md](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/README.md) | 905ca98dc8d07da70e19418f086060f293fb5b00 | L15~31 import, L74~84 tier, L278 exclusive, L673 memory 제약 |
| [scripts/recipe_tool.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/scripts/recipe_tool.py) | 814b1bf46c471aed36862f85a9b45036e7b7587c | 413줄; 아래 함수 식별자 |
| [llama-swap/scripts/launch-vllm-auto.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-vllm-auto.sh) | 59fc57b56de991d621ef7a046221bd71f2273620 | L64~76 기본값, L88~100 override, L137~160 구조/KV 추정, L175~247 메모리 관측/대기 |

Recipe tool의 cmd_export L72, preview_or_apply L96, cmd_import L137, build_block_from_sparkrun L159, apply_stack L284, cmd_import_sparkrun L315, cmd_list L356, main L368 선언 확인. README L20,31에는 이름 충돌 거부/동일 설정 무변경, 두 설정 백업, 일반 쓰기 실패 복구, power-loss crash atomicity 미보장, trusted image 요구, writable HF cache, 단일 노드 vLLM/llama-cpp 제약이 명시된다. shell operator/hooks/mods/includes/custom mounts/local path/environment templates/embedded credentials 거부 주장은 문서 근거이며 부정 시험 재현 아님.
Adaptive launcher 기본값 누락 복원: KV_DTYPE_BYTES=1, FP8 1 byte/BF16·FP16 2 bytes 설명(L23,66); KV batch 추정은 MAX_NUM_SEQS와 KV_BATCH_REALISTIC를 이용(L154~157). 일반 attention KV 용량 개념은 2 × layer × KV head × head dimension × context × batch × dtype bytes. 이는 일반 수식이며 Hybrid Attention, recurrent state/Mamba, PLE, MTP/DFlash2, CUDA graph, dequantization, page cache의 실제 사용량을 보증하지 않는다. GMEM_OVERRIDE 숫자 분기는 adaptive 계산을 우회(L88~100); 안전 gate로 간주하지 않는다. 기본 90초/3초 대기 설정 확인(L243~244). 최초 분석의 gateway 직접 접근 우회 및 일부 guard lock의 전역 소유권 한계는 기존 위험 판단으로 유지한다. P2/P3/P4/P5 신규 상세 분석·수용 시험은 수행하지 않았다.


## 2026-12-13 P0.5 — MIT 개별 허가 확인
사용자는 Orchestration Stack 개발자가 전체 재사용을 MIT 조건으로 허가했다고 명시했다 (USER_REPORTED_AUTHOR_PERMISSION). 공개 저장소의 라이선스 metadata는 null이고 고정 revision eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd의 LICENSE 조회는 404, recursive tree 138항목/truncated=false에서 LICENSE/LICENCE/COPYING/NOTICE/COPYRIGHT 이름은 발견되지 않았다. 공개 라이선스 게시와 개별 허가를 구분한다. 기존 DESIGN_ONLY/SOURCE_COPY_BLOCKED 판정은 이 신규 근거에 따라 권리자가 소유한 코드에 한해 MIT 재사용 후보로 대체한다. 승인 원문 및 권리자 범위는 직접 검증되지 않았으므로 실제 복사·공개 배포 전 보존된 허가 원문, 저작권자와 MIT 고지, 파일별 제3자 권리 및 출처를 확인한다. 독립 구현은 선택지이며 강제하지 않는다. 기술 채택은 P0.6 이후, 제품 변경 없음. 기존 분석 및 판정 이력 보존.
