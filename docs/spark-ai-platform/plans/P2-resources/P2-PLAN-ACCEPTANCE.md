# P2 — P0.8-5.2 계획 수용 및 P9 추적

계획 범위 수용 / 실제 P2 및 child TODO, 제품·fixture·실기 NOT_RUN. 입력 807ff3513d1dfe33b564258f61dd9d52018f1c26, PR #9 Draft, platform-ci 49683578464 SUCCESS(policy SUCCESS). develop 4c59987b62eb156a2bba320f8767c4088ffc1c35, ahead 26/behind 0. [상위](implement_plan.md), [공통 규칙](../P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [구현·검증 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 계획 인계이며 실제 시험 register/result 아님.

## 1. 4/4 Child 및 의존
| Child / 선행 | 상세 계획 및 계약 | 실제 |
|---|---|---|
| P2.1 / P1 | [관측](P2.1-resource-observation/implement_plan.md), [계약](P2.1-resource-observation/OBSERVATION-CONTRACT.md): typed read-only snapshot, per-field provenance/freshness, exact ownership | TODO |
| P2.2 / P2.1 | [정책](P2.2-memory-policy/implement_plan.md), [계약](P2.2-memory-policy/MEMORY-POLICY-CONTRACT.md): Fixed/Adaptive/Profiled, single UMA, memory-only proposal | TODO |
| P2.3 / P2.2 | [PLE/storage](P2.3-ple-storage/implement_plan.md), [artifact/FS](P2.3-ple-storage/PLE-STORAGE-CONTRACT.md), [예약/반환](P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md): capability/identity, composed proposal, pure CAS/release | TODO |
| P2.4 / P2.3 | [Acceptance](P2.4-resource-acceptance/implement_plan.md): fake harness, manifest, source acceptance, P9 register, P3 평가 | TODO |
P2 umbrella 집계, 별도 PR 없음. P1 소스 수용/통합 및 READY→P2.1→P2.2→P2.3→P2.4→P3 actual READY. 예약 branch/PR 유지, 실제 미생성. 기존 P2 fake GB10 시험 및 실기 계획 조건 보존, 전체 실행만 P9 이관.

## 2. 39개 그룹 추적
입력 child 표 RO8+MP10+PS8+RL5=31/31 ID 순서 포함 정적 대조, RA8 신규 횡단 그룹, 39개 고유 계획 그룹. 실제 variant는 구현 시 확정. 모두 NOT_RUN. 상세 원 조건은 소유 child 표 기준. 아래는 P9.1 전체 unit/contract/negative, P9.2 CPU/Fake integration/regression 목적지.
| ID | 책임 | 검증 의미 | P9 목적지 |
|---|---|---|---|
| RO-01 | P2.1 | meminfo/units/unknown | P9.1/2 |
| RO-02 | P2.1 | GPU process/N/A/coverage | P9.1/2 |
| RO-03 | P2.1 | monotonic freshness/boot | P9.1/2 |
| RO-04 | P2.1 | exact owner/PID reuse | P9.1/2 |
| RO-05 | P2.1 | cgroup constraints/overlap | P9.1/2 |
| RO-06 | P2.1 | FS/PLE/ATS domains | P9.1/2 |
| RO-07 | P2.1 | skew/timeout/partial | P9.1/2 |
| RO-08 | P2.1 | P1 ports/no side effects | P9.1/2 |
| MP-01 | P2.2 | exact fixed key/no fallback | P9.1/2 |
| MP-02 | P2.2 | checked KV math | P9.1/2 |
| MP-03 | P2.2 | hybrid/lifetime/unknown bound | P9.1/2 |
| MP-04 | P2.2 | profile identity/peak/coverage | P9.1/2 |
| MP-05 | P2.2 | UMA budget/liability/credit | P9.1/2 |
| MP-06 | P2.2 | stale/external/pressure | P9.1/2 |
| MP-07 | P2.2 | ledger revision/expiry | P9.1/2 |
| MP-08 | P2.2 | knobs/override protection | P9.1/2 |
| MP-09 | P2.2 | assessment not lease | P9.1/2 |
| MP-10 | P2.2 | overshoot/no kill/retry | P9.1/2 |
| PS-01 | P2.3 | device/engine ATS | P9.1/2 |
| PS-02 | P2.3 | PLE logical/allocated/resident | P9.1/2 |
| PS-03 | P2.3 | manifest/hash/revision | P9.1/2 |
| PS-04 | P2.3 | path/links/TOCTOU | P9.1/2 |
| PS-05 | P2.3 | FS bytes/inodes/quota | P9.1/2 |
| PS-06 | P2.3 | staging/rewrite/rollback peak | P9.1/2 |
| PS-07 | P2.3 | refs/inode/content/ownership | P9.1/2 |
| PS-08 | P2.3 | conjunction/prepare | P9.1/2 |
| RL-01 | P2.3 | atomic CAS/idempotency | P9.1/2 |
| RL-02 | P2.3 | state/timeout liability | P9.1/2 |
| RL-03 | P2.3 | stable samples/absence | P9.1/2 |
| RL-04 | P2.3 | independent settlement | P9.1/2 |
| RL-05 | P2.3 | conditional vs committable/P3 port | P9.1/2 |
| RA-01 | P2.4 | synthetic end-to-end | P9.2 |
| RA-02 | P2.4 | combined fail-closed | P9.2 |
| RA-03 | P2.4 | pressure/OOM/overshoot | P9.2 |
| RA-04 | P2.4 | competing proposals/replay | P9.2 |
| RA-05 | P2.4 | preflight/drain/release/recheck | P9.2 |
| RA-06 | P2.4 | memory vs storage | P9.2 |
| RA-07 | P2.4 | cancel/crash/identity/port | P9.2 |
| RA-08 | P2.4 | receipt/manifest/no false PASS | P9.1/2 |

