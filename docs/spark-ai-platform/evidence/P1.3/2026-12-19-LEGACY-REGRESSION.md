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
