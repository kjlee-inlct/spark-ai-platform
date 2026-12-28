# P0.8 — Phase 0 종합 점검 및 P1~P9 실행 계획 구체화

**GOV-04 원격 관측 기준:** PR #9 MERGED (16/16 계획 범위). [CURRENT](../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

Status: DONE (16/16; 계획 산출물 수용·제한 명시, 실제 PR 통합 대기). Dependencies: P0.7 (P0.1~P0.7 및 GOV-01/GOV-02의 수용·통합 근거 확인). Scope: SOURCE_ONLY / 계획·정합성 점검.
등록일: 2026-12-14. 등록 기준 head: 83ddc9725adcbd8dcf7f44d1da62836cd972bcc7, PR #7 Draft, platform-ci 49203475104 SUCCESS.
생성 완료 브랜치: `docs/p0.8-phase-closure`; PR 제목: [P0.8] docs: Phase 0 종합 점검 및 후속 구현 계획; base: develop. P0.7 통합 및 검증 후 기준 SHA에서 브랜치 생성 완료. 실제 P0.8 PR은 원격 확인한다.

## 목적 및 비목표

P0.1~P0.7에서 확보한 Git 기준선, 소스/CI/안전/출처 감사, Lane 매핑·ADR 및 P1 최소 구현 범위를 종합하여 누락·충돌·선후관계를 점검한다. 그 결과를 토대로 P1~P8의 구현 계획 및 P9 집중 검증 계획을 실행 가능한 단위로 구체화하고 Phase 0을 종료한다. P0.7에서 정의한 P1 최소 기술 설계·fixture 수용 명세·호환 조건을 입력으로 재사용하고 전체 P0 게이트 및 Phase 간 실행 계획을 최종 확정한다. P0.7의 필수 수용 조건은 유지하며 동일 설계를 재작성하지 않는다. P0.8은 기존 감사 전수 반복, 새로운 제품 구현, 새로운 전체 시험·실기 실행 또는 실제 운영 인증을 요구하는 단계가 아니다. 기존 근거를 재사용하고 변경 또는 실제 누락 범위만 추가 확인한다.

## 입력 문서 및 점검 기준

