# P2.1 — P9 이관·소비자 인계

2026-12-20 KST / SOURCE_ONLY / PR #14. [실행 계획](implement_plan.md), [체크 4](CHECK-4-CONSUMER-CONTRACT.md), [원 그룹](../../P9-validation/TRANSFER-GROUPS-P1-P4.md), [원장 계약](../../P9-validation/P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md).

## Exact 소스와 대표 검증
- 구현 head `5e4f134a4c9c4150f58b1756e323415f47803398`, tree `e915d91a5e0a4736b1cc2ca48db8db54f2e2236d`; [PR CI 50505266877](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505266877) SUCCESS, policy job 155837289238, checkout `53549117fce00c673a0a06a6f14d72c593c5e403` 실제 tree 동일, parents develop `63c20c902e263d1190c127bb3590768b971745fa` 및 구현 head.
- 필수 steps 3~20 모두 SUCCESS: Resource unit 49/49, 새 narrow contract 7/7, P1/legacy/Lane Registry(35 methods)/boxmem(15 methods)/layout(8 methods)/정책(6 methods)/문법. 두 선택 job SKIPPED. 기존 Alzeo 5개 소스 blob이 plan 착수 값과 일치. 전체 CPU SKIPPED_BY_POLICY, 실제 GB10/운영 NOT_RUN/NOT_CERTIFIED.
- 신규 CI 테스트 포함 외 기존 trigger/permissions/runner/검사 제거 없음. API는 원 관측을 되돌리고 실제 admission/cleanup 권한 없음. pressure/GB10/실제 headroom/authority 및 P2.2/P2.3 정책·domain·artifact 책임 미확정은 후속 child의 fail-closed 조건. [P2.2](../P2.2-memory-policy/implement_plan.md), [P2.3](../P2.3-ple-storage/implement_plan.md).

## P9 이관
[원장 인덱스](../../../../../tests/manifest/p9/p2.1-ro-transfer.json), RO-01~08 별 8 JSON shard(01~08). 원 그룹 8, 의미상 등록 변형 80(P9.1 64 / P9.2 16), 36 source/test/fixture/legacy/workflow blob 고정. 원 명세 `implement_plan.md` L45~52, blob `14261a5522727640ec9f79525bacb14b7a3bdc47` 및 위 exact source ref. Original group ID 및 권리/위험 유지. 현재 대표 56 methods PASS는 전체 variant PASS가 아니다.
- RO-01: [9개](../../../../../tests/manifest/p9/p2.1-ro-transfer-01.json)
- RO-02: [10개](../../../../../tests/manifest/p9/p2.1-ro-transfer-02.json)
- RO-03: [8개](../../../../../tests/manifest/p9/p2.1-ro-transfer-03.json)
- RO-04: [13개](../../../../../tests/manifest/p9/p2.1-ro-transfer-04.json)
- RO-05: [7개](../../../../../tests/manifest/p9/p2.1-ro-transfer-05.json)
- RO-06: [12개](../../../../../tests/manifest/p9/p2.1-ro-transfer-06.json)
- RO-07: [11개](../../../../../tests/manifest/p9/p2.1-ro-transfer-07.json)
- RO-08: [10개](../../../../../tests/manifest/p9/p2.1-ro-transfer-08.json)
정적 등록 점검: 8/8 원 ID, 80/80 qualified keys 중복 없음, 참조 fixture/test 모두 index pin 존재, 64+16=80, 모든 P9 결과 NOT_RUN 및 selector/argv 미확정(P9_TO_RESOLVE). P9 독립 expanded selector/fixture별 ID·합격 조건, 120s per-case 및 전체 stage deadline/실제 환경 검증은 원장 계약에 따라 별도 구현·실행. P9.3 실제 hardware 승인/시험은 별도. 기존 권리/FAIL/NOT_RUN 보존. 이관 상태 TEST_DEFERRED; P2.1 전체 SOURCE_VERIFIED 판정은 체크 5.

2026-12-20 최신: P2.1 5/5 DONE (SOURCE_VERIFIED + TEST_DEFERRED; PR #14 통합 확인 대기). 입력 `cdf24cd0d6a8466b87b42c7a87b015487e1e41ea`, [CI 50505591647](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505591647) SUCCESS, policy job 155838294277 실제 checkout f4272842/tree exact, 49 unit+7 contract PASS, 필수 steps 3~20 성공. 원본 blob/SA/권리/80 variant 이관 검토 완료. 최종 head exact CI 및 Git 통합 조건 충족 후 한국어 merge, develop CI 확인 후 P2.2 조건부 READY. P9 NOT_RUN/GB10 NOT_RUN/운영 NOT_CERTIFIED. [평가](FINAL-EVALUATION.md).
