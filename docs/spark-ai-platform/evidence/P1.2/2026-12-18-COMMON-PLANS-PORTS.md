# P1.2 체크 2B — 공통 Plan 및 Provider 계약

2026-12-18 KST / SOURCE_ONLY. 입력 853fed1a1d2f226e16efdf72c146062e556e1476 / [CI 50161673418](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50161673418) SUCCESS, policy job 154686028124 step 10 9 tests in 0.005s OK, step 9 Recipe 48 tests in 0.175s OK. [계획](../../plans/P1-core/P1.2-engine-contract/implement_plan.md), [2A](2026-12-18-COMMON-VALUES.md), [ENGINE](../../contracts/ENGINE.md), [P1.1 소비](../../plans/P1-core/P1.1-recipe-schema/TRANSFER-AND-CONSUMER-HANDOFF.md).

## 구현 결정
- engine.py: EngineValidatedRecipe는 P1.1 parser에 canonical envelope를 재입력하고 선언/manifest를 대조한다. trusted family validator 주입 필요. LaunchPlan schema v1은 immutable symbolic argv, scoped read-only mounts, env/secret reference/port/policy 및 artifact manifest digest/count/bytes를 canonical hash로 묶는다. SYNTHETIC/loopback만 허용, shell/credential flag 금지. 공통 helper의 token 구문/flag allowlist는 family별 exact token sequence 검증을 대체하지 않는다. 실제 family builder는 체크 3/4. ArtifactCheck는 주입 reader 결과일 뿐 서명된 증거, 권리, TOCTOU, 실행 허가가 아니다.
- StopPlan은 exact generation + fresh observation에서만 생성하며 stop 실행 없음. HealthEvidence/GenerationEvidence 분리, synthetic JSON shape 검증, 출력 text 미보존. MetricSample typed unit/unknown ≠ zero, 정수 단위만 사용. 실제 protocol/metrics 확장 P4/P6.
- engine_ports.py: 기존 Clock.sample() 유지, DiscoveryReader/MetricReader 추가, EngineAdapter 10연산 Protocol. clock/max_age_ns 등 호출자가 명시하는 signature로 구체화, 기존 10연산과 책임 유지.
- engines/base.py: injected provider 호출 전후 deadline/cancel, clock regression, exact identity 및 freshness, malformed Result/response 거부, provider exception 원문 미노출. 동기 provider 자체 bounded 반환 책임: 강제 interrupt/실제 I/O는 이 단계에 없음. discovery/observe/health/generation/metrics helper 제공.
- test_engine_plans_ports.py 12 method 작성(2A 9 + 2B 12 = 21 예상), 기존 Recipe 48 및 필수 CI 유지. EA-01/05/06/07/08/09/10/11/12 대표 공통 경계 시험. 실제 2B 결과 PENDING, 로컬 NOT_RUN, full EA/RC P9 이관 및 양 family 구현 후 검증은 후속.

체크 2는 exact CI 및 count/관련 오류 검증 후에만 완료. 다음 체크 3 vLLM independent validator/builder/fixture. 운영 NOT_CERTIFIED, 전체 CPU SKIPPED_BY_POLICY, 실제 GB10/외부 권리/실행 NOT_RUN.

## 실제 2B 실행 결과 및 수용

정확 head 04e947c1c41a8666fdabd470d5d99cedf66628de, [platform-ci 50171634829](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50171634829) completed SUCCESS. policy job 154720928570 step 10: Ran 21 tests in 0.044s / OK (2A 9 + 2B 12, fail/error/skip 0); step 9: Ran 48 tests in 0.192s / OK. 필수 step 3~11 모두 SUCCESS, 조건부 history-evidence/p03-runner-probe skipped. 전체 CPU SKIPPED_BY_POLICY, 로컬 별도 실행 NOT_RUN. 2B 공통 계약 범위 수용, 체크 2 DONE. 신규 family 구현/fixture 및 EA/RC 전체는 아직 수용 아님. 다음 체크 3 vLLM, 실제 provider/실행/운영 권한 없음. Plan helper의 trusted family argv 의미 검증과 provider 자체 bounded 반환 책임은 명시 제한으로 유지.
