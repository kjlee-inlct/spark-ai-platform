# C-07 - Recipe와 Registry 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P1, P5
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

Alzeo: installer/Lane별 pin, engine image digest와 checkpoint revision, checksum download 및 실행 검증. Spark Studio: Forge HF ID/Arena/Registry, proven/heuristic 구분, snapshot/lint/rollback. Orchestration Stack: SparkRun dry-run import, 두 config update, catchable failure rollback, 자동 restart 없음, 제한된 engine/node 및 위험 옵션 거부.
신규 schema: immutable digest, source URL/revision/license, engine/capability, model/quant/PLE/draft, limits, structured arguments, resource policy, verification receipts. V0 imported, V1 schema, V2 compatible, V3 boot, V4 generation, V5 functional, V6 bench, V7 stability, V8 certified의 단계 제안; 단계별 근거 필요. heuristic은 V0/V1 후보이며 실행 승인 아님. 임의 shell/hooks/mount/local path 및 secret 금지. dry-run -> validation -> staging -> atomic activation -> rollback, crash recovery/부분 실패 부정 시험. 원본 구현과 별도 설계.
[R-01](../repositories/ALZEO-ANALYSIS.md), [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md), [Recipe 계약](../../contracts/RECIPE.md).

## P0.4-8 재점검 E — 최초 비교 기록 보존 (2026-12-12)
출처: 첨부 최초 DGX Spark 비교 분석 export 및 앞선 R/D 복원 기록. HISTORICAL_REVIEW 또는 DESIGN_PROPOSED(제안), 명시된 원본 수치는 UPSTREAM_REPORTED. 신규 상세 분석·시험·채택 결정 없음.

최초 첨부 5.3절의 모델 관리 비교 보존:

| 항목 | Orchestration | Studio | Alzeo |
|---|---|---|---|
| 자동 다운로드 | O | O | O |
| 커스텀 모델 | 유연 | 매우 유연 | Lane 개발 필요 가능 |
| Recipe editor | 설정 파일 | Web UI | 관리 기능 |
| 자동 생성 | 변환 중심 | Forge | 등록 Lane 중심 |
| Snapshot | 일부 | O | 설정 백업 |
| Model revision pin | 일부 | 레시피 의존 | 핵심 원칙 |
| Image digest pin | 일부 | 레시피 의존 | 핵심 원칙 |
| Model SHA256 | 일부 프로파일 | 미확인 | 일부 다운로더 |

최초 제안 6절의 Registry 분류: 공식/커뮤니티/사용자/로컬 모델, Alzeo 검증·SparkRun·커뮤니티·import·사용자 recipe, engine registry. V0~V8 기존 등급 제안은 위 본문 유지. 초기 예시의 context 262144, max_num_seqs 8, MTP4, memory .80, host headroom 12 GiB, idle timeout 1800초는 schema 설명용 예시일 뿐 실행 승인값이 아니다. P1/P5 상세 계약 유지.
