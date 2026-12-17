# P1.2 체크 2A — 공통 값 및 주입 경계

2026-12-18 KST / SOURCE_ONLY / 부분 구현. 입력 f2d8f444b00c14512471b95dd19b6dc295870e67, platform-ci 50159193579 SUCCESS. [계획](../../plans/P1-core/P1.2-engine-contract/implement_plan.md), [착수](../../plans/P1-core/P1.2-engine-contract/START-READINESS.md), [ENGINE](../../contracts/ENGINE.md).

- EngineDescriptor: P1.1 engine canonical hash와 동일, image/native union, 선언은 존재나 권한이 아님. CapabilityMatrix 9개 exact 항목, UNKNOWN/UNSUPPORTED 명시.
- ExpectedIdentity: plan 이전과 generation 완전 binding 구분, exact mismatch STALE. SampleTime: UTC 기록, same-domain monotonic freshness, 미래/타 domain UNKNOWN. ResourceEstimate: unit/type/provenance/unknown ≠ zero, admission 아님. Observation: exact generation+fresh PRESENT만 current_owned 반환, stop 권한 아님.
- Deadline 1s 기본 후보/5s 상한, request 4 KiB/response 64 KiB/max tokens 16, health empty prompt와 generation 분리. Clock.sample()으로 UTC/monotonic/domain을 함께 받도록 제안 signature 구체화. provider 자체 bounded 반환 책임, 호출 전후 guard는 2B. 실제 transport 없음.
- AdapterRegistry: 명시 family/version 선택, 중복/미등록 거부, dynamic import/fallback 없음. 2B EngineAdapter Protocol과 결합할 예정. family별 validation 및 argv 생성은 체크 3/4.
- 시험: tests/unit/test_engine_contract.py의 9 method, EA-02/04/06/11/12 일부 대표. 명령 PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -v. 기존 Recipe 시험 및 안전/경로/문법 검사 유지. 신규 실제 CI 실행 결과 미확인(PENDING); 로컬 실행 NOT_RUN. 9는 작성한 method 수이지 실행 수 아님. 전체 원 EA 및 RC 이관/검증은 후속.

다음 2B: immutable LaunchPlan/StopPlan과 exact artifact manifest binding, typed health/generation/metric, bounded provider 전후 검사 및 10연산 Protocol. 체크 2 미체크. 실제 GPU/운영/권리 미변경, R-03 UNKNOWN/G7, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.

2026-12-18 실제 2A CI 50161673418 SUCCESS, 정확 head 853fed1a1d2f226e16efdf72c146062e556e1476, policy job 154686028124 step 10 Ran 9 tests in 0.005s, 9 method OK, step 9 Recipe 48 tests in 0.175s OK. 기존 필수 검사 성공. 2A 범위 수용, 전체 체크 2는 2B 검증까지 미체크.
