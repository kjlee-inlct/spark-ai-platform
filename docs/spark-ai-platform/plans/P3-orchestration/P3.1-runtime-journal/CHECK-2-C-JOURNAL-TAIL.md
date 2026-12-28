# P3.1 체크 2-C — 기존 journal writer 단절된 마지막 행 격리

2026-12-27 KST / SOURCE_ONLY. 입력 `b79a6b1821f4a7dead11f3e5c820b93f2f60497c`, [CI 52113394776](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52113394776) SUCCESS, policy 161141340692 36/36, 선택 history/probe SKIPPED. [2-B 감사 소비자](CHECK-2-B-AUDIT-CONSUMER.md). 해당 input exact clean checkout P1 runner PASS 2/2, assertions 4, spy_observations 12, attempts 0, run 2236388c593546da840eda2378083257, tree `168e65553876264fdd60eeae40715b201e20f58a`, base `4fb10dc7a777b7f33892d9266e8a72e372459cd5`; 이전 dirty rc2 BLOCKED 정정. 부모/source/tree/branch/PR Head 확인. P3.1 1/5, 체크 2 전체 구현 미완료.

## 실제 원본·참고·caller 검토

R01 Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5:dashboard/cockpit.py` L415–429 및 입력 `b79a6b18...` L415–429 `append_journal` 직접 대조: thread lock 내 rotation, append best effort, record newline, 파일 I/O 오류 무시. `add_event`/timeline, `audit`/job_start/job_end 및 installer current process audit 소비 경계는 [2-A](CHECK-2-A-LEGACY-JOURNAL.md), [2-B](CHECK-2-B-AUDIT-CONSUMER.md)와 동일. R02 원문 recovery/db CRUD 및 실제 tests 비교 [체크 1](CHECK-1-INPUT-REVIEW.md), durable authority 기능 직접 채택 없음; R03 404/권리 G7/채택 BLOCKED. 본 건은 R01 기존 append 기능의 독립 오류 REPAIR, 새 DB/manager/권한 아님.

## D-P31-04 — 단절된 마지막 행에 정상 새 행이 붙어서 손실

기존 journal append에 마지막 line separator 확인 없음. 비정상 중단 후 파일이 newline 없이 끝나면 다음 append의 정상 JSON 전체가 기존 torn bytes에 연결된다. reader malformed skip으로 이전 손상 행뿐 아니라 신규 정상 event/audit(예: job_start)까지 숨을 수 있다. 기존 `ItsTwoJournalsAreBounded`의 throwaway 파일 및 cp.add_event/cp.audit 그대로 재현(8 methods 중 2 FAIL, rc1); 실제 crash/engine/서비스 실행 없음.

기존 `JOURNAL_LOCK` 및 rename/rotate 뒤 현재 파일 마지막 byte만 best-effort 읽고, 비어 있지 않고 newline 누락 시 separator 하나 붙인 뒤 기존 append. 별도 읽기 권한을 요구하지 않음(read 실패는 기존 append 계속); 기존 정상 파일/두 파일 제한, audit/event schema, 이전 raw bytes 및 오류 분류 유지. 손상 기록 자체를 복구하거나 positive proof로 쓰지 않는다. 프로세스 외부 writer 경쟁/실제 저장 실패/fsync·atomic intent/corruption fencing, durable replay/CAS/검증 조건 미충족. 로컬 파일 잠금 보완만.

시험: `dashboard.tests.test_cockpit_jobs.ItsTwoJournalsAreBounded` 두 신규 RED(정상 event/audit append 소실), 정상 행 skip/재시작 기존 검사 보존; 읽기 실패시 append를 유지하는 추가 부정 회귀(총 9). 수정 후 9/9 PASS, rc0. 기존 필수 Cockpit step 명령에 이미 해당 class 포함; 전체 해당 선택 57/57 PASS, 단계 36 불변. 관련 동시 요청/감사 및 event ring 회귀 `dashboard.tests.test_concurrency.OneJobAtATime` 및 `SharedStateStaysReadable.test_the_event_ring_survives_concurrent_writers` 7/7 PASS, rc0. 두 파일은 임시 HOME/config; 기록 이외 실제 systemctl/docker/GPU/engine 동작 없음.

문서/Task/경로 1539개, layout 8/8, policy 10/10 및 diff-check PASS. source blob `31b37097a99db5b50727e56b6f86f8b7a6fa138f`.

## 남은 경계

P3.1 RJ-02/03/04/05/06/07/08/09/10/11/12의 actual fenced multiwriter, atomic store/intent/replay, exact P2 reservation/return, request lease 및 migration은 여전히 CHANGE_REQUIRED/BLOCKED. 본 2-C는 best-effort 진단 로그의 partial-write 이후 다음 record 경계만 확인; 전역 권한/operational READY 새 경로 금지. R03 원문·권리 및 P2 HOLD/actual proposal·settlement consumer 해소 조건 재평가. P3.1 1/5, 체크 2~5 미체크. 전체 CPU/P9/운영 NOT_RUN.

2026-12-27 exact head `5f3d21458e67deafe0263b65adfcbd83cb63597b`, [CI 52114035347](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52114035347) SUCCESS policy 161143388904 36/36 / 선택 2 SKIPPED. 원격 SHA 및 PR Head 일치/구문 rc0. [2-D](CHECK-2-D-REFERENCE-READINESS.md) R03 보존 원문 5/5 접근 성공, 권리/복원 차단 불변.
