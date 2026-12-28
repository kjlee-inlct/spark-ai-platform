# Target architecture (proposal, not implemented)

설계 목표 그림은 책임 및 호환 경계이며 패키지/새 관리자를 그대로 구축하라는 지시가 아니다. [Alzeo 누적 패치 및 참조 코드 우선](workflow/REFERENCE-REUSE-STANDARD.md), [세 프로젝트 융합 수용](workflow/PHASE-FUSION-ACCEPTANCE.md), [ADR-0001](adr/ADR-0001-ALZEO-BASE.md) 및 실제 caller/권리/기존 회귀가 적용된다. 원래 목표 기능의 차이는 제거하지 않는다.

```text
Clients / SDKs / OpenWebUI / Pi
             |
 Optional LiteLLM (no GPU control)
             |
 Native Gateway: auth, protocol, SSE, request validation
             |
 Orchestrator: route, admission, pin, queue, TTL
             |
 Runtime Manager: sole lifecycle authority + durable journal
             |
 Engine adapters: vLLM / SGLang / llama.cpp / Ollama / TensorFold
             |
 Docker / systemd / owned processes
             |
 GB10 unified memory / PLE / NVMe / GPU

Cockpit, CLI, Forge, Benchmark, Agent Lab -> control API -> Runtime Manager
Registry -> immutable recipe/model/engine identities -> Runtime Manager
Resource + Storage Manager -> observed inventory and policy decisions
```

## 책임 경계
Gateway는 API 인증·입력 검증·스트리밍을 담당한다. Orchestrator는 요청을 예약하고 모델 선택을 제안한다. Runtime Manager만 시작/종료/전환/복구를 승인한다. systemd는 실행 수단이며 별도 경쟁 스케줄러가 아니다. 외부 프로세스는 관측 대상이지 소유 대상이 아니다. Cockpit 및 Agent는 실행 권한을 우회하지 않는다.

초기에는 Alzeo의 systemd Lane 및 기존 Proxy를 호환 Adapter로 감싼다. 기존 직접 실행 경로를 감사하고 제어권을 단일화할 때까지 신규 오케스트레이션을 활성화하지 않는다. llama-swap은 대체 실행 Adapter로 검토할 수 있으나 독립 GPU 제어자로 동시에 운용하지 않는다.

## 목표 디렉터리 (점진적 도입)
core/{contracts,lifecycle,orchestration,resources,storage,journal,verification}; engines/{base,vllm,sglang,llama_cpp,ollama,tensorfold}; gateway/{native,openai,anthropic,ollama,litellm}; registry/{models,engines,recipes}; development/{forge,auto_fix,optimizer,evaluators}; integrations/{sparkrun,huggingface}; deploy/{systemd,docker}; tests/{unit,contract,integration,fake_gb10,hardware}.

기존 dashboard/, lanes/, servers/, clients/, systemd/, tools/, bench/, tests/를 먼저 이동하거나 삭제하지 않는다. 변경은 호환 테스트를 동반한 작은 단위로 진행한다.

## 신뢰 경계
인터넷 레시피, 모델 메타데이터, 로그, Agent 응답은 신뢰하지 않는 입력이다. 명령은 구조화 argv 및 허용된 mount/env로 구성하며 shell 평가를 금지한다. 인증·역할·CSRF·비밀정보 제거·감사 기록을 제어 API에 적용한다. API 포트와 관리 포트는 분리하고 엔진 직접 포트는 기본 loopback이다.

## 원본 기반 점진적 확장 (2026-12-18)
[ADR-0001](adr/ADR-0001-ALZEO-BASE.md)의 기존 구현이 기술적 출발점이다. 위 목표 구조/package는 책임 경계이지 재작성 지시가 아니다. lanes/systemd의 Engine/Installer, dashboard/lifecycle.py 및 Cockpit, servers/keepalive-proxy.py, 다운로드/GB10/PLE/ATS/bench/tests의 기존 구현을 보존·재사용·정정한다. 신규 contract/plugin/registry는 기존 진입점·상태·권한·기능에 대한 실제 최소 연결을 입증한다. 병렬 제어권 활성화 금지.
[CA01~08/22 Lane/29 target](audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md)의 text/non-text, CPU/GPU, native/container/composite 차이부터 검토한다. 모든 서비스에 동일 generation probe 또는 GPU/Docker를 강제하지 않는다. 모델 형식/Engine/서비스/실행/자원/protocol 의미를 구분하되 새 layer는 실제 차이와 소비자 근거로 결정한다. 참고 기능은 [통합 매트릭스](INTEGRATION-MATRIX.md)와 권리 조건에 따라 선별한다. [5R](plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md) 전 후속 구현 보류.
