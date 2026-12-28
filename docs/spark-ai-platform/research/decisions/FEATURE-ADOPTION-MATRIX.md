# D-02 - 기능 채택 및 Task 추적표

**최신 실행 해석(GOV-04):** 아래 초기 제안/비교표는 HISTORICAL_REVIEW 또는 목표 설계 이력. [ADR-0001](../../adr/ADR-0001-ALZEO-BASE.md), [원본·참고 재사용](../../workflow/REFERENCE-REUSE-STANDARD.md), [Phase 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md), [G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [P9 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md)이 우선한다. 독립 저장소는 Alzeo 누적 패치 기반이며 greenfield 또는 F04/R09 독립 구현 강제를 뜻하지 않는다. 참조 원문/권리/실제 caller를 우선; R-03 G7 차단 유지. 초기 P8 실기/운영 수용 표현은 P8 준비와 별도 승인 P9 실제 실행으로 구분한다. 원래 F/Task/시험/표는 보존.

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

## P0.7-1 — 구현 Task·계약·수용시험 추적 (2026-12-14)

입력 `fea1f077a4701472bac21cfadce3a691d93a0f46`, PR #7 MERGED, develop platform-ci 49252791010 SUCCESS. 기존 F01~F12와 [P0.6 기술 선정·ADR](../../INTEGRATION-MATRIX.md), [G1~G8 및 후보별 권리 원본](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [예약 child ID](../../workflow/TASK-BRANCH-PR-MAP.md), [로드맵](../../PROJECT-ROADMAP.md) 및 6개 계약 v0를 대조했다. 아래는 기존 범위의 계획상 시험과 책임 연결이며 실제 수용이 아니다. G 열은 P0.5-7 후보 행의 합집합이며 개별 후보의 적용 게이트 및 BLOCKED 우선 규칙이 권위 있다.

| 기능 | 관련 Task | 계약 입력 (v0) | 최소 정상·부정·회귀 수용시험 계획 | 후보·게이트 및 미확인/차단 경계 |
|---|---|---|---|---|
| F01 | P1/P2/P5/P8 | [RECIPE](../../contracts/RECIPE.md) / [ENGINE](../../contracts/ENGINE.md) / [RESOURCE](../../contracts/RESOURCE.md) | 두 엔진 fixture typed plan/capability 차이, 기존 Lane 인자·동작 회귀, 미지원 옵션·누락 image 거부; 저장·import 검증; 설치/복구 dry-run | R01/R03/I01/I02/D02/D05/B01/B03/B08 · G1/G2/G3/G5/G6/G8; B01/B03/B08; image/model/asset pin 및 실제 엔진 미확인 |
| F02 | P2/P3 | [RESOURCE](../../contracts/RESOURCE.md) / [RECIPE](../../contracts/RECIPE.md) / [ENGINE](../../contracts/ENGINE.md) / [ORCHESTRATION](../../contracts/ORCHESTRATION.md) | Fake GB10 stale/unknown·pressure/OOM·PLE/ATS 미지원·disk 부족·release timeout; admission 예약 한계 | R03/R09/I02/D02/B02/B03 · G1/G2/G3/G6/G7/G8; B02/B03; R09 G7, model/PLE 권리 및 실제 GB10 계측 미확인 |
| F03 | P1/P3 | [ENGINE](../../contracts/ENGINE.md) / [RUNTIME](../../contracts/RUNTIME.md) | 기존 Lane 호환; duplicate start/crash/reconcile/unknown ownership 차단; drain/release/rollback 실패 시 ready 금지 | R02/I01/I02 · G1/G6; 실제 서비스 권한/소유권 미인증 |
| F04 | P3 | [ORCHESTRATION](../../contracts/ORCHESTRATION.md) / [RUNTIME](../../contracts/RUNTIME.md) / [RESOURCE](../../contracts/RESOURCE.md) | bounded queue/aging/pin/TTL/lease/cancel, 같은 target coalesce, 외부 작업·busy/pinned eviction 거부 | R09/I01/I02/B02 · G1/G6/G7/G8; B02; R09 G7; multi-resident 비활성 |
| F05 | P4 | [GATEWAY](../../contracts/GATEWAY.md) / [ORCHESTRATION](../../contracts/ORCHESTRATION.md) / [RUNTIME](../../contracts/RUNTIME.md) | auth-before-body, OpenAI/Anthropic/Ollama coverage, SSE/error/cancel/backpressure 및 lease exactly-once; bypass 거부 | R02/I02 · G1/G6; 실제 protocol 전 범위 및 운영 미인증 |
| F06 | P3/P4 | [GATEWAY](../../contracts/GATEWAY.md) / [RUNTIME](../../contracts/RUNTIME.md) / [ORCHESTRATION](../../contracts/ORCHESTRATION.md) | 선택적 outer/adapter에서 제2 lifecycle 권한 및 backend 우회 차단; 미채택 시 근거 기록 | I02/D01/B01/B08 · G1/G2/G6/G8; B01/B08; LiteLLM/llama-swap artifact·전이 의존성 미확인, Enterprise 제외 |
| F07 | P1/P5 | [RECIPE](../../contracts/RECIPE.md) / [ENGINE](../../contracts/ENGINE.md) / [RUNTIME](../../contracts/RUNTIME.md) | canonical digest·schema/trust/argv, unknown field·secret·shell/mount 거부; import dry-run·revision 충돌·atomic activation crash/rollback | R03/R05/R09/I01/I02/D01/D03/B02/B03/B06/B08 · G1/G2/G3/G6/G7/G8; B02/B03/B06/B08; R05/R09·G7 및 artifact/model/remote code 권리 미확인 |
| F08 | P6 | [RECIPE](../../contracts/RECIPE.md) / [ENGINE](../../contracts/ENGINE.md) / [RESOURCE](../../contracts/RESOURCE.md) | pinned workload 동일성, TTFT/TPS/quality/memory 조건, tool/agent fixture 오류·비교 불가·외부 전송 제한 | R04/R06/R07/I02/D03/D04/D05/B04/B06/B07/B08 · G1/G2/G4/G5/G6/G8; B04/B06/B07/B08; dataset/vendor/도구 권리·실측 미확인 |
| F09 | P6 | [RECIPE](../../contracts/RECIPE.md) / [RUNTIME](../../contracts/RUNTIME.md) / [RESOURCE](../../contracts/RESOURCE.md) | proposal-only, 승인 없이 변경 금지, 격리·bounded retries·secret redaction·regression rejection/rollback | R07/I02/D03/B06 · G1/G2/G6/G8; B06; agent dependency 및 실제 성능 개선 미검증 |
| F10 | P7 | [GATEWAY](../../contracts/GATEWAY.md) / [RUNTIME](../../contracts/RUNTIME.md) / [ORCHESTRATION](../../contracts/ORCHESTRATION.md) | role/auth/CSRF/CLI/profile, 상태·로그 일치, 권한 없는 직접 실행·stale 상태 거부 | R04/I02/D03/D05/B05/B06/B08 · G1/G2/G4/G5/G6/G8; B05/B06/B08; UI asset·font·vendor 권리 미확인 |
| F11 | P0.4(감사 완료)/P2/P8 | [RESOURCE](../../contracts/RESOURCE.md) / [RUNTIME](../../contracts/RUNTIME.md) | read-only doctor, unknown/external ownership 보호, prefix/port 단독 판단 거부, 복구 dry-run·실패 복귀 | R04/R08/I02 · G1/G4/G5/G6; R04/R08 및 feat/platform-doctor 조건부; 실제 selftest/삭제 미승인 |
| F12 | P8 | [RECIPE](../../contracts/RECIPE.md) / [ENGINE](../../contracts/ENGINE.md) / [RUNTIME](../../contracts/RUNTIME.md) / [RESOURCE](../../contracts/RESOURCE.md) / [GATEWAY](../../contracts/GATEWAY.md) | 설치·갱신·제거 호환, 소유권 dry-run, backup/restore 장애·rollback, 별도 승인 실기·릴리스 수용 | R01/R04/I02/B08 · G1/G2/G4/G5/G6/G8; B08; 분기 전체 merge 금지, 실제 운영·릴리스 미승인 |

후속 계획 P1~P8에 해당 기능 재검토 시점을 연결해야 단계 1 완료. 각 child 구현 전 비교/ADR 및 실제 source/권리 근거를 대조하고 Phase 수용에서 결과를 기록한다. P0.8에서 전체 child 계획·위험·시험 추적 정합성을 재확인한다. 실제 복사·설치·배포 전 해당 G1~G8 필수, 미등록 및 B 후보 차단 유지. 사용자 보고 MIT 허가 원문/권리자/제3자 범위 미확인 유지. Lab/UI/설치 상세 계약은 해당 Phase 계획에서 정의하며 위 계약은 입력 경계이다. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

### 후속 Phase 재검토 배치 (P0.7-1, 2026-12-15)

기존 예약 child ID 기준. 모든 child 구현 전 해당 기능의 계약·비교·ADR·권리 근거를 최신 SHA에 대조하고 수용 child에서 결과를 기록한다. 실제 채택이나 시험 실행이 아니다. P0.8에서 전체 상세 계획 확정 전 재검토한다.

| Phase 계획 | 기능 | 재검토 시점 |
|---|---|---|
| [P1](../../plans/P1-core/implement_plan.md) | F01/F03/F07 | P1.1 schema·digest(F01/F07), P1.2 두 엔진 Fixture(F01/F03/F07), P1.3 기존 Lane 호환·제어권(F01/F03), P1.4 Core 수용(세 기능 전체) |
| [P2](../../plans/P2-resources/implement_plan.md) | F01/F02/F11 | P2.1 observation(F02/F11), P2.2 memory policy(F01/F02), P2.3 PLE/ATS/storage(F01/F02/F11), P2.4 Fake GB10 수용(세 기능 전체) |
| [P3](../../plans/P3-orchestration/implement_plan.md) | F02/F03/F04/F06 | P3.1 journal/ownership(F03/F04/F06), P3.2 lifecycle(F02/F03/F04/F06), P3.3 admission/queue(F02/F04), P3.4 pin/TTL(F04), P3.5 복구·경합 수용(네 기능 전체) |
| [P4](../../plans/P4-gateway/implement_plan.md) | F05/F06 | P4.1 native gateway(F05/F06), P4.2 OpenAI/Anthropic(F05), P4.3 Ollama(F05), P4.4 선택적 LiteLLM(F05/F06), P4.5 protocol 수용(두 기능 전체) |
| [P5](../../plans/P5-registry/implement_plan.md) | F01/F07 | P5.1 registry(F01/F07), P5.2 SparkRun import(F01/F07), P5.3 Forge/activation(F07), P5.4 registry 수용(두 기능 전체) |
| [P6](../../plans/P6-lab/implement_plan.md) | F08/F09 | P6.1 benchmark(F08), P6.2 tool/agent eval(F08), P6.3 proposal-only Auto-Fix(F09), P6.4 optimizer(F08/F09), P6.5 Lab 수용(두 기능 전체) |
| [P7](../../plans/P7-cockpit/implement_plan.md) | F10 | P7.1 control API, P7.2 cockpit, P7.3 CLI/profile, P7.4 UI 수용(모두 F10) |
| [P8](../../plans/P8-release/implement_plan.md) | F01/F11/F12 | P8.1 installer(F01/F12), P8.2 backup/recovery(F01/F11/F12), P8.3 별도 승인 실기(F01/F11/F12), P8.4 release readiness(세 기능 전체) |

P0.4 감사 책임인 F11 이력 유지. P1~P8의 모든 기존 checklist 및 의존성 유지. G1~G8·B 후보·별도 운영 승인 경계 변경 없음.

## 2026-12-18 실행 적용
F01~F12 기존 역할·근거 보존. 해당 Task에서 Alzeo 충족 범위/참고 추가 차이 및 KEEP/REUSE/REFACTOR/EXTEND/ADAPT/ADOPT/NEW 또는 보류·차단, actual caller·회귀·권리를 [자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)과 연결한다. 후보를 채택/지원 인증으로 승격하지 않는다.
