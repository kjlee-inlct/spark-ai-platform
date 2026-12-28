# GOV-05 — P1/P2 원래 계획 대비 실제 융합 정식 재평가

상태 DONE (5/5 문서 산출물, PR 통합 전) / SOURCE_ONLY / 2026-12-28. 선행 GOV-04 실제 통합/필수 CI. 기존 [초기 재점검](../../audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md)의 후속 책임이며 이전 P1/P2 소스 수용/시험 및 #18 기존 작업을 폐기하지 않는다. 준비 branch `docs/gov-05-p1-p2-fusion-review`, Draft PR로 착수 준비 기록; 실제 요구별 평가 전에는 0/5 유지. 이 Task는 감사/정정 후보 및 필요한 후속 구현 Task 지정용이며 신규 제품 코드·권리·운영 변경 승인 아님.

- [x] 최초 P0.8 계획 및 P1/P2 원 상위/child 요구·F01/F02/F07/F11, 원 판정/변경 승인과 세 원본의 pin/기존 시험을 고정. due 및 NOT_DUE 분리, 원래 요구 분모와 변경 이력 유지. [체크 1 원장](CHECK-1-ORIGINAL-REQUIREMENTS.md).
- [x] P1 전 due 요구별 R-01 실제 Alzeo 기능 및 R-02/R-03 참조 코드/시험/ADAPT 의사결정, develop 실제 caller/호환 경로·최소 검증 대조. 미확인은 UNKNOWN, 변경 필요/차단은 구분. [체크 2 P1 평가](CHECK-2-P1-PRODUCT-CALLERS.md).
- [x] P2 전 due 요구별 동일 평가; D1~D5 HOLD, PS/RL, 39/235(147 TEST_DEFERRED/88 BLOCKED) 이관 및 actual caller/권리/의존성 명시. 기존 미실행은 PASS 금지. [체크 3 P2 평가](CHECK-3-P2-PRODUCT-CALLERS.md).
- [x] [융합 규약](../../workflow/PHASE-FUSION-ACCEPTANCE.md)의 9축 누적 표/요구별 판정, 정식 Phase 판정 및 부족한 기능의 책임·정정 Task/검증/승인 조건 등록. 미구현 기능을 완료로 해석하거나 DUE 요구를 임의 삭제·이관하지 않는다. [체크 4 정식 판정](CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md); P1.5/P2.5/P2.6 등록.
- [x] #18의 선행 게이트/정확 다음 독립 작업과 영향받는 구현 READY를 갱신. 문서/관련 검증·Git 정책·CI 확인. 실제 구현 보완은 필요한 별도 승인된 Task로; 선행 판정 미달 시 제품 융합 PASS/의존 READY 금지. [체크 5 P3 인계](CHECK-5-P3-HANDOFF.md).

P1/P2 정식 재평가를 P3 독립 소스 검토와 분리하여 추적한다. R-03 권리 G7/복원 UNKNOWN, 기존 P2 HOLD, P9/운영 승인 유지. P3.1의 독립적 안전 검토는 지속 가능하나 그 결과로 관련 미달을 우회하지 않는다.


## 착수 준비 입력 (2026-12-28, 평가 미착수)

