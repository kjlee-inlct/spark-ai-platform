# P1.1 — 체크 5 소스 검토 (5A)

2026-12-18 KST, SOURCE_ONLY. 입력 337499605e9971c3ea3ba94dccd89cc621b67ef5, tree a3745c50095460887e65ea13c4b620757f880449, CI 50088184165 SUCCESS. [계획](../../plans/P1-core/P1.1-recipe-schema/implement_plan.md), [이관 및 소비 계약](../../plans/P1-core/P1.1-recipe-schema/TRANSFER-AND-CONSUMER-HANDOFF.md).

## 검토 범위와 발견 결함
develop c2dec65c7f8aafb47badaa0d9eb4407be21effdd 대비 10 commits ahead/0 behind, 42 changed files. 기존 lanes/dashboard/systemd/installer/runtime 경로 변경 없음. core 신규 7 files, tests layout에 core root, platform-ci에 Recipe test step 추가(기존 step 제거 없음), 자체 합성 fixture/단위시험/원장 및 문서. 소스 4개 주요 모듈과 Reader/단위시험/workflow/layout 직접 재조회.

| ID | 결함 및 영향 | 수정 및 시험 |
|---|---|---|
| P1.1-RV01 | ArtifactRead를 반환한 reader가 이미 resource를 획득했는데 status 또는 observed identity 불일치 시 기존 stream=None인 채 finally에 진입, chunks.close 누락. iter() 실패도 동일. | 상태 검사 전 chunks 참조만 확보, identity 수용 전 iteration 금지, 별도 iterator와 chunks를 각각 최대 한 번 정리. test_reader_cleanup_before_iteration, test_reader_iter_failure_still_closes_source. |
| P1.1-RV02 | close 속성 접근이 try 외부여서 예외가 raw로 전파될 수 있으며 다른 resource 정리를 막을 수 있음. | 각 cleanup getattr/call을 안전하게 감싸고 다른 정리 시도 유지, 실패 시 FAILED/ARTIFACT_READER_CLOSE_FAILED 및 안전 메시지. test_reader_distinct_resources_and_cleanup_error. |

수정 전 원격 코드에서 확인한 정적 결함이며 수정 전 별도 실패 실행은 NOT_RUN. 실제 device/file provider의 leak/TOCTOU 재현이나 운영 장애 입증은 아님. 반환 전/잘못된 response type은 trusted reader 책임, unopened generator의 body 진입에 resource release를 의존하지 않도록 port 명시. 기존 status/hash/size/manifest 거부 및 no-fallback 의미 보존. 결함을 P9로 미루지 않고 현재 PR에서 정정.

## 추가 좁은 계약 시험
tests/unit/test_recipe_contract_chain.py 2 method: 양 synthetic fixture에 parse→scoped byte check→recipe evidence expectation/match→artifact 변경 시 digest/old check 불일치 및 byte verification INVALID, old receipt STALE, same revision BLOCKED, new revision candidate도 무결성 검증 불가. synthetic→local receipt 승격 금지. 선언 digest mismatch no value 및 no-I/O spies. 실제 runtime/adapter/provider 통합 아님. 기존 discover selector가 5개 신규 시험을 수집하도록 파일명 유지; workflow 변경 없음. 실행 명령 PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v. 기대 48 tests OK; 신규 exact CI 확인 전 NOT_RUN. L0/L1/기존 회귀 유지.

## 다음
5A CI/log 및 수정 검토 후 5B SA-03/07/11, 원본 3개 고정 blob 및 기존 계약/권리·위험 추적, 이관 원장과 새 test identity 및 historical PASS 분리 갱신. 체크 5 완료 전 6 진입 금지. 4/6 유지. R-03 UNKNOWN/G7, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.
