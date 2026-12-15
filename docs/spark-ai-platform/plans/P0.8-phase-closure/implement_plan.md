# P0.8 — Phase 0 종합 점검 및 P1~P8 실행 계획 구체화

Status: IN_PROGRESS (3/15; P0.8-1~3 DONE, 다음 P0.8-4). Dependencies: P0.7 (P0.1~P0.7 및 GOV-01/GOV-02의 수용·통합 근거 확인). Scope: SOURCE_ONLY / 계획·정합성 점검.
등록일: 2026-12-14. 등록 기준 head: 83ddc9725adcbd8dcf7f44d1da62836cd972bcc7, PR #7 Draft, platform-ci 49203475104 SUCCESS.
생성 완료 브랜치: `docs/p0.8-phase-closure`; PR 제목: [P0.8] docs: Phase 0 종합 점검 및 후속 구현 계획; base: develop. P0.7 통합 및 검증 후 기준 SHA에서 브랜치 생성 완료. 실제 P0.8 PR은 원격 확인한다.

## 목적 및 비목표

P0.1~P0.7에서 확보한 Git 기준선, 소스/CI/안전/출처 감사, Lane 매핑·ADR 및 P1 최소 구현 범위를 종합하여 누락·충돌·선후관계를 점검한다. 그 결과를 토대로 P1~P8의 구현 계획을 실행 가능한 단위로 구체화하고 Phase 0을 종료한다. P0.7에서 정의한 P1 최소 기술 설계·fixture 수용 명세·호환 조건을 입력으로 재사용하고 전체 P0 게이트 및 Phase 간 실행 계획을 최종 확정한다. P0.7의 필수 수용 조건은 유지하며 동일 설계를 재작성하지 않는다. P0.8은 기존 감사 전수 반복, 새로운 제품 구현, 새로운 전체 시험·실기 실행 또는 실제 운영 인증을 요구하는 단계가 아니다. 기존 근거를 재사용하고 변경 또는 실제 누락 범위만 추가 확인한다.

## 입력 문서 및 점검 기준

