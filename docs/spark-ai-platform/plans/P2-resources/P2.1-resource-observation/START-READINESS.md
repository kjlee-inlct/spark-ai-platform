# P2.1 — 착수 입력 및 선행 통합 검증

2026-12-19 KST / SOURCE_ONLY / 준비 0/5 (실제 체크 1 미완료). [상위](../implement_plan.md), [개별 계획](implement_plan.md), [P1→P2 7기준 재평가](../P1-TO-P2-READINESS.md), [관측 계약](OBSERVATION-CONTRACT.md), [P2 계획 수용](../P2-PLAN-ACCEPTANCE.md).

## 1. 실측 Git·CI 게이트 (READY)
P1/P1.4 DONE 4/4·6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #13 MERGED, 최종 head `3dabd44f1915f3802c4427c09845b5f2086f40b9` / [PR CI 50480457305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480457305) SUCCESS; develop `63c20c902e263d1190c127bb3590768b971745fa`, tree `cd740e817e6c65edf1fd340e0e1644928c4f2f43`, [push CI 50480555464](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480555464) SUCCESS, policy job 155761491853. 실제 checkout/tree/base exact; 필수 검사·31 integration methods·HARNESS CLI 2/2 (4 assertions, 12 spy/0 attempts) SUCCESS. P2.1 READY/IN_PROGRESS 0/5, 신규 구현·관측·시험 NOT_RUN; P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.
- PR #13 최종 평가 입력 `5fd77a54f5d93a8d65b44bc0d3ea7bd9bb224436`, [CI 50477061027](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50477061027) SUCCESS. 마지막 변경 23 Markdown exact; 전체 PR 47 files, 37 Markdown, workflow 1 및 신규 test/fixture/ledger 9, 제품 변경·삭제 0. 최종 head 앞 12/뒤 0, review 제출/스레드 0/0, 충돌 없음.
- PR CI job 155761178242 실제 checkout `7927e87c45d805055be1db3759814a103a0ea0b1`, 최종 tree exact, HARNESS run `37b938ececbf4b9fb5e5f349bdf6f284`. 실제 merge SHA `63c20c902e263d1190c127bb3590768b971745fa`, compare develop identical, push CI 실제 run `bbd5a6bdc67c4697aba6292210b08bb1` tree exact, base `e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5`, Python 3.12.3 Linux. 모든 policy steps SUCCESS; 선택 job 2개 SKIPPED.
- 실제 refs/PR 검색 P2.1 정확 예약 이름 0/0 확인 후 `feat/p2.1-resource-observation`를 위 develop exact에서 생성. base develop, 착수 문서 commit 후 실제 PR #14 Draft 생성. P2.2~4 브랜치/PR 미생성.

## 2. 최초 순서 및 미완료
- P2.1 체크 1: 최신 source/권리/F02/F11/SA-04/05 및 P1 타입·error/identity 계약 대조. 22/22 pin(14 고유) 전체 P2 재평가 완료, P2.1 소스 및 호출 흐름 상세 검토는 아직 미완료. 기존 lanes/boxmem.py, engine-preflight.sh, flash-ats-check.sh, dashboard/cockpit.py/lifecycle.py, launch template 및 문서 원본을 분석. 관련 기존 test 부작용 분리와 실제 실행 범위 확인. 새로운 독립 probe에 앞서 기존 관측 함수/CLI/파서 활용 판단.
- P2.1 RO-01~08: read-only source/budget/typed units·unknown/partial/time/boot/ownership 및 protected external. P1 SampleTime/freshness/ExpectedIdentity, Clock/Deadline/CancellationToken, common ResultStatus 재사용; domain/총 budget/최대 5s, 실제 owner 발급 금지. 구현은 체크 1 수용, 최신 CI/권리 확인 후. 
- P2 39 원 그룹 및 23 위험 보존, 실제 P1 29/242 이관과 별도. R01/R02 동일 비교, R03 UNKNOWN/G7/B02; F02/F11 권리 및 G1~8 유지. 신규 product·fixture/test NOT_RUN, 실제 GPU/model/engine/probe/service 실행/배포/삭제/외부 포팅 미승인. 이전 FAIL 불변.
- 다음 세션: 원격 refs/PR/CI와 [CURRENT](../../../workflow/CURRENT.md) 재확인, 체크 1부터 순차적으로 영구 근거 추가. 체크를 통과할 때만 체크박스를 채운다.

2026-12-19 PR #14 Draft 실제 생성, 최초 착수 head `8a671cc29f699e11e4637ae30b0aacc9cd346465`, tree `1009956dc085fe975c1ed579eacb3a876d8799ec`, 17/17 Markdown 원격 내용 exact, 선행 원문 5/5 blob exact, ahead 1/behind 0. [최초 착수 CI 50480838151](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480838151) SUCCESS, policy job 155762342250, 실제 checkout/tree exact 및 필수 steps, HARNESS CLI 2/2 PASS. 0/5 준비 상태 유지; 최신 head의 필수 CI 확인 후 체크 1 착수.
