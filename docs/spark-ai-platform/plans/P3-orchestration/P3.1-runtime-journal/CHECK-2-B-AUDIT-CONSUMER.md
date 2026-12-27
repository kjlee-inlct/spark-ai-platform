# P3.1 체크 2-B — 기존 installer 감사 reader 보호 및 고정 소스 처분

2026-12-27 KST / SOURCE_ONLY. 입력 `ef2e342d0f628268366c813b3b8dc50d0a794aae` / [CI 52112421716](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52112421716) SUCCESS, policy 161138273905 36/36; 선택 history/probe SKIPPED. [2-A](CHECK-2-A-LEGACY-JOURNAL.md), [체크 1](CHECK-1-INPUT-REVIEW.md). PR #18 Draft, P3.1 1/5. D-P31-03 실제 결함 재현/독립 local source repair; 체크 2 atomic store/authority CHANGE_REQUIRED/BLOCKED 유지.

## 1. 기존 caller 및 실제 결함

R-01 Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5` `install.sh:cockpit_job_runs` L2551–2574, 입력 `install.sh` blob `234e73b6bbe3b0d99e781bb411ea6441d04b272d` L2553–2575 및 caller `cockpit_follows_clone` L2576–2588. 직접 조회 결과 audit/.1의 마지막 4000행, current cockpit service start timestamp 이후 job_start/job_end를 dict로 추적. source는 current process 중 known job이 있으면 early restart를 다음 단계로 미룬다. 기존 `cockpit.py:audit`/run_job와 `tests/test_install_follows_the_clone_early.py:TheCockpit` 실제 fixture. R02 원문 복구/DB/Runner/시험 비교 [체크 1](CHECK-1-INPUT-REVIEW.md): absence-based closure/name cleanup은 채택 금지, 이 reader는 **기존 active job 보호 버그의 REPAIR**만. R03 404/G7/B02 및 P2.2 HOLD 불변.

기존 parser는 `json.loads` 성공한 null/array/scalar에 e.get()을 호출하거나 malformed ID/action을 dict key/summary로 사용해 예외가 나고, pipeline nonzero가 caller에서 job 없음과 같은 경로로 해석된다. 기존 실제 test fixture의 fake systemctl/sudo를 통해 유효 job_start(delete_repo) 뒤 null 행을 기록했더니 fake sudo에 restart가 기록됨(rc1). 새 regression 1 method/2 subtests(current 및 .1 분할)에서 정상 active job 뒤 nonobject, invalid ID/ts/action 행을 제공한 결과 두 subtests 모두 FAIL(4 methods). 실제 서비스/삭제/재시작 호출 없음.

변경: event dict 및 job kind/id(nonempty string)/timestamp 검증, malformed row는 기존처럼 skip. 정상 ID의 잘못된 action label은 기존 기본 label `a job`으로 대체하여 확인된 job이 summary 오류로 사라지지 않게 한다. 유효한 job_end만 동일 ID 종료 처리. 기존 TZ, .1, 4000 rows, started time, 정상 결과/CLI/기존 job 보호 조건 유지. unknown/corrupt log로 유효 job_start 자체가 누락되었을 때의 durable fail-closed 보증 아님. audit writer I/O 실패/실제 crash/외부 owner는 미해결. 실제 install/운영/권한 변경 없음.

검증: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_install_follows_the_clone_early.py -v` 16/16 PASS, rc0; 기존 모의 syscalls 및 temp root, local fake stdout/sudo 기록만, bash -n install.sh PASS. 필수 기존 installer 디스크/준비 경계 step에 같은 module 추가, 단계 수 36 유지.

## 2. exact P1 pin 처분(기존 정책 보존)

install.sh는 P1 Legacy catalog/profile-golden 및 P2.2 HOLD 정책의 exact provenance 대상. [이전 D-P23-08/10 처분](../../P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md), [3-E root/Video](../../P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) 절차와 같은 방식. 공개 ref에는 source/receipt 모두 준비 후 한 번에 fast-forward. 미완료 source object 단독 branch push 없음.
- immutable source object `f9db95dfb6c1ddd0679434a41b281c4d2dd35c61`, parent `ef2e342d0f628268366c813b3b8dc50d0a794aae`, tree `bae0fe6e6dd9992950a9e077d2a7ab0bb7ce801f`, diff-tree 오직 install.sh. 실제 blob `3b3c53edef940d256a9613796e747212547948e6`, mode 100755 유지. 원 원격 baseline 보존.
- `profile-pins.json` 모든 entry source_sha 및 install.sh 단일 blob만 갱신; 6/7 다른 source blob 동일. 이전 fixture `52970ab4ab79d2528cfc7a2b60286ee21c5242f7` → `aa052a7324f232ab65100aa5e8b49dcedb64da3e`. `lane-inventory.json` source_sha만 재고정, 선언 및 registry blob 동일; `fd599e24d393ad44620bd1296aa1d698fbea480a` → `96887939c4be54cc04d97bfd71473d8c2bd6cafe`.
- `tests/unit/test_legacy_catalog.py` exact root reference와 `tests/test_platform_ci.py` 기존 history 검사에 새 source/parent 및 single-path diff, 7 blobs, 이전 provenance/receipt를 추가. 3-E/3-F 및 이전 검증 보존. `tools/platform_ci.py` HOLD exact profile fixture hash만 갱신. 보호 대상/원 합성 3 blob(`c584f1058d23a383c7b4bff3a4e8a9e7e6ca5251`, `3059c9ad2c9148fca0e801b4886b760367b628ac`, `5f417b497580dd6dd1db92a1efa123048f3529f4`), resource 경로/차단 알고리즘 불변.
- 로컬 단위 Legacy 44/44, Legacy contract 12/12, P1 integration 31/31, memory 26/26, P2 acceptance 13/13, policy 10/10, layout 8/8, 문서/Task 1537 paths 및 최종 문서 staging 후 1538 paths 검사 통과. 이전 P1 runner 호출은 작업 트리 갱신 중 rc2(BLOCKED, invalid input/checkout/report), PASS 아님. 최종 exact clean checkout/runner 및 원격 CI 필수, 이 이전 호출로 테스트 승격 금지.
- 실제 원 시험 및 P9 원장/fixture immutable 역사는 변경하지 않는다. 별도 R03 권리/원본·전역 authority/P2 proposal/CAS 보류 유지, 운영 NOT_CERTIFIED.

## 3. 다음

체크 2-B 제출 exact commit/CI 확인 후, 현재 writer의 진단/terminal evidence 경계(append I/O/rotation 및 실제 소비자, authority로 승격 금지)와 P2 HOLD/R03 해결 조건을 구체적으로 재평가한다. 체크 2~5 미체크, P3.2~3.5 미착수. 원본 호출자 권한을 이전하는 신규 독립 manager/database/lease를 앞서 작성하지 않는다.

2026-12-27 exact clean head `b79a6b1821f4a7dead11f3e5c820b93f2f60497c` / tree `168e65553876264fdd60eeae40715b201e20f58a`, source parent 고정 및 source+receipt 한 번의 nonforce ref 반영 확인. P1 Runner SOURCE_ONLY 2/2 PASS, assertions 4, spy attempts 0, run 2236388c593546da840eda2378083257; syntax rc0. 이전 dirty rc2는 이력. [2-C](CHECK-2-C-JOURNAL-TAIL.md).

2026-12-27 exact [CI 52113394776](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52113394776) SUCCESS policy 161141340692 36/36, 선택 2 SKIPPED. [2-C](CHECK-2-C-JOURNAL-TAIL.md) 별도 writer 경계 검토/보완.
