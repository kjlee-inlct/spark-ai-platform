# P1 — P0.8-5.1 계획 수용 및 추적

계획 수용 당시 기록: 실제 P1 TODO, 제품 시험 NOT_RUN. 입력 32b30a0daff9f1a521240a16e2666ab4ea91eed2, CI 49660125768 SUCCESS, PR #9 Draft. [상위](implement_plan.md), [공통 규칙](../P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [템플릿](../TEMPLATE.md), [P0.7 시험 원문](../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md), [모듈 원문](../P0.7-p1-scope/P1-MODULE-BOUNDARIES.md). 계획 추적표이며 실제 case manifest/제품 시험 결과 아님.

## 1. 계획 4/4 및 의존 (아래 초기 상태는 역사적 기록)
| Child / 선행 | 상세 계획 / 책임 | 실제 상태 |
|---|---|---|
| P1.1 / P0.8 | [Recipe](P1.1-recipe-schema/implement_plan.md) schema/digest/trust/evidence/provider | DONE, PR #10 MERGED |
| P1.2 / P1.1 | [Engine](P1.2-engine-contract/implement_plan.md) distinct fixtures/typed plans | DONE 6/6 SOURCE_VERIFIED/TEST_DEFERRED; PR #11 MERGED |
| P1.3 / P1.2 | [Legacy](P1.3-lane-adapters/implement_plan.md), [interface](P1.3-lane-adapters/LEGACY-INTERFACES.md) read-only 22/29/8 | IN_PROGRESS 1/6 |
| P1.4 / P1.3 | [Acceptance](P1.4-core-acceptance/implement_plan.md) 29 그룹/다음 Phase 평가 | TODO |
P1 umbrella는 집계, 별도 구현 PR 없음. P1 DONE은 4 child 실제 수용·통합 및 종료 근거 이후. P0.8→P1.1→P1.2→P1.3→P1.4, P1→P2, 기존 예약 branch/PR 유지. 계획 당시 실제 branch 미생성. 현재 실제 상태는 상위 계획/PR 기록 참조.

## 2. 29개 시험 그룹
모든 행 P1.4에서 manifest/핵심 검사·이관 확인, P9.1/2에서 전체 필수 variant 재검증; 상세 정상/부정/회귀·명령·기대값은 소유 child 및 P0.7 원문을 유지. 전부 NOT_RUN.
| ID | 주 책임 | 검증 의미 |
|---|---|---|
| RC-01 | P1.1 | strict envelope/two fixtures |
| RC-02 | P1.1 | canonical golden bytes/hash |
| RC-03 | P1.1 | body change/digest/evidence |
| RC-04 | P1.1 | immutable revision/receipt |
| RC-05 | P1.1 | unknown/duplicate/schema |
| RC-06 | P1.1 | int/range/UTF/NFC |
| RC-07 | P1.1 | explicit pin/no fallback |
| RC-08 | P1.1 | manifest/revision/hash/absence |
| RC-09 | P1.1 | scope/path/env/secret/argv |
| RC-10 | P1.1 | alias/digest/native/default/1m/64 |
| RC-11 | P1.1 | evidence scope/no promotion |
| EA-01 | P1.2 | discover |
| EA-02 | P1.2 | capabilities |
| EA-03 | P1.2 | validate_recipe |
| EA-04 | P1.2 | estimate_resources |
| EA-05 | P1.2 | build_launch_plan |
| EA-06 | P1.2 | observe |
| EA-07 | P1.2 | health |
| EA-08 | P1.2 | generation_probe |
| EA-09 | P1.2 | stop_plan |
| EA-10 | P1.2 | collect_metrics |
| EA-11 | P1.2 | cross-family distinct/invalid |
| EA-12 | P1.2 | real side effects 0 |
| LG-01 | P1.3 | frozen 22/29/8 |
| LG-02 | P1.3 | 18 GPU/1 OCR/3 CPU |
| LG-03 | P1.3 | 9 builtin/root vs 29 |
| LG-04 | P1.3 | reference lanes and IQ3 pin |
| LG-05 | P1.3 | state/port/authority/default |
| LG-06 | P1.4 | receipt mismatch/history preservation |
JS 정적 ID 대조: RC11 + EA12 + LG5 + LG-06 = P0.7 원문 29/29 EXACT(순서 포함), EA-01~10에 대응하는 10연산 고유, EA-11/12 횡단. P1.3의 RC-07/10 및 EA-05/12, P1.4 전체 그룹 책임 유지. 실제 count/exit/실행 결과 미생성.