- GOV-04 #20 MERGED: head `cb496709ed9feb5e641a385794f5c39e7041117a` / [PR CI 52196901606](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52196901606) SUCCESS 36/36; develop `d0b1391aabd830c91482d37587d340a46cd484ad`, tree `b14d5c8916c1d1be2ff7986b2393a5fc72cbefb9`; [push CI 52197308187](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52197308187) SUCCESS 36/36, 선택 2 SKIPPED. 원격 baseline ancestry 및 tree 확인.
- 활성 제품 #18 Draft 동기화 head `7014ca380554204f58bda04f7de2fe9f996a36a3`, tree `918145163199a79149cf5b9910fc1a863b1942f5`, base 위 develop, mergeable=true. [CI 52197492978](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52197492978) SUCCESS 36/36. P3.1 1/5, 독립 2-G 검토 후보, 영향 구현 READY 금지.
- 최초 P0.8 수용 #9 merge `c2dec65c7f8aafb47badaa0d9eb4407be21effdd`에 존재하는 [Phase 원 목표](https://github.com/kjlee-inlct/spark-ai-platform/blob/c2dec65c7f8aafb47badaa0d9eb4407be21effdd/docs/spark-ai-platform/plans/P0.8-phase-closure/PHASE-GOALS-AND-ACCEPTANCE.md), [P1 원 계획](https://github.com/kjlee-inlct/spark-ai-platform/tree/c2dec65c7f8aafb47badaa0d9eb4407be21effdd/docs/spark-ai-platform/plans/P1-core), [P2 원 계획](https://github.com/kjlee-inlct/spark-ai-platform/tree/c2dec65c7f8aafb47badaa0d9eb4407be21effdd/docs/spark-ai-platform/plans/P2-resources) 및 [P0.8 원본 추적](../P0.8-phase-closure/SOURCE-TRACE-INDEX.md).
- [R-01 Alzeo](../../research/repositories/ALZEO-ANALYSIS.md), [R-02 Spark Studio](../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [R-03 Orchestration Stack](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md), [D-02](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [초기 재점검](../../audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md). 원본 pin/권리 및 원 요구별 증거 대조는 체크 1에서 수행; 원 요구 분모와 판정 아직 미확정.
- 판정: SOURCE_ONLY 문서 재평가 착수 가능; 실제 융합 판정은 기존 CHANGE_REQUIRED 유지. 본 준비는 코드/권리/운영 변경이나 첫 체크 완료가 아니다. 다음 세션은 체크 1부터 전수 원장 작성.

## 체크 1 완료 및 체크 2 재개 (2026-12-28 KST)

[원 요구·출처 원장](CHECK-1-ORIGINAL-REQUIREMENTS.md): P0.8 종료 고정 commit의 P1/P2 8 child, 29/39 시험 그룹, F01/F02/F03/F07/F11의 해당 slice, 세 원본 pin/path/blob·권리/시험 한계, 정책 변경·HOLD·이관 이력을 고정했다. 제품/기능 평가 0건; 정식 융합 CHANGE_REQUIRED, P3 영향 구현 READY 보류. 다음은 체크 2 P1 네 행부터 원본 실제 함수·시험, develop native caller, R-02/R-03 참조 선택과 관련 검증을 대조한다. R-03 G7/복원 UNKNOWN과 P2 D1~D5/PS·RL 차단, P9 NOT_RUN 유지. 이 문서 제출 head의 CI는 별도 확인한다.

## 체크 2 완료 및 체크 3 재개 (2026-12-28 KST)

체크 1 제출 `1191414107a7d2a0884511d2a3077c2d4678e0c3`의 [CI 52203281236](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52203281236) SUCCESS (policy job, 선택 2 SKIPPED). [P1 due 평가](CHECK-2-P1-PRODUCT-CALLERS.md): P1.1~1.3의 계약·합성 시험과 실제 native 제품 caller의 단절을 CHANGE_REQUIRED, P1.4는 TEST_ONLY source asset 수용만 유지. R-02 함수·시험 원문 직접 확인, R-03 공개 원문 404 및 G7 BLOCKED. 다음 체크 3은 P2.1~2.4 원 요구, 기존 Alzeo 원본 메모리/preflight/PLE/ATS/disk caller와 R-02/R-03 후보, D1~D5 HOLD/PS·RL/39·235 변형을 대조한다. 이 문서 포함 신규 head의 CI 별도 확인. P3 영향 구현 READY 보류.

## 체크 3 완료 및 체크 4 재개 (2026-12-28 KST)

[P2 네 due 평가](CHECK-3-P2-PRODUCT-CALLERS.md): 기존 Alzeo 관측/메모리/preflight/ATS/PLE/registry 제품 caller와 신규 합성 자산을 분리했다. P2.1~2.3의 미연결 기능 CHANGE_REQUIRED 및 MP·PS/RL 부분 BLOCKED, P2.4의 시험 자산 source 수용/실제 RA 기능 차단을 기록. 39/235(147 TEST_DEFERRED/88 BLOCKED), D1~D5 HOLD, R-03 G7/복원 UNKNOWN 및 P9 NOT_RUN 그대로. 체크 2 head의 [CI 52203693645](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52203693645)는 제출 전 관측에서 IN_PROGRESS, 완료 확인 전 PASS 금지. 다음 체크 4는 9축 누적 판정과 요구별 책임/정정 Task 및 검증·권리·승인 조건을 확정한다. 이번 head CI 별도 확인.

## 체크 4 완료 및 체크 5 재개 (2026-12-28 KST)

[9축·8 child 정식 판정](CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md): P1.4/P2.4 test asset source 수용 보존, 제품 due 6/6 CHANGE_REQUIRED·일부 BLOCKED. P1/P2 융합 미달. 신규 leaf P1.5/P2.5/P2.6의 계획·branch 예약·선행/시험/권리 조건을 task/map에 등록; 미생성 branch/PR. 체크 2 head CI 52203693645 SUCCESS. 체크 3 head CI 52204095596는 관측 시 IN_PROGRESS로 최신 확인 필요. 다음 체크 5는 #18 P3.1 정확한 선행/독립 2-G 범위 및 본 PR 완결·CI/리뷰 확인. 이 문서 head CI 별도.

## 체크 5 완료 (2026-12-28 KST)

[#18 선행/독립 2-G 인계](CHECK-5-P3-HANDOFF.md), 제품 READY 보류. 체크 3 head 655f1a414af1ae59f4b85110ea9668c714cfd7e9 [CI 52204095596](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52204095596) SUCCESS. 체크 4 head efb102494016783f293349429e00e037f0de4b29 CI 52235128689 관측 시 IN_PROGRESS. 최종 head CI/검토/통합·develop push CI와 #18 동기화는 실제 Git 단계에서 확인. 새 제품/GB10/P9 시험 NOT_RUN.
