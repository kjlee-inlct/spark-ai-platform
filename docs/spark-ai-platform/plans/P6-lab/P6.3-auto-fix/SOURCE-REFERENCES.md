# P6.3 — 원본 코드 및 원본 분석 근거

P0.8-6 부분 F / 입력 bfd1c571c30edfc0deca48d5623e4d9523d45aba, CI 49925892137 SUCCESS. SOURCE_ONLY, 실제 구현·시험 NOT_RUN. [개별 계획](implement_plan.md), [전수 기준](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). 책임 F09, AF-01~22. read-only diagnosis and typed proposal, exact scope/rights, no effect/retry/activation.

## R-01 계승 및 비교 원본
A = Alzeo 계승 d4d82c196e378133670f1c8825537845974c0ce5, B = 비교 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D = project 입력 bfd1c571c30edfc0deca48d5623e4d9523d45aba. 비절단 tree 3개 대조; -5.6 기존 직접 조회 및 SA 본문 근거 재사용, 이번 전수 본문 재감사/실행 아님. SAME_BLOB은 identity만 의미. 아래 시험 prefix는 해당 child 원 명세/수용표와 함께 추적.
| A 원본 / blob | D 계승 / B 비교 | 요구·시험 |
|---|---|---|
| [tools/extras/opencode/auto-continue.js](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tools/extras/opencode/auto-continue.js#L13-L77) / `489db43ad0b975beacc9d7d8a530e6d62a78efa9` | [tools/extras/opencode/auto-continue.js](https://github.com/kjlee-inlct/spark-ai-platform/blob/bfd1c571c30edfc0deca48d5623e4d9523d45aba/tools/extras/opencode/auto-continue.js#L13-L77) / [tools/extras/opencode/auto-continue.js](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/tools/extras/opencode/auto-continue.js#L13-L77) / SAME_BLOB | EV/AF/LA: throttle/budget/relaunch, L153~209 error/compaction/idle; explicit scope/terminal proof, no auto resume. |
| [tests/test_engine_health_no_generation.py](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_engine_health_no_generation.py) / `36d185de832c1a444cc2693a27faf42fb4f94951` | [tests/test_engine_health_no_generation.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/bfd1c571c30edfc0deca48d5623e4d9523d45aba/tests/test_engine_health_no_generation.py) / [tests/test_engine_health_no_generation.py](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/tests/test_engine_health_no_generation.py) / SAME_BLOB | AF/LA: whole file existing static SGLang health-no-generation guard; no new support. |


## R-02 Studio 고정 원본 — REFERENCE / INDEPENDENT
고정 6062680394b43e487a175c55c877350929fad2b6, 비절단 tree blob 일치. 기존 -5.6 직접 조회 범위 재사용(이번 본문 재조회 아님). 프로젝트 동일 구현 없음/대응 미확정.
| 원본 / blob | 관련 계약·차이 |
|---|---|
| [agents.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py#L336-L463) / `d73223a4f09c68549261da63eb4dbb8be3a8e75f` | EV/AF/OP: L289~409 detection, L563~620 context, L676~797 JSON/fallback, L96~125/161~180/220~241 tuning hints; explicit provider/strict parse, no permission bypass or defaults. |
| [server.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/server.py#L1634-L1790) / `0c79b978202f13e216a42eb00d53d4166e4c2152` | AF/OP: auto-fix loop; L1778~2015 optimize/upsert/start/stop/restore, no READY proof; proposal-only, no direct effects. |
| [doctor.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/doctor.py#L1-L160) / `153ffa341b0bfc8ab6ee76fb391c364ce7261ada` | AF: health/host probes; existing scoped receipts only. |
| [recipe_guard.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recipe_guard.py#L121-L204) / `9c456d049c6d5433087a1841afff50ec49357f18` | AF/OP: snapshot/prune/overwrite; P5 immutable prior ref/new epoch, no prune. |
| [tests/test_agents_auth.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/tests/test_agents_auth.py#L1-L114) / `5007fb61451b18ca8030bb2bb77040618d03dbbe` | AF: mocked identity/no token leak; no login/token acquisition. |
[agents.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/agents.py#L676-L797), [tools/extras/opencode/auto-continue.js](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tools/extras/opencode/auto-continue.js#L153-L209): 기존 -5.6 부분 C의 proposal/auto-resume 경계. AF-03/05/08/13~16/19/20 및 AF-12/17/18/21/22 (SA09-F08/SA08-F02).

[R-02 root/license](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md), [dependency audit](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md). R04/R06/R07 및 I02 조건부/독립. Studio source·test fixture·dataset·runner·agent/provider 권리 별개. 실제 CLI/SDK/binary/model/corpus dependency 및 exact release/digest 미승인. 코드/데이터/수치 기본값 채택 없음.

## R-03 — 직접 대응 원본 없음 / 역사적 비교
[C-08](../../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C-09](../../../research/comparisons/BENCHMARK-COMPARISON.md), [R-03](../../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md): admission/자원/recipe 중심, 동등한 Lab/Auto-Fix/Optimizer 구현 미확인. 본 Task의 직접 대응 source INDEPENDENT/N/A(동일 원본 확인되지 않음), 과거 P2/P3/P5 자원·lease·recipe 근거만 해당 계약으로 이관. P1~P5 공개 contents/tree 404 기록 유지, 이번 별도 R-03 Lab source 추정·재조회 없음. G7/R09/B02 및 복원 UNKNOWN 그대로; source 복사/채택 없음.

## 분석·계약·시험·권리
- [SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md) F02 부분 skip/rc0≠전체 PASS; F05 기존 CLOSED/PASS_SOURCE_ONLY 범위만. [SA-09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md) F08 agent resume/load approval, P7 공동 책임. [SA-10](../../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md) source/corpus/runner/asset provenance.
- [R-01](../../../research/repositories/ALZEO-ANALYSIS.md), [R-02](../../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [C-08](../../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C-09](../../../research/comparisons/BENCHMARK-COMPARISON.md), [D-02](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [D-03](../../../research/decisions/SOURCE-REUSE-CANDIDATES.md): historical measurements/heuristics ≠ actual evidence.
- [RECIPE](../../../contracts/RECIPE.md), [ENGINE](../../../contracts/ENGINE.md), [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [GATEWAY](../../../contracts/GATEWAY.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [P3](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P4](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [P5](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P6 104 그룹](../P6-PLAN-ACCEPTANCE.md), [2 위험](../P6-RISK-TRACE.md). 원 owner-qualified ID/variant/합격 조건, P9.1/2 및 별도 승인 P9.3~6 유지.
- [권리 G1~8](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [보존 상태](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [고지](../../../THIRD-PARTY-LICENSES.md). F08 R04/R06/R07/I02/D03/D04/D05 및 B04/B06/B07/B08, F09 R07/I02/D03/B06 원 G1/G2/G4/G5/G6/G8 유지. 실제 권리/실행 미승인, P5 YAML 제한 유지. P3만 execution/admission, P5만 승인된 publication/activation, P6 proposal-only 및 isolated fake initial scope. P7 typed read/intents, P8/P9 실제 승인 별도.

## 상태
LINKED_WITH_LIMITATIONS. 신규 harness/proposal/measurement contract는 INDEPENDENT/N/A 동일 upstream 구현. 기존 원본은 REFERENCE/계승 회귀 근거이며 실제 채택 판단 아님. -7 전수 의미·줄/variant/권리 검증. 제품/fixture/GB10/실제 agent·benchmark NOT_RUN, 운영 NOT_CERTIFIED.
