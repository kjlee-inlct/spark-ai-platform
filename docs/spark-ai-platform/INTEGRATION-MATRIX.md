# Integration matrix — design candidates

**최신 해석:** 아래 초기 설계 표 및 과거 기술 선정은 후보/역사. [참고 코드 규약](workflow/REFERENCE-REUSE-STANDARD.md)과 [융합 수용](workflow/PHASE-FUSION-ACCEPTANCE.md), [G1~G8](audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)이 우선하며 독립 구현은 강제가 아니다. 원래 선정과 권리/시험 조건 보존.

| Feature | Reference | Target approach | Gate |
|---|---|---|---|
| Installer, pinned lanes | Alzeo | compatibility adapter, preserve existing scripts | P0/P1 |
| Lifecycle and cockpit | Alzeo dashboard/lifecycle.py | extract states, single authority | P1/P3 |
| PLE and ATS | Alzeo lanes/flash-ats-check.sh and flash docs | per-engine resource preflight | P2 |
| Download integrity | Alzeo ckpt-fetch.py, gguf-fetch.py | storage manager and immutable receipts | P2/P5 |
| Keepalive, API guards | Alzeo servers/keepalive-proxy.py | native gateway compatibility | P4 |
| Admission, priority, pin, TTL | Orchestration Stack | independent implementation, no source copy pending permission | P3 |
| Adaptive memory | Orchestration Stack design + Alzeo measurements | per-engine fixed/adaptive/profiled policy | P2 |
| LiteLLM / llama-swap | official upstreams | optional gateway/adapter, never second GPU authority | P3/P4 |
| Forge, registry, SparkRun | Spark Studio forge.py, registry.py | audited MIT reuse or adapter | P5 |
| Auto-Fix / Optimize | Spark Studio agents.py, recipe_brain.py | isolated proposal and controlled bench loop | P6 |
| Bench and tool eval | Spark Studio bench.py, benchy.py, tooleval.py; Alzeo bench/ | comparable workload and quality checks | P6 |
| Doctor, recovery | Spark Studio doctor.py, recovery.py; Alzeo existing diagnostic tools | read-only doctor and owned-resource recovery | P0/P2/P8 |
| UI profiles | both MIT projects | Alzeo UI base, beginner/advanced | P7 |

Exact external revision and source-level reuse decisions remain pending. No independent manager may start GPU jobs outside Runtime Manager. Existing upstream paths are reference points, not confirmation that all advertised features pass.

## 상세 비교 근거 및 추적성 (2026-12-12)
[외부 비교 분석](research/README.md), [기능 채택 추적표](research/decisions/FEATURE-ADOPTION-MATRIX.md), [소스 재사용 후보](research/decisions/SOURCE-REUSE-CANDIDATES.md)를 연결한다. 위 초기 통합 계획은 보존한다. 원본별 상세 근거, 수치의 조건, 미채택 이유 및 검증 과제를 별도 문서에서 관리한다. P0.5 exact source/license, P0.6 ADR, P0.7 Task/시험 연결은 아직 미완료.

## P0.4 감사 연계 (2026-12-13)
[위험 등록부](audits/RISK-REGISTER.md)의 88개 위험 및 책임 Task, [재사용·재설계 매트릭스](audits/REUSE-REFACTOR-MATRIX.md)의 조건부 후보를 기존 후속 계획에서 참조한다. 신규 채택 결정, ADR, 시험 또는 구현 완료를 주장하지 않는다.


## 2026-12-13 P0.5 — MIT 개별 허가 확인
사용자는 Orchestration Stack 개발자가 전체 재사용을 MIT 조건으로 허가했다고 명시했다 (USER_REPORTED_AUTHOR_PERMISSION). 공개 저장소의 라이선스 metadata는 null이고 고정 revision eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd의 LICENSE 조회는 404, recursive tree 138항목/truncated=false에서 LICENSE/LICENCE/COPYING/NOTICE/COPYRIGHT 이름은 발견되지 않았다. 공개 라이선스 게시와 개별 허가를 구분한다. 기존 DESIGN_ONLY/SOURCE_COPY_BLOCKED 판정은 이 신규 근거에 따라 권리자가 소유한 코드에 한해 MIT 재사용 후보로 대체한다. 승인 원문 및 권리자 범위는 직접 검증되지 않았으므로 실제 복사·공개 배포 전 보존된 허가 원문, 저작권자와 MIT 고지, 파일별 제3자 권리 및 출처를 확인한다. 독립 구현은 선택지이며 강제하지 않는다. 기술 채택은 P0.6 이후, 제품 변경 없음. 기존 분석 및 판정 이력 보존.

