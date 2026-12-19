# P1.3 체크 5 — 기존 회귀 및 교차 계약 검증

상태 IMPLEMENTED / 로컬 관련 시험 PASS / exact PR CI PENDING / 전체 P9 NOT_RUN. SOURCE_ONLY. 입력 head `c7256734859025829fe57d9737523fa62e193734`, tree `8767b37079898d1fcc9f8d0aa2b356661bdbc97b`, [CI 50449192095](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50449192095) SUCCESS, 196 methods, PR #12 Draft. develop 103a56670a436a339d0247bfe6af5f758fbdd4b0, ahead 8/behind 0. [계획](../../plans/P1-core/P1.3-lane-adapters/implement_plan.md), [체크 4](2026-12-19-LEGACY-OBSERVATION.md).

## 착수 입력 및 변경 범위
- 실제 recursive tree 1482 entries, truncated=false. [고정 pin 표](../../plans/P1-core/P1.3-lane-adapters/START-READINESS-SOURCE-PINS.md) 51/51 rows 및 profile 7/7 blob exact. R-01 main 37081f5b4265170dd3fa0aa1a47d9a1c8ec49090, R-02 main 6062680394b43e487a175c55c877350929fad2b6 동일, R-03 HTTP 404 UNKNOWN/G7/B02. 신규 포팅 NONE. 보존/복원 UNKNOWN/NOT_RUN 유지.
- 신규 [test_legacy_compatibility.py](../../../../tests/contract/test_legacy_compatibility.py) 3 methods: 실제 고정 Catalog→Profile→합성 Recipe→artifact receipt→Engine plugin→SYNTHETIC Plan→주입 관측. 5 fixtures, declared port와 다른 synthetic port, 동일 port Q4/IQ3 및 Stock/Flash cross identity 거부, unbound plan 및 4 side-lane target 거부, no-effect spies. 생성된 fake binding은 실제 lease/소유권 아님. 기존 제품/test/fixtures 변경 없음.
- 기존 [test_lane_registry.py](../../../../tests/test_lane_registry.py) blob 875251e11333786589b94d1f236deafc9a4a88c6의 35 method를 경량 CI에 추가한다. 기존 시험 L42~54 순수 module load, L566~585 AST subset compile 및 provider main JSON 출력, L1306~1320 provider 합성 인자(`/k`, loopback URL 문자열), L1437/1455 target mapping; 호출 대상 lane_registry/boxmem/dashboard engines/test_lane_lists_whole/layout 및 10 provider script 본문 대조. 기존 oc-qwen4 provider의 OC_MAJOR 1 default를 명시해 분기 통제. 실제 컨테이너·systemd·network 실행 없음; repo read-only, CI isolated runner, `PYTHONDONTWRITEBYTECODE=1 OC_MAJOR=1 timeout 120s python3 tests/test_lane_registry.py`. 기존 CI 경량 경로 및 trigger 보존. 다른 기존 tests/test_layout.py, tests/test_boxmem.py, tests/test_patch_yarn.py, tests/test_patch_kv.py, tests/test_platform_ci.py는 동일 CI 기존 단계 유지. 실제 기존 시험 실패는 원인 정정 전 차단.

## 로컬 관련 시험 (SOURCE_ONLY)
Windows Python 3.13.15, GitHub connector exact ref에서 받아 고정된 83 files (2 golden 원문 무개행 복원 후 exact blob) 및 신규 test 1, PYTHONDONTWRITEBYTECODE=1, suite timeout 120s. 직접 GitHub clone 및 Linux 환경은 사용 불가; exact Linux 원격 CI에서 기존 시험 포함 검증 예정.

