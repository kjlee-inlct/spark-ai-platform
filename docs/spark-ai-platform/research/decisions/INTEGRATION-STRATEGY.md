# D-04 - 점진 통합 전략 및 검증 로드맵

**최신 실행 해석(GOV-04):** 아래 초기 제안/비교표는 HISTORICAL_REVIEW 또는 목표 설계 이력. [ADR-0001](../../adr/ADR-0001-ALZEO-BASE.md), [원본·참고 재사용](../../workflow/REFERENCE-REUSE-STANDARD.md), [Phase 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md), [G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [P9 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md)이 우선한다. 독립 저장소는 Alzeo 누적 패치 기반이며 greenfield 또는 F04/R09 독립 구현 강제를 뜻하지 않는다. 참조 원문/권리/실제 caller를 우선; R-03 G7 차단 유지. 초기 P8 실기/운영 수용 표현은 P8 준비와 별도 승인 P9 실제 실행으로 구분한다. 원래 F/Task/시험/표는 보존.

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.6, P0.7, P1~P8
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 경계
단일 Runtime Manager; Registry/Recipe, Engine Adapter, Resource Manager, Scheduler/Journal/Lease, Gateway 및 개발/UI/운영 모듈 분리. Manual exclusive 기본, 자동 기능은 별도 수용 후 활성화. native gateway 기본, 선택적 LiteLLM, llama-swap은 통제된 adapter만. 기존 Lane/서비스 경로와 신규 core/engines/gateway/registry/development/integrations/deploy/tests 구조는 점진 migration(실제 디렉터리 생성 계획, 현재 존재 보장 아님).

## 단계 및 수용
| Phase | 목표 | 증거 |
|---|---|---|
| P0 | 인벤토리/CI/권한/출처·비교/ADR/범위 | 소스 감사, 위험, 추적성 |
| P1 | universal recipe + engine adapter | schema/digest/두 fixture |
| P2 | resource/storage/PLE/ATS | fake stale/pressure/release |
| P3 | lifecycle/orchestration | journal/lease/crash/race |
| P4 | gateway/protocol | auth/SSE/cancel/guard |
| P5 | registry/Forge/import | provenance/atomic/negative |
| P6 | bench/AI lab | workload/품질/격리·rollback |
| P7 | cockpit/CLI/profile | role/CSRF/UI |
| P8 | installer/release/운영 수용 | 안전 migration/backup/restore 및 승인된 GB10 시험 |

초기 단일 GB10 128GB, 64GB/멀티노드 별도 검증. 설치 profile Minimal/Standard/Multi-Model/Developer/AI Lab/Full/Custom 제안. 운영 실기와 전체 CPU 회귀는 일반 PR Merge와 구분하고 실제 인증 범위만 주장한다.
실행 전환 preflight/drain/stop/release/start/health/generation/ready, failure rollback or BLOCKED. 각 모듈의 재사용/대체는 원본 기능 회귀와 소유권 테스트로 확인한다. [채택 추적표](FEATURE-ADOPTION-MATRIX.md), [기존 로드맵](../../PROJECT-ROADMAP.md), [아키텍처](../../ARCHITECTURE.md).

## P0.4-8 재점검 B — 최초 통합 제안 복원 (2026-12-12)
출처: 첨부 DGX Spark 비교 분석 export, 2026-12-11 13:49 응답, 4~12절. DESIGN_PROPOSED 역사 기록이며 계약 또는 신규 구현 승인 아님.

| 초기 설치 Profile | 제안 구성 |
|---|---|
| Minimal | Runtime Manager, 단일 engine, CLI |
| Standard | Minimal + Cockpit, native gateway |
| Multi-Model | Standard + 자동 전환, admission |
| Developer | Standard + Forge, benchmark |
| AI Lab | Developer + Auto-Fix, optimizer, Agent Lab |
| Enterprise | Multi-Model + 선택적 LiteLLM 및 사용자별 권한·관리 |
| Full | 전체 기능 |
| Custom | 사용자 선택 |

Enterprise는 명칭이며 기업용 인증을 의미하지 않는다. 최초 운영 모드 제안: Manual, Automatic, Pinned, Priority, Scheduled, Multi-Resident, Exclusive, Development, Maintenance. 실제 허용 모드·전환 조건은 P3에서 검증하며 현재 Manual exclusive 기본 방침 유지.

최초 Cockpit 메뉴 제안: Overview(장비·모델 상태), Models(검색·revision·다운로드·삭제), Recipes, Engines, Runtime, Orchestration, Gateway, Chat, Benchmark(TTFT/TPS/prefill/concurrency), Recipe Forge, AI Lab, Resources(UMA/PLE/KV/storage), Logs, Maintenance(update/backup/restore/cleanup), Settings. Beginner/Advanced 분리 후보. 관리 UI와 Lab은 동일 backend API를 사용하고 GPU/container 직접 제어 금지. P7/P8에서 수용 범위 확정.

초기 계층 책임: Gateway(auth/streaming/keepalive/routing/usage), orchestration(queue/pin/TTL/drain/admission), runtime(lifecycle/ownership/container/process/health/recovery/journal), engine adapters, resource manager(UMA/GPU/CPU/NVMe/PLE/ATS/KV/CUDA/온도/전력). 다운로드는 Storage Manager, 실행은 Runtime Manager 승인. 전환 전 target compatibility/storage/image/model 확인, 기존 요청 drain, stop, release 검증 및 memory 안정화 후 start, health/generation 확인; rollback 역시 검증 없이는 성공으로 판정 금지. 새 Task/계약 추가 없이 원래 제안을 보존한다.
