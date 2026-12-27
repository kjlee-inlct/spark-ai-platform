# P2 — GB10 resource manager

Status: IN_PROGRESS (P2.1 DONE 5/5·PR #14 MERGED/CI SUCCESS; P2.2 DONE 5/5 원본 패치 한정·PR #15 MERGED/CI SUCCESS; P2.3 3/5 체크 2/3 SOURCE_VERIFIED + TEST_DEFERRED; 2/4 child DONE). Dependencies: P1 MERGED/통합 CI SUCCESS. Scope: SOURCE_ONLY unless separate approval.

## 구현 우선 수용 (2026-12-16)
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 아래 원 시험 명세/합격 조건은 보존하며 개발 중에는 소스 구현/필수 최소 핵심 관련 검사·CI·검토 및 이관 기록으로 SOURCE_VERIFIED를 판정한다. RO 및 정책/예약 핵심 단위·계약, P2.4 fake harness 자체 구현 및 최소 검증·이관. 전체 Fake GB10 및 통합 P9.1/2, 실제 P9.3. 마지막 child의 전체 시험 실행 요구는 P9로 이관(시험 자산 구현 유지). DONE은 소스 수용 범위, 상세 시험 TEST_DEFERRED/NOT_RUN, 기존 FAIL·권리·승인 보존. P9에서 실제 결과를 확인하며 다음 Phase는 실제 소스 통합/CI 및 READY 이후.

## P0.8-7 C2 사전 실행 검토
[실행 가능성 검증](../P0.8-phase-closure/EXECUTION-VERIFICATION-P2.md) C2-01~03 및 [C1 공통 조건](../P0.8-phase-closure/EXECUTION-VERIFICATION-P1.md) 적용. 필수 variant/selector·nonzero count, Git 객체 및 격리 subprocess 확인. 기존 preflight/ATS/PLE/launcher는 host read/wait/write/delete 경로가 있어 안전한 synthetic/정적 경계 확인 전 직접 실행 금지. legacy rc0를 신규 승인 근거로 승격 금지. 원 시험 및 권리/승인 범위 유지.

## Goal
Implement resource observations and fail-closed GB10 policy.

## Read first
contracts/RESOURCE.md; memory/ATS and storage audits.

## Implementation checklist
- [ ] P0.7-1 기능 추적 재검토 (F01/F02/F11): [기능별 계약·시험·권리 근거](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [기술 선정·ADR](../../INTEGRATION-MATRIX.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 해당 child 착수 전 현재 SHA 기준 대조한다. 재검토 배치(예약 ID, 활성화 아님): P2.1 observation(F02/F11), P2.2 memory policy(F01/F02), P2.3 PLE/ATS/storage(F01/F02/F11), P2.4 Fake GB10 수용(세 기능 전체). Phase 수용 시 결과와 미확인/차단을 기록한다. 기존 권리/승인 조건 유지; P0.8에서 상세 실행 계획 확정.
- [ ] [자원 비교](../../research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md)를 엔진별 memory/PLE/ATS 및 stale/pressure 시험과 대조한다.
- [ ] 소스 분석 체크포인트 (SA-04, SA-05): 각 자원 정책 child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: GB10 관측, 메모리, 저장소.
- [ ] Define observation freshness and ownership evidence.
- [ ] Implement fixed/adaptive/profiled estimates, ATS/PLE and storage checks.
- [ ] Test fake GB10 stale observations, memory pressure, release timeout and external workload.
- [ ] Document real-device tests requiring approval.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## 예약 child 상세 계획 (P0.8-5.2 부분 A/B/C/D)
- [x] [P2.1 Resource observation](P2.1-resource-observation/implement_plan.md) — DONE 5/5 SOURCE_VERIFIED + TEST_DEFERRED; PR #14 MERGED/CI SUCCESS.
- [x] [P2.2 Memory policy](P2.2-memory-policy/implement_plan.md) — DONE 5/5 원본 패치 SOURCE_VERIFIED + TEST_DEFERRED, D1~D5 HOLD/33 BLOCKED, [최종 평가](P2.2-memory-policy/FINAL-EVALUATION.md), PR #15 MERGED·통합 CI SUCCESS.
- [ ] [P2.3 PLE/ATS/storage](P2.3-ple-storage/implement_plan.md) — 3/5 체크 2-D 141 PASS/2 XFAIL [근거](P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md), D-P23-08 동결 충돌 BLOCKED, 독립 [3-A](P2.3-ple-storage/CHECK-3-A-REGISTRY-DEVICE-INODE.md) 33 PASS, [3-B](P2.3-ple-storage/CHECK-3-B-DISK-AVAILABILITY.md) 62 PASS, [3-C1](P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md) 121 PASS/3 XFAIL(D-P23-10 Switch pin BLOCKED), [3-C2](P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md) installer 100 PASS, [3-D1](P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md) cache 97 PASS, [3-D2A](P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) fallback 104 PASS(로컬, 제출 CI FAIL); [3-D2B1](P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) Text/vLLM 및 단위 시험 정정 284 PASS/3 XFAIL (CI 50932417905 SUCCESS); [3-D2B2](P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 멀티모달 292 PASS/3 XFAIL (CI 50940263516 SUCCESS); [3-D3A](P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) Registry partial/alloc 101 PASS (CI 50946783483 SUCCESS); [3-D3B1](P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) root/snapshot/caller unknown 188 PASS, CI 51874325734 SUCCESS; [3-D3B2](P2.3-ple-storage/CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) refs/plan/hub 131 PASS; [3-D3C](P2.3-ple-storage/CHECK-3-D3C-PLE-SIZE-BOUNDARY.md) PLE 66 PASS/2 XFAIL; [4](P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md) authority BLOCKED, [5](P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13 그룹 예비 이관; 소스 CI 51926000510 SUCCESS, [D-P23-08/10 처분](P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md) 좁은 수정/5 XFAIL 정상 해소, CI 51928825336 SUCCESS; 다음 [3-E](P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video SOURCE_VERIFIED, 213+129 PASS/CI 51979245304 SUCCESS; [3-F](P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md) H3 SOURCE_VERIFIED, 127+56 PASS/CI 52030412223 SUCCESS; 체크 3 기존 소스 수용(TEST_DEFERRED), 다음 체크 4 authority BLOCKED 및 [체크 5-A](P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13/77 의미 원장(29 TEST_DEFERRED/48 BLOCKED, 5-A CI 52042087944 SUCCESS, 5-B 교차 위험 7개·정적 8+대표 67 PASS, CI 52042775311 SUCCESS·권한 순환 의존 BLOCKED); 최종 수용 미완료, [착수 입력](P2.3-ple-storage/START-READINESS.md); P2.2 MERGED/CI SUCCESS. [PLE/저장소](P2.3-ple-storage/PLE-STORAGE-CONTRACT.md), [예약/반환](P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md).
- [ ] [P2.4 Fake GB10 acceptance](P2.4-resource-acceptance/implement_plan.md) — 계획 작성, 구현 TODO; P2.3 선행. [P2 계획 수용·추적](P2-PLAN-ACCEPTANCE.md).
실제 수용 체크박스이며 계획 완료로 체크하지 않는다. P2.1 typed observation/ownership/freshness 및 RO-01~08 후보, P2.2 estimate/accounting, P2.3 storage/reservation/release, P2.4 전체 수용 및 P3 계획 평가. P1 ResourceEstimate와 actual/fake ResourceSnapshot 분리. P3 단일 mutation authority. P2.2 fixed/adaptive/profiled, single UMA pool, read-only reservation view 및 memory-only proposal. MP 10그룹 후보, 핵심 필수 검사 유지/전체 P9 이관. P2.3 artifact/FS/ATS 및 pure reservation/release, PS8/RL5 후보, P3 durable single authority, 최소 필수 검사/전체 P9 이관. P2.4 RA8, 31 원+8=39 그룹, fake harness 및 최소 검사/이관, P3 계획 평가. -5.2 DONE(계획 범위); 실제 P2/child TODO. 후속 -5.3/-5.9/-6/-7/-8 교차 검토 유지.

## Deliverables
Resource manager, fake fixtures and hardware test plan.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; no real GPU authorized.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 원본 계승 우선 실행 검토 (2026-12-18)
[자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 Phase별 요구를 child 착수 및 전환 평가에 적용. 검토 범위: Alzeo GB10 preflight/boxmem·ATS/PLE·다운로드/저장소와 참고 adaptive memory; 기존 관측/보호 및 단위 의미. 실제 고정 원본/참고 소스·caller/시험, 재사용/최소 변경·NEW 이유, 권리/안전/호환·회귀 기록. 현재 재검토 요구 등록이며 개별 child 평가/코드 변경/READY 아님. 기존 ID/의존/체크박스/수용 조건 불변.

### 5R-2B1 계획 재평가 (2026-12-18)
[P2 자원 관측·회계·예약 계승 및 Child 검토](../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P2-RESOURCES.md): 4/4 child 계획 검토, 22/22 원 근거 blob 동일. 실제 P1 결과/READY 선행, 원 31+8 그룹·권리 및 기존 동작 유지. 실제 구현 TODO.

## 2026-12-19 P1 실제 구현 기반 계획 재평가
[재평가](P1-TO-P2-READINESS.md): 4 child/39 그룹 및 22/22 source pin 유지. 시간 포트, 선언 profile, artifact identity와 독립 원장 계약 연결 보완. P2.1 조건부 READY(실제 PR #13 통합 및 develop push CI SUCCESS 이후), P2/child TODO/NOT_RUN 유지.

2026-12-19 실제 통합 검증: P1/P1.4 DONE 4/4·6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #13 MERGED, 최종 head `3dabd44f1915f3802c4427c09845b5f2086f40b9` / [PR CI 50480457305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480457305) SUCCESS; develop `63c20c902e263d1190c127bb3590768b971745fa`, tree `cd740e817e6c65edf1fd340e0e1644928c4f2f43`, [push CI 50480555464](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480555464) SUCCESS, policy job 155761491853. 실제 checkout/tree/base exact; 필수 검사·31 integration methods·HARNESS CLI 2/2 (4 assertions, 12 spy/0 attempts) SUCCESS. P2.1 READY/IN_PROGRESS 0/5, 신규 구현·관측·시험 NOT_RUN; P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [착수 입력](P2.1-resource-observation/START-READINESS.md).

2026-12-19 최신: P2.1 체크 1 DONE(정적 입력 검토), 1/5, PR #14 Draft. 입력 head `c44dac25e78e890cfeb86a728b7f71da36aad8eb`, CI 50480912118 SUCCESS; 체크 2 typed fields/bounded parser/synthetic reader 한정 READY(이번 문서 head exact CI 확인 후). 신규 P2 코드/시험 NOT_RUN, P9 NOT_RUN, 운영 NOT_CERTIFIED. [체크 1](P2.1-resource-observation/CHECK-1-INPUT-REVIEW.md).

2026-12-19 최신: P2.1 체크 2 DONE(typed source fields/units·bounded parser/scope·scripted synthetic reader 범위), 2/5, PR #14 Draft. 구현 head `2c75dd1d3ac2c77ae7498f812126220821ce61e1`, tree `a350297a81b469c9bc8c9492220719435c95e04c`, [CI 50497628429](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50497628429) SUCCESS; policy job 155813693835 실제 checkout a7fa5b15(merge 2c75dd1d3ac2c77ae7498f812126220821ce61e1 into develop), 필수 steps 3~19 SUCCESS, resource 29 methods PASS, 선택 2 SKIPPED. 로컬 29/29 PASS, 최초 fixture ERROR 및 정정 이력 보존. 다음 체크 3 freshness/collection/swap delta 및 exact identity join·protected external 한정 READY(마감 head exact CI 이후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [체크 2](P2.1-resource-observation/CHECK-2-HOST-METADATA.md).

2026-12-20 최신: P2.1 체크 3 DONE(합성 freshness/collection·swap delta·GPU exact identity join 및 external/unknown 보호), 3/5, PR #14 Draft. 구현 head `acf538611ec46e25ade0dad9eafa0c891b76ef9f`, tree `d78a32945b90af203f7be7aa092752bc6a8e0edd`, [CI 50504456830](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50504456830) SUCCESS; policy job 155834770935 실제 checkout 543bdc84(merge acf538611ec46e25ade0dad9eafa0c891b76ef9f into develop 63c20c902e263d1190c127bb3590768b971745fa), 필수 steps 3~19 SUCCESS, Resource 49 methods PASS, 선택 2 SKIPPED. 로컬 49/49 PASS, 최초 시험 입력 ERROR 정정 이력 보존. 다음 체크 4 estimate/observation 분리·P2.2/2.3 consumer contract·side-effect spies 및 변경 관련 회귀(마감 head exact CI 확인 후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED. [근거](P2.1-resource-observation/CHECK-3-OWNERSHIP.md).

2026-12-20 최신: P2.1 체크 4 DONE, 4/5. 구현 head `5e4f134a4c9c4150f58b1756e323415f47803398`, tree `e915d91a5e0a4736b1cc2ca48db8db54f2e2236d`, [CI 50505266877](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505266877) SUCCESS, policy job 155837289238, 실제 checkout 53549117/tree exact. Resource 49 unit + 7 narrow contract PASS, 23 API spies 0 calls, 기존 관련 회귀 및 필수 steps 3~20 SUCCESS. RO-01~08 8 group/80 의미 변형(64/16) TEST_DEFERRED, P9 NOT_RUN. 다음 체크 5 최종 SOURCE_VERIFIED/TEST_DEFERRED·SA/PR review 및 통합 조건; 4/5 Draft, 마감 head CI 확인 후 재개. 전체 CPU SKIPPED_BY_POLICY, 실제 GB10 NOT_RUN, 운영 NOT_CERTIFIED. [이관 근거](P2.1-resource-observation/TRANSFER-AND-CONSUMER-HANDOFF.md).

2026-12-20 최신: P2.1 5/5 DONE (SOURCE_VERIFIED + TEST_DEFERRED; PR #14 통합 확인 대기). 입력 `cdf24cd0d6a8466b87b42c7a87b015487e1e41ea`, [CI 50505591647](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505591647) SUCCESS, policy job 155838294277 실제 checkout f4272842/tree exact, 49 unit+7 contract PASS, 필수 steps 3~20 성공. 원본 blob/SA/권리/80 variant 이관 검토 완료. 최종 head exact CI 및 Git 통합 조건 충족 후 한국어 merge, develop CI 확인 후 P2.2 조건부 READY. P9 NOT_RUN/GB10 NOT_RUN/운영 NOT_CERTIFIED. [평가](P2.1-resource-observation/FINAL-EVALUATION.md).

2026-12-20 실제 통합 및 다음 착수: P2.1 DONE 5/5 SOURCE_VERIFIED + TEST_DEFERRED, PR #14 MERGED, 최종 head `11103fbde4cdd0d4679eb43e19de8749244b03e1` / [PR CI 50505882244](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505882244) SUCCESS; develop `3037677434886a569dd64232cde22311cc80db23`, tree `f7ed02b42fe7fb5a11c5f05f3293d5254015d620`, [push CI 50505974144](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505974144) SUCCESS, policy job 155839490539 checkout exact, 필수 steps 3~20 및 Resource 49+7 methods PASS. Merge 부모 63c20c902e263d1190c127bb3590768b971745fa 및 11103fbde4cdd0d4679eb43e19de8749244b03e1. P9 NOT_RUN, 운영 NOT_CERTIFIED. P2.2 0/5 착수 준비, PR #15 Draft 확인, 첫 체크 1 미착수.

2026-12-20 체크 1 DONE(정적 입력·계승·권리·계약 대조), 1/5, PR #15 Draft. 입력 head `013acf94ea75217e4cc47fa4a7a6e773bf6f45ab`, [CI 50506212284](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50506212284) SUCCESS. 신규 코드/시험 NOT_RUN; 다음 체크 2 typed policy/profile/demand 및 checked arithmetic/lifetime/overlap 구현(본 문서 head exact CI 확인 후). P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](P2.2-memory-policy/CHECK-1-INPUT-REVIEW.md).

2026-12-20 [참고 코드 ADAPT 규약](../../workflow/REFERENCE-REUSE-STANDARD.md) 및 [P2 재평가](../../audits/P1-P2.2-SOURCE-REUSE-P2.md) 적용. 다음 child 착수 전 각 기능의 실제 Alzeo/R-02/R-03 구현·시험을 대조해 선택 원문/target/수정·제외 및 권리·검증 상태를 기록한다. 신규 독립 구현은 정당한 차이만, R-03 G7 차단 불변.