[task.md](../../../../task.md), [Phase 로드맵](../../PROJECT-ROADMAP.md), [계획 인덱스](../README.md), [구현 상태](../../IMPLEMENTATION-STATUS.md), [세션 로그](../../workflow/SESSION-LOG.md), [SA 인덱스](../../audits/source-analysis/README.md), [위험 등록부](../../audits/RISK-REGISTER.md), [통합 매트릭스](../../INTEGRATION-MATRIX.md), [비교 연구](../../research/README.md), [기능 추적표](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [외부 감사](../../audits/EXTERNAL-SOURCE-AUDIT.md), [G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), P0.6 Lane 맵/ADR, [P0.7 계획 및 단계별 근거](../P0.7-p1-scope/implement_plan.md), [P1 설계 결정 및 이관](../P0.7-p1-scope/P1-DESIGN-HANDOFF.md), [P0.7 최종 수용 보고서](../../audits/P0.7-CLOSURE.md) 및 [P1 계획](../P1-core/implement_plan.md), [검증 게이트](../../workflow/VERIFICATION-GATES.md), [Task 경로](../../workflow/TASK-BRANCH-PR-MAP.md), [문서 규약](../../workflow/DOCUMENTATION-STANDARD.md).

## 구현 우선 시험 정책 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용. 기존 P1~P8 원 시험 ID/합격 조건 보존, 소스 수용 및 최소 필수 검증과 P9 집중 시험 분리. -5.9 신규, 총 16개 checkpoint/41 child/50 계획. -5.1 명세 수용 유지, 작성된 기존 계획의 실행 시점 정합화 완료(CI 49676591697 SUCCESS), P2/P3/P4 계획 수용, -5.4/-5.5/-5.6/-5.7 DONE(계획), -5.8 DONE(계획), 다음 -5.9.

## Implementation checklist

- [x] P0.8-1 — 입력 기준선 및 선행 수용: P0.1~P0.7/GOV의 계획 체크리스트·종료 문서·PR/merge SHA·CI를 대조한다. 완료/제한 수용/미실행/실패/차단을 구분하고 현재 입력 SHA 및 근거 인덱스를 기록한다.
- [x] P0.8-2 — 종합 정합성 점검: SA-01~11, 위험 등록부, Lane 맵, 계약·ADR, F01~F12 및 재사용 후보/권리 게이트, 기존 기능 호환 및 보안 경계 간 누락·충돌을 식별한다. 기존 분석은 유지하고 변경된 범위만 조사한다. 실제 차이는 기존 ID에 연결하거나 안정적인 새 ID를 부여한다.
- [x] P0.8-3 — 미완료 및 차단 처리: 각 발견사항의 영향, 근거, 책임 Task, 선행조건, 해소 기준, 검증 방법을 기록한다. Phase 0 종료 자체를 막는 결함은 해결 또는 추적된 정정 PR로 처리하고 P1 착수를 보류한다. 후속 구현에서 해소할 항목은 책임과 실행 전 게이트를 명시한다. 기존 DONE/FAIL/NOT_RUN을 임의 재분류하지 않는다.
- [x] P0.8-4 — 공통 구현 경계 및 Phase 간 선후관계 정합화: P0.7 기술 설계 결과와 기존 ADR/계약/migration을 재사용하여 공통 목표·비목표, 채택/미채택, 모듈 간 입력/출력·데이터/실행/소유권 흐름, 호환 및 rollback 경계를 확정 또는 명시적 보류한다. 각 Phase별 상세 설계·실행 계획은 P0.8-5.1~5.9에서 담당하며 이 단계에서 다시 작성하지 않는다.
- [x] P0.8-5.1 — P1 상세 실행 계획 (P1.1~P1.4): [P1 상위 계획](../P1-core/implement_plan.md), P0.7 기술 수용 보고서 및 P1 기술 계획을 입력으로 Recipe schema/digest/trust, 두 distinct engine fixture, Adapter 계약, 22 Lane/29 target 호환 및 invalid input 회귀 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-4.
- [x] P0.8-5.2 — P2 상세 실행 계획 (P2.1~P2.4): [P2 상위 계획](../P2-resources/implement_plan.md), P1 계획 및 Resource 계약을 입력으로 GB10 관측/예약, fixed/adaptive/profiled, PLE/ATS·저장소·외부 소유권, Fake GB10 경합·OOM·release 실패 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.1.
- [x] P0.8-5.3 — P3 상세 실행 계획 (P3.1~P3.5): [P3 상위 계획](../P3-orchestration/implement_plan.md), P2 계획 및 Runtime/Orchestration 계약을 입력으로 단일 authority, journal/lease, drain/release, 전환·취소·경합·재시작·rollback 실패 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.2.
- [x] P0.8-5.4 — P4 상세 실행 계획 (P4.1~P4.5): [P4 상위 계획](../P4-gateway/implement_plan.md), P3 계획 및 Gateway 계약을 입력으로 Native Gateway, OpenAI/Anthropic/Ollama, auth/SSE/NDJSON·취소·우회 차단, 선택적 LiteLLM 및 권리 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.3.
- [x] P0.8-5.5 — P5 상세 실행 계획 (P5.1~P5.4): [P5 상위 계획](../P5-registry/implement_plan.md), P1~P4 계획 및 Recipe 계약을 입력으로 불변 Registry/revision/digest, SparkRun import, Forge, provenance/dry-run/atomic activation/rollback 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.4.
- [x] P0.8-5.6 — P6 상세 실행 계획 (P6.1~P6.5): [P6 상위 계획](../P6-lab/implement_plan.md), P1~P5 계획 및 검증 게이트를 입력으로 고정 workload/benchmark, Tool·Agent Eval, proposal-only Auto-Fix/Optimizer, 격리 및 실패 rollback 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.5.
- [x] P0.8-5.7 — P7 상세 실행 계획 (P7.1~P7.4): [P7 상위 계획](../P7-cockpit/implement_plan.md), P1~P6 계획 및 관리·인증 경계를 입력으로 Control API, 역할/CSRF, Cockpit/CLI/Profile, 상태·로그 일치 및 기존 운영 UX 회귀 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.6.
- [x] P0.8-5.8 — P8 상세 실행 계획 (P8.1~P8.4): [P8 상위 계획](../P8-release/implement_plan.md), P1~P7 계획 및 migration/rollback 설계를 입력으로 설치/갱신/Migration, 백업·복구·삭제 보호, 실기 및 릴리스 준비·P9 이관 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.7.
- [x] P0.8-5.9 — P9 집중 검증 상세 계획(P9.1~9.6): [P9 상위](../P9-validation/implement_plan.md), P1~P8 원 시험 이관 register, 전체 unit/contract/CPU/Fake GB10/실기/성능/설치·복구/릴리스 검증과 별도 승인·재검증·수용. 선행: P0.8-5.8.
- [x] P0.8-6 — 전체 검증·추적 매트릭스 정합성: P0.7-1 및 P0.8-5.1~5.9의 Phase별 기능/위험/출처/시험 추적을 재사용한다. F01~F12·위험·권리·Task·계약/ADR·정상/부정/회귀시험·증거 연결의 전역 누락과 충돌을 검사하고 필요한 부분만 수정한다. 각 child SA 체크포인트·최소 관련 시험·Phase 수용·G1~G8 및 별도 GB10/운영/릴리스 승인 경계 확인. 선행: P0.8-5.9 및 모든 Phase 계획 수용. [개별 계획서 원본 연결](FINAL-EVALUATION-AND-SOURCE-LINKS.md) 50개 전수 필수.
- [x] P0.8-7 — 계획 검증: 전체 child ID/의존성의 중복·누락·순환 및 미등록 참조, 산출물·검증 책임·추적 누락, 상대 링크, 이전 체크리스트/근거 보존을 확인한다. 각 Phase의 구체화 여부를 평가하고 미완료는 명시한다. 계획 점검과 실제 기능 시험을 구분한다. [원본 연결 전수 검증](FINAL-EVALUATION-AND-SOURCE-LINKS.md) 필수. [부분 검증 인덱스](PLAN-VERIFICATION-INDEX.md). [자율 개발 및 Phase 전환 규칙](../../workflow/AUTONOMOUS-DEVELOPMENT.md)에 따른 대화 없는 재개·실패·변경·다음 계획 평가 시나리오를 문서로 점검한다.
- [x] P0.8-8 — Phase 0 최종 수용 및 종료: 종합 수용 보고서에 결과와 제한, P1 착수 가능 여부, 미해결 차단 및 후속 게이트를 기록한다. [P0.8 자체 최종 평가](FINAL-EVALUATION-AND-SOURCE-LINKS.md) 결과와 원본 연결 전수 근거를 merge 전에 기록한다. 최종 산출물 수용 후 같은 P0.8 PR에 task.md/계획/CURRENT/구현 상태/세션 로그/라우팅/인수인계 변경을 반영하고 필수 CI 및 검토 후 통합한다. 실제 Merge SHA 및 통합 CI 확인은 후속 체크포인트에 기록한다. [Phase 전환 규칙](../../workflow/AUTONOMOUS-DEVELOPMENT.md)에 따라 P1 계획을 평가하고 통합 후 착수 READY 여부를 확인한다.

## 세부 계획 및 분할 문서

[원본 소스 보존·복원 정책](../../workflow/UPSTREAM-SOURCE-PRESERVATION.md): R-01~03의 원본 객체/독립 snapshot·mirror/bundle, 복원 검증, 3-way 변경 비교 및 채택 추적. 세부 단계별 책임은 외부 갱신 계획에 연결한다. 현재 [보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md): private mirror 3/3 및 보호 tag/commit 4/4 원격 확인, R-01/R-02 사용자 로컬 Bundle 복원 PASS, R-03 후속 Bundle/복원 UNKNOWN. 전체 객체 및 독립 복원 검증 미실행; [이력 01](PLAN-HISTORY-01.md)의 역사적 미실행/차단 근거는 보존한다.

[공통 계획 규칙](PLANNING-RULES.md): 기존 내부 단계 분할·공통 완료 조건·기존 요구 보존, -4 공통 설계와 교차 Phase 의존성 및 41개 child 계획 규칙. [단계별 완료 기준](CHECKPOINT-ACCEPTANCE.md): 16개 체크포인트별 산출물, 차단 분류, -6/-7의 책임 구분. [원본·참고 갱신 계획](UPSTREAM-REVIEW-PLAN.md): 세 저장소 읽기 전용 관측부터 추적/검증까지. [공통 계획 템플릿](../TEMPLATE.md)을 사용한다.

분할 근거: [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/4c59987b62eb156a2bba320f8767c4088ffc1c35/docs/spark-ai-platform/plans/P0.8-phase-closure/implement_plan.md), blob 95441652c178c7263aec69416d723415d966b314. 원문 줄 33–56은 PLANNING-RULES.md의 첫 부분, 57–59은 UPSTREAM-REVIEW-PLAN.md의 첫 부분에 그대로 이동했다. 기존 상대 링크는 동일 디렉터리로 유지한다. 두 원문 구간과 유지 구간의 재결합 EXACT 검증 후 추가 규칙을 붙였다. 원래 15개 체크리스트 및 기존 요구·수용 조건은 보존한다(2026-12-16 -5.9 추가, 현재 16개).

[Phase별 목표·산출물·수용 기준](PHASE-GOALS-AND-ACCEPTANCE.md) — 9 Phase, P9 이관 및 기존 수용 조건. 문서 크기 관리로 상세 분할.

## Evidence / blockers / Resume

[원본 추적 인덱스](SOURCE-TRACE-INDEX.md): -6 DONE, 50/50 연결 및 [전역 정합성](../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [갱신 등록부](../../workflow/UPSTREAM-SYNC-REGISTER.md). 다음 -7.

P0.8-5.9 DONE(계획 6/6): [P9.6](../P9-validation/P9.6-release-acceptance/implement_plan.md), [P9 계획 수용](../P9-validation/P9-PLAN-ACCEPTANCE.md). 입력 e8808cf0ccf2a5084af19059b6810781b9f2c32f / CI 49899872799 SUCCESS. 원 572 복합 키/35 child 유지, P9 자체 134 그룹(VL16/IV22/GV22/PV24/RV26/FV24), P9.6 major route 16, 고정 project blob 6개. 실제 variant/권리/실행 가능성 및 50개 원본 연결 -6/-7, 종합 평가 -8. 실제 P1~P9 TODO, 제품/GB10/릴리스 NOT_RUN, 운영 NOT_CERTIFIED. P0.8 13/16, 다음 P0.8-6.

P0.8-5.9 부분 E [P9.5](../P9-validation/P9.5-install-recovery/implement_plan.md) 및 [설치·복구 실행 계약](../P9-validation/P9.5-install-recovery/INSTALL-RECOVERY-EXECUTION-CONTRACT.md) 계획 작성(5/6), 입력 41f043a3fbf0234e0f53cd26ee8122dc8913e156 / CI 49898953807 SUCCESS. 10 고정 project source/test blob, RV26, IN28+BR28+HW6+RA9=71 명시 P9.5 major route 및 P2~P7 보충 경로 연결. Installed receipt vs clone, atomic file vs transaction, no-boot/pending, backup/isolated restore/live recovery 및 선택 제거 별도 승인. 실제 설치/backup/restore/삭제/승인/시험 NOT_RUN/TBD, 운영 NOT_CERTIFIED. 다음 P9.6 최종 검증·릴리스 수용 계획. P0.8 12/16, -5.9 미체크, 실제 P1~P9 TODO.

[계획 이력 07](PLAN-HISTORY-07.md) — P9.3~4 원문 보존.



[계획 이력 06](PLAN-HISTORY-06.md) — P9.1~2 부분 계획 원문 보존(이력 05 연결 유지).



현재 16/16. P0.8-4 DONE (공통 계획 범위): 목표 package·자료형/오류·설정/권한·저장/복구·관측·시험, 7개 교차 의존 및 원본 보존·갱신 경계. 입력 9188b40255caa07b359d54d694cd69f0b23d67f7 / CI 49486081026 SUCCESS. P0.8-5.1~5.8 DONE(계획), -5.9/-6/-7/-8 DONE(계획). [최종 평가](P0.8-FINAL-EVALUATION.md), PR #9 통합 대기. 실제 P1 착수는 P0.8 최종 수용·통합 전 금지. 제품/fixture/GB10 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.

| 상세 근거 | 범위 |
|---|---|
| [입력 기준선](../../audits/P0.8-BASELINE-ACCEPTANCE.md) | -1 |
| [정합성 A](../../audits/P0.8-CONSISTENCY-REVIEW-A.md) / [B](../../audits/P0.8-CONSISTENCY-REVIEW-B.md) | -2 |
| [차단 판정](../../audits/P0.8-BLOCKER-DISPOSITION.md) / [책임 인덱스](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md) | -3 |
| [공통 구현 경계](COMMON-IMPLEMENTATION-BOUNDARIES.md) / [보존·갱신 경계](SOURCE-SYNC-BOUNDARIES.md) | -4 |
| [계획 이력 01](PLAN-HISTORY-01.md) | 기존 준비 및 -1~3 상세 이력 원문 |
| [계획 이력 02](PLAN-HISTORY-02.md) | -5.1~5.4 부분 D 상세 이력 원문 |
| [Task별 로그](../../workflow/SESSION-LOG-P0.8-04.md) | 시간순 진행·CI·재개 근거 |

분할 입력 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/9188b40255caa07b359d54d694cd69f0b23d67f7/docs/spark-ai-platform/plans/P0.8-phase-closure/implement_plan.md), blob b87a2b6ce23bcf8c5d8069481fb024a93addccf8, 17835 bytes. 분할 전 65–87행(기존 Evidence / blockers / Resume 전체)을 PLAN-HISTORY-01.md에 변경 없이 이동; 1–64행 유지 구간과 원문 구간 재결합 EXACT 확인 후 최신 상태/링크만 갱신. 같은 디렉터리이므로 기존 상대 링크 유지. 앞으로 상위 계획에는 16개 체크리스트/최신 상태/재개 및 단계별 근거 링크만 갱신하고 상세 증거는 해당 Phase/child·audit·로그 문서에 기록한다. 이력 01은 추가 append 없이 보존. -5.n별 독립 상세 계획, 16 KiB 분할 검토/32 KiB 상한을 적용한다. 이전 수용/FAIL/NOT_RUN 근거 삭제 금지.

3차 분할 입력 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/13732f339749a4caa546c5d58c0ed4b5ae561597/docs/spark-ai-platform/plans/P0.8-phase-closure/implement_plan.md), blob 413907141f64539d4defd8a15be873c1deacdabc. 원문 49–51행 동일 디렉터리 PLAN-HISTORY-02.md로 그대로 이동, 상태/링크 변경 전 재결합 EXACT. 기존 이력 01/02 append 금지; 체크리스트 16개 원 문구 유지(-5.4 상태만 변경).
