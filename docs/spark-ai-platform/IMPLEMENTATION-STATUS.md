# Implementation status — 최신 요약

SOURCE_ONLY / [task.md](../../task.md), [CURRENT](workflow/CURRENT.md), [세션 로그](workflow/SESSION-LOG.md).

| 항목 | 최신 상태 | 근거 |
|---|---|---|
| P0.1~P0.7 및 GOV | DONE, 기존 제한·실패 보존 | [선행 수용](audits/P0.8-BASELINE-ACCEPTANCE.md) |
| P0.8 | DONE 16/16 / PR #9 MERGED / develop c2dec65c7f8aafb47badaa0d9eb4407be21effdd, push CI 50051010946 SUCCESS | [최종 평가](plans/P0.8-phase-closure/P0.8-FINAL-EVALUATION.md) |
| P1 | IN_PROGRESS (1/4 child DONE·통합 완료; P1.2 착수) | [상위](plans/P1-core/implement_plan.md) |
| P1.1 | DONE 6/6, SOURCE_VERIFIED + TEST_DEFERRED; PR #10 MERGED | [착수 근거](plans/P1-core/P1.1-recipe-schema/START-READINESS.md) |
| P1.2 | IN_PROGRESS 4/6; 5A PASS, 5R DONE, 5B-1 PASS, 5B-2/3 DONE, 5C 구현/CI 대기 | [착수](plans/P1-core/P1.2-engine-contract/START-READINESS.md) |
| P1.3~P9.6 | TODO | [계획 인덱스](plans/README.md) |
| 실제 운영 | NOT_CERTIFIED | [구현·검증 정책](workflow/IMPLEMENTATION-VALIDATION-POLICY.md) |

