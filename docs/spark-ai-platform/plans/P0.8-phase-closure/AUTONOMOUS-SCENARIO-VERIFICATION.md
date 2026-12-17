# P0.8-7 D — 자율 개발·재개·예외 시나리오 검증

입력 `181af398fe3b4535d2d0c6e1a6bdcfc4b38c3a78`, tree `1f860ceabce68ac847640eacf38a579c9f6010a1`, platform-ci 50007202557 SUCCESS. PR #9 OPEN Draft. SOURCE_ONLY 문서 tabletop 검토 및 읽기 전용 원격 관측. [전수 인덱스](PLAN-VERIFICATION-INDEX.md), [완료 기준](CHECKPOINT-ACCEPTANCE.md), [자율 판단](../../workflow/AUTONOMOUS-DEVELOPMENT.md), [Git](../../workflow/GIT-WORKFLOW.md), [CI](../../workflow/CI-POLICY.md), [시험 시점](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). 실제 장애 유발·시험·복원·포팅·운영 변경 없음.

## 1. 대화 없는 재개 — 실제 원격 및 문서 추적

2026-12-17 KST: 원격 develop `4c59987b62eb156a2bba320f8767c4088ffc1c35`, active head 위 입력, PR base/head 일치, compare ahead 99/behind 0, merge base=develop. 보호 계승 ref upstream/alzeo-baseline `d4d82c196e378133670f1c8825537845974c0ce5` 일치. develop의 CURRENT는 P0.7 종료 기록 및 초기 P0.8 0/15를 보존하고 있다. active CURRENT는 P0.8 14/16, B 50/50 및 C 41/41 제한 명시 완료, 다음 D. 최신 PR 및 정확 ancestor와 active 문서로 판단하여 P0.7 재개/중복 P0.8 branch 생성 방지. 실제 P1.1 branch는 조회한 14개 branch 목록에 없음. 로컬 사용자 dirty tree는 원격 Agent로 관측 불가, 로컬 변경 없음으로 추정하지 않는다.

문서 추적 실례:
- [AGENTS](../../../../AGENTS.md) → [agent](../../../../agent.md), [rules](../../../../rules.md), [task](../../../../task.md), [CURRENT](../../workflow/CURRENT.md) → [상위 계획](implement_plan.md) → [B/C 근거](PLAN-VERIFICATION-INDEX.md) → D/E. 현재 체크리스트를 재개하는 실제 경로 확인.
- 정상 다음 leaf 예: [P1.1 계획](../P1-core/P1.1-recipe-schema/implement_plan.md) → [고정 원본/분석](../P1-core/P1.1-recipe-schema/SOURCE-REFERENCES.md) → dashboard/recipes.py A=D 고정 blob 8b76892e26c1f36a56c33ddb992df54b184cc5cb 및 SA/RC-05/06/07/09 연결 → strict parser/digest/negative 및 rollback. 실제 P0.8 통합/CI/READY 전 착수 금지.
- 선행 계약/권리 예: [P3.1 계획](../P3-orchestration/P3.1-runtime-journal/implement_plan.md) → [원본/분석](../P3-orchestration/P3.1-runtime-journal/SOURCE-REFERENCES.md) → dashboard/lifecycle.py A=D 39671d1ecb574593fca4513692d44f77fc282439, RJ-05/11 및 LM/OA 경계. 실제 journal/fence/권리/부정 검증과 R-03 독립 구현 구분.
- 실기 예: [P9.3 계획](../P9-validation/P9.3-gb10-engine/implement_plan.md) → [고정 원본/분석](../P9-validation/P9.3-gb10-engine/SOURCE-REFERENCES.md), [실행 계약](../P9-validation/P9.3-gb10-engine/GB10-EXECUTION-CONTRACT.md) → lanes/flash-ats-check.sh blob d9f5e43919383884d2c241ee1a70908f204ae828, GV-07, exact device/approval/abort/terminal evidence. 실제 장비 명령 실행권한 없음.

