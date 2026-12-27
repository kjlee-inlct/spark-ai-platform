# P3.1 체크 2-A — 기존 저널 writer/reader 및 복구 경계

2026-12-27 KST / SOURCE_ONLY. 입력 `33b410260ba5bba91217dff4af8f828b1402257c` (체크 1), [CI 52111634277](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52111634277) SUCCESS, policy 161135776990 필수 36/36, history/probe 각 SKIPPED. [체크 1 원본/F/SA/CD/권리 검토](CHECK-1-INPUT-REVIEW.md). PR #18 Draft, develop baseline 변경 없음.

판정: **체크 2 부분 A 기존 진단 journal 소비자 결함의 최소 보완만 READY/LOCAL PASS. P3.1 1/5 유지**. 실제 atomic intent/CAS/event/replay/authority는 CHANGE_REQUIRED/BLOCKED, 체크 2 완료 아님. P2.2 D1~D5 HOLD, P2.3 PS/RL 원장, R-03 원문/권리 UNKNOWN, RJ01~12 의무 그대로. 새로운 저장소/권한/실행 경로 없음.

## 1. 현재 원본과 참고 구현 비교

- R-01 Alzeo 고정 `d4d82c196e378133670f1c8825537845974c0ce5` 및 입력 `33b41026...`의 `dashboard/cockpit.py` L415–454 `append_journal`, `add_event`, `load_events` 직접 검토. 순환 2 파일, thread-local process lock, write/rotation OSError 무시, 이벤트 ring 복구는 100개 raw lines; audit JSONL 및 event JSONL은 best-effort 진단 내역이다. 기존 파일 구조/rotation 유지 (KEEP/REUSE). `test_cockpit_jobs.py` baseline/current 동일 blob `38c10c2a50ee8ac0f26964a5625a45c85033acb5`, `ItsTwoJournalsAreBounded` 기존 4 tests 그대로.
- 실제 소비 경로: 입력 `cockpit.py` L10735–10736 main → load_events가 collector/서버 시작 전에 호출됨. L4818–4830 lifecycle snapshot → events; `dashboard/static/js/now.js` L411–445 foldEvents/renderEvents는 ev.kind, ev.msg.match/replace, ev.ts 이용. `dashboard/static/js/ops.js` L927 이후 snapshot 이벤트. writer L430–435는 ts/str kind/str msg. 따라서 non-object/잘못된 필드와 invalid UTF-8 오류는 진단 읽기/시작에 직접 영향.
- R-02 실제 고정 원문/시험: [체크 1 2절](CHECK-1-INPUT-REVIEW.md). Spark Studio `recovery.py` L31–124 mutable run recovery 및 Docker cleanup, `db.py` L12–26, L191–196, L367–410 SQLite CRUD와 temp tests; 이 진단 reader를 대체하거나 독립 run DB로 채택하지 않는다. `tests/test_recovery.py`, `tests/test_db.py` 원문 참고했으나 실행 NOT_RUN. R-03 404/채택 BLOCKED, 확인하지 못한 코드는 복사/추정하지 않는다. 본 건은 R-01 기존 기능 오류 정정으로 외부 ADAPT/신규 설계 아님.

## 2. 결함 D-P31-02 — 진단 이벤트 복구 시 손상 행

재현: 기존 `load_events()`의 전체 파일 `read_text()`는 단일 invalid UTF-8 byte에서도 UnicodeDecodeError → main 시작 중단 가능. 기존 `json.loads` 후 무검증 append는 JSON null/array/scalar 및 invalid field를 timeline에 전달 → 실제 소비자의 object/string 가정 파괴. 기존 JSONDecodeError만 skip. 원 시험의 restart/rotation 경계 내에서 독립 수정 가능.

변경: `load_events`의 파일 read를 raw bytes + 동일 두 파일/마지막 100 raw rows로 유지. 한 행씩 UTF-8 decode + JSON parse, dict와 numeric finite(ts, bool 제외), kind/msg string을 검사. ValueError(UnicodeDecodeError/JSONDecodeError 포함), OverflowError/RecursionError 및 invalid row만 skip; 정상 행 순서/기존 event shape/로그 write/rotation 유지. 로그 원본 수정/삭제/운영 환경 접근 없음. 누락/손상된 기록을 positive proof로 취급하지 않으며 audit, durable intent/result, CAS 구현과 독립. 모든 damaged journal에 대한 복구나 완전한 보존을 보장하지 않고 이전처럼 최근 raw 100행 범위만 이용.