P9.3 승인된 실제 GB10/engine/device/ATS/ownership/PLE/storage/admission/release 관련 원 조건 확인. P9.4 peak/pressure/long-run/stability (MP-04/06/10, RL-03, RA-03/05); P9.5 install/storage/recovery (PS-03~07, RL-02/04, RA-06/07 관련) 및 별도 권리/승인. synthetic 결과와 실제 범위 상호 대체 금지. -5.9 register schema, -6/-7 전체 추적 검토. 실제 register는 ID+variant+destination, immutable source/test identity, 명령/환경/rc/expected/actual/scope/approval/rights/reason/remaining tests, 최소 검사 및 FAIL/NOT_RUN 보존.

## 3. 최소 필수 검증 및 P3 인계
- P2.1 RO-01/02/03/04/07/08 대표, P2.2 MP-01~10 대표, P2.3 PS-01~08/RL-01~05 대표, P2.4 RA-01~08 대표 및 변경 관련 필수 안전·보안·좁은 통합/회귀. 각 child 계획의 최소 목록은 상한이 아니다. 관련 FAIL/필수 검사 누락 이관으로 우회 금지. 실제 검사/CI/검토 확인 전 SOURCE_VERIFIED 금지.
- P1 ResourceEstimate와 P2 ResourceSnapshot/DemandEstimate 분리, immutable identity/units/per-field freshness/coverage, UNKNOWN≠0/absence. single UMA A-R-L-X, CUDA/cgroup 추가 풀 아님. storage 독립 domain, logical/allocated/resident/ownership 분리. No inferred release/cleanup credit, legacy thresholds/GMU/probe rc0는 호환 및 source evidence만.
- memory-only ELIGIBLE 및 conditional preplan 승인 아님. P3.1 단일 durable authority가 P2.3 candidate/transition/stable receipt CAS 및 identity/revision/expiry/recheck 후 commit. P3.2 minimum port: target conditional preflight→authorized drain/stop→stable receipt + settlement→fresh target assessment→commit→launch/health/generation. P3.3 queue concrete 이전 독립 구현 가능. P3.4 pin/TTL≠release; P2는 P3 concrete import/mutation 금지. P4 request lease 별도, P5 artifact persistent transfer/registry, P8 승인된 migration/cleanup, P6/P9 실측, P7 read-only projection. 실제 signature/threshold는 후속 계획 및 선행 구현에 맞춰 검토.
- P2.4 종료 PR에 P2 actual source DONE/4 child evidence/이관, F01/F02/F11/SA 마감/권리/P3 계획 평가. 실제 통합 SHA/develop CI/delta 확인 후 READY. 차단 시 CHANGE_REQUIRED/BLOCKED, 실제 P3 착수 금지. 계획 수용과 실제 Phase gate 구분.

