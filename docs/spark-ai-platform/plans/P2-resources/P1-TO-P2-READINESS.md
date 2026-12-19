# P1 → P2 실제 소스 기반 착수 재평가

2026-12-19 KST / SOURCE_ONLY / P1.4 체크 6. **계획 재평가 PASS(보완 반영), 구현 TODO/NOT_RUN. P2.1 조건부 READY: 이 PR 최종 exact head 필수 CI·검토·merge 및 실제 develop push CI SUCCESS 이후만 착수.** [P1 종료 평가](../../audits/P1-CLOSURE.md), [P2 추적](P2-PLAN-ACCEPTANCE.md), [자율 개발](../../workflow/AUTONOMOUS-DEVELOPMENT.md), [원본 계승](../../research/README.md).

## 1. 고정 입력 및 선행 수용
- PR #13 평가 head `5fd77a54f5d93a8d65b44bc0d3ea7bd9bb224436`, tree `0d4b2b4ce8d30bd15a2c42e7e7a485f12e79ed87`, develop `e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5`, tree `43a34cc7fd20f1d6b3cd0e0856f92295c6521e04`. [CI 50477061027](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50477061027) SUCCESS, job 155750719887, 실제 checkout 818b1e8707a354620a24c618b134933c35e7ca32 tree exact. 31 integration methods, 기존 234+34 methods, HARNESS 2/2(4 assertions, 12 spy observations, 0 attempts), SA08-F05 guard PASS. P1.1~3 이미 PR #10~12 MERGED 및 통합 CI SUCCESS.
- P1.4 평가 diff: ahead 11/behind 0, merge-base exact, 37 paths(27 Markdown, workflow 수정 1, 신규 test/fixture/ledger 9); 제품 변경 및 삭제 없음. 리뷰 제출/스레드 0/0, 요청 reviewer 없음, mergeable true(평가 시점); 최종 문서 head에서 다시 검토. 29 원 그룹/242 의미 variant(197 P9.1/45 P9.2), 전체 P9 NOT_RUN, CPU 전체 SKIPPED_BY_POLICY, 실기 NOT_CERTIFIED.
- 기존 P2 plan blob(평가 전): 상위 16a3acd30ae6ee9485490aff96819069e689d25f, P2.1 8e49afd293dbdd934464a2c268316d337f5ea22e, P2.2 ed0e81e72686eb5e57473fcf50f3f6b9e0638baf, P2.3 cf889be7f53867634864207c3419a9ed3ec51162, P2.4 165033a6a3c9b75a0fae0f2cad5e6d1fa78f80d4, 수용 f3ad53d1a023dda3da2b344b94a77aae069aba6c. 계획의 22/22 소스 pin(고유 14 파일) exact. 관련 기존 test 13 파일 확인, 아래 실제 실행 근거와 구별.
- 4 child, 39 고유 owner-qualified 원 그룹(RO 8 / MP 10 / PS 8 / RL 5 / RA 8), 모두 기존 순서와 ID 보존; 아직 실행 manifest/variant 수 확정 아님.

## 2. 계획 재평가 7 기준
| 기준 | 최종 계획 평가 | 근거/조건 |
|---|---|---|
| 선행 수용 | PASS | P1 source DONE, PR final 검토·CI·통합은 별도 gate |
| 계획 대 실제 | PASS (CHANGE_REQUIRED → 반영) | 아래 공통 시간·선언 profile·artifact identity·ledger 규칙 |
| 기술 의존성 | PASS | P1 실제 계약 재사용, P2.1→2.2→2.3→2.4; P3 durable authority 분리 |
| 기능·호환·보안 | PASS (CHANGE_REQUIRED → 반영) | 원본 우선, fail-closed, 권한/단일 UMA/경로 및 소유 경계 유지 |
| 시험 실행 가능성 | PASS (계획) | 변경별 순수/fixture/기존 관련 시험 및 경량 CI; 실제 P2 미실행 |
| 위험·권리·외부 변경 | PASS (계획) | 23 위험 추적 유지, 외부 미승인/미확인 경계 차단 유지 |
| 재개 가능성 | PASS | 4 child/계약/기존 pin/시험·gate 및 아래 첫 순서, 실제 통합 이후 branch |

