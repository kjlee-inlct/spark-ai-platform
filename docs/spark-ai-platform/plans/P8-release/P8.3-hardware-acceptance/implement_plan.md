# P8.3 — 실제 GB10 시험 준비 및 P9 인계

상태 TODO / P0.8-5.8 부분 C 계획. 입력 5c790c5846fa003b6ecf55b3513e2f44a3348c9d, PR #9 Draft, platform-ci 49812515103 SUCCESS(policy SUCCESS; unrelated jobs SKIPPED). 선행 actual P8.2 SOURCE_VERIFIED/통합 CI/READY. 예약 branch test/p8.3-hardware-acceptance, PR [P8.3] docs: 실제 장비 시험 준비 및 인계, base develop. 실제 branch/시험/장비 변경 NOT_RUN.

## 1. 목표 및 범위
[P1.5 실행 인계](../../P1-core/P1.5-native-fusion/EXECUTION-TRANSFER-P8-P9.md)는 HW-01/06/09/10/11/12의 실제 recipe·model/tokenizer/draft/PLE/engine/alias 후보와 검증 범위·승인/복구 준비 입력이다. P8.3은 절차 준비만 책임지고 실기 결과를 PASS로 기록하지 않는다. P1.5의 source 구현 및 필수 최소 검사는 선행 Task 책임으로 유지한다.

[상위](../implement_plan.md), [GB10 시험 절차](GB10-TRIAL-PROTOCOL.md), [설치](../P8.1-installer/INSTALL-MIGRATION-CONTRACT.md), [복구](../P8.2-backup-recovery/BACKUP-RECOVERY-CONTRACT.md), [P2](../../P2-resources/P2-PLAN-ACCEPTANCE.md), [P3](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P4](../../P4-gateway/P4-PLAN-ACCEPTANCE.md), [P5](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P6](../../P6-lab/P6-PLAN-ACCEPTANCE.md), [P7](../../P7-cockpit/P7-PLAN-ACCEPTANCE.md), [P9](../../P9-validation/implement_plan.md). P8.3 prepares version-bound trial plan, environment/approval/limits/abort/recovery/evidence and P9 execution mapping; not hardware acceptance. Single GB10 default planning target, actual platform and capacity not assumed. Existing P1~P8 groups preserved; new HW groups are preparation coverage, never test result. P9.3/4/5 actual approval and execution, P9.6 final evidence; P8.4 candidate readiness only.

