# P1.2 체크 5A — 양 family 교차 계약 smoke

2026-12-18 KST / SOURCE_ONLY / 입력 f25f437a507d8350576ae119579bc5da209fe5e4, CI 50177013620 SUCCESS. 선행 CA03 exact head 56c6a1ebe1af45fe0b275616c84fae7740c799fe / CI 50175432617, Engine 38 및 Recipe 48 OK. [계획](../../plans/P1-core/P1.2-engine-contract/implement_plan.md), [CA02](2026-12-18-VLLM-ADAPTER.md), [CA03](2026-12-18-LLAMACPP-ADAPTER.md), [원 EA/RC](../../plans/P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md).

## 최소 관련 계약 시험
- tests/contract/test_engine_fixture_contract.py: P1.1 unit stub이 아닌 실제 두 family callback을 등록한 별도 합성 policy, reader, fixed clock/deadline/cancel. 기존 engine recipe/byte assets 재사용, 두 family 별도 exact adapter.
- 6 method: 동일 alias/공통 runtime label이어도 recipe/engine/manifest/plan digest 구분, explicit registry 및 wrong family/version, synthetic receipt cross-family STALE 및 synthetic-to-local UNKNOWN; extension/model 교차·artifact mismatch·traversal/pin 거부; discovery ABSENT/UNKNOWN/error/timeout; observation/stop/probe foreign identity, stale/unknown/health-only/cancel/timeout; metrics zero/unknown/malformed/duplicate/stale; 양 family 10개 연산 정상/부정 대표 및 13개 fail-on-call 외부 I/O/프로세스/파일 mutation spy.
- 신규 CI step은 기존 unit 38/Recipe 48 및 모든 필수 검사 유지. 명령 PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -v. 작성 6개 method, 실제 최신 head 실행 PENDING; 로컬 NOT_RUN.
- 이 smoke는 모든 상세 variant, 실제 executor/secret provider/runtime, 독립 collection/containment/timeout 증명을 대신하지 않음. 5B에서 exact log와 source SHA/tree/blob/원 명세 행, EA-01~12 전체 의미 variant 및 P9.1/2 목적지·NOT_RUN·관련 RC/위험/권리·소비 계약 작성. 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED, R-03 UNKNOWN/G7 유지.

## 실제 5A 검증 및 순서 변경
정확 head adc88b76710159f027b81375f4b932c0eb1e70aa, [CI 50177385991](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50177385991) SUCCESS. policy job 154740981116 step 9 Ran 48 tests in 0.249s OK, step 10 Ran 38 tests in 0.272s OK, step 11 Ran 6 tests in 0.168s OK. 필수 step 3~12 SUCCESS, 조건부 두 job skipped. 5A PASS. 원 5B 이관은 사용자 승인에 따라 5D로 이동(원 조건 불변); [5B/5C 확장성](../../plans/P1-core/P1.2-engine-contract/ENGINE-EXTENSIBILITY.md) 선행. 체크 5 미완료.