| 명령 (repo-relative) | 실제 결과 |
|---|---|
| python -m unittest discover -s tests/unit -p 'test_recipe*.py' -q | 58/58, exit 0 |
| python -m unittest discover -s tests/unit -p 'test_engine*.py' -q | 56/56, exit 0 |
| python -m unittest discover -s tests/contract -p 'test_engine*.py' -q | 14/14, exit 0 |
| python -m unittest discover -s tests/unit -p 'test_legacy*.py' -q | 44/44, exit 0 |
| python -m unittest discover -s tests/contract -p 'test_legacy*.py' -q | 12/12(기존 9+신규 3), exit 0 |
합계 184 methods, 신규 test local blob `39df4f66deb6154469be31c8691b7d4f7d524295`. 원격 CI의 신규 Lane registry 및 기존 회귀 결과는 아직 PENDING. P9 semantic variants/원장/실행별 count는 다르며 LG-06은 P1.4 책임. 실제 P08-C02/C03, 실제 엔진/GB10 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.

## 원격 관련 회귀 결과 및 체크 5 판정 (2026-12-19)
구현 head `11d9018b2ee7d209a862bd0b21e16bced969ec7e`, tree `425244730696488bba53599702caa9e09b238237`, [CI 50450965294](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50450965294) SUCCESS; policy job 155668773702 step 3~16 SUCCESS. 실제 checkout `47244e99c2a6b2c85ee60264443f0be0ce8d1ac9`, tree 및 develop/head 부모 exact.

| suite | 실제 method PASS |
|---|---:|
| Recipe / Engine / Engine 교차 계약 | 58 / 56 / 14 |
| Legacy unit / contract | 44 / 12 |
| Lane Registry / boxmem | 35 / 15 |
| 주요 합계 | 234 |
| 정책 / layout / 인벤토리 / KV 기존 회귀(별도) | 6 / 8 / 5 / 15 |
총 unittest 268 methods OK, SA08-F05 15 refusal cases 및 valid/omitted revision 별도 PASS, 문법/문서/고정 인벤토리 성공. 조건부 history-evidence/p03-runner-probe SKIPPED. 실제 CI checkout tree/부모와 구현 head 일치. develop 대비 ahead 9/behind 0, 44 paths, 기존 파일 수정은 문서 및 CI만; 신규 5 core, 5 test, 8 fixture, 삭제 0. 실제 기존 runtime/installer/client/unit 변경 0. 로컬 184와 CI 234 중복 합산 금지.

[이관](../../plans/P1-core/P1.3-lane-adapters/TRANSFER-AND-CONSUMER-HANDOFF.md): LG-01~05 5/47(33+14), original P0.7 5행/child 5행 exact, 47 unique qualified keys, 37 related RC/EA variant IDs exact reference-only(9+28), 기존 11/64 및 12/110 원장 불변, 원 fixture/source/시험 pin exact. JSON index + 5 shards, all NOT_RUN, selector/argv 미확정, 실제 실행 P9. 정적 검증 PASS(구조/ID/route/source & fixture/test refs/receipt), 이후 P9 schema/runner/독립 수집 및 per-case timeout 검증 별도. LG-06 P1.4.

체크 5 DONE(최소 회귀+이관), P1.3 5/6. 마감 문서/원장 CI 재확인 및 체크 6 최종 SA/수용·통합 판단 남음. 전체 CPU SKIPPED_BY_POLICY, 실제 GB10/운영 NOT_CERTIFIED, P08-C02/C03 actual 미해결, R03 UNKNOWN.

## 체크 5 마감 exact CI 확인
평가 head `534dd2da7598d59a32da618740e7f34a10f5d6e8`, tree `8d29863993103a685657c0fa35075d35faff695c`, [CI 50451501706](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451501706) SUCCESS, policy job 155670466709, 실제 checkout `0f4439ee56db2c3eea4397fc56706a89915336e0`, tree 및 develop/head 부모 exact. step 3~16 SUCCESS, 주요 234 + 별도 34 methods OK, SA08-F05 guard PASS. 원장/문서 20개 blob exact, 기존 RC/EA 9 blobs 및 나머지 source/test 불변. [최종 평가](../../plans/P1-core/P1.3-lane-adapters/FINAL-EVALUATION.md)에서 체크 6 판정. P9 NOT_RUN.

수량 정정(최종 tree 직접 대조): 체크 5 제출 당시 신규 fixture는 9개(5 Recipe, IQ3 bytes, fixture-bindings, inventory, profile-pins)이며 위 8 표기는 산술 오기. 실제 검증 내용/총 시험 수/44 paths/삭제 0 불변.
