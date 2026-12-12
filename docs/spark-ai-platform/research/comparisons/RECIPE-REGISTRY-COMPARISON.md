# C-07 - Recipe와 Registry 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P1, P5
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

Alzeo: installer/Lane별 pin, engine image digest와 checkpoint revision, checksum download 및 실행 검증. Spark Studio: Forge HF ID/Arena/Registry, proven/heuristic 구분, snapshot/lint/rollback. Orchestration Stack: SparkRun dry-run import, 두 config update, catchable failure rollback, 자동 restart 없음, 제한된 engine/node 및 위험 옵션 거부.
신규 schema: immutable digest, source URL/revision/license, engine/capability, model/quant/PLE/draft, limits, structured arguments, resource policy, verification receipts. V0 imported, V1 schema, V2 compatible, V3 boot, V4 generation, V5 functional, V6 bench, V7 stability, V8 certified의 단계 제안; 단계별 근거 필요. heuristic은 V0/V1 후보이며 실행 승인 아님. 임의 shell/hooks/mount/local path 및 secret 금지. dry-run -> validation -> staging -> atomic activation -> rollback, crash recovery/부분 실패 부정 시험. 원본 구현과 별도 설계.
[R-01](../repositories/ALZEO-ANALYSIS.md), [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md), [Recipe 계약](../../contracts/RECIPE.md).