B의 전체 50 계획 및 C의 41 child 기록을 재사용; 위 3개 대표 trace는 해당 근거의 발견 가능성과 결정 경계를 확인한 것이며 전수 소스 재감사 아님.

## 2. 정상 및 예외 tabletop (18개)

각 행은 입력 조건을 정책에 대입하여 기대되는 행동/차단/재개 근거를 확인한 결과다. PASS는 문서상 분기 정의의 적합성에 한정. 가정한 장애를 실제로 유발하거나 Git/장비 상태를 변형하지 않았다.

| ID / 상황 | 기대 판정 및 절차 | 근거/검토 |
|---|---|---|
| D01 정상 세션 재개 | live ref/PR/ancestor 및 active plan 우선, D부터 재개, 완료 반복 금지 | 실제 §1, Git Discover/Resume, PASS |
| D02 중단·동시 수정/dirty work | 기존 work 보존, expected parent 재조회/비강제 조정; 미해결 충돌 BLOCKED | agent BOOT/CHECKPOINT, rules Git, Git Commit, PASS |
| D03 PR/CI 표시 지연 또는 stale SHA | 정확 head 및 run 일치 재확인; pending/absent mandatory CI는 merge hold, 과거 성공 대체 금지 | Git PR lifecycle, CI policy, PASS |
| D04 관련 unit/contract 실패 | 원 FAIL/argv/env/rc 보존, 소유 수정 및 영향 재시험; 테스트 완화/이관으로 통과 금지 | 자율 §1 및 검증 정책 §2, PASS |
| D05 관련 없는 선택 CI 실패 | 원 FAIL 기록·비관련 근거 확인, 일반 PR을 그 이유만으로 막지 않음; 관련 mandatory 결함은 hold | CI policy, Git 변경 범위별 CI; D-F1 정정 후 PASS |
| D06 계획 파일/API 차이 | 호환 정정은 계획·코드·시험 함께; 중요한 범위 변경 CHANGE_REQUIRED/ADR/승인 | 자율 §1/2.1, PASS |
| D07 완료 선행 계약 결함 | 영향/원 수용/FAIL 보존, 별도 추적 정정 PR, 통합 전 의존 작업 금지 | Git 종료 문서 게이트 및 자율 §1, PASS |
| D08 권한 부족/명시 보류 | read-only 근거/차단 조건, 독립 승인 범위만 수행; 사용자 보류 우선, force/삭제/실기 금지 | agent environments, rules, 자율 §2.2, PASS |
| D09 원본 변경 없음 | 정확 ref read 동일 관측만, reviewed/adopted 경계 자동 이동 금지 | §3 실제 R-01/02, PASS |
| D10 원본 신규 descendant | A/B/D 고정 비교, 영향/권리/보존/보류/Port Mapping, 관련 child 또는 승인 sync PR; blind merge 금지 | Upstream policy, register, PASS |
| D11 원본 rewrite/삭제/non-ancestor | 기존 archive ref 보존, 자동 force/prune 금지, A 복구 후 비교; A 미확보면 UNKNOWN/BLOCKED | 보존 정책 §2/3, PASS |
| D12 외부 404/권리 차단 | 변경 없음/삭제라고 추정 금지, R-03 현재 UNKNOWN/채택 BLOCKED; 독립 경로 별도 | §3 실제 R-03 및 G7/B02, PASS |
| D13 보호 ref 누락/객체 mismatch/LFS | PARTIAL/UNKNOWN/BLOCKED, exact ref/tree/blob/fsck 및 제외 범위; 보호 ref 덮어쓰기 금지 | 보존 정책 §3/4 및 runbook, PASS |
| D14 Bundle 손상 또는 offline restore 실패 | checksum/크기/prerequisites 및 새 격리 repo restore 검증; 과거 사본 보호, 실제 RESTORE_VERIFIED 금지 | 보존 정책 §3, runbook, PASS |
| D15 포팅 충돌/필수 CI 실패·통합 후 결함 | 기존 안전 변경 보호, 영향/권리 검토, hold 또는 owned non-force correction/revert 별도 PR | Upstream policy §2 및 Git, PASS |
| D16 Phase 정상 전환 | 현재 수용/종료 문서 동일 PR, 실제 merge SHA 및 develop CI/delta, next plan READY 후 eligible leaf | 자율 §2.1/2.2, Git 종료 게이트, PASS(가정) |
| D17 Phase 계획 불일치/착수 차단 | CHANGE_REQUIRED면 정정 및 재평가, BLOCKED면 해소 조건 기록; 현재 Phase 자체 결함과 다음 전용 차단 구분 | 자율 §2, 차단 판정, PASS(가정) |
| D18 P8→P9/실기·릴리스 | source DONE/TEST_DEFERRED ≠ VERIFIED/CERTIFIED; P9 승인·manifest·복구 별도, main/tag/publish/deploy 금지 | 시험 시점 §3/4 및 자율 §4, D-F2/3 정정 후 PASS |