이전 평가 기록: P1.1 DONE 6/6 (산출물 수용 SOURCE_VERIFIED + TEST_DEFERRED, PR #10 통합 전). 평가 head cfa1da8ad9e7cc6901a2e0557e5c342741a87d58, tree dee1e78a0edbd50baf2e629913053ea59f564bf4, platform-ci 50094903398 SUCCESS, policy job 154450732736 step 9 / 48 tests in 0.189s OK, RV01/02 정정 및 SA08-F05 회귀 성공. 원 RC-01~11 / 64 variants(P9.1 54, P9.2 10) 전체 P9 NOT_RUN, 이전 43/48 시험 증거 보존. 이 종료 문서 commit의 exact head 필수 CI/review·충돌 확인 후 merge commit 방식 통합, 실제 develop SHA/tree/push CI 확인 전 P1.2 착수 금지. 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED, R-03 UNKNOWN/G7 유지.

[원문 이력](IMPLEMENTATION-STATUS-HISTORY-P0.8-CLOSURE.md) — 입력 c2dec65c7f8aafb47badaa0d9eb4407be21effdd, blob 81124d1808dae18f056a12801de4ebd0908ffe3f, 전체 원문 EXACT(동일 디렉터리).

최신 통합/재개: P1.1 DONE 6/6, PR #10 MERGED, develop 7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c / push CI 50158413670 SUCCESS; 최종 head 9e0e8229ce33d7485c835c43ddad4e14a6a36178 / CI 50096194078 SUCCESS (48 tests OK). P1.2 IN_PROGRESS 4/6, feat/p1.2-engine-contract; PR #11 Draft. 체크 2 DONE(공통 계약 범위), head 04e947c1c41a8666fdabd470d5d99cedf66628de / CI 50171634829 SUCCESS, Engine 21 tests OK (2A 9 + 2B 12), Recipe 48 tests OK. 체크 3 DONE(CA02 합성 범위), head 48d36ca6a89555730d30dde48a395d25db10fd5f / CI 50172577344 SUCCESS, Engine 29 tests OK (vLLM 8), Recipe 48 tests OK. 체크 4 DONE(CA03 합성 범위), head 56c6a1ebe1af45fe0b275616c84fae7740c799fe / CI 50175432617 SUCCESS, Engine 38 tests OK (llama.cpp 9), Recipe 48 tests OK. 체크 5A PASS: head adc88b76710159f027b81375f4b932c0eb1e70aa / CI 50177385991 SUCCESS, Recipe 48/Engine 38/교차 계약 6 OK. 사용자 승인으로 5B 확장성 보강, 5C 제3 합성 Engine, 5D EA·RC·확장성 P9 이관으로 재배치(전체 6개 유지). 5B-1 구현 후 CI 50178988604 FAILURE(Recipe 48/48, Engine 45/46, 교차 계약 미실행). 5R-0 문서 반영/검토 범위 DONE(정확 CI 50182285806 문서 step 3~5 PASS, 전체 FAIL 유지). 5R-1A 기존 22/29 및 선택 68 blob SAME_BLOB, 등록/Recipe 책임 부분 대조; 신규 Alzeo 23/30 ds4 발견·별도 추적. 5R-1B1/B2 대표 CA01~08 helper/launcher·artifact·서비스 계약 차이 및 기존 시험 자산 대조. 5R-1B3 실제 원본 실행 호출 경계 및 29 target 정적 집합 대조(양방향 누락/추가 0), 기존 회귀 연결. 5R-1C R-02 실제 runner/recipe/registry/Forge/guard 및 R-03 보존 근거·권리 비교 범위 완료(R-03 현재 404/G7/B02 유지). 5R-1 계획용 비교 마감; 5R-2A P1 계약 gap/최소 보강 및 P1.3/1.4 수용 계획 검토 완료(구현 CHANGE_REQUIRED); 5R-2B1 P2/P3 관련 9개 child 계획 검토 완료(44/44 기존 참조 blob 일치); 5R-2B2 P4/P5 관련 9개 child 계획 검토 완료(프로젝트 24/24 및 외부 12/12 참조 blob 일치); 5R-2B3 P6/P7 관련 9개 child 계획 검토 완료(프로젝트 39/39 및 Studio 16/16 참조 blob 일치); 5R-2B4 P8/P9 관련 10개 child 검토 완료(68/72 고정 blob 일치, 4 변경 참조 대조); 전체 5R-2 계획 범위 완료. 5R-3 DONE, 5B-1 PASS(CI 50235248135); 5B-2 DONE(CI 50245164717 SUCCESS), 5B-3 DONE(CI 50246890205 SUCCESS), 5C 구현/CI 대기, 공식 4/6·Merge 보류. 실제 운영 NOT_CERTIFIED.

5R-3 종합 판정: 시험 정정 head 89ee67cabb9c633437a5f643e05d109a02135582, tree 4f8500f609e5e92c139c80d14be9fa6ed937c32e, [CI 50235248135](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50235248135) SUCCESS, policy job 154934598527 step 3~12 SUCCESS. Recipe 48/48, Engine 46/46(기존 실패 method OK), 양 family 교차 계약 6/6, 변경 소스 문법 PASS. 전체 CPU SKIPPED_BY_POLICY, history-evidence/p03-runner-probe skipped, 운영 NOT_CERTIFIED. [근거](plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R3-DISPOSITION.md). 5B-2 한정 READY, 4/6 유지.

5B-2 완료: 구현 head e473dbdc19baac368f7901b6dce264c82db59e96, tree de3ab174dfb46ea276594a70c8f5dbd6a1859df6, [CI 50245164717](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50245164717) SUCCESS, policy job 154966934534 step 3~12 SUCCESS; Recipe 58/58(기존 48+신규 10), Engine 46/46, 교차 계약 6/6, 문법 PASS. history-evidence/p03-runner-probe skipped. [근거](evidence/P1.2/2026-12-18-TRUSTED-FORMAT-HANDLERS.md). 5B-3 한정 READY, 4/6 유지.

5B-3 완료: 구현 head e020a87785ef35d1c184e556bd8aaf7c21e59a78, tree 5bf9ed186883ff51f83967f9c62cbb7f2adb072f, [CI 50246890205](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50246890205) SUCCESS, policy job 154972570508 step 3~12 SUCCESS; Recipe 58/58, Engine 56/56(기존 46+신규 10), 교차 계약 6/6, 문법 PASS. history-evidence/p03-runner-probe skipped. [근거](evidence/P1.2/2026-12-18-NAMESPACED-CAPABILITY-RESOURCE.md). 5C 구현/CI 대기, 4/6 유지.

5C 구현: [근거](evidence/P1.2/2026-12-18-SGLANG-SYNTHETIC-EXTENSION.md). 자체 `sglang-synthetic` native text 및 독립 format/optional profile, 1·2 exact/lifecycle/identity, 10연산. 기존 Core/Engine/Fixture/test 변경 없음. 로컬 Recipe 58/Engine 56/교차 14 PASS(신규 8), exact CI 대기. 4/6 유지.