## 4. 위험·권리
[원 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md)의 P2 23 위험 ID 범위 연결, 상태 및 타 Phase 실제 책임 유지.
| 위험 ID | P2 계획 연결 / 후속 |
|---|---|
| SA04-F01/F06 | RO-01/06, MP-01/05/08 |
| SA04-F02/F09, SA05-F04 | RO-02/03/04/07, MP-05/06/07/10, RL-01~05, RA-02~05/07 |
| SA04-F03 | RO-06, PS-01, MP-03 |
| SA04-F04/F12 | PS-03/04 |
| SA04-F05/F13 | PS-04/06/07/08, P3/P5/P8 writer |
| SA04-F07/F08 | PS-07/08, RL-04, RA-06 |
| SA04-F10/F14/F15 | RO-06/07, MP-01/03/04/06, PS-03/04/08 |
| SA04-F11 | RO-06, PS-05/06 |
| SA02-F02 | RL-01/02/05, RA-04/07, P3 lifecycle |
| SA01-F13/F23/F24, SA02-F06/F07/F10 | PS-04/06/07/08, RL-02/04/05, RA-06/07; 실제 mutation/복구 P3/P5/P8 |
F01/F02/F11 [기능 추적](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [C-04](../../research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md), [권리 G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md). R03 G1/G3/G6, R08 G1/G6, D02 G2/G3/G6 조건부; R09 G1/G7/G6 미확인, B02 G1/G7/G8 및 B03 G3/G8 BLOCKED 유지. I02 등 원 조건 유지, R-03 복원 UNKNOWN/G7 [보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md). 외부 실제 채택/운영 변경 없음.

## 5. 계획 수용 결론
4/4 child 및 상위 계획, 예약 ID/경로/순서, 31 원+8 횡단 그룹, source/contract/예정 파일/명령/환경/합격·실패/rollback·재개·권리·위험 및 P9 이관 경계 대조. -5.2 DONE(계획), P0.8 6/16; 다음 -5.3 P3.1~3.5 상세 계획, -5.9/-6/-7/-8 교차 검토. 제품/fixture/GB10 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. 새 head CI/문서 검토 실패 시 정정.

## P1 종료 이후 계획 재평가(2026-12-19)
[실제 입력 및 7 기준](P1-TO-P2-READINESS.md): 계획 PASS(보완 반영), 4/4 child·39 groups·22/22 legacy source pins, 원 위험/ID/기존 실패 보존. 실행 매니페스트 및 P2 시험 NOT_RUN; 실제 선행 통합 gate 이후만 착수.

2026-12-27 실제 착수 검토: [P2.3 체크 4 순환 의존](P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md#2026-12-27-착수-순환-의존-검토) CHANGE_REQUIRED/BLOCKED. [5-B](P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md)의 7 SA 위험 원 그룹 링크 및 5 역사 pin 추가. P2.3 → P2.4 → P3.1 선행 통합 조건과 체크 4의 실제 P3.1 authority/P2.2 HOLD 충돌, 위 수용 요구 및 소유권은 명시적 범위·순서 처분 전 변경 없음. P2.4/P3.1 착수·Merge 금지, P9 NOT_RUN.

2026-12-27 [P2.3 원본 수용 처분](P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): 앞선 순환 의존은 기존 source-only 수용 순서에 한정하여 명시 처분. actual 권한/48 BLOCKED 및 P2.2 HOLD·원 안전/시험 조건 유지. P2.4 RA 기존 제품/RA-08 필수 확인, 미구현 하위 원 RA BLOCKED/후속 책임. P3 READY는 actual P2.4 종료 평가·CI 이후.

2026-12-27 [P2.4 최종 source 범위 평가](P2.4-resource-acceptance/FINAL-EVALUATION.md) 및 [P3 계획 보강](P2.4-resource-acceptance/P3-READINESS-REVIEW.md): P2 4/4 child source acceptance, P2.4 5/5, 이관 exact CI 52053851795 SUCCESS. 원 목표 미구현/실제 시험의 88 BLOCKED·147 TEST_DEFERRED(39/235) 및 P9 NOT_RUN 유지. 최종 PR #17 exact head CI/normal Merge/develop CI 및 P3.1 actual source-first 시작 gate 별도.