## 3. 9개 논리 모듈
| P0.7 모듈 | 예정 파일/책임 |
|---|---|
| Recipe parser/validator | P1.1 core/contracts/recipe.py |
| Identity/canonicalization | P1.1 core/contracts/identity.py |
| Artifact/trust boundary | P1.1 identity.py + recipe.py / ArtifactReader |
| Evidence binding | P1.1 core/verification/evidence.py + P1.4 harness |
| Adapter interface/dispatch | P1.2 core/contracts/engine.py + engines/base.py |
| Engine-specific typed plans | P1.2 engines/vllm, engines/llama_cpp adapter.py/extension.py |
| Observation/probe/estimate boundary | P1.2 core/contracts/engine_ports.py + engine.py |
| Legacy mapping/facade | P1.3 core/compatibility/legacy_catalog.py, legacy_profiles.py, legacy_provider.py, legacy_observation.py |
| Acceptance harness | P1.4 tests/p1_acceptance.py + tests/integration/test_p1_core_acceptance.py, test_p1_evidence_acceptance.py |
core/engines root 추가는 P1.1/1.2 해당 역할만 layout 검사에 반영. core는 concrete adapter/registry/UI/tests import 금지, 명시 주입 port 사용. 제품 파일 미생성.

## 4. 교차검토 및 차이 정정
- plan-dependent receipt: P1.1 기본 evidence identity에 plan/generation scope를 구체화하여 P1.2 ExpectedIdentity 및 P1.4 LG-06과 연결. recipe-only scope에는 해당 없음(reason), 누락 wildcard 금지. receipt는 recipe digest와 분리. 실제 signature 후속 검토.
- Family ID: 기존 registry vllm/llamacpp와 package llama_cpp 구분, explicit family/schema extension 등록. GMU generic scaled 0..10000와 vLLM positive 1..10000 구분. native/default/numeric context 별도 typed selection, missing/invalid를 임의 숫자로 강제하지 않음; 64GB profile/class/actual capacity 분리.
- P1.1 stub validators와 P1.2 distinct synthetic fixtures, P1.3 read-only mapping 및 P1.4 통합 재검증 연결. actual pin을 synthetic으로 치환해 실행하는 것이 아님. P1.3 현재 입력의 22/29 target, 8 CA, root/builtin 9/9, 18/1/3 그룹 정적 대조 근거 재사용.
- P08-C02 표시 fallback ≠ observed endpoint, C03 note/prepare는 P1.3 typed observation 및 P3/P7/P8 actual 책임 유지. C01 media/capability는 P1.2/P4, C04 채택 차단 유지.
- P2 estimate/units/freshness, P3 immutable plan/identity/provider/authority, P4 capability/generation, P5 durable registry, P6 evidence/metrics, P7 typed UI, P8 migration. 후속 -5.2~5.8/-6/-7/-8에서 소비 계약 재대조. API 동결이나 P2 READY 아님.

