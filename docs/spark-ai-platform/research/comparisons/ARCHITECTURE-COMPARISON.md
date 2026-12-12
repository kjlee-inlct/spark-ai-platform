# C-01 - 아키텍처 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.6, P1, P3
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| 항목 | Alzeo | Spark Studio | Orchestration Stack |
|---|---|---|---|
| 중심 제어 | systemd/Lane/Cockpit | Python backend/SQLite/runner | LiteLLM + llama-swap + Compose |
| 기본 목표 | GB10 운영 안정성 | 모델 발견/실험/평가 | 요청 기반 모델 전환 |
| 실행 경계 | 고정 Lane/서비스 | 엔진 직접 실행·감시 | on-demand Docker 및 persistent engine |
| 영속 상태 | 설정/서비스/라이프사이클 | SQLite/recipe snapshot | config/Redis/Postgres 등 |
| 확장 방법 | Lane 추가 | engine runner/Forge | route/profile/adapter |
| 핵심 한계 | Lane 결합/단일 주 모델 | 운영 인증 및 권한 | 중복 lifecycle/공유 GPU |

## 신규 구조 (DESIGN_PROPOSED)
Client -> Gateway -> Admission/Scheduler -> Runtime Manager -> Engine Adapter -> systemd/Docker/process. Resource Manager는 관측과 계획, Registry는 immutable recipe, Evidence/Journal은 상태 및 검증 근거, Cockpit/CLI는 제어 요청만 전달한다. Spark Studio 기능은 개발 모듈로 분리한다. llama-swap은 필요 시 Runtime Manager 아래 adapter이며 별도 lifecycle authority 금지. Native gateway 기본, LiteLLM 선택적.
기존 Alzeo 경로는 점진 migration 대상이며 신규 관리자와 legacy launcher가 동시에 제어하지 않도록 ownership/lease contract 필요. 초기 단일 GB10, 이후 멀티노드 별도 확장.
[원본 R-01](../repositories/ALZEO-ANALYSIS.md), [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md), [통합 결정](../decisions/INTEGRATION-STRATEGY.md).

## P0.4-8 재점검 E — 최초 비교 기록 보존 (2026-12-12)
출처: 첨부 최초 DGX Spark 비교 분석 export 및 앞선 R/D 복원 기록. HISTORICAL_REVIEW 또는 DESIGN_PROPOSED(제안), 명시된 원본 수치는 UPSTREAM_REPORTED. 신규 상세 분석·시험·채택 결정 없음.

최초 비교의 설계 철학: Orchestration은 요청 및 라우팅 중심, Studio는 개발·실험 중심, Alzeo는 모델별 검증된 운영 중심이다. Lane의 기존 구성 요소는 checkpoint/revision, engine, image digest, draft, launch parameters, memory policy, chat template, systemd service, generation verification, benchmark의 10개 영역으로 정리되었다. 이를 공통 Registry와 단일 Runtime Manager로 분리하자는 당시 제안을 [D-04](../decisions/INTEGRATION-STRATEGY.md)에 복원했다. 신규 구조 확정은 기존 P0.6/P1/P3 범위에 남긴다.
