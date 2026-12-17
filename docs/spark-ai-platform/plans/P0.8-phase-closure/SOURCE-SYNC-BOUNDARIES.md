# P0.8-4 — 외부 원본 보존 및 Source Sync 공통 경계

상태: DESIGN_BOUNDARIES_SPECIFIED / SOURCE_ONLY, 2026-12-15 KST. 입력 `9188b40255caa07b359d54d694cd69f0b23d67f7`, platform-ci 49486081026 SUCCESS.
[원본 보존 정책](../../workflow/UPSTREAM-SOURCE-PRESERVATION.md), [보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [실행 절차](../../workflow/UPSTREAM-ARCHIVE-RUNBOOK.md), [Upstream 정책](../../UPSTREAM-POLICY.md), [갱신 계획](UPSTREAM-REVIEW-PLAN.md), [단계 3 차단 판정](../../audits/P0.8-BLOCKER-DISPOSITION.md). 기존 정책의 실행·승인·권리 요구를 유지하며 실제 로컬 파일/비공개 설정을 다시 검증하지 않는다.

## 1. 영역 및 책임

| 영역/논리 locator | 결정 및 현재 증거 | 미확인/책임·시점 |
|---|---|---|
| 제품 repo | main/develop/Task 및 Alzeo immutable 계승 baseline만 제품 코드 계승 경로. 참고 전체 이력·Bundle·raw manifest 넣지 않음. | Git Agent는 기존 Git 정책/승인된 Task의 non-force 작업만. |
| R-01/R-02/R-03 private mirror | 사용자 관리 별도 private 보존 repo 세 곳, 명시 upstream/main 및 보호 tag/commit 4/4 이전 원격 확인. 최초 보호 ref를 갱신하거나 삭제하지 않음. | 운영자: 실제 ACL/소유자·접근·서버 ruleset·refspec 확인. private locator는 로컬 관리, 공개 문서는 논리 ID만. 실제 설정 확인 전 ruleset 보호 인증 금지. |
| 로컬 bare mirror/capture | 사용자 지정 제품 repo 외부 private 경로, runbook 도구 사용. 운영자가 권리·용량·접근을 확인한 범위만 Git heads/tags/지정 객체 확보. | 도구 local capture/권한 확인은 운영자 책임. LFS payload/submodule 별도 범위, 전체 server refs 및 제3자 권리 검증되지 않음. |
| 독립 복구 copy/Bundle | R-01/R-02 사용자 로컬 restore PASS 보고, R-03 후속 Bundle/restore UNKNOWN. 같은 디스크 기본 bundle은 재해 복구 독립 사본으로 취급하지 않음. | 독립 저장 매체/계정·실제 보관 위치/비용/용량 및 접근·복구 책임자는 운영자 확인 필요. 실제 별도 매체 또는 복원 인증 없음. |
| 보관 기간·정리 | 보호 revision/참조된 manifest·이전 bundle은 추적 필요 기간 동안 보존, 임의 자동 만료/prune/force/GC·삭제 금지. | 구체 보존 기간/보유 용량 한도/삭제 승인자 미확정. 운영자가 보유 정책 확정하기 전 기존 자료 유지; 용량 부족이면 신규 capture BLOCKED, 기존 보호 객체 보존. |
| 권리 | R-03 사용자 허가 보고와 최초 로컬 BLOCKED를 구분. G7 원문/권리자/제3자 범위와 R09/B02 그대로. | 운영자 보유 권리 원문 및 scope, 필요한 검토자/기술 담당의 비민감 확인·G1~8 증거 전 실제 채택 금지. |

보존 담당은 실제 사용자 관리 보존 영역의 운영자, 제품 측 Agent는 공개 가능한 메타데이터/변경 분석/Task 근거 관리, 실제 복구 수행은 승인된 환경의 운영자 또는 위임된 담당. 이는 사람/계정/스토리지 위치를 추정하여 등록한 것이 아니다. 실제 ACL·독립 매체·retention·복구 담당 지정은 운영자 확인이 필요한 보류로 유지한다. -6 register에 논리 ID와 상태/책임 연결, -7 실패 절차 확인, -8 필요한 착수 조건 판정. P1 독립 합성 slice에 R-03 채택이 필수는 아니나 실제 원본 의존 변경의 선행 보존/권리 요구는 면제하지 않는다.

## 2. 상태 및 비교 입력

각 repo의 고정 계승 baseline(Alzeo만), 관측 SHA, 확보/보존 SHA, 실제 복원 검증 범위, 검토한 구간 및 채택 SHA/port mapping을 독립 관리. composite key=(research ID, canonical repo/ref, full commit SHA); ref 이동은 새 관측, 보호 snapshot은 immutable. 연구 ID R-01~03과 권리 후보 R01~09 구분.
A→B 원본 change, A↔D project difference, B↔D selective port의 의미 유지. R-01 기존 A=56c3b64… B=403c88e…는 -2에서 24개 patch 대조, -3에서 ADAPT 4/BLOCKED 1 분류. 기존 계승 SHA d4d82c1… 별개. R-02/R-03은 -1 관측 pin 동일, 전체 검토 완료/채택 SHA 아님. 관련 단계의 정확 SHA/근거는 [부분 A](../../audits/P0.8-CONSISTENCY-REVIEW-A.md), [최종 B](../../audits/P0.8-CONSISTENCY-REVIEW-B.md), [차단 판정](../../audits/P0.8-BLOCKER-DISPOSITION.md). -6 영구 register에서 이전/신규·보류 상태 정리, 전체 검토되지 않은 구간은 UNKNOWN. 새 관측은 기준을 소급 덮어쓰지 않는다.

## 3. 변경 대응 및 활성 Task 보호

| 상황 | 처리/금지 |
|---|---|
| 신규 관측 없음 또는 관련 변경 없음 | 실제 ref 조회·비교 범위 기록. 현재 Task 계속. 미조회·오류를 변경 없음으로 기록하지 않음. |
| 관련 신규 변경 | 고정 A/B/D, path/commit/hunk·기능 및 권리/의존성/보안/호환 영향 기록. ADOPT/ADAPT/ALREADY_PRESENT/DEFER/REJECT/BLOCKED 분류 및 담당/시험·rollback 연결. 포팅 전 필요한 원본 확보 및 실제 권리 확인. |
| 활성 Task와 독립 | 우선 backlog, 해당 예정 child 또는 별도 승인된 sync PR 검토. 활성 Task의 소유 변경 및 기존 수용 근거를 무단 변경하지 않음. |
| 긴급 변경/실제 선행 결함 | 관련 범위 진행 중지, exact head·원인·영향/검증 보존, 기존 Git 정책에 따른 추적된 정정 PR. 독립 작업은 승인 범위에서만. 선행 수정 통합/CI 및 active Task 재대조 후 재개. |
| 이력 rewrite/원본 삭제/보호 ref 누락 | 강제 동기화 금지. 기존 archive A 복원·조회, 새 이력 별도 candidate, 확보 불가면 UNKNOWN/BLOCKED 및 기준 재설정 검토. |
| 채택 승인 및 통합 | 기존 Task 또는 승인된 sync/upstream-... / sync/ref-r02-... / sync/ref-r03-... 정책 경로 사용; 정확 branch 규칙은 원래 Git/Upstream 정책. 권리 G1~8, 관련 시험/CI·검토/충돌 없을 때 정상 merge. 롤백은 owned 변경 non-force revert, 원본/타 Task 이력 보호. |
| 설치 갱신 | Git source sync는 소스 개발 PR일 뿐 장비에 자동 설치·restart·switch·model download하지 않음. P8.1~8.4 MG/RC 및 별도 실제 승인·복구 근거. |

관측 주기는 기존 정책의 세션 재개/관련 Task 착수·수용/릴리스 검토 및 사용자 요청. P0.8 중 관측 후 새 delta는 -6/-7에서 선별하여 반영하고 -1~5 무한 반복 금지. 자동 polling/workflow/force update/외부 전송/포팅을 이번 변경으로 실행하거나 승인하지 않는다.

## 4. Manifest·검증·복구 시점

- -6에서 예정 workflow/UPSTREAM-SYNC-REGISTER.md의 저장소별 인덱스 및 상태 스키마를 관리한다. 실제 로컬 capture manifest(도구 출력)와 공개 추적 metadata를 분리하고 schema version, identity, scope/제외, 보호 ref, object/tree 검증, bundle SHA256/size/prerequisites, 복원 및 권리/근거 상태, 비교/채택/rollback·Task를 연결한다. 실제 값 미확인은 UNKNOWN/NOT_RUN. 기계 판독 공개 manifest의 정확 파일/형식은 -6에서 필요성·민감정보 검토 후 확정, 원본 도구 raw manifest는 공개 금지.
- 승인된 local 환경에서 실제 필요한 원본 채택 전 exact pin/tree/blob, refs 및 fsck/전체 허용 객체 확인, bundle SHA-256/bytes와 독립 저장 위치 및 오프라인 빈 repo 복원·ref/tree 비교. 기존 capture 또는 복원 결과가 해당 exact revision/scope와 일치할 때만 재사용. source archive 수용과 제품 설치/운영 수용은 다름.
- -7은 missing ref, 권리/접근·용량·객체 오류, bundle 손상·오프라인 복원 불가, rewrite/충돌/CI 실패/rollback의 계획상 실행 가능성을 검토한다. 실제 운영자 출력 또는 독립 검증 근거 없이는 상태 승격 금지. -8은 계획 종료와 P1의 실제 필수 원본·권리 조건, 물리 보존/복원 상태를 별도 판정한다.
- 실제 R-01/R-02 전체 객체/Bundle 독립 검증과 R-03 후속 복원 및 G7 미해소, 독립 복구 매체/retention/ACL 미확인 모두 유지. 구체 실행은 기존 runbook 및 별도 권리·환경 승인 범위. 현재 단계는 새 mirror/Bundle 생성/Push/restore를 수행하지 않았다.

## 5. 수용

보존 방식 및 논리 위치, 책임, 권한/보관·독립 복구의 미확인 항목과 해소 시점, 원본 비교/선별 포팅/활성 Task 보호/복귀의 공통 경계를 확정했다. 실제 신규 source sync/포팅/권리 해제/복원 검증 없음. [공통 구현 경계](COMMON-IMPLEMENTATION-BOUNDARIES.md)와 함께 P0.8-4 정적 계획 범위를 충족한다. 실제 상세 Manifest/추적은 -6, 실행 가능성은 -7, 최종 판정은 -8.
