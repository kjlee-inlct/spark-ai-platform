# D-02 - 기능 채택 및 Task 추적표

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.6, P0.7, P1~P8
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| ID | 기능 | 원본/비교 | 채택 방향 | Task 및 검증 |
|---|---|---|---|---|
| F01 | Lane/Installer/Engine | Alzeo, [C-03](../comparisons/ENGINE-COMPARISON.md) | 호환 adapter | P1/P8: fixture/설치·복구 |
| F02 | resource/PLE/ATS | Alzeo + 독립 adaptive, [C-04](../comparisons/RESOURCE-MANAGEMENT-COMPARISON.md) | fixed/adaptive/profiled | P2: stale/pressure/ATS/storage |
| F03 | lifecycle/journal/ownership | Alzeo, [C-05](../comparisons/ORCHESTRATION-COMPARISON.md) | 단일 관리자 | P3: crash/race/release |
| F04 | admission/priority/pin/TTL | Orchestration 설계 참조, C-05 | 독립 구현 | P3: fairness/cancel/lease |
| F05 | native gateway | Alzeo, [C-06](../comparisons/GATEWAY-COMPARISON.md) | OpenAI/Anthropic/Ollama adapter | P4: auth/SSE/guard |
| F06 | LiteLLM/llama-swap | 공식 upstream, C-06/C-05 | 선택적; 제2 권한 금지 | P3/P4: adapter/ownership |
| F07 | Forge/Registry/Recipe/import | Spark Studio + 설계 참조, [C-07](../comparisons/RECIPE-REGISTRY-COMPARISON.md) | 안전 schema/activation | P1/P5: digest/negative/crash |
| F08 | Bench/Tool Eval/Agent Lab | Alzeo+Studio, [C-08](../comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C-09](../comparisons/BENCHMARK-COMPARISON.md) | 격리된 개발 도구 | P6: workload/quality |
| F09 | Auto-Fix/Optimizer | Studio, C-08 | proposal-only/rollback | P6: isolation/regression |
| F10 | Cockpit/CLI/Profile | Alzeo+Studio, C-08 | 역할별 UI | P7: auth/role/CSRF |
| F11 | Doctor/recovery/cleanup | Alzeo+Studio, [C-10](../comparisons/SECURITY-COMPARISON.md) | 읽기 전용 진단 및 소유권 복구 | P0.4/P2/P8: ownership/rollback |
| F12 | 원본 설치/안전·release | Alzeo, C-10 | 운영 검증 별도 | P8: 승인/복구/실기 |

미채택: 세 실행 관리자 동시 제어, unlicensed source 복사, 무조건적 upstream merge, 무제한 shell/host 권한, 모델 동시 실행 보장, 전체 weight 다운로드, 성능 단일 수치로 품질 인증. 단계·시험은 계획이며 실제 완료가 아님. [기존 통합 매트릭스](../../INTEGRATION-MATRIX.md)와 P0.6/P0.7에서 정합화.

## P0.4-8 재점검 D — 최초 기능별 채택 판단의 세분화 복원 (2026-12-12)
출처: 첨부 DGX Spark 비교 분석 export, 최초 응답 8절 및 2026-12-11 13:49 응답 2/10/16절. 아래는 당시 제안 23개 항목을 기존 F01~F12에 대응한 역사적 기록이다. 새 F ID, Task, 우선순위, 계약 또는 재사용 승인 추가 없음. 최초 제안의 통합 표현은 현재의 안전·라이선스 경계를 대체하지 않는다.