## 3. 외부 원본 현재 관측과 복원 제한

[갱신 등록부](../../workflow/UPSTREAM-SYNC-REGISTER.md), [원본 정책](../../UPSTREAM-POLICY.md), [보존 정책](../../workflow/UPSTREAM-SOURCE-PRESERVATION.md), [보존 현황](../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [실행 절차](../../workflow/UPSTREAM-ARCHIVE-RUNBOOK.md). 이번 3개 공개 원본 main commit GET(읽기 전용):

| 원본 | 결과 | 이전 관측 대비 |
|---|---|---|
| R-01 | 403c88ea909ef70b83cfe1df20039c2a40acfd0b | 동일; 기존 14 commit/24 path 검토·5 후보 유지 |
| R-02 | 6062680394b43e487a175c55c877350929fad2b6 | 동일; 선택 근거 및 전체 검토 UNKNOWN 유지 |
| R-03 | HTTP 404 | UNKNOWN; 고정 pin eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd 및 G7/B02 유지 |

과거 private mirror 3/3 및 보호 tag/commit 4/4, 사용자 R-01/02 로컬 restore PASS 보고는 기존 증거다. 이번 private mirror/Bundle/전체 객체/서버 보호/ACL/retention 독립 재검증은 NOT_RUN. R-03 후속 복원 UNKNOWN; 기존 초기 권리 차단 및 404 기록 보존. 과거 합성 Git 5/5 PASS는 runbook의 해당 범위만 인용. 이번 D14는 실제 복원 실행 아님. 현재 관련 신규 원본 delta가 확인되지 않았으며 R-03 변경 없음 주장은 불가. 실제 채택 NONE, 권리 해제 없음.

## 4. 발견·정정·현재 판단

D-F1: root AGENTS/agent/rules의 오래된 "CI 실패/대기/미실행" 문구를 필수 CI 또는 관련 필수 시험 실패/대기/미실행으로 명확화한다. 관련 없는 선택적 실패는 기존 CI 정책에 따라 분류, 필수 게이트/독립 승인/안전 경계 완화 없음.
D-F2: 자율 개발 규칙과 보존 정책의 적용 Phase P1~P8 표현을 P1~P9로 정합화한다. P9 실제 승인/운영 게이트는 기존 그대로.
D-F3: upstream review 및 preservation의 현행으로 읽힐 수 있는 기존 15/35 수치를 당시 역사와 현행 16/41로 구분한다. 실제 과거 완료/실패 기록 수정 없음.

실제 현재 P0.8 14/16, E/-8 미완료, PR #9 Draft. P1.1 실제 착수 BLOCKED(선행 수용/통합 미완료). R-03 등 후속 채택 차단과 P1 독립 구현 가능성은 별개이며 현재 READY 선언하지 않는다. [차단 분류](../../audits/P0.8-BLOCKER-DISPOSITION.md) 및 기존 권리/위험 유지. D 18/18 문서 시나리오 검토(정정 및 실제 read-only 근거 포함), 실제 Git conflict/fault injection/복원/장비 실행 NOT_RUN. 다음 E 전수 검증 수용(정정 diff, 링크/체크리스트/정확 CI, 제한과 -8 인계). -7 미체크.