## 3. Child별 실제 계약 대조 및 수정
| Child | 실제 P1/Alzeo 의존 및 보완 | 변경 기능 최소 검증 후보 |
|---|---|---|
| [P2.1](P2.1-resource-observation/implement_plan.md) | core/contracts/engine.py SampleTime/freshness, ExpectedIdentity/match_generation, Observation/current_owned; engine_ports.py Clock/Deadline/CancellationToken. 동일 clock domain 및 5s 상한의 Deadline을 호출 전체 budget/하위 budget에 적용; 단순 deadline_ns는 독립 권한 아님. boot/host/source/PID 재사용 검증과 P1 generation·시간 판단 분리. | RO 정상/unknown, partial/N/A, stale/future/reboot/domain, wrong owner/PID reuse 및 malformed, timeout/cancel/overflow, read-only legacy boxmem/preflight/ATS/input/lifecycle 관련 회귀. |
| [P2.2](P2.2-memory-policy/implement_plan.md) | ResourceEstimate 14 공통 field 단위/strict uint/UNAVAILABLE None 그대로. ExtensionResourceProfile 및 validate_extension_resources, engines/base.py match_declared_resource_profile 선언 검증만; profile identity는 plan_digest None, 측정·실행 plan identity와 분리. exact descriptor/kind/version 검증 없이 사용 금지. 공통 합산/UMA + cgroup 상한, 별도 메모리 pool 가정 금지. | MP 정상/부족/unknown/overflow/non-int, 중복 회계·declared/MEASURED 거부, identity mismatch, extension 미지원/불완전; legacy boxmem/native limits/flash knobs 관련 순수 회귀. |
| [P2.3](P2.3-ple-storage/implement_plan.md) | core/contracts/identity.py parse_recipe/verify_artifacts, 공통 ArtifactFormatRegistry, canonical_json_bytes/digest 재사용; 합성 verified artifact는 실제 파일/FS/owner 증거 아님. P2 proposal/conditional accounting versus P3 durable generation/권한. | PS/RL symlink/path/format/digest/race/disk/ATS/PLE 및 rollback/release 연속 관측/재사용 부정 검사; 기존 PLE table, disk symlink/disk need/switch room/registry 회귀에서 실제 write 분리. |
| [P2.4](P2.4-resource-acceptance/implement_plan.md) | P1 test-only CaseKey/CaseSpec/collect_outcomes/evaluate_acceptance 순수 helper 재사용 검토, P1 runner는 HARNESS 2 case 고정. P2 독립 expected/discovered/executed matrix, fixed registry, 39 owner-qualified groups 및 의미 variant 대비 실측 실행 별개. 기존 P1 원장/CI 불변. | RA empty/missing/duplicate/failed/skip, case identities/artifacts/timeout/spy 및 fake GB10 경계; actual/전체 P9 별도. |

추가 공통 의미: P1 ResultStatus는 OK/INVALID/UNSUPPORTED/UNKNOWN/STALE/BLOCKED/FAILED만. P2 TIMEOUT/CANCELLED/PARTIAL은 domain reason/별도 domain status로 표현(공통 enum 임의 확장 금지); 미래/clock domain 불일치는 P1 freshness UNKNOWN, 구문/단위 위반 INVALID와 구분. LaunchPlan SYNTHETIC-only이며 expected_identity는 plan bound, runtime triplet은 전부 또는 없음. current_owned는 소유권 발급/프로세스 kill 권한이 아니다. 실제 model/engine sizing·probe·service・GPU 실행 금지.

## 4. 위험·권리 및 검증 이관
- 원 P2 23 위험: SA02-F02, SA04-F01~09, SA05-F04, SA01-F13/F23/F24, SA02-F06/F07/F10, SA04-F10~15. [P2 수용 원장](P2-PLAN-ACCEPTANCE.md), F01/F02/F11, C-04, SA-04/05, 기존 5R/2B1 연구를 각 child 착수 시 실제 diff와 다시 대조. 전체 88 위험 중 87 REVIEW/NOT_RUN, SA08-F05 제한 CLOSED/PASS_SOURCE_ONLY; 과거 FAIL 불변. 신규 위험 종결 주장 없음.
- R-01 main `37081f5b4265170dd3fa0aa1a47d9a1c8ec49090`, R-02 main `6062680394b43e487a175c55c877350929fad2b6` GitHub compare identical; R-03 compare 404 UNKNOWN/G7/B02, 삭제 추정 금지. 신규 delta/외부 채택 없음; R01 ds4/nano DEFER, R03/R08/D02 조건부, R09 G7/B02, B03 외부 binary/model 실제 도입 금지. G1~8 유지. [업스트림 관측](../../workflow/UPSTREAM-SYNC-REGISTER.md).
- 관련 13 기존 시험 파일의 원본/관계는 정적으로 확인했다. 현재 CI에서 실행 확인한 것은 boxmem 및 P1 관련 필수 집합뿐이다. P2 각 child에서 해당 시험의 부작용 없는 분리를 검토한 뒤 실제 실행 결과를 기록한다. 새 P2 fixture/코드/시험 미실행; 실제 GB10·전체 검증 P9.1/2/3 후속, 운영 NOT_CERTIFIED.

## 5. 실행 순서 및 통합 게이트
1. 이 문서 PR #13 동일 head에 P1/P1.4 source DONE을 기록; 최종 exact CI/자체 코드 및 문서 리뷰, 충돌/리뷰 요청·스레드 및 base/head 재확인 후 merge commit(non-force). 실제 SHA/통합 CI 별도 수집(미발생 결과를 PASS 처리하지 않음).
2. 실제 merge SHA와 develop 동일성, push CI SUCCESS 확인 후 P2.1 기존 ref/PR 존재 재확인; 없으면 정확한 develop에서 `feat/p2.1-resource-observation` 생성, 준비 문서와 Draft PR. 기존 ref가 있으면 재개. 첫 체크는 실제 관측 영역 Alzeo source/callers, F02/F11, SA/위험·권리 및 변경된 API/pin 대조.
3. P2.2~2.4는 선행 child source 수용과 통합 CI 이후 순차. 모든 원 체크 및 계획은 유지; 필요 시 Task에 결함/차단 근거 등록. 별도 승인 대상은 수행하지 않음.
