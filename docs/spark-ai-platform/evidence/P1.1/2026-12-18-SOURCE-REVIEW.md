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

## 2026-12-18 — 5B 원격 시험 및 원본·계약 대조

검토한 구현 head 8ea0fea6eb925451bcfa0beafa83a7d53384e795, tree aeb263826343405d4467be1b8e6d64da1bbfedc8; [CI 50089669007](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50089669007) SUCCESS, policy job 154432138548 step 9, 실제 log Ran 48 tests in 0.243s / OK, 신규 5개 method 전부 ok, 이전 43개 모두 재실행. 기존 L0 문서/경로, L1 변경 소스 문법, 정책/layout/inventory, step 8 명시 revision 회귀(15 refusal cases/valid/omitted) SUCCESS. L2 및 좁은 L3 cross-contract smoke(합성 두 엔진만) PASS. 선택 2 jobs skipped 조건부, 전체 L4 CPU SKIPPED_BY_POLICY, 실제 provider/GB10/engine/권리 NOT_RUN. Runner Ubuntu 24.04 image 20261129.29.1; 상세 Python 버전/독립 raw log hash 미확보, local checkout 실행 NOT_RUN.

- 변경 범위 재대조: develop c2dec65c7f8aafb47badaa0d9eb4407be21effdd 대비 11 ahead / 0 behind, 44 files, 삭제 0, 승인 범위 밖 경로 0. 마지막 수정은 identity.py, 2 test files, 4 문서(7 files). 기존 installer/lanes/dashboard/systemd 및 CI 기존 단계 보존. 신규 source 의존은 recipe → stdlib, identity → recipe/stdlib, provider → identity/recipe, evidence → identity/stdlib; 제품 adapter/runtime 또는 test module 역의존 없음. 수정된 Reader contract의 반환 stream cleanup 소유권을 소비 계약에 추가.
- 고정 원본 3/3 직접 재조회 및 blob 일치: systemd/qwen38-flash-local.service.template L77–120 b99527a37efde5ff4ab83863289b876ca0ed0b90, lanes/install-flash-unsloth.sh L99–139 679fd52e4d775f73f0c9afb18c3fc5a1b885e236, dashboard/recipes.py L351–445 8b76892e26c1f36a56c33ddb992df54b184cc5cb. PLE/secret/structured args, GGUF four-part+draft exact hash, legacy tag/float/native semantics 차이 확인. 실제 값/모델/실행은 사용하지 않음. 기존 R-02 reference/권리 및 R-03 UNKNOWN/G7는 기존 착수 근거를 유지하며 이번 외부 원격 재조회는 수행하지 않음.
- 계약 3/3 exact: RECIPE 2af5c5dc347e84b7877a006097eb44e5e5d3d1d5, ENGINE 3b3730d7a2f769f0ff7e6131a43921cfdd606d4b, ADR-0003 9b0230bcb4be1622dd5a2ef4fed70398b745f1c8. F01/F07의 P1.1 독립 strict input/identity/receipt 경계만 반영. SA-03/07/11 원문과 기존 GAP 보존 및 새 결과 링크. native/default, engine-specific extension/argument, non-text/mmproj 및 legacy 22 Lane/29 target의 실제 지원은 P1.2/P1.3/P1.4의 계약/호환 책임으로 남고 현재 두 fixture에서 지원 인증하지 않음. actual path/TOCTOU/rights P2/P5, atomic registry P5, readiness/evidence authority P3/P6/P9. 기존 87 REVIEW/NOT_RUN 및 SA08-F05 한정 CLOSED/PASS_SOURCE_ONLY 유지.
- RV01/RV02 수정된 identity.py blob 07b111cb84d84f4f9052e59c50bb1d9c6f5c968d (L283–298, L326–391), 새 test_recipe_identity.py blob 89e0c74eb3ce99e11d4519968d0d7f1116a43a2f, test_recipe_contract_chain.py blob 7bd7947fff9b84e5e30b0222ff9ed99833c1d79e. 새 5개 관련 시험 PASS, 실제 provider resource lifecycle 검증으로 승격하지 않음. 기존 43개 기록/원장 64 variant 불변; [새 실행 보충 원장](../../../../tests/manifest/p9/p1.1-rc-review-receipt.json)으로 48개 method identity 및 RC-03/04/08/09/11의 대표 연결을 추가. 원 P9 전부 NOT_RUN. 체크 5 수용 범위에서 추가 차단 결함은 확인되지 않았으며 최종 문서 head CI 및 체크 6 review/merge 필요.
