# Durable session log — 인덱스

상태 ACTIVE. [CURRENT](CURRENT.md), [문서 규약](DOCUMENTATION-STANDARD.md). 기존 기록은 변경하지 않고 Task별 상세 로그에 누적한다.

활성 로그: [P1.2-02](SESSION-LOG-P1.2-02.md). 이전 로그: [P1.2-01](SESSION-LOG-P1.2-01.md), [P1.1-01](SESSION-LOG-P1.1-01.md), [P0.8-05](SESSION-LOG-P0.8-05.md), [P0.8-04](SESSION-LOG-P0.8-04.md), [P0.8-03](SESSION-LOG-P0.8-03.md), [P0.8-02](SESSION-LOG-P0.8-02.md), [P0.8-01](SESSION-LOG-P0.8-01.md), [P0.7-01](SESSION-LOG-P0.7-01.md).
 
이전 평가 기록: P1.1 DONE 6/6 (산출물 수용 SOURCE_VERIFIED + TEST_DEFERRED, PR #10 통합 전). 평가 head cfa1da8ad9e7cc6901a2e0557e5c342741a87d58, tree dee1e78a0edbd50baf2e629913053ea59f564bf4, platform-ci 50094903398 SUCCESS, policy job 154450732736 step 9 / 48 tests in 0.189s OK, RV01/02 정정 및 SA08-F05 회귀 성공. 원 RC-01~11 / 64 variants(P9.1 54, P9.2 10) 전체 P9 NOT_RUN, 이전 43/48 시험 증거 보존. 이 종료 문서 commit의 exact head 필수 CI/review·충돌 확인 후 merge commit 방식 통합, 실제 develop SHA/tree/push CI 확인 전 P1.2 착수 금지. 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED, R-03 UNKNOWN/G7 유지.

[원문 이력](SESSION-LOG-INDEX-HISTORY-P0.8-CLOSURE.md) — 입력 c2dec65c7f8aafb47badaa0d9eb4407be21effdd, blob b4effe76515ceedf0daa3161a0532eb215e57976, 전체 원문 EXACT(동일 디렉터리).

최신: P1.1 DONE 6/6, PR #10 MERGED, develop 7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c / push CI 50158413670 SUCCESS; 최종 head 9e0e8229ce33d7485c835c43ddad4e14a6a36178 / CI 50096194078 SUCCESS (48 tests OK). P1.2 IN_PROGRESS 4/6, feat/p1.2-engine-contract; PR #11 Draft. 체크 2 DONE(공통 계약 범위), head 04e947c1c41a8666fdabd470d5d99cedf66628de / CI 50171634829 SUCCESS, Engine 21 tests OK (2A 9 + 2B 12), Recipe 48 tests OK. 체크 3 DONE(CA02 합성 범위), head 48d36ca6a89555730d30dde48a395d25db10fd5f / CI 50172577344 SUCCESS, Engine 29 tests OK (vLLM 8), Recipe 48 tests OK. 체크 4 DONE(CA03 합성 범위), head 56c6a1ebe1af45fe0b275616c84fae7740c799fe / CI 50175432617 SUCCESS, Engine 38 tests OK (llama.cpp 9), Recipe 48 tests OK. 체크 5A PASS: head adc88b76710159f027b81375f4b932c0eb1e70aa / CI 50177385991 SUCCESS, Recipe 48/Engine 38/교차 계약 6 OK. 사용자 승인으로 5B 확장성 보강, 5C 제3 합성 Engine, 5D EA·RC·확장성 P9 이관으로 재배치(전체 6개 유지). 5B-1 구현 후 CI 50178988604 FAILURE(Recipe 48/48, Engine 45/46, 교차 계약 미실행). 5R-0 문서 반영/검토 범위 DONE(정확 CI 50182285806 문서 step 3~5 PASS, 전체 FAIL 유지). 5R-1A 기존 22/29 및 선택 68 blob SAME_BLOB, 등록/Recipe 책임 부분 대조; 신규 Alzeo 23/30 ds4 발견·별도 추적. 5R-1B1/B2 대표 CA01~08 helper/launcher·artifact·서비스 계약 차이 및 기존 시험 자산 대조. 5R-1B3 실제 원본 실행 호출 경계 및 29 target 정적 집합 대조(양방향 누락/추가 0), 기존 회귀 연결. 5R-1C R-02 실제 runner/recipe/registry/Forge/guard 및 R-03 보존 근거·권리 비교 범위 완료(R-03 현재 404/G7/B02 유지). 5R-1 계획용 비교 마감; 5R-2A P1 계약 gap/최소 보강 및 P1.3/1.4 수용 계획 검토 완료(구현 CHANGE_REQUIRED); 5R-2B1 P2/P3 관련 9개 child 계획 검토 완료(44/44 기존 참조 blob 일치); 5R-2B2~B4 및 5R-2 전체 37/37 계획 검토 완료. 5R-3 DONE, 5B-1 PASS(CI 50235248135); 5B-2 DONE(CI 50245164717 SUCCESS), 5B-3 DONE(CI 50246890205 SUCCESS), 5C DONE(CI 50249128524 SUCCESS), 다음 5D 한정 READY, 공식 4/6·Merge 보류. 실제 운영 NOT_CERTIFIED.

5R-3 결과: 시험 정정 head 89ee67cabb9c633437a5f643e05d109a02135582, tree 4f8500f609e5e92c139c80d14be9fa6ed937c32e, [CI 50235248135](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50235248135) SUCCESS, policy job 154934598527 step 3~12 SUCCESS. Recipe 48/48, Engine 46/46(기존 실패 method OK), 양 family 교차 계약 6/6, 변경 소스 문법 PASS. 전체 CPU SKIPPED_BY_POLICY, history-evidence/p03-runner-probe skipped, 운영 NOT_CERTIFIED. [P1.2-02 활성 로그](SESSION-LOG-P1.2-02.md), 5B-2 한정 READY.

최신 5B-2 DONE(CI 50245164717 SUCCESS), 다음 5B-3 한정 READY. [활성 로그 02](SESSION-LOG-P1.2-02.md), [구현 근거](../evidence/P1.2/2026-12-18-TRUSTED-FORMAT-HANDLERS.md), 공식 4/6.

최신 5B-3 DONE(CI 50246890205 SUCCESS), 5C DONE(CI 50249128524 SUCCESS), 다음 5D 한정 READY. [활성 로그 02](SESSION-LOG-P1.2-02.md), [구현 근거](../evidence/P1.2/2026-12-18-NAMESPACED-CAPABILITY-RESOURCE.md), 공식 4/6.

최신 5C DONE(CI 50249128524 SUCCESS), 다음 5D 한정 READY. [활성 로그 02](SESSION-LOG-P1.2-02.md), [근거](../evidence/P1.2/2026-12-18-SGLANG-SYNTHETIC-EXTENSION.md), 4/6 유지.

2026-12-19 최신 5D DONE(CI 50409344839 SUCCESS), 다음 체크 6, [인계](../plans/P1-core/P1.2-engine-contract/TRANSFER-AND-CONSUMER-HANDOFF.md), [근거](../evidence/P1.2/2026-12-19-EA-TRANSFER.md), [활성 로그 02](SESSION-LOG-P1.2-02.md), 5/6.
