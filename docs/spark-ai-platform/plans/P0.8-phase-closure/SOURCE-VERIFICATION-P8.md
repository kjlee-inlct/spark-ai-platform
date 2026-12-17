# P0.8-7 B8 — P8 원본 및 분석 근거 검증

상태 VERIFIED_WITH_LIMITATIONS (계획 근거). 입력 63a07e43035e442f79d9c2d0ff74fd969e9ba1d8, platform-ci 49964035110 SUCCESS. [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [P8 수용](../P8-release/P8-PLAN-ACCEPTANCE.md). SOURCE_ONLY, 실제 설치/복구/시험/운영 NOT_RUN.

## 1. 고정 객체 및 계획 pin

5개 계획과 전용 SOURCE-REFERENCES 본문 및 비절단 tree 대조. A=d4d82c196e378133670f1c8825537845974c0ce5, B=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D=a73e09fdea15e96b9cc5c6c6bc26e2881d4be9d9, Studio=6062680394b43e487a175c55c877350929fad2b6.

| 근거 | URL 발생 | tree/blob 확인 | 상대 경로 |
|---|---:|---:|---:|
| [P8](../P8-release/SOURCE-REFERENCES.md) | 3 | 3 | 23 |
| [P8.1](../P8-release/P8.1-installer/SOURCE-REFERENCES.md) | 26 | 26 | 17 |
| [P8.2](../P8-release/P8.2-backup-recovery/SOURCE-REFERENCES.md) | 23 | 23 | 18 |
| [P8.3](../P8-release/P8.3-hardware-acceptance/SOURCE-REFERENCES.md) | 19 | 19 | 20 |
| [P8.4](../P8-release/P8.4-release-readiness/SOURCE-REFERENCES.md) | 14 | 14 | 19 |
| 합계 | 85 | 85 | 97 |

고유 68/68 tree/path/blob 확인, R-01 A=D 19/19, B 12 동일/7 변경, Studio 3. 별도 프로젝트 4경로: pin-watch/layout ADAPT, platform-ci 및 고지 PROJECT_ONLY. 선언 blob 불일치 0, 상대 경로 누락 0. B 변경 파일은 아래 고정 tree 객체만 확인; 전체 본문/신규 줄 대응/포팅 미확정. [기존 delta](../../audits/P0.8-CONSISTENCY-REVIEW-B.md), [갱신 경계](SOURCE-SYNC-BOUNDARIES.md) 유지.

| B 변경 원본 | blob |
|---|---|
| [get.sh](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/get.sh) | 8e5ba73d5180e136ea90ec998018def508516d62 |
| [install.sh](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/install.sh) | efa744e274ebe7569937800292adfcdb5c78a187 |
| [uninstall.sh](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/uninstall.sh) | fd92248b6b1d6772b87b5de607880a5797224ad4 |
| [dashboard/install-dashboard.sh](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/dashboard/install-dashboard.sh) | 745e074b63fd8f187c5f11f5f91f62f68ecbebf4 |
| [dashboard/install-agent.sh](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/dashboard/install-agent.sh) | a6f0d87edc47395706cb098a8b53d327ed1b67e0 |
| [lanes/vllm-lane.sh](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/lanes/vllm-lane.sh) | b238ebf3b85c163ecc04db9ad950adccea6aac1b |
| [tools/check-pins.sh](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/tools/check-pins.sh) | 7c598189814c0e2ccd9b53d61c1cce603baecd3a |

초기 P8.1 57dd477b72191a30dd64da33a49ad5758ad2ac06 8 pin, P8.2 fe224c5cf56bc8cf81d6eb77b08891e3fcfe0f1c 6 pin, P8.3 5c790c5846fa003b6ecf55b3513e2f44a3348c9d 6 pin, P8.4 47ba24b07f58986c27417e4fd1489033d458bd88 5 pin, 총 25 직접 pin 일치(중복 path 포함). 4개 초기 project tree에서 legacy 19/19 각각 D와 일치. SAME_BLOB은 identity만 의미. P8.1 초기 CI 49802748538 FAILURE 및 문서 표현 정정 이력 유지.

## 2. 고정 원본 직접 검토

31 고유 줄 범위(30 직접 범위 및 check-pins L143~161은 L137~161에 포함), 7개 무구간 ADAPT tree 확인. 동일 blob B/D 중복 본문 조회 제외. 아래 EOF 정정 후 유효 줄 기준.

| 원본 | blob | 관찰 |
|---|---|---|
| [get.sh:L345–409](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/get.sh#L345-L409) | 024f799800a9d86d655a97a8b6ac6606447253a5 | ref/worktree mutation |
| [install.sh:L1–55](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/install.sh#L1-L55) | 392533e641cc49e04a7970b43ee2d03f89946a2a | rerun claim / staging |
| [uninstall.sh:L1–100](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/uninstall.sh#L1-L100) | 87f22390a8bd451334c28477e94a1115a32b0cac | inventory, not owner proof |
| [dashboard/install-dashboard.sh:L89–131](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/install-dashboard.sh#L89-L131) | c87926af58eef482f89482a012604d51b41bd19e | unit before sudoers validation |
| [dashboard/install-agent.sh:L138–166](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/install-agent.sh#L138-L166) | 4c08e61586cdaec9e1051df9c6b8ee5fe2ca013c | secret migration |
| [lanes/conformity.py:L585–637](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/conformity.py#L585-L637) | 73ce683f29a63c0192a5552027a83faf59663ed7 | choice vs observation |
| [tests/test_install_plan_list.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_install_plan_list.py#L1-L85) | a750fb2dc8b45e16893a88e49c953f625bf19d52 | synthetic choice regression |
| [tests/test_uninstall_inventory.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_uninstall_inventory.py#L1-L85) | 2ac711d902cdc8ed981cdc5fddd8e176886bf828 | static pins inventory |
| [dashboard/registry.py:L482–623](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/registry.py#L482-L623) | 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | shared reference/delete boundary |
| [dashboard/cockpit.py:L8534–8585](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L8534-L8585) | 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | image replan/guard |
| [dashboard/cockpit.py:L8924–8958](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L8924-L8958) | 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | runtime cleanup / positive proof |
| [lanes/vllm-lane.sh:L362–455](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/vllm-lane.sh#L362-L455) | 52c3ba9a792b9bd2194064e2a727e225669dfe6a | prove and EXIT restoration |
| [lanes/ple-table.py:L245–335](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/ple-table.py#L245-L335) | 0dc953032a773a4019c4c8d39a5d5862a29016b8 | PLE revision/mapping |
| [uninstall.sh:L277–309](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/uninstall.sh#L277-L309) | 87f22390a8bd451334c28477e94a1115a32b0cac | stop/removal/host setting |
| [tests/test_switch_native_restore.py:L1–72](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_switch_native_restore.py#L1-L72) | c3cf0884baa9d0547617de4e330481e227ab3d8d | stub restoration |
| [tests/test_engine_preflight.py:L1–70](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_engine_preflight.py#L1-L70) | 48ed04f2f1f38b72fa238d58294a668814686121 | fake proc / GPU guard setup |
| [tests/test_install_smoke.py:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_install_smoke.py#L1-L65) | e040c8348d102ad021b60fb263e886ce38a7e7d2 | stub smoke |
| [bench/bench.sh:L1–70](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/bench.sh#L1-L70) | c897737fc805b531ee91f6d67181971154e35884 | health/measurement setup |
| [bench/conc-check.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/bench/conc-check.py#L1-L85) | e0183c726acb08c638b79134da225fba8bb60b3c | fixed workload |
| [tests/test_side_lane_restore_lists.py:L1–45](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_side_lane_restore_lists.py#L1-L45) | d00a164c5a78890473bb97976063276169999e3f | static restore coverage |
| [tools/check-pins.sh:L137–161](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tools/check-pins.sh#L137-L161) | 1bef47f017adad9e1d08286224f83a481fbf368e | external query boundary |
| [.github/workflows/pin-watch.yml:L11–60](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/.github/workflows/pin-watch.yml#L11-L60) | 160653bb803d9e4cc7463cb2744bdce3b7c74664 | upstream issue write |
| [tests/test_layout.py:L176–186](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_layout.py#L176-L186) | 88e51ac7e72cd01bf34d8b95ef6fb2676b7b3a09 | upstream moved path guard |
| [install.sh:L1–75](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/install.sh#L1-L75) | 497ed734a07a9b6b62f83523f514be86d2bced10 | interactive/default distinction |
| [doctor.py:L1–85](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/doctor.py#L1-L85) | 153ffa341b0bfc8ab6ee76fb391c364ce7261ada | probe status/timeout |
| [recovery.py:L1–95](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recovery.py#L1-L95) | 1cef4272cabe854cbb494272448a587ec3d10f4c | prefix/in-memory/DB/unknown |
| [.github/workflows/platform-ci.yml:L1–25](https://github.com/kjlee-inlct/spark-ai-platform/blob/a73e09fdea15e96b9cc5c6c6bc26e2881d4be9d9/.github/workflows/platform-ci.yml#L1-L25) | 78383a21827adfbb80f7ff2d8d1f5092f2c0a36e | project CI policy |
| [.github/workflows/pin-watch.yml:L11–60](https://github.com/kjlee-inlct/spark-ai-platform/blob/a73e09fdea15e96b9cc5c6c6bc26e2881d4be9d9/.github/workflows/pin-watch.yml#L11-L60) | 5df6ad0ffdfc216425f8e158df9962f04c228836 | manual trigger / issue write |
| [tests/test_layout.py:L176–186](https://github.com/kjlee-inlct/spark-ai-platform/blob/a73e09fdea15e96b9cc5c6c6bc26e2881d4be9d9/tests/test_layout.py#L176-L186) | bfa3409f34da9f6624ca4d23babb0ca2863c7728 | project root guard |
| [docs/spark-ai-platform/THIRD-PARTY-LICENSES.md:L3–11](https://github.com/kjlee-inlct/spark-ai-platform/blob/a73e09fdea15e96b9cc5c6c6bc26e2881d4be9d9/docs/spark-ai-platform/THIRD-PARTY-LICENSES.md#L3-L11) | 7eebcd3365324e7774be99f96ffe7338685227df | rights vs reported permission |

전체 파일 응답으로 EOF 2건 정정: tests/test_switch_native_restore.py 75→72, tests/test_side_lane_restore_lists.py 65→45. P8 전용 근거/계획의 해당 링크·plain-text 범위만 정정. 기존 입력 SHA 원문 보존, blob/요구/체크리스트 변경 없음.

## 3. 의미 및 기존 시험 근거

- IN: legacy bootstrap backup ref, checkout/forced update와 제품 release/installer를 분리. read-only plan은 ref/worktree/host 변경 승인 아님. generic rerun claim은 durable step journal/idempotency 증거가 아니다. unit/sudoers/secret을 별도 검증된 staging transaction으로 처리하며 transport-only probe를 READY로 판정하지 않는다. Studio noninteractive default는 사용자 승인 대체 불가.
- BR: reference graph, active writer/reader, exact ownership and canonical identity, positive absence proof 필요. 이름/prefix나 조회 오류의 빈 목록을 삭제 허가로 취급하지 않는다. manifest/backup 존재 ≠ restore proof. PLE revision/hash/active mapping과 이전 generation의 복원/READY 증거를 test result와 분리. 실제 삭제/복구/host 변경 미승인.
- HW: fake GPU/preflight와 실기 release evidence 구분. semantic smoke와 exact target/generation 확인, B6의 workload/cache/metric 범위 유지. 실제 GB10/engine/benchmark는 별도 승인 및 P9 이관. 역사적 성능 수치는 새 실기 증거 아님.
- RA: project platform-ci policy와 full suite, hardware, release approval 구별. pin-watch manual trigger/issue-write 및 check-pins 외부 query는 별도 승인, 실행 없음. upstream sync, product release, device update 독립. root layout과 원 고지 유지. 배포 artifact 권리/보존/승인 분리.
- 기존 시험 6개 전체 파일 확인: install_plan_list L61~80 선택/추천, uninstall_inventory L71~101 static pin, switch_native_restore 전체 72줄 stub, engine_preflight L131~145 fake held memory, install_smoke L52~68 timeout/corrupt/empty, side_lane_restore_lists L29~41 static Conflicts/boot coverage. 실제 실행이 아니라 assertion 본문 근거. IN28+BR28+HW20+RA18=94 그룹 및 [45 위험](../P8-release/P8-RISK-TRACE.md) 원 owner/variant/합격 조건 유지.

## 4. 분석·권리 및 수용

16 고유 분석 문서 본문 확인: [delta](../../audits/P0.8-CONSISTENCY-REVIEW-B.md), [F01/F11/F12](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [R01](../../research/repositories/ALZEO-ANALYSIS.md), [R02](../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [R03](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md), [G1~8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md), [설치 감사](../../audits/INSTALLER-AUDIT.md), [SA01](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [SA02](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA05](../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA08](../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA10](../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md), [SA02 cleanup](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-03-UI-DELETE-CLEANUP.md), [SA04](../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA06](../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md). 별도 source sync/P8 수용·위험표 본문 확인. F01/F11/F12 R01/R03/R04/R08/I01/I02/D02/D05/B01/B03/B08, B01/B03/B08 BLOCKED 및 G1/G2/G3/G4/G5/G6/G8 유지. R-03 동일 설치·복구·릴리스 구현 미확인 INDEPENDENT/N/A, 이번 신규 조회 없음, 이전 404/G7/restore UNKNOWN 유지. R-02 참고/조건부, 실제 복사/채택 없음. 기존 위험 REVIEW/NOT_RUN 유지.

결론: P8 5/5 계획 근거 VERIFIED_WITH_LIMITATIONS, 누적 43/50. -7 미체크/14/16, 다음 B9 P9 7개. 실제 NOT_RUN/NOT_CERTIFIED. C/D/E/-8 잔여.