## 2. 고정 소스 및 분석 근거
6 distinct inherited project source/test blobs inspected at input, selected lines, not proof of upstream origin equivalence or successful hardware trial. Each clickable pinned path below is project baseline evidence; original upstream repository/ref/commit equivalence and relevant analysis detail are reconciled in [P0.8 최종 평가 및 원본 연결](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md).
| 고정 코드 / blob | 관측 및 준비 요구 |
|---|---|
| [tests/test_engine_preflight.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/5c790c5846fa003b6ecf55b3513e2f44a3348c9d/tests/test_engine_preflight.py#L1-L70) / 48ed04f2f1f38b72fa238d58294a668814686121 | fake proc/nvidia-smi and preflight memory guard, real driver-held memory and release proof required |
| [tests/test_install_smoke.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/5c790c5846fa003b6ecf55b3513e2f44a3348c9d/tests/test_install_smoke.py#L1-L65) / e040c8348d102ad021b60fb263e886ce38a7e7d2 | synthetic curl timeout/empty/corrupt response, real target identity and semantic smoke, not merely HTTP |
| [bench/bench.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/5c790c5846fa003b6ecf55b3513e2f44a3348c9d/bench/bench.sh#L1-L70) / c897737fc805b531ee91f6d67181971154e35884 | health, protected key reference, CPU contention and probe workload; no raw secrets, pinned metrics/identity |
| [bench/conc-check.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/5c790c5846fa003b6ecf55b3513e2f44a3348c9d/bench/conc-check.py#L1-L85) / e0183c726acb08c638b79134da225fba8bb60b3c | serial baseline vs concurrent correctness and distinct failed request exit; historical data not new acceptance |
| [tests/test_side_lane_restore_lists.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/5c790c5846fa003b6ecf55b3513e2f44a3348c9d/tests/test_side_lane_restore_lists.py#L1-L45) / d00a164c5a78890473bb97976063276169999e3f | static Conflicts/active/enable inventory and prior lane restoration coverage |
| [tools/check-pins.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/5c790c5846fa003b6ecf55b3513e2f44a3348c9d/tools/check-pins.sh#L143-L161) / 1bef47f017adad9e1d08286224f83a481fbf368e | external credential/endpoint queries; no live pin check here, approve exact external scope |
원본 분석: [SA-01](../../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [설치 감사](../../../audits/INSTALLER-AUDIT.md), [소유권 감사](../../../audits/RUNTIME-OWNERSHIP-AUDIT.md). Existing F01/F11/F12 and all actual approval/rights gates retained. No source execution, provider calls, benchmark, pin-watch or device access.

## 3. 예정 산출물 및 순서
| 예정 경로 (logical) | 책임 |
|---|---|
| docs/spark-ai-platform/plans/P8-release/P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md | trial structure, environment, limits and abort/recovery |
| docs/spark-ai-platform/plans/P8-release/P8.3-hardware-acceptance/HARDWARE-HANDOFF-MANIFEST.json (proposed; not created) | original group/variant, prerequisite, workload, command/env/timeout, expected/actual/evidence and destination |
| tests/fixtures/p8/hardware/ | synthetic manifest/schema and missing evidence samples only when actual P8.3 starts |
| tests/contract/test_hardware_handoff.py | verify complete/negative preparation manifest without GPU |
- [ ] P8.2 integrated/READY, exact release candidate source, P1~P8.2 original groups, risk/rights and SA delta.
- [ ] prepare identity-bound trial/environment/approval/abort and rollback manifest, explicit acceptance thresholds and blocked values.
- [ ] prepare GB10 function/engine/UMA/PLE/ATS/gateway/UI/CLI, performance and install/recovery scenario procedures; no run.
- [ ] validate preparation manifest and negative cases in synthetic safe scope, record actual command/results when implemented.
- [ ] hand off P9.3/4/5/6, P8.4 exact candidate readiness and unresolved approval/limits.

## 4. 준비 검증 명세 (NOT_RUN)
| ID | 준비 산출물 및 합격 조건 | P9 실제 책임 |
|---|---|---|
| HW-01 | exact candidate SHA/tree/release/artifact/profile/engine/model/tokenizer/recipe identities | P9.3/6 |
| HW-02 | hardware/OS/kernel/driver/CUDA/Docker/arch and actual memory class inventory | P9.3 |
| HW-03 | exact target host/installation/owner, protected service and data inventory | P9.3/5 |
| HW-04 | approved scope/time/window/operator/commands/resources and independent recovery access | P9.3/4/5 |
| HW-05 | baseline UMA/storage/PLE/ATS/mount/thermal/power/network observations and UNKNOWN handling | P9.3/4 |
| HW-06 | pinned compatibility matrix and per-engine/lane applicable vs unsupported, no silent fallback | P9.3 |
| HW-07 | staged install/upgrade/migrate/owned uninstall procedure and exact previous generation | P9.5 |
| HW-08 | backup coverage, isolated verification, protected resources and rollback prerequisites | P9.5 |
| HW-09 | admitted model load/start/health and exact serving identity, semantic smoke | P9.3 |
| HW-10 | transition/stop/cancel/terminal/release/driver-held memory and no new admission if unknown | P9.3/4 |
| HW-11 | PLE/ATS/native variants, replacement/hash/mmap/UMA proof and unsupported cases | P9.3/4 |
| HW-12 | gateway API/stream/auth/management realm/UI/CLI parity and direct bypass protection | P9.3 |
| HW-13 | deterministic workload, input/output tokens, warm/cold distinction and correctness | P9.4 |
| HW-14 | TTFT/TPOT/decode TPS/end-to-end latency/errors/throughput with sample/units | P9.4 |
| HW-15 | concurrency ladder and serial correctness baseline, no unapproved stress | P9.4 |
| HW-16 | soak/stability/pressure budgets and stop limits, no uncontrolled OOM/restart | P9.4 |
| HW-17 | failure injection/recovery/previous lane and partial/unknown distinction | P9.3/5 |
| HW-18 | exact selective cleanup and positive absence, preserve external/shared refs | P9.5 |
| HW-19 | redacted evidence manifest, command/rc/count/metrics/raw artifact hash, retention | P9.6 |
| HW-20 | original group/variant mapping, approval/rights/threshold gaps and readiness decision | P9.6 |
HW20 preparation groups. Required minimum preparation checks: manifest schema/identity completeness, missing approval/limits/recovery and unknown-state rejection, original ID/variant coverage. P9.1/2 verify schema and fake/CPU regression as applicable; P9.3/4/5 execute real trials only with scope-bound approval. Proposed synthetic command `python3 -m unittest discover -s tests/contract -p 'test_hardware_handoff.py' -v` (Python 3.12, no network/GPU, tempdir/fakes, 120s); document CI `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`. HW validation test invokes actual manifest validation path; missing/duplicate/stale identity, missing approval/limits/recovery and false hardware PASS negatives. Redacted metadata only; evaluated input SHA/tree and separate evidence commit/ref, no self-hash cycle. Actual commands and numerical limits specified per approved scenario in P9 detail/at execution, no fabricated thresholds, no operational execution now.

## 5. 위험·권리·수용
[위험](../../../audits/RISK-REGISTER.md), [이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [F01/F11/F12](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [검증](../../../workflow/VERIFICATION-GATES.md).
SA01-F01~F10/F11~F13/F17~F28, SA02-F05, SA04-F05, SA05-F02/F05~F10, SA06-F01/F06/F07, SA08-F01/F03/F04/F06, SA09-F02/F04/F06/F07: all 45 original P8 risks remain REVIEW/NOT_RUN; HW01~20 link via IN/BR plans and P8.4 exact trace. F01/F11/F12 union R01/R03/R04/R08/I01/I02/D02/D05/B01/B03/B08, G1/G2/G3/G4/G5/G6/G8, B01/B03/B08 blocked; inherited owner scopes unchanged; R-03 G7 restore UNKNOWN. No new adoption or operational rights. Acceptance: preparation coverage and blocked parameters explicit, P9 routes, exact recovery and evidence, required synthetic checks and CI when implemented. No actual hardware PASS, no source/runtime change here. Owned non-force Git revert only, actual recovery separately approved. P8 3/4(IN28+BR28+HW20=76), P0.8 11/16, next P8.4, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P8-RELEASE.md): 기존 preflight/smoke/bench/concurrency/restore source/test 재사용, 정확 trial identity/ownership/ATS/PLE/all-domain limits/lease/capability-specific proof and rollback. HW20 준비만, actual P9.3/4/5 별도 승인; no invented threshold/health-only readiness. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
