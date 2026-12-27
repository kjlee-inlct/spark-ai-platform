# ADR-0002 — Runtime Manager 단일 실행 권한

상태: ACCEPTED_DESIGN / P0.6-5 (목표 설계 결정, 실제 구현·권리·운영 미승인). 결정 입력: 79dc365b641989690529f921fbfa1d48bf37af33, platform-ci 49235531259 SUCCESS. 이전 P0.6-1 입력 초안은 아래 이력으로 보존.
입력: cf8ab420f515d6fdd97f05a75ffa29dffa1731f5; 비교 C-01/C-02/C-04/C-05/C-06/C-08/C-10, D-02/D-04; 기능 F02/F03/F04/F05/F06/F09/F10/F11/F12.

## P0.6-1 비교 및 결정 입력 (이력)
Runtime Manager가 start/stop/switch/recover를 독점한다. Resource/Orchestrator는 관측·정책·lease, Gateway/UI/Lab은 요청만 담당. Manual/exclusive 기본; R09는 G7 조건부.

## 연결 근거
[통합 매트릭스](../INTEGRATION-MATRIX.md), [비교 인덱스](../research/README.md), [기능 추적표](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [P0.5 권리 게이트](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [RUNTIME 계약](../contracts/RUNTIME.md), [P0.6 계획](../plans/P0.6-lane-mapping/implement_plan.md).

## P0.6-1 후속 검토 (이력)
SA-03/07/11 및 Lane·제어 경로 매핑 결과를 대조한 후 대안, 결정 이유, 결과, 호환/검증 조건을 구체화한다. Migration 및 rollback 순서는 P0.6-6에서 확정한다. 권리 G1~G8 및 기존 위험/실패 상태 유지. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.


## 결정 (2026-12-14, P0.6-5)
Runtime Manager만 관리 대상 workload의 start/stop/switch/reconcile/recover/rollback 실행을 승인하고 상태 전이를 소유한다. systemd/Docker/native backend 및 제한된 broker는 검증된 계획의 실행자이며 별도의 scheduling authority가 아니다. Cockpit/CLI/Lab/자동화/Gateway는 operation request를 전달하고, Orchestrator는 alias resolve/admission/queue/pin/TTL 및 정책, Resource Manager는 신선한 관측·estimate/reservation accounting·release 증거, Engine Adapter는 typed plan/observe/probe를 제공한다. 관리 모드에서 direct launch/stop, 독립 launcher/autoheal, 독립 llama-swap/Studio runner, proxy의 lifecycle 우회는 허용하지 않는다. 외부 관리자/root 자체의 권한을 기술적으로 제거한다는 뜻은 아니며 외부 변경은 reconcile 및 conflict/UNKNOWN으로 취급한다.

### 대안과 선택 이유
| 대안 | 판정 및 근거 |
|---|---|
| 공통 Runtime 단일 권한, backend별 제한 실행 | 채택. CD01~12의 분리된 lock/job/boot/recovery를 하나의 승인 경계로 수렴 |
| 기존 CLI·UI·installer lock만 보강 | 미채택. 프로세스 사이 경쟁과 관측-실행 시간차, pending/boot 및 복구 불일치 잔존 |
| 외부 orchestrator에 실행 권한 전체 위임 | 미채택. 기존 호환 및 검증되지 않은 제어 경로, G7 권리 조건 |
| 여러 manager의 동시 GPU 제어 | 미채택. ownership·자원·rollback 경합 |

### 실행·상태 불변조건
1. 초기 manual/exclusive 기본, multi-resident 비활성. GPU OCR beside 및 CPU side-service는 별도 자원·소유권·호환성 검증 대상. CPU side-service라도 unified memory/host reserve를 무시하지 않는다.
2. 작업마다 immutable recipe/image/model identity, job ID, service/container 또는 PID/start identity, port, lease generation, actor/reason 및 durable journal evidence를 연결한다. 이름·포트·active flag만으로 소유권을 입증하지 않는다. stale/unknown/external conflict이면 mutation 거부.
3. target preflight/권리/준비 승인 → source drain → stop → stable release 확인 → launch → health와 bounded generation → ready routing 순서. preflight 실패 시 source를 유지한다. desired/installed/boot/serving 상태를 분리한다. 실제 transition과 request/prepare/cleanup lease의 범위·lock 순서·journal 형식은 P3/P8에서 구체화하며 이 ADR은 하나의 전역 무제한 lock을 강제하지 않는다.
4. duplicate request/cancel/retry는 idempotent, bounded deadline 및 coalescing을 적용한다. manager 재시작 시 journal과 실제 backend/자원 관측 reconcile 전 무조건 restart 금지. 복귀는 원래 recipe/ownership/자원이 유효하고 새 readiness 증거가 있어야 성공. 실패 시 failed/blocked, 자동 ready 또는 무한 재시작 금지.
5. request lease는 stream 종료/cancel 및 scoped abort까지 추적한다. busy/pinned 모델을 묵시적으로 evict하지 않으며 TTL은 마지막 요청 완료 기준. 실제 boot·service restart 경로도 승인된 generation의 supervisor 경계에 둔다.

### 영향 및 검증 계획
CD01~12별 목표 권한은 [제어권 지도](../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md)를 따른다. 기존 보호/위험은 유지하고 실제 권한 전환은 P0.6-6 계획 및 P3/P8의 승인된 구현 이후에만 수행한다. R09의 채택/독립 구현 선택은 G7과 G1/G6에 종속된다.
| 책임 | 수용 입력 (NOT_RUN) |
|---|---|
| P2 | stale/unknown observation, external workload, storage/reference 경합, release 안정화 및 OCR/CPU 예외 |
| P3 | 경쟁 start/switch, 동일 target coalescing, 취소/lease expiry, stale generation, journal 중단·재시작, rollback 실패 no-ready |
| P4 | request lease·drain·cancel 및 backend 우회 거부 |
| P6/P7/P8 | Lab/UI/CLI/recovery/install/uninstall의 직접 권한 우회 거부 및 기존 기능 호환, 승인된 복구 |

구현 세부 상태 머신, 실제 권한 차단, 장비 시험은 아직 수행하지 않았다.

## 결정 근거 및 제한
[Lane 실행·자원 지도](../audits/LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md), [호환 Adapter/제어권 지도](../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [SA-11](../audits/source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md), [위험 등록부](../audits/RISK-REGISTER.md). 기존 C/D 비교 원문, P0.5 후보/게이트 및 실패 상태 보존. 실제 코드·fixture·DGX 실행 없음. P0.6-5 설계 산출물 수용, 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## P0.6-6 migration 연결
[Migration/rollback 설계](../plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md): MG00~08 개발·검증 순서, RC00~06 운영 전환 후보 게이트 및 복귀 조건. 이 ADR의 ACCEPTED_DESIGN 및 기존 승인/제약을 변경하지 않는다. 실제 전환 NOT_RUN.

2026-12-20 누적 패치 적용: 단일 authority는 새 독립 executor/daemon을 추가하는 의미가 아니다. 기존 Cockpit Job/lock, systemd unit, launcher, proxy의 권한 경계를 먼저 매핑하고 정확 identity/공통 fence/terminal proof 등 실제 부족한 부분만 보강한다. 기존 직접 CLI는 운영 호환을 보존하고 신규 자동 orchestration 기능은 해당 권한 경계를 검증한 뒤에만 선택적으로 활성화한다. [정합화 근거](../plans/P2-resources/P2.2-memory-policy/CHECK-3-PATCH-CONTRACT-ALIGNMENT.md). 기존 안전 목표·별도 승인 유지.

2026-12-27 순서 보강: [P2.3 원본 소스 수용 처분](../plans/P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md). 소스 증분 수용과 실제 단일 durable 권한을 분리하며 P2.4 이후 P3 실제 caller 기반 권한 검토를 유지. 기존 Runtime 단일 권한, fail-closed, HOLD/권리/승인 불변; 신규 독립 manager/실기/권한 활성화 승인 아님.
