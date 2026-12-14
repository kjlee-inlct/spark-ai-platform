# P0.5-6 — 분기 브랜치 출처 감사

2026-12-14 P0.5-6: 입력 581d6aee97d59cb74aceac42c306ee8c826ac256, platform-ci 49200223278 SUCCESS. 원격 branch 11개 compare, 실제 diverged 2개 upstream head 및 MIT LICENSE blob 일치. 고유 commit 12개/변경 경로 39개 기록, develop 동일 경로 비교 ABSENT 28/DIFFERENT 11/MATCH 0. 분기 출처 감사 DONE (정적 범위), merge/cherry-pick 없음. P0.5 6/8, 다음 P0.5-7 라이선스 게이트 및 통합 매트릭스. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 입력 및 범위
기준 develop 5c5bfa09c519ea8690ab0dab507be0e5300f8426. 앞선 동일 head 조사에서 GitHub REST branches 첫 페이지 per_page=100 반환 11개, 각 고정 head와 develop compare의 ahead/behind/merge-base를 확인하였다. develop recursive tree 비절단. 원본 hasso5703/alzeo의 두 분기 head를 직접 조회하여 일치 확인했다. 이번 기록은 그 조사 근거의 영구 보존이며 전체 파일 본문·권리·실행 검증이 아니다. 직전 작업의 도구 호출 한도 오류로 미커밋된 결과를 복구한다. [단계 5 분류](EXTERNAL-SOURCE-AUDIT-P0.5-5.md), [출처 정책](../SOURCE-PROVENANCE.md).

| branch | head | 상태 | ahead | behind |
|---|---|---|---:|---:|
| develop | 5c5bfa09c519ea8690ab0dab507be0e5300f8426 | identical | 0 | 0 |
| main | d4d82c196e378133670f1c8825537845974c0ce5 | behind | 0 | 116 |
| upstream/alzeo-baseline | d4d82c196e378133670f1c8825537845974c0ce5 | behind | 0 | 116 |
| docs/git-workflow-policy | 20325118083e519afce06d65adf8cddee4c55281 | behind | 0 | 108 |
| docs/gov-02-task-closure | 4d9f1020388b98515806b46c89f6d5a84192a126 | behind | 0 | 93 |
| docs/p0.2-source-inventory | 237e767feea0a2e020acc5c161ca634ae877d333 | behind | 0 | 95 |
| test/p0.3-ci-baseline | 796e30db12a4ac8c091dc2dcd671e09082f51cb4 | behind | 0 | 80 |
| docs/p0.4-safety-audit | 8a92754c9a5d7c94f530644e4b574436a5ef7f4d | behind | 0 | 1 |
| docs/p0.5-source-provenance | 581d6aee97d59cb74aceac42c306ee8c826ac256 | ahead | 51 | 0 |
| claude/epic-mccarthy-evpuhg | c683c66e91bddf1cd73a348b7512614ddb9921e0 | diverged | 3 | 1596 |
| feat/platform-doctor | bc03cc8812430f433fed3870e596db4c31f1634f | diverged | 9 | 1961 |

behind branch의 공통 조상은 각각 자신의 head, 현재 Task branch의 공통 조상은 develop head. 두 역사적 분기의 공통 조상은 아래와 같다. 현재 Task branch는 정상 ahead이며 역사적 diverged branch와 구분한다.

## claude/epic-mccarthy-evpuhg

