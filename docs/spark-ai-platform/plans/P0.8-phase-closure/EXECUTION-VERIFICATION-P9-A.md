# P0.8-7 C9-A — P9.1/2 실행 계획 검증

입력 `923ee8923e64ec3b2349ddefa7d386055166fdac`, tree `3924c6c9660248baddbb5c83ab369012fbf4a734`, platform-ci 49993771550 SUCCESS, PR #9 Draft. develop 4c59987b62eb156a2bba320f8767c4088ffc1c35 기준 ahead 97 / behind 0. SOURCE_ONLY 정적 계획 검토. [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [P9 상위](../P9-validation/implement_plan.md), [P9 수용](../P9-validation/P9-PLAN-ACCEPTANCE.md). 실제 제품/fixture/전체 CPU/실기 실행 없음, NOT_RUN/NOT_CERTIFIED.

## 1. 기존·예정 자산

고정 입력 recursive tree truncated=false. P9.1 계획의 3개 및 P9.2의 12개 기존 경로 blob 15/15 일치. P9.1의 예정 3경로와 P9.2의 2경로는 모두 부재(계획 대상이지 결함 아님).

| Child | 기존 / 예정 | 책임 |
|---|---|---|
| [P9.1](../P9-validation/P9.1-unit-contract/implement_plan.md) | 3 / 3 | unit/contract/negative 및 ledger |
| [P9.2](../P9-validation/P9.2-cpu-integration/implement_plan.md) | 12 / 2 | CPU/Fake integration, legacy 및 isolation |

- P9.1 기존: `tools/platform_ci.py` a74bd42c07d7979cc1b7d9d1ffc0a096ee514002; `tests/test_platform_ci.py` 365c0fbe91c0a57d949a531ea37d475f731a5af8; `tests/test_layout.py` bfa3409f34da9f6624ca4d23babb0ca2863c7728.
- P9.2 기존: `tests/run_suite.py` 6a4b9a1947e81d08d9edd32ae18302477f7af9c8; `tests/run_single.py` eefed176b358ef3887cef5338726bf2de5dbb623; `tests/suite_reaper.py` 62d09a1effc85ce7241e6b2ac16b249388c0e641; `tests/declared.py` 39dfa6b8d78b92831065dc8a6eb6b0ba183477d5; `tests/test_suite_isolation.py` 3d3d553263276cc6606e19c52d3a92c3be576d36; `tests/test_engine_preflight.py` 48ed04f2f1f38b72fa238d58294a668814686121; `tests/test_ple_table.py` 1dbbae2bf107247537b6fbe05c1847a867c4cb8b; `tests/test_proxy_abort.py` def241ffedf1e0b482a138bf0f30ca4fd887f327; `tests/test_fresh_machine.py` 03caefeeb77339fa88b52dfac40f1895b8692f33; `tools/ci-local.sh` 2b77ea76e0a8f430a7c534b090dde30b3fb41741; `.github/workflows/ci.yml` 701f0e3880ba5246bbf01657e9c7ecb6eaaf86f3; `.github/workflows/nightly.yml` 5a80a03e9c82d0dd4a05d4703ac0cd268a378875.
- 예정: `tests/manifest/p9`, `tools/validation`, `tests/contract/test_validation_ledger.py`, `tests/integration/test_p9_cpu_acceptance.py`, `tests/contract/test_cpu_runner.py`. 기존 tools/tests 하위이므로 신규 root 승인 불필요; 실제 package/import/fixture/schema 및 exact 파일 목록은 착수 시 확정. `tests/test_layout.py` L19~24, L98~105 root 규약 유지.

## 2. 실행 경계 및 발견