시험 `dashboard.tests.test_cockpit_jobs.ItsTwoJournalsAreBounded`: 2 신규 methods(현재/.1 파일 UTF-8 손상 후 정상 이웃 복구; null/array/scalar, 누락/타입/비유한 ts, torn JSON row 제외). 기존 4 methods 보존.
- 입력 재현 6 methods 중 4 PASS/2 ERROR (UnicodeDecodeError 및 TypeError), rc1.
- 수정 후 6/6 PASS, rc0. temp config/home, closed localhost port 1; 해당 class는 diagnostic file만 사용. 실제 GPU/service/engine 없음.
- 기존 필수 Cockpit 선택에 동일 class를 추가하여 `TZ=UTC PYTHONDONTWRITEBYTECODE=1 python3 -m unittest dashboard.tests.test_cockpit_boot_watch dashboard.tests.test_cockpit_gpu_clock.TheClockIsReadWithThePowerAndTheTemperature dashboard.tests.test_cockpit_one_engine_gate dashboard.tests.test_cockpit_jobs.ItsTwoJournalsAreBounded -v` 54/54 PASS, rc0. 이전 필수 36 단계 유지.
- 문서/Task/경로 1537개 tracked PASS, layout 8/8, policy regression 10/10, diff-check PASS. source blob `4d8870103db42be85ef4b305b3df151df6dc648b`.
- RJ-10/11 관련 local reader 부분 증명, durable crash matrix/independent writer/corruption fail-closed ownership NOT_RUN/BLOCKED. 해당 전체 원 시험 PASS로 승격하지 않는다.

## 3. 추가 실제 caller와 남은 차단

D-P31-03 후보 (SOURCE_OBSERVED/REPRO_PENDING): `install.sh:cockpit_job_runs` L2553–2575, `cockpit_follows_clone` L2576–2588. audit log/.1에서 현 service start 이후 job_start/job_end를 추적, Python e.get/ID key 형식 검증 부재로 damaged valid JSON/타입 오류가 reader 전체 실패로 이어질 가능성. caller nonzero를 job 없음과 동일 처리하고 early restart로 진행할 수 있어 source-only fixture `tests/test_install_follows_the_clone_early.py`의 fake systemctl/sudo로 재현 및 최소 수정 여부 재검토 필요. 이 후보는 본 부분 A에서 수정하거나 실제 재현한 것이 아니다. 설치/실제 서비스 및 권한 변경 금지. 단순히 malformed file 전체를 empty로 바꾸거나 정상 job을 무시하지 않는다.

Writer `audit()`는 best-effort append, rotation/시간 문자열·현 process 시작 기준, Job id는 process-local registry. 정상/실패/UNKNOWN의 durable 의도·결과/identity/ownership/RL all-domain authority는 미구현. 본 수정은 audit parser/installer의 동작을 변경하지 않음. 체크 2 다음: D-P31-03 실제 재현, audit writer 실패/오류 경계 및 실제 caller 책임 재검토, P2/HOLD와 R-03 권리/원문이 없는 신규 DB/manager를 선작성하지 않는다. [계약](JOURNAL-AUTHORITY-CONTRACT.md), [체크 1](CHECK-1-INPUT-REVIEW.md). P3.1 1/5, 전체 RJ/P9 및 운영 인증 NOT_RUN. PR Draft 유지.

2026-12-27 제출 exact head `ef2e342d0f628268366c813b3b8dc50d0a794aae` / [CI 52112421716](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52112421716) SUCCESS policy 161138273905 36/36, 선택 2 SKIPPED; 원격/PR/head/tree 일치 확인. 후속 [2-B D-P31-03](CHECK-2-B-AUDIT-CONSUMER.md) 실제 fake sudo 재시작 결함 재현 및 수정, 이전 REPRO_PENDING 판정 이력 보존.