## 5. 위험·권리·계획 종료
[위험·권리](../P0.7-p1-scope/P1-GATES-AND-RISKS.md), [F01/F03/F07](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md), [G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md). SA01-F16 RC-07/LG-03/04, SA01-F25 RC-07/09 EA-03/05/11/12 LG-04, SA04-F10/F14 RC-08 EA-01/04~06/08/10 LG-06. SA08-F05 CLOSED/PASS_SOURCE_ONLY 보존. 직접 위험 4개 및 직접 권리 후보 9개 R01/R05/I01/I02/D02/D05/B01/B03/B08와 R09/B02 G7 등 기존 조건 유지. [보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md) R-03 복원 UNKNOWN/권리 미확인. 실제 제품/fixture/GB10 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.
4 child 및 parent, 예약 ID/의존/branch, 목표·비목표, source anchors, 자료형/API/경로/순서/시험/명령·환경/권리·위험/수용/rollback/재개를 대조. 29/29, 10/10, 9/9 계획 연결, 기존 legacy 근거 유지. 발견한 receipt/ID 경계 보강. P0.8-5.1 DONE(계획 범위); 최신 CI 실패 시 정정. 다음 -5.2 P2.1~2.4 계획. P1 착수 BLOCKED until P0.8 16/16, PR #9 통합, develop CI, READY. P1 실제 수용/P2 READY는 P1.4 미래 책임.

## 2026-12-16 정책 정합화
[구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). 기존 29 ID/10연산/9모듈/4 child 계획 수용 유지. P1.1~1.4 전체 명세/시험 asset 및 핵심 필수 실행 구분 반영; 상세 실행 P9.1/2, 실제 P1 SOURCE_VERIFIED/TEST_DEFERRED 및 P2 READY 평가. 기존 29/29 정적 ID 대조는 실제 시험 PASS가 아니다. P9 실행 이전 NOT_RUN/NOT_CERTIFIED 유지, -5.9/-6/-7/-8 재검토.

2026-12-19 [P1.2 최종 평가](P1.2-engine-contract/FINAL-EVALUATION.md), [EA 이관](P1.2-engine-contract/TRANSFER-AND-CONSUMER-HANDOFF.md). 29 원 그룹/9 모듈 유지; 제3 자체 합성 plugin/format과 110 EA 이관 및 RC 64 참조. P1.3 착수는 실제 통합·CI 후, P1.4 전체 수용 및 P9 미실행.

2026-12-19 실제 P1.4 체크 4 제출: [29/242 의미 추적 및 LG-06 이관](../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md), 10연산·3 합성 family·9 모듈/legacy 22/29/8/9 정적 검증 추가, 이전 원장 보존, P9 NOT_RUN. exact CI 이후 공식 체크 4 마감.

2026-12-19 체크 4 DONE: 실제 CI 50474776421 SUCCESS, 29/242 정적 등록 및 31 integration methods 포함 기존 필수 검증 PASS; P1.4 4/6, 전체 P9 NOT_RUN. [근거](../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md).

2026-12-19 체크 5 DONE(Phase 1 소스 종료 평가, SA-03/07/11, 원본/실패·위험·권리·29/242 이관 대조), P1.4 5/6. 입력 CI 50474900028 SUCCESS(31 integration methods 및 기존 필수 검사); 평가 문서 exact CI 후 체크 6 P2 계획 평가/최종 통합. P9 NOT_RUN, 운영 NOT_CERTIFIED. [P1 종료 평가](../../audits/P1-CLOSURE.md). P1.1~1.3 실제 MERGED, P1.4 5/6, 기존 계획 원문 및 전체 시험 조건 보존.

2026-12-19 체크 6: P2 계획 재평가 PASS(필요 보완 반영); P1/P1.4 산출물 DONE(4/4 child, 6/6, SOURCE_VERIFIED + TEST_DEFERRED). 평가 head `5fd77a54f5d93a8d65b44bc0d3ea7bd9bb224436`, CI [50477061027](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50477061027) SUCCESS, 31 integration + 기존 234+34 methods, HARNESS CLI 2/2; P1.4 최종 문서 head CI/검토·PR #13 merge 및 실제 develop push CI는 별도 gate. P2.1 조건부 READY, P9 NOT_RUN, CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.
[최종 평가](../../audits/P1-CLOSURE.md), [P2 재평가](../P2-resources/P1-TO-P2-READINESS.md).