## 2026-12-14 P0.5-7 권리 게이트 연결
[단계 5 후보 분류](audits/EXTERNAL-SOURCE-AUDIT-P0.5-5.md), [단계 7 통합 추적](audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 최신 권리 경계로 적용한다. 초기 표는 역사적 설계 후보로 보존한다. Admission/priority 등의 독립 구현은 선택지이며 Orchestration R09 조건부 재사용도 G7 충족 시 검토 가능하다. 실제 기술 선정은 P0.6, Task/시험 연결은 P0.7. 두 분기 전체 merge 금지 및 단일 Runtime Manager 권한 유지.

## P0.6 — 비교 근거에서 ADR 입력으로 (2026-12-14)

입력 develop `ea0a534ed7cfb1b5827928dd85196ca53e64645f` (PR #6 MERGED, push CI 49203048971 SUCCESS). 기존 C/D 연구 원문 및 6개 계약 초안과 [P0.5-7 권리 추적](audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)을 대조했다. 아래 ADR 번호는 계획상 예정 식별자이며 실제 ADR 파일·Lane 맵은 아직 작성하지 않았다. 기술 방향의 비교 입력으로만 사용한다. 원문 revision은 위 입력 SHA로 고정한다.

| 근거 | 채택/제외 방향 | 기능 ID | 예정 ADR 번호 |
|---|---|---|---|
| [C-01](research/comparisons/ARCHITECTURE-COMPARISON.md) | 기존 Lane 계승 및 단일 제어 계층; 개발 도구 분리 | F01/F03/F04/F12 | 0001/0002 |
| [C-02](research/comparisons/FEATURE-COMPARISON.md) | 기능별 선택적 통합, 전면 합병 제외 | F01~F12 | 0001~0004 |
| [C-03](research/comparisons/ENGINE-COMPARISON.md) | 엔진별 adapter와 명시 capability; Ollama 실지원 미확인, 모델·이미지 pin 별도 | F01/F02 | 0001/0003 |
| [C-04](research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md) | GB10 통합 메모리 fixed/adaptive/profiled, stale·unknown fail-closed; upstream 수치 일반화 금지 | F02/F04 | 0002/0003 |
| [C-05](research/comparisons/ORCHESTRATION-COMPARISON.md) | Runtime 단일 권한, manual/exclusive 기본, lease/queue/TTL; R09 조건부 및 G7 유지 | F03/F04/F06 | 0002 |
| [C-06](research/comparisons/GATEWAY-COMPARISON.md) | native proxy 우선, 프로토콜 분리, auth/cancel/SSE; LiteLLM 선택적, 제2 실행 권한·Enterprise 제외 | F05/F06 | 0002/0004 |
| [C-07](research/comparisons/RECIPE-REGISTRY-COMPARISON.md) | immutable recipe, 구조화 argv, digest·신뢰 검증·원자적 활성화 | F07/F01 | 0003 |
| [C-08](research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md) | Lab 격리·Auto-Fix proposal-only·역할별 UI; 무제한 shell 제외 | F08/F09/F10 | 0002/0003/0004 |
| [C-09](research/comparisons/BENCHMARK-COMPARISON.md) | 동일 workload·품질·조건 및 증거 기록; 단일 TPS 인증 제외 | F08 | 0003 |
| [C-10](research/comparisons/SECURITY-COMPARISON.md) | 소유권 검증·auth/role/CSRF·복구·별도 운영 승인; 이름/포트만으로 소유권 추정 금지 | F05/F10/F11/F12 | 0001/0002/0004 |
| [D-01](research/decisions/BASE-PROJECT-SELECTION.md) | Alzeo 기준선·이력 보존, 선택적 호환 계승 | F01/F12 | 0001 |
| [D-02](research/decisions/FEATURE-ADOPTION-MATRIX.md) | 기존 F01~F12 보존, 후속 Task/시험 매핑 P0.7 | F01~F12 | 0001~0004 |
| [D-03](research/decisions/SOURCE-REUSE-CANDIDATES.md) | R/I/D/B 24개 최신 분류 및 G1~G8 우선; 실제 채택 미승인 | F01~F12 | 0001~0004 |
| [D-04](research/decisions/INTEGRATION-STRATEGY.md) | 기존 동작 보존형 단계 이전, 전환·rollback 설계는 후속 단계 | F01~F12 | 0001~0004 |

ADR-0001 Alzeo 기반, ADR-0002 단일 실행 권한, ADR-0003 범용 Recipe, ADR-0004 Gateway. Migration은 네 ADR의 교차 경계로 다루며 단계별 이전·rollback은 계획의 기존 6번째 체크리스트에서 확정한다. C/D 14개 입력은 연결했으나 F별 상세 채택 결정 및 실제 ADR 참조는 미완료이므로 첫 체크리스트 OPEN 유지. R/I/D/B 개별 게이트와 BLOCKED 우선 규칙은 P0.5-7의 기존 등록부가 권위 있다. 실제 채택·권리·기능 수용 PASS 없음. 역사적 분기 전체 merge 금지.


## P0.6-1 — 기능별 기술 선정 및 권리 경계 (2026-12-14)

입력 `cf8ab420f515d6fdd97f05a75ffa29dffa1731f5`, platform-ci 49204272578 SUCCESS. P0.5-5 후보 24개 및 P0.5-7 게이트 표를 기능별 역매핑하여 기존 D-02 F01~F12 기술 방향을 구체화했다. 위 C/D 14개와 아래 기능별 연결을 실제 ADR 입력 초안에 연결한다. 여기서 채택은 **목표 설계 방향**이며 소스 복사·실제 dependency/model 설치·운영 실행의 승인 또는 시험 PASS가 아니다. I02는 해당 기능의 대체 구현 경로이며 전 기능에 강제하지 않는다. G열은 해당 기능의 관련 후보 게이트 합집합으로 개별 적용은 P0.5-7 행을 따른다. B 및 미등록 후보가 우선 차단된다.

| 기능 | 기술 선정 방향 | 제외/유보 | R/I/D 후보 | B 차단 | 관련 G | ADR 입력 | 관련 Phase |
|---|---|---|---|---|---|---|---|
| F01 (C-01/C-03/C-10) | 계승 Lane/installer/systemd 유지, 호환 Adapter와 명시 capability를 공통 계약으로 분리 | 전체 교체·미검증 엔진/모델 및 image 자동 채택 제외 | R01/R03/I01/I02/D02/D05 | B01/B03/B08 | G1/G2/G3/G5/G6/G8 | [ADR-0001](adr/ADR-0001-ALZEO-BASE.md) / [ADR-0003](adr/ADR-0003-UNIVERSAL-RECIPE.md) | P1/P2/P5/P8 |
| F02 (C-04/C-05) | GB10 unified memory 기반 fixed/adaptive/profiled, PLE/ATS·저장소 및 release 관측 | 일률적 GPU 메모리 공식·stale 관측·자동 삭제 제외; R09는 조건부 | R03/R09/I02/D02 | B02/B03 | G1/G2/G3/G6/G7/G8 | [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) / [ADR-0003](adr/ADR-0003-UNIVERSAL-RECIPE.md) | P2/P3 |
| F03 (C-01/C-05) | Alzeo lifecycle 호환 상태를 단일 Runtime/journal/ownership으로 수렴 | 동시 관리자·PID/이름만으로 소유권 추정 제외 | R02/I01/I02 | — | G1/G6 | [ADR-0001](adr/ADR-0001-ALZEO-BASE.md) / [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) | P1/P3 |
| F04 (C-04/C-05) | manual/exclusive 기본, admission/lease/queue/priority/pin/TTL은 공통 계약에 도입 | R09 실제 복사는 G7 충족 전 금지; 독립 구현 I01/I02 가능; 동시 적재 기본 비활성 | R09/I01/I02 | B02 | G1/G6/G7/G8 | [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) | P3 |
| F05 (C-06/C-10) | Alzeo native proxy 호환 유지, protocol별 auth/SSE/cancel/guard와 lease 경계 | backend 직접 우회·미지원 필드 묵시 변경 제외 | R02/I02 | — | G1/G6 | [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) / [ADR-0004](adr/ADR-0004-NATIVE-GATEWAY.md) | P4 |
| F06 (C-05/C-06) | LiteLLM 허용 공개 부분은 선택적 outer gateway; llama-swap은 통제된 adapter 후보 | Enterprise 및 독립 GPU 제어권 제외; 실제 artifact/권리 확인 전 설치 금지 | I02/D01 | B01/B08 | G1/G2/G6/G8 | [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) / [ADR-0004](adr/ADR-0004-NATIVE-GATEWAY.md) | P3/P4 |
| F07 (C-07) | 공통 immutable Recipe/Registry, Studio Forge 조건부 재사용, SparkRun dry-run/validation/atomic activation | 임의 shell/mount/remote code·자동 실행 및 불명확 model/recipe 복사 제외 | R03/R05/R09/I01/I02/D01/D03 | B02/B03/B06/B08 | G1/G2/G3/G6/G7/G8 | [ADR-0003](adr/ADR-0003-UNIVERSAL-RECIPE.md) | P1/P5 |
| F08 (C-08/C-09) | Alzeo bench 호환과 Studio 선별 평가, workload·품질·환경 증거 동일 기준 | 미확인 dataset/vendor/GPL 도구 및 무단 업로드 제외; upstream 수치 PASS 아님 | R04/R06/R07/I02/D03/D04/D05 | B04/B06/B07/B08 | G1/G2/G4/G5/G6/G8 | [ADR-0001](adr/ADR-0001-ALZEO-BASE.md) / [ADR-0003](adr/ADR-0003-UNIVERSAL-RECIPE.md) | P6 |
| F09 (C-08) | Auto-Fix는 제안 전용, Optimizer는 승인·동일 조건 비교·rollback | Agent 직접 host/GPU 제어 및 자동 운영 변경 제외 | R07/I02/D03 | B06 | G1/G2/G6/G8 | [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) / [ADR-0003](adr/ADR-0003-UNIVERSAL-RECIPE.md) | P6 |
| F10 (C-08/C-10) | Alzeo Cockpit/CLI 계승, 관리 API 역할별 profile·auth/CSRF | UI 직접 실행 우회·미확인 vendor/폰트/이미지 제외 | R04/I02/D03/D05 | B05/B06/B08 | G1/G2/G4/G5/G6/G8 | [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) / [ADR-0004](adr/ADR-0004-NATIVE-GATEWAY.md) | P7 |
| F11 (C-10) | 읽기 전용 Doctor 및 소유권 입증된 복구; 기존 진단 경로 유지 | prefix/포트 기반 정리 및 실제 selftest/삭제 자동 실행 제외 | R04/R08/I02 | — | G1/G4/G5/G6 | [ADR-0001](adr/ADR-0001-ALZEO-BASE.md) / [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) | P2/P8 |
| F12 (C-01/C-10) | Alzeo 이력·설치/갱신/제거 호환 유지, 단계별 migration 및 검증 | 전체 분기 merge·무조건 upstream 적용·실기/릴리스 자동 승인 제외 | R01/R04/I02 | B08 | G1/G2/G4/G5/G6/G8 | [ADR-0001](adr/ADR-0001-ALZEO-BASE.md) / [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) | P8 |

역사적 분기: [P0.5-6](audits/EXTERNAL-SOURCE-AUDIT-P0.5-6.md) 판정 보존. claude/epic-mccarthy-evpuhg는 REVIEW_ONLY (I01/I02, F12, G1/G6); feat/platform-doctor는 CONDITIONAL_REUSE (R04/R01/R02, F11/F12, G1/G6 및 해당 G2). 전체 merge/cherry-pick 또는 자동 hook/patch/selftest 적용은 하지 않는다. 기존 SA-01/02/04/05/06/08/09 및 위험 등록부 판정을 변경하지 않는다.

Migration 공통 입력: 기존 기능의 동작·고지 보존, compatibility adapter 우선, 신규 Runtime 활성화 전에 중복 제어 경로 차단, 안정적인 client endpoint 유지, rollback은 기존 소유권·recipe·readiness 재검증을 조건으로 한다. 정확한 단계 및 중단/복귀 조건은 P0.6-6에서 확정한다. F별 Task 및 시험 상세 추적은 P0.7, 전 Phase 구체화는 P0.8 책임이다.

검증: 기존 C/D 14개 입력, D-02 F 12개, 후보 24개 및 G1~G8을 조회·정적 역매핑했다. 중복/누락 후보 0, 모든 F 연결. ADR 4개는 실제 경로에 입력 초안으로 생성했으며 P0.6-5에서 SA/Lane 근거를 바탕으로 결정 본문/대안/결과/검증을 작성하고 수용한다. P0.6-1 비교·기술 방향 및 ADR 입력 연결 범위 DONE; 실제 기술 구현·권리 게이트 NOT_RUN/BLOCKED. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## P0.6-5 — 설계 결정 수용 (2026-12-14)
P0.6-5 DONE (ADR 설계 결정 범위): 입력 79dc365b641989690529f921fbfa1d48bf37af33, platform-ci 49235531259 SUCCESS. ADR-0001~0004를 PROPOSED 입력 초안에서 ACCEPTED_DESIGN으로 구체화. 각 결정의 대안·이유·영향·불변조건·후속 검증과 CA01~08/CD01~12, F01~F12, G1~G8 연결을 기록. 실제 구현/권리/운영 승인 아님. P0.6 5/7, 다음 P0.6-6 migration 및 rollback 설계. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| ADR | 결정 | 기존 기능 및 설계 입력 |
|---|---|---|
| [ADR-0001](adr/ADR-0001-ALZEO-BASE.md) | Alzeo 기준선과 호환 계승, 전체 병합 제외 | F01/F03/F08/F11/F12, CA01~08, CD01~06 |
| [ADR-0002](adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) | Runtime Manager 단일 권한, manual/exclusive 기본 | F02/F03/F04/F05/F06/F09/F10/F11/F12, CD01~12 |
| [ADR-0003](adr/ADR-0003-UNIVERSAL-RECIPE.md) | immutable Recipe 및 typed Adapter, 증거/activation 분리 | F01/F02/F07/F08/F09, CA01~08, CD02/03/10/11 |
| [ADR-0004](adr/ADR-0004-NATIVE-GATEWAY.md) | Native Gateway 기본, protocol 분리, LiteLLM 선택적 outer | F05/F06/F10, CD07/09/12 |

위 표는 기존 F/CA/CD의 설계 연결이며 실제 채택 허가가 아니다. [후보별 G1~G8](audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [Lane 지도](audits/LANE-CONTRACT-MAP.md), [제어권 지도](audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md)를 기준으로 실제 구현 전 검증한다. 상세 계약 v0는 기존 상태 유지. 단계 6 migration/rollback, P0.7 수용 시험 연결, P0.8 전체 실행 계획 구체화가 남아 있다.

## 2026-12-18 구현 판단 연계
기존 매트릭스는 계승/선별 후보의 기준이며 실제 구현은 [자율 개발 3절](workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)에서 원본 연결·신규 필요성·회귀를 판단한다. F/SA/R/C/D·권리/차단 보존.

## 세 프로젝트 융합 수용 (2026-12-28, GOV-03)
[필수 Phase 종료 융합 수용 기준](workflow/PHASE-FUSION-ACCEPTANCE.md) 적용. 최초 비교 9축의 강점 외곽선 확장을 목표로 당초 Phase 요구 대비 실제 원본/참조 코드 활용·제품 연결·보존/증분·검증 및 미달을 별도 판정한다. 정성 비교 점수·계획·기존 소스 수용을 실제 융합 PASS로 간주하지 않는다. P1/P2 기존 종료·시험 이력 유지.
