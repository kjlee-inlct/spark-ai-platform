# P2.4 — Fake GB10 Resource Acceptance 및 P3 인계

**GOV-04 원격 관측 기준:** PR #17 MERGED (5/5 소스 범위, P9 NOT_RUN). [CURRENT](../../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

상태 DONE 5/5 (SOURCE_VERIFIED + TEST_DEFERRED, PR #17 MERGED/통합 CI SUCCESS) SOURCE_ONLY. 실제 P2.3 DONE 5/5 원본 패치 한정, PR #16 MERGED, develop b902f06b606470790baea89dfb098b1800a8e927 / CI 52050621953 SUCCESS. P2.2 HOLD/PS·RL 48 BLOCKED 유지. 예약 branch `test/p2.4-resource-acceptance` 생성, PR #17 Draft. [체크 1 실제 입력](CHECK-1-INPUT-REVIEW.md), [체크 2 구현 및 local 대표 실행](CHECK-2-TRANSFER-HARNESS.md), 11/11 + 10/10 local PASS, 실제 RA/P9 NOT_RUN; 체크 3 exact CI 52053352166 SUCCESS, [체크 4](CHECK-4-P9-HANDOFF.md) 이관 등록 및 local 13/13 PASS, 체크 5 [최종 평가](FINAL-EVALUATION.md) 및 [P3 계획 보강](P3-READINESS-REVIEW.md) DONE; 최종 head CI·통합 SUCCESS.

## 1. 목적·범위·입력
[상위 P2](../implement_plan.md), [전체 계획 수용](../P2-PLAN-ACCEPTANCE.md), [P2.1 관측](../P2.1-resource-observation/OBSERVATION-CONTRACT.md), [P2.2 정책](../P2.2-memory-policy/MEMORY-POLICY-CONTRACT.md), [P2.3 PLE/저장소](../P2.3-ple-storage/PLE-STORAGE-CONTRACT.md), [예약/반환](../P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md), [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [P1 수용](../../P1-core/P1-PLAN-ACCEPTANCE.md), [C-04](../../../research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md), [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md).
목표: deterministic Fake GB10 harness, 원 31개 시험 그룹 및 신규 횡단 RA-01~08 manifest, 최소 필수 횡단 시험, P9 이관, P2 소스 수용/P3 계획 평가. 부분 A/B/C의 5/8/9 고정 source blob 검토(중복 포함) 재사용, 이번 신규 제품 소스 조회/실행 아님. 실제 착수 시 변경 source와 관련 legacy 시험을 검토한다. 비목표: 실제 GB10, GPU context, Docker/서비스/프로세스 실행, durable journal, 실제 예약/launch/cleanup, 운영 수용, threshold calibration, 외부 채택. P2.4는 test asset을 구현하고 발견한 제품 결함은 해당 소유 모듈의 좁은 정정 및 영향 시험으로 처리한다.

## 2. 예정 파일 및 계약
| 파일/경로 (예정) | 책임 |
|---|---|
| tests/p2_acceptance.py | manifest-driven deterministic harness, 명시 test selection, case ID/variant/expected/result/identity binding 및 누락/중복/빈 suite 거부 |
| tests/fixtures/p2/acceptance/ | synthetic topology, fake clock/reader/scripted snapshots와 ledger revisions, scenario manifest |
| tests/integration/test_p2_resource_acceptance.py | RA-01~07, P1/P2 횡단 계약 및 side-effect spies |
| tests/integration/test_p2_evidence_acceptance.py | RA-08, manifest/receipt/이관 검증 |
| 기존/선행 확인 | P2.1~2.3 unit/contract 예정 파일, P1 core acceptance, tests/test_boxmem.py, tests/test_layout.py, tests/test_platform_ci.py, tools/platform_ci.py |
입력: immutable P1 estimate/recipe/expected identity, P2 ResourceSnapshot/field stamps, policy/demand/budget, capability/manifest/inventory, ReservationView, synthetic clock/deadline/cancel. injected reader/identity provider, scripted monotonic time, fake authority view와 CAS simulation만 허용. P3 durable journal/lease/queue를 선구현하거나 fake를 실제 authority로 사용하지 않는다. actual host/proc/SMI/Docker/network/secret/write 호출은 즉시 실패, tempdir 합성 입력/시험 출력만 허용. no real wait, bounded steps, reason/expected result, per-domain liability, generation/revision, receipt scope 및 spy=0 비교.

## 3. 횡단 시험 명세 (NOT_RUN)
RO-01~08, MP-01~10, PS-01~08, RL-01~05 원 variant/합격 조건 유지. RA는 신규 횡단 그룹으로 기존 시험 대체 또는 중복 PASS 집계 금지.
| ID | 원 시나리오 및 합격 조건 | 개발 중 최소 대표 |
|---|---|---|
| RA-01 | typed P1 estimate→fresh observation→Fixed/Adaptive/Profiled memory+PLE/storage→candidate; identity, single UMA 및 별도 FS domain, no actual approval | 정상 synthetic + memory eligible/disk blocked |
| RA-02 | stale/partial/N/A/boot mismatch/unknown·external ownership/wrong ATS device/artifact mismatch; 다른 gate 성공으로 상쇄 금지 | stale required field, external/unknown, wrong artifact/ATS 차단 |
| RA-03 | pending/active liability, one-byte short, pressure/swap/OOM/overshoot/driver refusal/failed start, no false READY/kill/retry | pressure 또는 OOM 후 held liability/no credit |
| RA-04 | competing proposals same revision, replay/expiry/cancel/owner/gen/plan mismatch, atomic CAS all domains, same idempotency replay | 하나만 synthetic commit, stale 거부, no double credit |
| RA-05 | conditional preflight before drain, stop rc0/timeout/duplicate/stale/partial/pressure spike, stable distinct samples, recheck revision/expiry 및 fresh target reassessment | duplicate/stale no release, timeout retains, stable synthetic 후 재평가 |
| RA-06 | memory stable vs retained storage, persistent artifact transfer, shared inode/content/ref/reader/partial inventory, exact domain release | memory stable만으로 storage credit 금지 및 unknown ref 보호 |
| RA-07 | cancel/ambiguous side effect/crash/reconciliation synthetic, changed generation/old receipt, fail-closed rollback, P3 minimum port without concrete import | wrong generation/receipt와 cancelled proposal 거부, spy=0 |
| RA-08 | exact source/test/manifest/recipe/scope receipt, missing/duplicate/skip/fail/wrong SHA/synthetic-to-actual mismatch, non-empty suite, register ID+variant+destination | 누락/FAIL/identity mismatch 거부, no promotion 및 spies 0 |
OOM은 실제 고갈 유발 아닌 합성 실패 입력. 예 A=100 GiB,R=8,L=12,X=0→H=80, demand 76 eligible(다른 gate 충족 시); CUDA bound 65>C60이면 INSUFFICIENT. P2.3의 3 samples/1s gap/2s window/60s deadline은 합성 예시만. 실제 peak/threshold/coverage는 P9.3/4 승인 검증.

## 4. 구현 체크리스트 및 검증
- [x] P2.1~2.3 실제 소스 수용/통합/CI/이관 및 P1 호환, F01/F02/F11/SA-04/05·권리·source delta 대조. [체크 1 실제 입력](CHECK-1-INPUT-REVIEW.md): 31/220 원장 및 49+8+26+15+9+2 input 시험 PASS, RA/P9 NOT_RUN.
- [x] 31 원 그룹 + RA8의 ID/variant/파일/명령/기대/환경/위험/권리/목적지 manifest 및 harness/synthetic inputs 구현. [체크 2](CHECK-2-TRANSFER-HARNESS.md): 31/220 원장 불변, RA8/15(8 TEST_DEFERRED/7 BLOCKED), 5 고정 합성 case/27 assertions, P9 NOT_RUN.
- [x] [승인된 RA 소스 범위](../P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md#ra-횡단-수용-경계)의 기존 제품 대표/RA-08 및 변경 관련 필수 안전/계약/회귀 실행. 미구현 원 RA 부분은 명시 BLOCKED/NOT_RUN, fake CAS로 제품 검증 주장 금지. 선행 최소 검사 증거 대조, 변경/불일치 시 관련 RO/MP/PS/RL/P1/legacy 재실행. 알려진 관련 FAIL/필수 누락 BLOCKED. exact CI 52053352166 SUCCESS 36/36, [실행 근거](CHECK-2-TRANSFER-HARNESS.md).
- [x] 전체 원 variant 및 Fake/CPU P9.1/2, 실제 P9.3/4/5 이관. 실제 결과 및 계획 분리, receipt 및 SA 마감. [체크 4](CHECK-4-P9-HANDOFF.md): 39 groups/235 의미 변형, RA 16 route targets, 13/13 local PASS, exact 이관 head CI는 마지막 통합 gate에서 확인.
- [x] P2 소스 수용 및 P3 평가/필요 보강을 동일 종료 PR에 기록. [최종 평가](FINAL-EVALUATION.md), [P3 계획 평가](P3-READINESS-REVIEW.md), 이관 exact CI 52053851795 SUCCESS. 최종 마감 head CI/필수 검사/검토/권리/충돌 및 non-force merge/develop SHA/CI/delta는 별도 Git 통합 gate, 충족 및 P3 READY 전 다음 구현 착수 금지.

예정 환경: isolated repo root, Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, injected readers/clock/views/tempdir, 각 명령 120s bound. 예정 명령:
- `python3 -m unittest discover -s tests/integration -p 'test_p2*acceptance.py' -v` (개발 시 위 대표를 실제 test method selector로 선정/실행·기록; 전체 P9.2).
- `python3 -m unittest discover -s tests/unit -p 'test_resource*.py' -v` 및 동일 형식 test_memory*, test_ple*, test_storage*, test_artifact*, test_reservation*, test_release* (P9.1 전체, 관련 최소/영향 검사 실행).
- `python3 -m unittest discover -s tests/contract -p 'test_resource*.py' -v` 및 test_memory*, test_engine* (관련 계약 및 P9.1/2).
- `python3 tests/test_boxmem.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>` (실제 SHA 치환, 관련 legacy/필수 CI 적용).
실제 구현 시 경로/명령/selector/timeout/case count 확정. 두 integration 시험에서 test-only tests/p2_acceptance.py의 manifest 검증/집계/receipt 경로 자체를 호출하여 RA-08의 empty/missing/duplicate/FAIL/skip/identity 부정을 assert한다. 실제 import/entry와 임시 manifest/report 위치 및 120s 외부 bound를 명시한다. 별도 CLI 강제 아님; exit 0 또는 manifest 존재만으로 수용 금지. 최소 검사 rc0, 모든 선택 case PASS, non-empty count, spy=0, known relevant FAIL 없음; P9 전체 39그룹 해당 원 variant 및 P1/legacy 회귀. FAIL/NOT_RUN/skip 보존, 현재 명령 실행 없음.

## 5. 권리·이관·실패·수용
[구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [자율 전환](../../../workflow/AUTONOMOUS-DEVELOPMENT.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [위험/권리](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md). [전체 39 그룹 추적](../P2-PLAN-ACCEPTANCE.md); register schema -5.9, R03/R08/R09/D02/B02/B03 및 G7, R-03 복원 UNKNOWN 유지. P9.3 actual device/engine/ATS/PLE/release, P9.4 peak/pressure/stability, P9.5 승인된 storage/install/recovery, 권리/환경/복구/threshold/별도 승인 확인. 실제 운영 NOT_CERTIFIED.
소스 수용: 4 child SOURCE_VERIFIED+이관, harness/manifest 및 필수 최소 검사 실제 PASS, no relevant defect, exact CI/검토/권리/충돌, P3 최소 포트·계획 평가. 실패 시 원 ID/재현/근거 기록, owned source/test만 non-force revert 또는 좁은 정정, 실제 운영/외부 자원 변경 금지. P3 계획 차이는 CHANGE_REQUIRED/BLOCKED 및 보강. P2.4 실제 TODO.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### 5R-2B1 구체 인계 (계획, 기존 TODO 유지)
[원본 계승·최소 보강 및 회귀](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P2-RESOURCES.md). 원 31+8 그룹·P1 29 및 확장성 receipt, legacy class/rc0/PLE-size vs hash/FOREIGN·nontext·release domain 대표 회귀. P3 실제 소비 및 READY 재평가, P9 이관 유지. 실제 착수 직전 선행 통합/CI/READY 및 source delta 대조.

## P1 실제 소스 연계 보완 (2026-12-19)
[재평가 및 최소 검사 후보](../P1-TO-P2-READINESS.md). P1 test-only CaseKey/CaseSpec/collect_outcomes/evaluate_acceptance 순수 helper 재사용 검토; HARNESS 2 cases 고정 runner에 임의 manifest 실행 금지. P2 별도 expected/discovered/executed와 39 owner-qualified groups, 의미 variant와 실측 case 분리. P1 원장/CI 보존. 원 체크리스트/시험/권리 유지. 구현·시험 NOT_RUN.

2026-12-27 입력 재검토: [P2.3 체크 4 순환 의존](../P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md#2026-12-27-착수-순환-의존-검토) CHANGE_REQUIRED/BLOCKED. [체크 5-B 원장](../P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13/77, 7 SA 교차 위험, PS/RL 전체 NOT_RUN이며 실제 RL 등 48 BLOCKED. 현 P2.4 착수 수용 조건과 RA 필수 요구 불변, TODO; 명시적 순서/범위 처분 및 선행 통합 전 branch/구현 착수 금지.

2026-12-27 [P2.3 명시 수용 처분](../P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): 48 BLOCKED의 원 ID/소유권 및 실제 책임, RA-01~08 수용 분리. 위 명세/원 합격 조건은 역사 및 목표로 유지. P2.4 실제 harness/기존 caller evidence 및 RA-08 검사 필수; P3 actual authority 및 P2.2 HOLD를 미리 구현하거나 미구현 RA PASS 금지. actual authority RA-04 등 원 요구는 BLOCKED/NOT_RUN, 후속 승인된 P3/P5/P8 검토 및 구현/시험. P2.4 실제 착수는 P2.3 소스 수용/merge/develop CI 성공 뒤, 현재 TODO. P3 READY 평가는 이 Task 마감에서 별도.

2026-12-27 [체크 2 실제 구현](CHECK-2-TRANSFER-HARNESS.md) DONE. 체크 3 local 대표 11+10 PASS, exact CI/관련 회귀 검토 뒤 확정; 체크 4 P9 인계 및 SA 마감, 체크 5 P2/P3 평가 대기. 실제 RA/P9 NOT_RUN.

2026-12-27 [최종 소스 평가](FINAL-EVALUATION.md) 체크 5 산출물 DONE/5/5, [P3 계획 보강](P3-READINESS-REVIEW.md). 실제 P2 scope 4/4 child source acceptance; exact 최종 PR head CI 및 통합 별도.

2026-12-27 P2.4 DONE 5/5, P2 4/4 child source-only DONE, PR #17 MERGED, develop 4fb10dc7a777b7f33892d9266e8a72e372459cd5 / 최종 PR CI 52054374275 및 push CI 52054664297 SUCCESS(각 36/36, 선택 2 SKIPPED). 39/235(147 TEST_DEFERRED/88 BLOCKED), P9 NOT_RUN. [P3.1 착수](../../P3-orchestration/P3.1-runtime-journal/START-CHECKPOINT.md).
