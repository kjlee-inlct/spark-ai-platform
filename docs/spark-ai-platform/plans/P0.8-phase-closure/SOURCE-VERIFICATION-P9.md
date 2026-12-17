# P0.8-7 B9 — P9 검증 계획 원본 및 분석 근거 검증

상태 VERIFIED_WITH_LIMITATIONS (계획 근거). 입력 29440604f58116f87f52d4e56fc3b4bf189cf334, platform-ci 49970121873 SUCCESS. [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [P9 수용](../P9-validation/P9-PLAN-ACCEPTANCE.md). SOURCE_ONLY, 실제 P9 시험 및 인증 NOT_RUN/NOT_CERTIFIED.

## 1. 고정 객체 및 계획 pin

A=d4d82c196e378133670f1c8825537845974c0ce5, B=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D=797922ff0e2eeea2bf631dd402a5fb39b51d89cb. 비절단 tree와 7개 계획별 SOURCE-REFERENCES 본문 대조.

| 대상 | URL 발생 | tree/blob 확인 | 상대 경로 |
|---|---:|---:|---:|
| [P9](../P9-validation/SOURCE-REFERENCES.md) | 0 | 0 | 34 |
| [P9.1](../P9-validation/P9.1-unit-contract/SOURCE-REFERENCES.md) | 5 | 5 | 29 |
| [P9.2](../P9-validation/P9.2-cpu-integration/SOURCE-REFERENCES.md) | 36 | 36 | 32 |
| [P9.3](../P9-validation/P9.3-gb10-engine/SOURCE-REFERENCES.md) | 24 | 24 | 30 |
| [P9.4](../P9-validation/P9.4-performance-stability/SOURCE-REFERENCES.md) | 24 | 24 | 27 |
| [P9.5](../P9-validation/P9.5-install-recovery/SOURCE-REFERENCES.md) | 28 | 28 | 26 |
| [P9.6](../P9-validation/P9.6-release-acceptance/SOURCE-REFERENCES.md) | 12 | 12 | 30 |
| 합계 | 129 | 129 | 208 |

고유 122/122 접근/tree/blob 일치, 44 project path: A=D 35, B 31 동일/4 변경(switch-model.sh, install.sh, uninstall.sh, tests/test_update_no_boot_lane.py); project ADAPT 4(layout, ci, nightly, pin-watch), PROJECT_ONLY 5. ADAPT 원본 8개 무구간 참조 tree 확인, 전체 변경 본문/채택 미확정. 초기 계획별 직접 pin 3/12/8/8/10/6=47/47, 44 고유 path 초기 project tree와 D 일치. R-02/R-03 동일 신규 P9 harness는 독립; P1~8 기존 원본 근거 유지, 이번 신규 R-03 조회 없음.

## 2. 지정 원본 구간

47 계획별 줄 범위 중 동일 blob/범위 중복 1개 제외, 46 고유 구간 본문 직접 조회. 아래 EOF 정정 후 범위. A/D의 고정 링크 및 blob은 원 SOURCE-REFERENCES/초기 계획에 함께 고정되어 있다.

| Task | 고정 원본 줄 |
|---|---|
| P9.1 | [tools/platform_ci.py:L13–113](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/tools/platform_ci.py#L13-L113) |
| P9.1 | [tests/test_platform_ci.py:L12–53](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/tests/test_platform_ci.py#L12-L53) |
| P9.1 | [tests/test_layout.py:L98–186](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/tests/test_layout.py#L98-L186) |
| P9.2 | [tests/run_suite.py:L1–115](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/run_suite.py#L1-L115) |
| P9.2 | [tests/run_single.py:L1–150](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/run_single.py#L1-L150) |
| P9.2 | [tests/suite_reaper.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/suite_reaper.py#L1-L85) |
| P9.2 | [tests/declared.py:L1–48](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/declared.py#L1-L48) |
| P9.2 | [tests/test_suite_isolation.py:L1–80](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_suite_isolation.py#L1-L80) |
| P9.2 | [tests/test_engine_preflight.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_engine_preflight.py#L1-L85) |
| P9.2 | [tests/test_ple_table.py:L1–90](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_ple_table.py#L1-L90) |
| P9.2 | [tests/test_proxy_abort.py:L1–105](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_abort.py#L1-L105) |
| P9.2 | [tests/test_fresh_machine.py:L1–70](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_fresh_machine.py#L1-L70) |
| P9.2 | [tools/ci-local.sh:L1–125](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tools/ci-local.sh#L1-L125) |
| P9.2 | [.github/workflows/ci.yml:L1454–1595](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/.github/workflows/ci.yml#L1454-L1595) |
| P9.2 | [.github/workflows/nightly.yml:L1–33](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/.github/workflows/nightly.yml#L1-L33) |
| P9.3 | [lanes/engine-preflight.sh:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/engine-preflight.sh#L1-L65) |
| P9.3 | [lanes/flash-ats-check.sh:L1–32](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/flash-ats-check.sh#L1-L32) |
| P9.3 | [lanes/ple-table.py:L1–55](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/ple-table.py#L1-L55) |
| P9.3 | [lanes/boxmem.py:L1–55](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/boxmem.py#L1-L55) |
| P9.3 | [switch-model.sh:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/switch-model.sh#L1-L65) |
| P9.3 | [tests/test_engine_health_no_generation.py:L1–40](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_engine_health_no_generation.py#L1-L40) |
| P9.3 | [tests/test_proxy_abort.py:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_abort.py#L1-L65) |
| P9.3 | [tests/test_engine_config_read_only.py:L1–45](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_engine_config_read_only.py#L1-L45) |
| P9.4 | [bench/bench.sh:L1–203](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench.sh#L1-L203) |
| P9.4 | [bench/bench-matrix.sh:L1–96](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench-matrix.sh#L1-L96) |
| P9.4 | [bench/conc-check.py:L72–152](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/conc-check.py#L72-L152) |
| P9.4 | [bench/bench-agent.py:L102–242](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench-agent.py#L102-L242) |
| P9.4 | [bench/bench-systemone.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench-systemone.py#L1-L85) |
| P9.4 | [tests/test_bench_median.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_bench_median.py#L1-L85) |
| P9.4 | [tests/test_bench_agent_exits.py:L1–70](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_bench_agent_exits.py#L1-L70) |
| P9.4 | [tests/test_gpu_clock_removal.py:L1–75](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_gpu_clock_removal.py#L1-L75) |
| P9.5 | [install.sh:L1–55](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/install.sh#L1-L55) |
| P9.5 | [uninstall.sh:L1–60](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/uninstall.sh#L1-L60) |
| P9.5 | [tests/test_install_plan_list.py:L1–75](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_install_plan_list.py#L1-L75) |
| P9.5 | [tests/test_install_records_release.py:L1–70](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_install_records_release.py#L1-L70) |
| P9.5 | [tests/test_install_crash_loop.py:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_install_crash_loop.py#L1-L65) |
| P9.5 | [tests/test_uninstall_inventory.py:L1–75](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_uninstall_inventory.py#L1-L75) |
| P9.5 | [tests/test_uninstall_reclaim.py:L1–70](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_uninstall_reclaim.py#L1-L70) |
| P9.5 | [tests/test_update_no_boot_lane.py:L1–80](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_update_no_boot_lane.py#L1-L80) |
| P9.5 | [tests/test_update_waits_for_load.py:L1–75](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_update_waits_for_load.py#L1-L75) |
| P9.5 | [tools/upstream_archive.py:L1–65](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/tools/upstream_archive.py#L1-L65) |
| P9.6 | [.github/workflows/platform-ci.yml:L1–44](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/.github/workflows/platform-ci.yml#L1-L44) |
| P9.6 | [.github/workflows/pin-watch.yml:L11–60](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/.github/workflows/pin-watch.yml#L11-L60) |
| P9.6 | [tools/platform_ci.py:L1–75](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/tools/platform_ci.py#L1-L75) |
| P9.6 | [tests/test_install_records_release.py:L1–70](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_install_records_release.py#L1-L70) |
| P9.6 | [dashboard/tests/test_cockpit_version.py:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/tests/test_cockpit_version.py#L1-L65) |
| P9.6 | [docs/spark-ai-platform/THIRD-PARTY-LICENSES.md:L1–23](https://github.com/kjlee-inlct/spark-ai-platform/blob/797922ff0e2eeea2bf631dd402a5fb39b51d89cb/docs/spark-ai-platform/THIRD-PARTY-LICENSES.md#L1-L23) |

EOF 5건: nightly.yml 35→33, tests/declared.py 55→48, flash-ats-check.sh 34→32 (전체 파일 확인), bench.sh 204→203, bench-matrix.sh 97→96 (B6 동일 blob 전체 파일 근거 및 이번 구간 확인). 각 SOURCE-REFERENCES/초기 계획 링크 정정. 원본 코드/Blob/요구 및 체크리스트 변경 없음. 기존 입력 SHA 원문 보존.

## 3. 의미 및 검증 경계

- VL16: platform_ci의 canonical path/DAG/문서 검사는 제품 시험이 아님. test_platform_ci의 임시 경로/invalid case assertion과 layout 정책 보존. P9.1 원 owner-qualified group + variant + actual selector ledger 검증, P9.2~6 실제 실행 책임과 분리.
- IV22: run_suite per-file 실행 및 serving contact 관측, run_single grouped/one-process와 skip 허용, declared count, suite_reaper 및 HOME leakage 근거 확인. 기존 runner는 보안 sandbox 아님. 별도 허용 환경/명령/timeout, 기대 test inventory, 실기·외부 접촉 방지 및 test-owned process만 정리. ci/nightly manual job 및 의존성 준비는 별도 승인.
- GV22: engine preflight 및 ATS unknown 처리, PLE plan/copy/mount 차이, memory class와 실제 admission 구별. health≠generation, read-only mount≠secret isolation, fake abort≠실기 종료 증거. switch-model 실제 변경 금지; approved actual GB10 identity/lease/restore 증거 요구.
- PV24: B6의 wall clock, usage fallback, paired delta, serial/concurrent contamination, cache flush, partial exit와 hosted corpus 경계 유지. 정확한 workload/denominator, 실패/skip 분리, 동일 조건 품질/자원/안정성. GPU clock cap restoration은 별도 승인/소유권.
- RV26: B8의 durable receipt/positive ownership/restore 증거, install receipt와 clone HEAD 분리. 기존 설치·복구 test harness 본문은 synthetic 패턴이며 실제 복원 성공 아님. Git archive와 장비 backup 구별.
- FV24: exact final SHA/CI 및 installed receipt vs code-on-disk 구별. 외부 pin-watch 및 issue write 미실행, release 승인/rights/실기 결과 별도. 계획 수용과 운영 인증 구별.

## 4. 이관 및 분석

[등록부](../P9-validation/TRANSFER-GROUP-INDEX.md), [P1~4](../P9-validation/TRANSFER-GROUPS-P1-P4.md), [P5~8](../P9-validation/TRANSFER-GROUPS-P5-P8.md), [P9 수용](../P9-validation/P9-PLAN-ACCEPTANCE.md) 본문 확인. 기존 572 원 그룹/35 child와 P9 자체 134 그룹/6 child 분리, 실제 variant/test count 미확정. 원 그룹별 owner/ID/route 및 전체 실행 가능성 재검증은 C 단계에서 수행. 이전 -6의 572/572 정적 추적 근거 유지.

17 고유 분석 문서 본문 확인: [SA 인덱스](../../audits/source-analysis/README.md), [F01~12](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [위험 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [SA08](../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [등록부](../../audits/RISK-REGISTER.md), [SA02](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA04](../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA05](../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA06](../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA01](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [SA03](../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md), [SA07](../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md), [SA09](../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [C09](../../research/comparisons/BENCHMARK-COMPARISON.md), [설치 감사](../../audits/INSTALLER-AUDIT.md), [SA10](../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md). 기존 88 위험/24 후보/G1~8, R-03 G7/복원 UNKNOWN, B01/B03/B08 및 이전 접근 제한 유지. 실제 신규 fixture, CPU full suite, GB10, benchmark, 설치/복구, release NOT_RUN.

결론: B9 P9 7/7 VERIFIED_WITH_LIMITATIONS, B 전체 50/50 계획별 원본 근거 점검 완료(접근 불가 및 권리 제한 명시, 실제 채택 아님). -7 미체크/14/16. 다음 C 41 child 파일·명령·fixture·승인·이관 실행 가능성 검증. D/E/-8 잔여.