[task.md](../../../../task.md), [Phase 로드맵](../../PROJECT-ROADMAP.md), [계획 인덱스](../README.md), [구현 상태](../../IMPLEMENTATION-STATUS.md), [세션 로그](../../workflow/SESSION-LOG.md), [SA 인덱스](../../audits/source-analysis/README.md), [위험 등록부](../../audits/RISK-REGISTER.md), [통합 매트릭스](../../INTEGRATION-MATRIX.md), [비교 연구](../../research/README.md), [기능 추적표](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [외부 감사](../../audits/EXTERNAL-SOURCE-AUDIT.md), [G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), P0.6 Lane 맵/ADR, [P0.7 계획 및 단계별 근거](../P0.7-p1-scope/implement_plan.md), [P1 설계 결정 및 이관](../P0.7-p1-scope/P1-DESIGN-HANDOFF.md), [P0.7 최종 수용 보고서](../../audits/P0.7-CLOSURE.md) 및 [P1 계획](../P1-core/implement_plan.md), [검증 게이트](../../workflow/VERIFICATION-GATES.md), [Task 경로](../../workflow/TASK-BRANCH-PR-MAP.md), [문서 규약](../../workflow/DOCUMENTATION-STANDARD.md).

## Implementation checklist

- [x] P0.8-1 — 입력 기준선 및 선행 수용: P0.1~P0.7/GOV의 계획 체크리스트·종료 문서·PR/merge SHA·CI를 대조한다. 완료/제한 수용/미실행/실패/차단을 구분하고 현재 입력 SHA 및 근거 인덱스를 기록한다.
- [x] P0.8-2 — 종합 정합성 점검: SA-01~11, 위험 등록부, Lane 맵, 계약·ADR, F01~F12 및 재사용 후보/권리 게이트, 기존 기능 호환 및 보안 경계 간 누락·충돌을 식별한다. 기존 분석은 유지하고 변경된 범위만 조사한다. 실제 차이는 기존 ID에 연결하거나 안정적인 새 ID를 부여한다.
- [x] P0.8-3 — 미완료 및 차단 처리: 각 발견사항의 영향, 근거, 책임 Task, 선행조건, 해소 기준, 검증 방법을 기록한다. Phase 0 종료 자체를 막는 결함은 해결 또는 추적된 정정 PR로 처리하고 P1 착수를 보류한다. 후속 구현에서 해소할 항목은 책임과 실행 전 게이트를 명시한다. 기존 DONE/FAIL/NOT_RUN을 임의 재분류하지 않는다.
- [ ] P0.8-4 — 공통 구현 경계 및 Phase 간 선후관계 정합화: P0.7 기술 설계 결과와 기존 ADR/계약/migration을 재사용하여 공통 목표·비목표, 채택/미채택, 모듈 간 입력/출력·데이터/실행/소유권 흐름, 호환 및 rollback 경계를 확정 또는 명시적 보류한다. 각 Phase별 상세 설계·실행 계획은 P0.8-5.1~5.8에서 담당하며 이 단계에서 다시 작성하지 않는다.
- [ ] P0.8-5.1 — P1 상세 실행 계획 (P1.1~P1.4): [P1 상위 계획](../P1-core/implement_plan.md), P0.7 기술 수용 보고서 및 P1 기술 계획을 입력으로 Recipe schema/digest/trust, 두 distinct engine fixture, Adapter 계약, 22 Lane/29 target 호환 및 invalid input 회귀 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-4.
- [ ] P0.8-5.2 — P2 상세 실행 계획 (P2.1~P2.4): [P2 상위 계획](../P2-resources/implement_plan.md), P1 계획 및 Resource 계약을 입력으로 GB10 관측/예약, fixed/adaptive/profiled, PLE/ATS·저장소·외부 소유권, Fake GB10 경합·OOM·release 실패 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.1.
- [ ] P0.8-5.3 — P3 상세 실행 계획 (P3.1~P3.5): [P3 상위 계획](../P3-orchestration/implement_plan.md), P2 계획 및 Runtime/Orchestration 계약을 입력으로 단일 authority, journal/lease, drain/release, 전환·취소·경합·재시작·rollback 실패 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.2.
- [ ] P0.8-5.4 — P4 상세 실행 계획 (P4.1~P4.5): [P4 상위 계획](../P4-gateway/implement_plan.md), P3 계획 및 Gateway 계약을 입력으로 Native Gateway, OpenAI/Anthropic/Ollama, auth/SSE/NDJSON·취소·우회 차단, 선택적 LiteLLM 및 권리 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.3.
- [ ] P0.8-5.5 — P5 상세 실행 계획 (P5.1~P5.4): [P5 상위 계획](../P5-registry/implement_plan.md), P1~P4 계획 및 Recipe 계약을 입력으로 불변 Registry/revision/digest, SparkRun import, Forge, provenance/dry-run/atomic activation/rollback 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.4.
- [ ] P0.8-5.6 — P6 상세 실행 계획 (P6.1~P6.5): [P6 상위 계획](../P6-lab/implement_plan.md), P1~P5 계획 및 검증 게이트를 입력으로 고정 workload/benchmark, Tool·Agent Eval, proposal-only Auto-Fix/Optimizer, 격리 및 실패 rollback 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.5.
- [ ] P0.8-5.7 — P7 상세 실행 계획 (P7.1~P7.4): [P7 상위 계획](../P7-cockpit/implement_plan.md), P1~P6 계획 및 관리·인증 경계를 입력으로 Control API, 역할/CSRF, Cockpit/CLI/Profile, 상태·로그 일치 및 기존 운영 UX 회귀 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.6.
- [ ] P0.8-5.8 — P8 상세 실행 계획 (P8.1~P8.4): [P8 상위 계획](../P8-release/implement_plan.md), P1~P7 계획 및 migration/rollback 설계를 입력으로 설치/갱신/Migration, 백업·복구·삭제 보호, 별도 승인된 실제 GB10 및 릴리스 수용 범위를 [공통 완료 조건](PLANNING-RULES.md)에 따라 확정한다. 선행: P0.8-5.7.
- [ ] P0.8-6 — 전체 검증·추적 매트릭스 정합성: P0.7-1 및 P0.8-5.1~5.8의 Phase별 기능/위험/출처/시험 추적을 재사용한다. F01~F12·위험·권리·Task·계약/ADR·정상/부정/회귀시험·증거 연결의 전역 누락과 충돌을 검사하고 필요한 부분만 수정한다. 각 child SA 체크포인트·최소 관련 시험·Phase 수용·G1~G8 및 별도 GB10/운영/릴리스 승인 경계 확인. 선행: P0.8-5.8 및 모든 Phase 계획 수용.
- [ ] P0.8-7 — 계획 검증: 전체 child ID/의존성의 중복·누락·순환 및 미등록 참조, 산출물·검증 책임·추적 누락, 상대 링크, 이전 체크리스트/근거 보존을 확인한다. 각 Phase의 구체화 여부를 평가하고 미완료는 명시한다. 계획 점검과 실제 기능 시험을 구분한다. [자율 개발 및 Phase 전환 규칙](../../workflow/AUTONOMOUS-DEVELOPMENT.md)에 따른 대화 없는 재개·실패·변경·다음 계획 평가 시나리오를 문서로 점검한다.
- [ ] P0.8-8 — Phase 0 최종 수용 및 종료: 종합 수용 보고서에 결과와 제한, P1 착수 가능 여부, 미해결 차단 및 후속 게이트를 기록한다. 최종 산출물 수용 후 같은 P0.8 PR에 task.md/계획/CURRENT/구현 상태/세션 로그/라우팅/인수인계 변경을 반영하고 필수 CI 및 검토 후 통합한다. 실제 Merge SHA 및 통합 CI 확인은 후속 체크포인트에 기록한다. [Phase 전환 규칙](../../workflow/AUTONOMOUS-DEVELOPMENT.md)에 따라 P1 계획을 평가하고 통합 후 착수 READY 여부를 확인한다.

## 세부 계획 및 분할 문서

[원본 소스 보존·복원 정책](../../workflow/UPSTREAM-SOURCE-PRESERVATION.md): R-01~03의 원본 객체/독립 snapshot·mirror/bundle, 복원 검증, 3-way 변경 비교 및 채택 추적. 세부 단계별 책임은 외부 갱신 계획에 연결한다. 현재 [보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md): private mirror 3/3 및 보호 tag/commit 4/4 원격 확인, R-01/R-02 사용자 로컬 Bundle 복원 PASS, R-03 후속 Bundle/복원 UNKNOWN. 전체 객체 및 독립 복원 검증 미실행; 아래 역사적 미실행/차단 근거는 보존한다.

[공통 계획 규칙](PLANNING-RULES.md): 기존 내부 단계 분할·공통 완료 조건·기존 요구 보존, -4 공통 설계와 교차 Phase 의존성 및 35개 child 계획 규칙. [단계별 완료 기준](CHECKPOINT-ACCEPTANCE.md): 15개 체크포인트별 산출물, 차단 분류, -6/-7의 책임 구분. [원본·참고 갱신 계획](UPSTREAM-REVIEW-PLAN.md): 세 저장소 읽기 전용 관측부터 추적/검증까지. [공통 계획 템플릿](../TEMPLATE.md)을 사용한다.

분할 근거: [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/4c59987b62eb156a2bba320f8767c4088ffc1c35/docs/spark-ai-platform/plans/P0.8-phase-closure/implement_plan.md), blob 95441652c178c7263aec69416d723415d966b314. 원문 줄 33–56은 PLANNING-RULES.md의 첫 부분, 57–59은 UPSTREAM-REVIEW-PLAN.md의 첫 부분에 그대로 이동했다. 기존 상대 링크는 동일 디렉터리로 유지한다. 두 원문 구간과 유지 구간의 재결합 EXACT 검증 후 추가 규칙을 붙였다. 원래 15개 체크리스트 및 기존 요구·수용 조건은 유지한다.

## Phase별 구체화 목표 (현재 계획, 구현 완료 아님)

| Phase | 기존 계획 | 구체화 초점 |
|---|---|---|
| P1 | [Core](../P1-core/implement_plan.md) | Recipe schema·digest·trust, 두 engine fixture, Adapter 호환 및 invalid input |
| P2 | [Resources](../P2-resources/implement_plan.md) | GB10 관측·예약·메모리 정책, PLE/ATS·저장소·외부 소유권, Fake GB10 |
| P3 | [Orchestration](../P3-orchestration/implement_plan.md) | 단일 Runtime, journal/lease, drain/release, 전환·취소·경합·복구 |
| P4 | [Gateway](../P4-gateway/implement_plan.md) | Native/API protocol 계약·인증·SSE·취소, 선택적 LiteLLM |
| P5 | [Registry](../P5-registry/implement_plan.md) | 불변 Registry·Forge·SparkRun import, provenance·atomic activation |
| P6 | [Lab](../P6-lab/implement_plan.md) | 비교 가능한 benchmark·Tool/Agent Eval, proposal-only Auto-Fix/Optimizer, 격리 |
| P7 | [Cockpit](../P7-cockpit/implement_plan.md) | 관리 API·역할·CSRF, UI/CLI/profile 및 상태 일관성 |
| P8 | [Release](../P8-release/implement_plan.md) | 설치·Migration·백업/복구·삭제 보호, 별도 승인된 실기 및 릴리스 수용 |

## 산출물 및 관리

- Phase 0 최종 수용 보고서 (P0.7 범위 수용 보고서와 기존 증거에 링크; 중복 복제 금지).
- P1~P8 기존 상위 계획 업데이트 및 child Task별 독립 implement_plan.md; 각 계획은 변경/추가 대상, 계약, 테스트·실패 경로, rollback, 승인 및 차단 조건을 갖춘다.
- 기능·위험·권리·Task·시험 추적 매트릭스와 차단/이관 목록: 기존 등록부를 갱신하고 신규 상세가 필요할 때만 분할 문서 생성.
- task.md, 계획 인덱스, 로드맵, TASK-BRANCH-PR-MAP, CURRENT, IMPLEMENTATION-STATUS, SESSION-LOG, 인수인계 최신화. 문서 크기 규약에 따라 세부 계획/근거는 분할한다.

## Acceptance and rollback

선행 수용 및 통합 확인, 실제 차단 사항의 분류/책임/해소 조건, 8개 Phase와 모든 승인된 child Task의 실행 계획 및 추적성, 검증·롤백 경계가 문서로 확인되어야 한다. 이전 완료/제한/FAIL 및 권리 미확인 근거를 보존한다. Phase 0 계획 수용은 전체 CPU/실제 GB10/운영 인증과 별개이며 관련 시험은 지정 시점과 별도 승인에 따른다. P1의 실제 착수는 P0.8 종료 PR의 필수 CI 및 merge/develop 원격 확인 후에만 가능하다. 정정은 owned 변경의 non-force revert/후속 추적 PR로 수행한다.

## Evidence / blockers / Resume

이전 계획 조정 이력(TODO 0/15, 당시 P0.6 통합 완료, P0.7 2/7 진행 중): 2026-12-15 사용자 승인에 따라 P0.7/P0.8 책임 조정 및 P0.8-5.1~5.8 단계 분할(입력 78ee2e9f4a00825cceed1e6468e483faf85888df / CI 49360772719 SUCCESS). 이 계획 변경은 P0.8의 어떤 체크리스트도 수용하지 않는다. 실제 점검 결과·명령·환경·exit code·CI는 실행 시 기록한다. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. P0.7 통합 후 최신 develop을 확인하고 P0.8-1부터 순차 수행한다.

2026-12-15 준비 문서 정리: P0.7 PR #8 MERGED, 최종 head 8a525f3a3f4f68e2906682d05b11cae1ff78989e / CI 49381518965 SUCCESS, develop 4c59987b62eb156a2bba320f8767c4088ffc1c35 / CI 49383909904 SUCCESS. P0.8 브랜치 동일 SHA 생성 확인. 사용자 요청에 따라 기존 계획 검토의 보완 사항을 상세 규칙/완료 기준/갱신 계획으로 분할하고 공통 템플릿을 보강했다. 실제 단계 1 수행은 하지 않음. P0.8 TODO 0/15, 다음 P0.8-1. 새 제품/fixture/실기 시험 NOT_RUN, 운영 NOT_CERTIFIED. 최신 head 및 CI는 원격 확인.

2026-12-15 추가 사용자 요청: [자율 개발 및 Phase 전환 규칙](../../workflow/AUTONOMOUS-DEVELOPMENT.md)을 공통 정책에 연결. P0.8-4 공통 실행 경계, -5.1~5.8 종료·다음 계획 평가 책임, -6/7 추적/실행 가능성, -8 P1 전환 평가에 반영한다. 기존 15개 단계/35 child 유지, 실제 단계 미착수. 이전 준비 분할 CI 49385750100 FAILURE(root layout)는 별도 정정 커밋 45b4606fc8861d0013af6c082b6dabcb486afc20 및 [로그](../../workflow/SESSION-LOG-P0.8-01.md)에 기록. 최신 CI 원격 확인.

2026-12-15 원본 보존 보강: 입력 2d4a287e24b2f78e0dc0726b8d440feae9eb7621 / CI 49388333134 SUCCESS. [보존 정책](../../workflow/UPSTREAM-SOURCE-PRESERVATION.md) 및 외부 갱신 계획/수용 기준에 원본 접근·보존/복원·비교 상태 및 권리/차단 책임을 연결했다. P0.4-8 기존 수용 유지, P0.8 TODO 0/15. 실제 mirror/복제/복원 시험 미실행, 다음 -1.

2026-12-15 사용자 요청 실제 mirror/bundle 구축 시도: 입력 d5cb81a221432b3ea62710b17ac06f6af0c05c2b / CI 49395908825 SUCCESS. [실행 절차](../../workflow/UPSTREAM-ARCHIVE-RUNBOOK.md), 로컬 보존 도구·격리 합성 Git 시험 5/5 PASS, 실제 R-01/R-02 DNS 차단 및 R-03 권리 원문 대기. 실제 archive/bundle 미생성, 복원 NOT_RUN. P0.8 0/15, 단계 -1 전체 미착수 유지. 사용자 환경에서 보존 실행 및 실제 상태 확인 필요.

2026-12-15 사용자 원본 보존 Push 확인: 입력 78251d220ee3275f2385f0f0aeffd11e1dd848df / CI 49414449027 SUCCESS. [최신 보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md)에서 private mirror 3/3, 보호 tag/commit 4/4 확인 및 사용자 R-01/R-02 복원 출력, R-03 후속 Bundle/복원 UNKNOWN과 G7 구분. -1~4/-6~8 기존 평가에 재사용. 0/15 유지.

2026-12-15 P0.8-1 부분 검증: [입력 기준선 및 선행 수용 근거](../../audits/P0.8-BASELINE-ACCEPTANCE.md). 선행 PR 8/8 MERGED, ancestry 및 통합 push CI 8/8 성공, 원본 main 3/3 관측. 남은 종료 문서·PR head CI·기준선 접근 대조 후 수용 판단. 체크박스 유지.

2026-12-15 P0.8-1 DONE (입력·문서 수용 범위). 입력 e30bdb0d9457a94a57ff3edcacb53fa18d2869f6, platform-ci 49473792687 SUCCESS. 선행 종료 근거 대조, 최종 PR head CI 8/8 SUCCESS, 통합 ancestry/push CI 8/8, baseline ref 및 비교 pin 3/3 접근 확인. [수용 근거](../../audits/P0.8-BASELINE-ACCEPTANCE.md). 기존 권리/복원/시험 제한 유지. 전체 1/15, 다음 -2.

2026-12-15 P0.8-2 부분 A: 입력 9963e0a911d75d4b1a7009fbd6a18160b69770ca / platform-ci 49474395570 SUCCESS. [근거](../../audits/P0.8-CONSISTENCY-REVIEW-A.md): R01-DELTA-01~05, A→B 14 commit/24 파일, 3-way blob 24/24 대조, 본문 6개 부분 확인. 나머지 18개 및 세부 정합성 미완료. 1/15 유지, -2 미체크. 다음 잔여 본문 및 기존 위험·계약·기능 추적 대조.

2026-12-15 P0.8-2 DONE (정적 범위): 24/24 변경 patch 및 3-way blob, 5 후보/4 검토 항목, SA 11/위험 88/후보 24/G1~8/F 12/계약 6/ADR 4 정합성. 다음 -3 차단·책임·해소 기준. 입력 c691396cf06849c66478c780ba72fcfac0d11bdd / CI 49475493109 SUCCESS. [최종 수용](../../audits/P0.8-CONSISTENCY-REVIEW-B.md). 전체 2/15, 실제 채택/시험 미실행.

2026-12-15 P0.8-3 DONE (분류 범위): 기존 위험 88/권리 후보 24/G1~8, 신규 delta 5 및 P08-C01~04 책임·해소 기준; P0.8 종료·P1 착수 및 실제 채택/실기/운영 게이트 분리. 입력 530983a3d8c1d01353c01d9e2b52d9e6fb56b6ec / CI 49478788054 SUCCESS. [단계 3 판정](../../audits/P0.8-BLOCKER-DISPOSITION.md), [책임 인덱스](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md). 전체 3/15, 다음 -4. 실제 채택/검증 미실행.