공통 조상 e07dd47efc6668014030d31e8ed58bfce3a7ad7a, head c683c66e91bddf1cd73a348b7512614ddb9921e0. [원본 upstream](https://github.com/hasso5703/alzeo/tree/c683c66e91bddf1cd73a348b7512614ddb9921e0), [고정 compare](https://github.com/kjlee-inlct/spark-ai-platform/compare/e07dd47efc6668014030d31e8ed58bfce3a7ad7a...c683c66e91bddf1cd73a348b7512614ddb9921e0). upstream head 및 MIT LICENSE blob 2caa5f9146b42ea44412061fe38c27d82fac6119 일치.

| 고유 commit | 제목 원문 |
|---|---|
| 359bd5961c7d1f2a30792bcff606de7b38e39a90 | docs: a cloud review of v1.37.7, five measured recommendations and their first steps |
| 1a7244da9ae1aa3dfa916345ee32491a06179af3 | docs/reviews: the environment probe of patch 2 finds a leak test_env_isolation.py misses |
| c683c66e91bddf1cd73a348b7512614ddb9921e0 | docs/reviews: affected-tests.py missed no failing test file on five one-line mutants |

변경 21개 모두 added, develop 동일 경로 ABSENT. 다음 표의 prototype 경로는 docs/reviews/2026-10-21-prototypes/ 기준 상대 경로이며 첫 행만 전체 경로이다.

| 경로 | branch blob |
|---|---|
| docs/reviews/2026-10-21-plan-amelioration.md | 47c25bf1f5f2ca1a1e80833375c4e9024deae3f5 |
| README.md | a0f23dea64b7bddcfd675a1c0d13dc4729fa8ef0 |
| claude/CLAUDE.project.md | 2e16c25cbd4f4232ebfc6c26397473424442503c |
| claude/agents/repo-reviewer.md | 2a0453615157e8bb7fdad8f00f9197abcbded107 |
| claude/hooks/fast-checks.sh | 3dc0d0a9dc119e3304850b6deb83fbdba34246e2 |
| claude/hooks/guard-release.sh | 6177dfd53897ba61277b36485423ca4d37533dff |
| claude/inventory.sh | cd8fc76620b6c4f7ca5481b7db8b074bdf04f03e |
| claude/settings.proposed.json | 4e6fe48faeca0bfb7b476e821cd90ea6e4a9c15c |
| claude/skills/new-lane/SKILL.md | 514f2d0e52072f604a47ce0c75336e344b6b1e8c |
| claude/skills/qualify-lane/SKILL.md | 0431d9f455aa2e7f29f634fa10ed63f4d1b8d66e |
| claude/skills/release/SKILL.md | 5dbaa6bea4e44070e91f24061b221d15d5923 |
| github/ci-promote-job.yml | 258954b8bf52793a2a4c9a370061cba69a328a5f |
| lanes.toml | e2af7f4c2cbfa2af145e1ae76b944c9f15de8a52 |
| patches/ci-local-stamp.diff | 31517c4fcfe41eab168c354bd7b4516d61b82504 |
| patches/cockpit-env-leak.diff | 27e8fd2bb1e9d1ceb8d6ad181bc06666a93ef215 |
| patches/env-probe-instead-of-rerun.diff | fd40fe6efb648eed7a7ba95b6c56020ff35b15ee |
| patches/proxy-drop-test-race.diff | 46206fdcc5b20e5eb61d27672ba5a399d13bd9e8 |
| patches/test-text-lane-reduced.diff | cd618be5a0af4750564126fee67d136554728a3e |
| tools/affected-tests.py | 7b24d131a80fadaaf9f039dcc8fdd6399566510d |
| tools/anchor-ratchet.py | 647677f2242b07fd93b9b7d8796342ac3c9adc |
| tools/lanegen.py | a134f81e62dd3adfd4b5c2ab80ee194866eabbc6 |

판정 REVIEW_ONLY / 독립 설계 참고. 리뷰·prototype·patch는 실제 제품 적용이 아니다. 기존 CI 정책과 겹치는 제안을 재검토하며 원문 보고 시험을 현재 프로젝트 PASS로 승격하지 않는다. 자동 hook/CI/patch 적용 및 전체 merge 금지.

## feat/platform-doctor

공통 조상 c0c0ec7b2fbda9418b53b34d7a3bf5c5c88e2753, head bc03cc8812430f433fed3870e596db4c31f1634f. [원본 upstream](https://github.com/hasso5703/alzeo/tree/bc03cc8812430f433fed3870e596db4c31f1634f), [고정 compare](https://github.com/kjlee-inlct/spark-ai-platform/compare/c0c0ec7b2fbda9418b53b34d7a3bf5c5c88e2753...bc03cc8812430f433fed3870e596db4c31f1634f). upstream head 및 MIT LICENSE blob 2caa5f9146b42ea44412061fe38c27d82fac6119 일치.

| 고유 commit | 제목 원문 |
|---|---|
| c34ffadc0996740f66b922dfd3d6b223b5f41248 | doctor.py: what this GB10 box is, and what is known about it |
| 66a53951ccbb3e5f235aaa14c323df401cce098d | selftest.py: does this box serve? Seven real requests, the way clients send them |
| 962dff151ce47042c3ca90b17d73d4cf2d6e1335 | cockpit + doctor.py: a text lane that stopped is told what is known about why |
| c0f61a41260396425038ef03afa51682edc06ac2 | cockpit: a Platform panel in the Machine view, from doctor.py |
| 76a21db26d415d30690c71cbb812bc891d91e4b9 | doctor.py: the next boot, a driver waiting for a reboot, NVIDIA's own reference |
| d577dcae10298ed948fb0af92925b2b688291136 | doctor.py: a driver off the 580 branch, which NVIDIA supports on DGX Spark |
| 5ae376cb87b96bd36a2249412a3c69f2cdcdf757 | doctor.py + platforms.json: the kho=off hotfix, a driver unpaired from its GSP firmware, Xid 120 |
| 67fa296ff35186652991cd289072f3c55c14171d | selftest.py: metrics that cannot answer say nothing, and the test runs |
| bc03cc8812430f433fed3870e596db4c31f1634f | cockpit: a crash's kernel read is retried when it did not answer, and its window follows the crash |

| 변경 경로 | branch blob | develop 동일 경로 |
|---|---|---|
| .github/workflows/ci.yml | 6cfbf208e6a7471ffac6b07ea4e63f74e7ccd74c | DIFFERENT |
| CHANGELOG.md | ec3658fe3f25aab10345b58f80a5a50cf89ae229 | DIFFERENT |
| README.md | 95874629274e8ad5033681ae4cf16bacc6506ea7 | DIFFERENT |
| dashboard/CAPABILITIES.md | 6c09b57a3f7af75d937a809ce3ac0ebcd117e1c3 | DIFFERENT |
| dashboard/cockpit.py | 50f015a1bec65bf4679aa9aa1b44b22a15b9f189 | DIFFERENT |
| dashboard/static/css/cockpit.css | 0564f36c6f12ccded0ffc6e54f3144165015032a | DIFFERENT |
| dashboard/static/index.html | ae4d6dad43d31c8bf2958374a009c627341c76ff | DIFFERENT |
| dashboard/static/js/base.js | 5a2c279094dc713ff22041747c911121583a27ed | DIFFERENT |
| dashboard/static/js/ops.js | ae3b43d5ded50204655251fd334902de157667d0 | DIFFERENT |
| dashboard/tests/test_cockpit_crash_cause.py | 5bd47fe305bd53b0a04e5d1a50538c58fe3b719b | ABSENT |
| dashboard/tests/test_page_behaviour.py | 66622ca9eed4eb924968a4478319400eb47318aa | DIFFERENT |
| docs/platforms.md | a48d80b659304e99d869047eaec7d2a3cb1d67c4 | ABSENT |
| doctor.py | 73e764f66e2b35fb9620d576c9e1761640ab78a5 | ABSENT |
| install.sh | 5cdcb27c5add4769385987126e8090ea0cf891de | DIFFERENT |
| platforms.json | b365898a6a212cdfaa11ecc038b85a8b3b4e40ee | ABSENT |
| selftest.py | e17132ecd1ee62a0420bf4ea5aa5a02ebeaab063 | ABSENT |
| tests/test_doctor.py | b2dcd364ec1c99fe8f72708238b1629c037654f7 | ABSENT |
| tests/test_selftest.py | 015a20d29ffc07f99bccfc0e988ab87fa4f7cc76 | ABSENT |

18개 변경 중 added 7/modified 11. 판정 CONDITIONAL_REUSE 후보 (단계 5 R04 및 R01/R02 관련). 실제 선택은 P0.6 및 관련 구현 Task. doctor/selftest/platform matrix/diagnostic UI의 기능·권한·부작용·호환을 현재 기준으로 재검토하고 최신 NVIDIA 근거 및 고지를 확인한다. selftest의 실제 요청, installer/CI 변경 및 전체 merge 금지.

## 수용 및 제한
두 분기 모두 upstream head 일치 및 고정 commit/변경 파일 출처 기록. commit metadata 및 MIT root는 파일별 소유권/제3자 고지/실제 기술 적합성 증명이 아니다. 현재 develop과 경로/blob 차이가 있는 경우에도 동일 기능이 없다고 단정하지 않는다. 미확인 파일 복사·실행·배포는 채택 전 검증 대상이다. 새 하위 단계 없이 P0.5-6 DONE (정적 출처 및 변경 인벤토리 범위). 두 분기 및 기준선 ref 보존. P0.5-7에서 분기별 검토 조건과 단계 5 후보 ID를 통합 매트릭스에 연결한다. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.