| 최초 기능 영역 | 참고 원본 | 당시 제안 | 기존 추적 ID |
|---|---|---|---|
| 설치 시스템 | Alzeo | 유지·범용화 | F01/F12 |
| 시스템 상태 관리 | Alzeo | 유지 | F03/F11 |
| Lifecycle State Machine | Alzeo | 확장 | F03 |
| 메모리 보호 | Alzeo + Orchestration | 공통 정책 개발 | F02 |
| 모델 다운로드 | Alzeo | 범용 모델 지원 | F01/F07 |
| PLE 관리 | Alzeo | 엔진별 모듈화 | F02 |
| Cockpit UI | Alzeo | 유지·확장 | F10 |
| API Gateway | Alzeo + Orchestration | 다중 프로토콜 | F05/F06 |
| 모델 자동 전환 | Orchestration | 신규 통합 | F03/F04 |
| GPU Admission | Orchestration | 신규 통합 | F04 |
| 모델 우선순위 | Orchestration | 신규 통합 | F04 |
| Model Pinning | Orchestration | 신규 통합 | F04 |
| Adaptive Launcher | Orchestration | 모델별 profile로 확장 | F02 |
| Recipe Forge | Spark Studio | 통합 | F07 |
| Recipe Registry | Spark Studio | 통합 | F07 |
| SparkRun 연동 | Spark Studio | 통합 | F07 |
| Benchmark | Studio + Alzeo | 통합 | F08 |
| Tool Calling 평가 | Spark Studio | 통합 | F08 |
| AI Auto-Fix | Spark Studio | 통합 | F09 |
| AI Optimize Speed | Spark Studio | 통합 | F09 |
| Agent Lab | Spark Studio | 통합 | F08 |
| 인증/보안 및 CI/회귀 | Alzeo(인증), Alzeo + Studio(CI) | 강화 및 통합 | F05/F10/F12, 관련 Task 시험 |

원래 제안의 마지막 두 항목(인증·보안, CI·회귀)은 표에서 한 행으로 묶었으므로 원래 기능 영역은 23개, 대응 행은 22개다. 실제 구현에서는 Orchestration 원본 코드를 복사하지 않고 독립 구현, Studio는 라이선스 검증 후 선별, Alzeo 기존 기능은 호환·회귀를 보존한다. LiteLLM은 사용자별 API Key/라우팅/사용량 관리에 유리하지만 의존성 및 GB10 보호 계층이 추가되어 기본 native gateway를 대체하지 않는 선택적 확장이다. llama-swap도 독립 실행 제어권을 갖는 형태는 미채택한다. 상세 결정 및 검증은 기존 연계 Task에서 수행한다.


## 2026-12-13 P0.5 — MIT 개별 허가 확인
사용자는 Orchestration Stack 개발자가 전체 재사용을 MIT 조건으로 허가했다고 명시했다 (USER_REPORTED_AUTHOR_PERMISSION). 공개 저장소의 라이선스 metadata는 null이고 고정 revision eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd의 LICENSE 조회는 404, recursive tree 138항목/truncated=false에서 LICENSE/LICENCE/COPYING/NOTICE/COPYRIGHT 이름은 발견되지 않았다. 공개 라이선스 게시와 개별 허가를 구분한다. 기존 DESIGN_ONLY/SOURCE_COPY_BLOCKED 판정은 이 신규 근거에 따라 권리자가 소유한 코드에 한해 MIT 재사용 후보로 대체한다. 승인 원문 및 권리자 범위는 직접 검증되지 않았으므로 실제 복사·공개 배포 전 보존된 허가 원문, 저작권자와 MIT 고지, 파일별 제3자 권리 및 출처를 확인한다. 독립 구현은 선택지이며 강제하지 않는다. 기술 채택은 P0.6 이후, 제품 변경 없음. 기존 분석 및 판정 이력 보존.

## P0.5-7 권리 추적 연결
[F01~F12와 단계 5 후보 ID/관련 Task/게이트 연결](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md). 기존 기능 ID 및 안전 조건 유지. P0.6 기술 선정과 P0.7 시험 추적에서 사용하며 실제 채택 승인 아님.

## P0.6-1 기술 선정 입력 (2026-12-14)
[기능별 선정 및 제외, R/I/D/B·G1~G8 및 ADR 입력 연결](../../INTEGRATION-MATRIX.md). F01~F12의 기존 ID·기능·후속 Task를 유지한다. 기존 독립 구현 방향은 선택지이며 R09의 조건부 재사용은 G7을 포함한 개별 권리 충족 전에는 실행하지 않는다. P0.7은 상세 Task/시험 연결, P0.8은 전체 Phase 실행 계획의 종합 수용 책임을 가진다. 구현 및 권리 수용은 아직 아님.
