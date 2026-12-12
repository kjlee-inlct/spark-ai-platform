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
