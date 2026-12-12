# C-05 - 모델 전환 및 오케스트레이션 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P3
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

Alzeo는 단일 text Lane 중심의 설치/전환·lifecycle·boot marker/canary, Spark Studio는 runner/watchdog/메모리 guard 및 실험용 stop/restore, Orchestration Stack은 S/M/L tier, L exclusive, GPUAdmission/GPULease, priority, pin/headroom, request-driven swap 관측.
신규 Runtime Manager만 start/stop/switch/recover 승인 권한을 가진다. mode: manual(exclusive 기본), auto, pinned, priority, scheduled, multi-resident(별도 검증), exclusive, development, maintenance. 상태: idle/preflight/draining/stopping/waiting-release/starting/loading/warming/verifying/ready/degraded/wedged/failed/recovering/blocked. 전환 순서 preflight -> drain -> stop -> release 확인 -> start -> health/generation -> ready. 실패 시 durable journal/owner 검증 후 rollback 또는 BLOCKED. 
Queue fairness, coalesce 동일 모델 요청, pin TTL, cancellation, lease exactly-once, crash reconciliation; 알 수 없는 외부 프로세스 제거 금지. Gateway/CLI/Cockpit가 직접 실행하지 않는다. 원본 구현 복사 없이 계약 기반 독립 작성.
[R-01](../repositories/ALZEO-ANALYSIS.md), [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md), [실행 계약](../../contracts/RUNTIME.md), [오케스트레이션 계약](../../contracts/ORCHESTRATION.md).