P9.1: [ledger 계약](../P9-validation/P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md), VL-01~16(16 계획 그룹). 독립 expected variant와 실제 collected ID/실행 결과, schema/negative/권리·승인/과거 FAIL, no forbidden effects; root Python 3.12-compatible CPU, owned temp HOME/fixture, offline. 예정 unittest discover unit/contract/ledger, 기존 script는 original command와 cwd; mandatory layout/platform policy. 발견 C9-A1: unittest discover 자체는 개별 case timeout이나 외부 effect containment를 제공하지 않는다. 실제 구현은 독립 수집 및 enforceable per-case/outer wall budget, owned child cleanup proof, no empty/skip PASS를 계약에 보강. 계약상 120s는 계획 ceiling이지 실제 측정 또는 실행 결과가 아니다. 실제 테스트 경로/manifest의 부재는 그대로 유지.

P9.2: [CPU 실행 계약](../P9-validation/P9.2-cpu-integration/CPU-INTEGRATION-CONTRACT.md), IV-01~22(22 계획 그룹). tree에서 root direct Python test 294, dashboard direct Python 93 / mjs 10을 재계수하여 기존 기록과 일치. 이는 test 파일 수이지 실행/수용 수가 아니다. run_suite.py L88~89 top-level glob, L102~115 dashboard cwd 및 file timeout 1800s, L141~174 outer report/rc; run_single.py L89~90 root-only unittest, L112~115 subprocess timeout 없음, L126~177 one-process 및 skip 검사. suite_reaper.py L171~216 Linux prctl/fork, blocking wait 이후 owned descendant 검사 및 cleanup: outer hang bound가 아니며 foreign host process에 적용 금지. 발견 C9-A2: grouped/one-process도 별도 enforceable watchdog/owned containment가 필요, 대기 중 timeout 시 reaper 자체 강제 종료만으로 cleanup 완료로 보지 않는다. 실제 독립 witness/empty/skip/count 검증 및 nested/browser/legacy selector 명시. 발견 C9-A3: ci-local.sh L30 YAML load, L170 bash 실행, L239~285 worktree 생성/remove --force/prune 포함. 기본 SOURCE_ONLY에서 전체 launcher 실행 및 실제 checkout/worktree 삭제·prune 금지, 격리 실행 스텝별 승인/효과 판정; 원 workflow와 test floors 유지. 별도 승인 없는 provisioning/external calls 미실행. 기존 runner 전체 안전성 또는 test PASS를 주장하지 않는다.

## 3. 원 시험 이관의 정적 독립 대조

현재 8개 원 수용표에서 첫 ID/owner 행을 추출하고, P1 공통 P9.1/2 및 P2 4번째 열, 나머지 3번째 열의 주요 route를 사용. 두 [P1~P4 이관표](../P9-validation/TRANSFER-GROUPS-P1-P4.md), [P5~P8 이관표](../P9-validation/TRANSFER-GROUPS-P5-P8.md)의 묶음 ID를 개별 행으로 확장하여 (owner, ID, 주요 route) 튜플을 비교했다. 572 원행/572 이관행, 양쪽 572 고유 튜플, 누락 0/추가 0, 35 owner, 550 raw ID. P2/P5/P8 RA 충돌 namespace 유지. 기존 C1~8 보충 목적지 기록은 유지; variant/actual selector 수·실제 결과는 미확정. P9 자체 그룹과 원 572를 중복 집계하지 않는다.

## 4. 제한 및 재개

SA08-F01/F03/F04/F06 REVIEW/NOT_RUN, 기존 SA08-F05 CLOSED/PASS_SOURCE_ONLY 이력 보존; [위험](../../audits/RISK-REGISTER.md), [권리 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md) 기존 88 위험/24 후보/G1~8 및 R-03 G7/복원 UNKNOWN 유지. no blanket acceptance. Owned non-force Git correction only, actual host recovery 별도 승인. C9-A 2/6, C 누적 37/41 제한 명시 검토. 다음 C9-B P9.3~9.6의 예정 경로, 승인/실행·정확 identity/limits/rollback 및 GV22/PV24/RV26/FV24(96 그룹) 검토 후 C9 종합 및 D/E. -7 미체크, 14/16. P1/P9 실제 착수 금지.
