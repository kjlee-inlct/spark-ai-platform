# P3.1 체크 1 — 실제 원본/선행 입력 및 실행권한 대조

2026-12-27 KST / SOURCE_ONLY. 입력 `79719bb3385bd6073a2a8353ef82cd07d6a16ff5`, PR #18 Draft/OPEN, develop `4fb10dc7a777b7f33892d9266e8a72e372459cd5` (0 behind/2 ahead), [입력 CI 52099867400](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52099867400) policy 161098023679 36/36 SUCCESS, history/probe SKIPPED. [P2 통합 검증](START-CHECKPOINT.md), [P2 실제 입력](../../P2-resources/P2.4-resource-acceptance/P3-READINESS-REVIEW.md). R-01 Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5` 보존. 기존 계획/권리/시험 조건은 변경하지 않는다.

**판정: 체크 1 SOURCE_REVIEWED_WITH_LIMITATIONS. 영속 authority 전체 CHANGE_REQUIRED/BLOCKED; 기존 CD08 local gate의 독립 결함 보완만 READY(이 문서 4절).** R-03 원문 미확보를 전체 원본 비교 PASS로 승격하지 않는다. 체크 2~5 미완료. 신규 DB/manager/queue/parallel execution 작성 금지. 신규 authority 구현 전 실제 caller/권한과 P2 HOLD 협력 경계의 해소/최소 변경 필요성 다시 판정.

## 1. Alzeo 계승 경로의 실제 delta 및 재사용

아래 baseline/current blob 직접 대조(5 CHANGED, 2 SAME). 지정 부분 직접 검토 및 [원 역사 분석](SOURCE-REFERENCES.md), [CD01~12](../../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md) 연결. 전체 소스/실행 증명 아님.

| 실제 path / baseline → 입력 blob | 관측 / 판단 |
|---|---|
| `dashboard/lifecycle.py` `39671d1ecb574593fca4513692d44f77fc282439` → `2961937f14f705d81efedcb80027a41c24d34a10` | L654–721 blocked_reasons/warn_reasons, 누락 state는 stopped, BUSY/orphan/transition 차단. 기존 정책 REUSE, positive identity/unknown 판단으로 승격 금지. |
| `dashboard/cockpit.py` `5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4` → `73e9a8d5d3e069337ce0866b845849925b88f82b` | L415–429 bounded append/rotation, OSError 무시; L6024–6103 Job/local lock 및 audit, L6174–6280 run_job/terminal audit/lock release; L9197–9274 start_action closed enum/argv 및 LIFE_LOCK snapshot → JOB_LOCK → thread. baseline L9107–9151도 같은 순서. KEEP 기존 실행/권한/감사, audit≠durable WAL; 좁은 race REPAIR. |
| `lanes/lanes.sh` `d75c47ba8ab76d76bab06bbda481a70a25d92814` → `419b14aa4a039cf9966b7c3f5d6a894e39ea7cb5` | L1360–1459 run_mark/runs_beside: PID/start marker, rename/stale marker 및 동일 계정 범위; 실패는 일부 생략. KEEP 독립 installer, marker≠lease/fence. |
| `systemd/qwen38-sglang.service.template` `8def25df64d5b5d9a3f0b2c32ed69de98c0a6305` SAME | L10–25,81–89 Conflicts/After, name-based rm/stop, Restart=always. 기존 unit 계약 KEEP, 관리모드 exact ownership/승인 migration 필요. |
| `lanes/run.sh` `78b89624a493a9bf4d19780db0be6f27c0b77b2f` SAME | L120–150 service/name/port/GPU guard 및 직접 foreground 실행; SMI 실패 empty 및 check-to-act. 기존 dev 경로 KEEP, 자동 인수/해제 금지. |
| `dashboard/registry.py` `14c9f22c35d28bbb8ec873b2a8e95482d46ad202` → `18aa490595fb779b499d956a4e1372e7853600f7` | L640–648 plan, L778–825 apply_repo_deletion 실제 multi-effect/ref rewrite. P2 패치 유지, exact lease/P5/P8 scoped ownership 미해결. |
| `lanes/engine-preflight.sh` `e0087ccea2029c0754867fb1420b5a9ae82f1f67` → `0c094bf43729ae76a727399c3b5fa450aec2233d` | P2 관측 보완 이후에도 holder/unknown/remnant 등 기존 사전검사; 관측 rc/metadata ≠ all-domain settlement. KEEP. |

CD 경계 재대조(역사 감사의 범위를 유지; 모든 세부 caller 재감사 완료 아님):
- CD01/02/03 install/switch/prepare: 독립 변경, script allowlist/기존 stage 보존. CLI switch `switch-model.sh` L85–102, prepare caller `cockpit.py` L5845–5853. CD04 foreground, CD05 installer proof/restore, CD06 direct systemd/start/restart/boot: 위 실제 실행 경계 및 기존 감사; 단일 프로세스 잠금으로 공유되지 않는다.
- CD07 Browser Load: chained prepare/apply/switch/unit jobs; CD08 handler L10559 → start_action, CD09 autoheal/zombie L4643/4668, autofit L3107, boot L9173 → start_action 또는 기존 별도 경로. 새 실행 진입점 없이 현 gate 보완만 채택.
- CD10 pending apply/run marker; CD11 cleanup/registry; CD12 proxy/client/external: 기존 marker/ref/lease 후보와 distinct authority; 관리 대상 전체의 단일 writer, fencing 및 외부 observe-only 필요는 미해결. 실제 migration P8 승인.

## 2. 참고 구현 및 시험 원문 비교

R-02: TheAwaken1/Spark-Studio 고정 `6062680394b43e487a175c55c877350929fad2b6`. 해당 파일 contents 직접 재조회; 시험 원문 검토, 실행 NOT_RUN. 외부 코드 복사/변환 없음.
| 원문/고정 blob | 실제 동작 및 재사용 판단 |
|---|---|
| [recovery.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recovery.py#L31-L124) `1cef4272cabe854cbb494272448a587ec3d10f4c` | clear_finished_runs는 in-memory에 없는 row를 exited로 변경; Docker 조회 실패/없음 empty, live 이름 및 active sparkrun 보호 후 prefix rm -f. REFERENCE/REJECT 삭제·terminal 판정의 직접 채택: empty/absence 및 이름은 exact ownership 아님. |
| [tests/test_recovery.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/tests/test_recovery.py) `d252768cb97da538e76ca41259e8b007426cdd82` | mocked Docker 부재, 외부/live 이름, active job, empty status 및 rm 실패. 테스트 방식 참고, prefix rm 또는 stale row 종료 기대를 그대로 이식하지 않는다. |
| [db.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/db.py#L12-L26) `ef8d5936ef28922f2c0fb187d80afc5d59ef6a7b` | L12–26 module-global SQLite autocommit/WAL/FK, L191–196 cursor, L367–410 runs CRUD. REFERENCE; 다중 writer/lease CAS, atomic intent+result/fence 또는 durability 보증 아님. 독립 DB 채택 DEFER. |
| [tests/test_db.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/tests/test_db.py#L31-L52) `ee8928c1495d31ef7ac81b72806427eee13a0fb3` | temp DB synchronous OFF, L306–362 run CRUD. local fixture 방식만 참고; fsync/process crash 및 CAS 검증 대체 불가. |
| [runners.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/runners.py#L483-L509) `23585a37785ffaaf291061fd02d0def14c40d9b0` | process-local RLock/endpoint 및 external 등록, L586–655 preflight/command, L776–852 stop/signal, L989–1002 name stop, L1142–1169 external 등록. 로컬 잠금 경계 설계 참고, 별도 Runner 도입/실행·정지 복사 REJECT. |

R-03: mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama 고정 `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`. `LiteLLM/gpu_admission.py` 및 `llama-swap/scripts/guard-large-model.sh` contents 각각 HTTP 404. [이전 고정 blob/설계 기록](SOURCE-REFERENCES.md)만 보존, 현 코드 및 시험 UNKNOWN. G7 허가 범위/권리자/제3자 + 원본/복원 UNKNOWN 해소까지 ADOPT/ADAPT/NEW 판단 완료 불가. 404는 삭제 또는 기능 미존재 증명이 아니다. 기존 Alzeo 실제 결함 국소 정정은 신규 R-03 기능 채택 아님.

## 3. 실제 P1/P2 input 및 남은 책임

- `core/contracts/identity.py` recipe/artifact digest 및 exact immutable recipe validation, `core/resources/ownership.py` proc identity/ownership classification, `observation_ports.py` typed observation request/reader, `memory_estimate.py` resolve_legacy_memory_input/summarize_demand 등 실제 pure input을 확인. provider/identity/ownership 계약은 REUSE 후보, 기존 제품 caller 교체 금지. 측정/계산과 launch 권한은 분리.
- `git ls-files core` 기준 `core/resources/admission_ports.py`, `reservation.py`, `release.py` 및 composed proposal/settlement authority 미존재. [P2.2 D1~D5 HOLD](../../P2-resources/P2.2-memory-policy/SOURCE-FIRST-ARCHITECTURE-HOLD.md), [P2.3 PS/RL 이관](../../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md) 유지. 선행 P2 source 통합 DONE은 실제 CAS READY 아님.
- RJ-02/06/07/09 및 RL-01/02/04: 실제 transition draft의 동일 immutable target/owner/generation, observation validity, all-domain intent/reservation/settlement atomic fence 필요; 부재 시 관리모드 dispatch/자동 credit 불가. RL-03/05 PS-08 RA-01/02 협력 재평가. 필요한 실제 authority 경계/권한 승인/migration/identity consumer를 찾아야 하며 별도 P2 ledger/DB/manager 선작성 금지.
- RJ-01/03/04/05/08/10/11/12: existing job/log/marker/health를 durable commit/lease/proof로 사용할 수 없음. P3.2 최소 port 및 P4 request lease는 실제 소비자/legacy 유지 근거 필요. 독립 구현 확정 아님.
- F03 lifecycle/journal/ownership: R02/I01/I02 G1/G6; SA02-F01/F02/F03/F05, SA05-F04, RJ03/05/09/11. F04 admission/priority/pin: R09/I01/I02/B02 G1/G6/G7/G8, SA04-F02/F09, RJ05/06/07. F06 LiteLLM/llama-swap: I02/D01/B01/B08 G1/G2/G6/G8; SA05-F02/F03/F07/F08/F10 및 SA09-F03/F04, RJ02/03/04/05/08/09/11/12. [F matrix](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [SA02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md). SA02-F04/cleanup은 P3.2/P5/P8 유지. B01/B02/B08 및 전체 G7 미해소, 새 의존성/권리 승격 없음.

## 4. 실제 결함 D-P31-01 — CD08 잠금 획득 전 관측

REPAIR/REUSE (R-01 기존 local gate, 새로운 설계/외부 ADAPT 아님). 재현: HTTP dry-run에서 기존 `LIFE`가 stopped를 관측한 뒤 JOB_LOCK 획득 시 collector의 ready/transition publish 모사. 입력 코드에서 stale snapshot으로 202 및 새 Job 등록, stop warning 누락. 실제 GPU/engine 미사용. CD08/RJ-03/11의 **부분** 회귀; durable/독립 writer 시험 아님.

변경: `dashboard/cockpit.py:start_action`의 기존 사전 refusal/409 busy 우선순위, allowlist, argv, API, Job/run_job, audit, 기존 특별 engine gate 모두 보존. 기존 non-blocking JOB_LOCK 성공 직후 LIFE_LOCK 아래 snapshot 재취득 후 기존 `lc.blocked_reasons`와 `lc.warn_reasons` 재사용. 차단 시 기존 audit + lock release + 409, Job/dispatch 없음. 허용 warning은 갱신 관측. 잠금 획득 이후에도 collector lag/외부 process race/독립 CLI/daemon 및 state 누락은 남는다; 전역 fence/actual READY 증명 아님. 특별 gate 적용 경계 및 stale/missing observations는 P3.1/2 후속 검토에서 다룬다.

시험: `dashboard/tests/test_cockpit_one_engine_gate.py` 기존 HTTP login/CSRF, throwaway config, DRY_RUN=1, fake 상태 전환, 실제 systemctl/docker/engine 미실행. 새 3 methods (unit 차단/해제 후 stop 허용, switch/prepare subtests, 최신 warning).
- 수정 전 6 methods 중 4 PASS/2 FAIL(신규 unit 차단 202 != 409, warnings=[]); 저장된 재현과 수정 후 6/6 PASS. switch/prepare 추가 최종 suite 7 methods 포함 아래 exact CI 선택 명령.
- `TZ=UTC PYTHONDONTWRITEBYTECODE=1 python3 -m unittest dashboard.tests.test_cockpit_boot_watch dashboard.tests.test_cockpit_gpu_clock.TheClockIsReadWithThePowerAndTheTemperature dashboard.tests.test_cockpit_one_engine_gate -v`: 최종 48/48 PASS, rc0. 기존 정책 CI Cockpit 단계에 동일 선택 추가(36 단계 유지).
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest dashboard.tests.test_concurrency.OneJobAtATime -v`: 6/6 PASS, rc0. 기존 동시 요청/해제/감사 회귀.
- 문서/Task/경로 검사 1536개 tracked PASS, layout 8/8 및 policy regression 10/10 PASS, 변경 Python 2개 AST parse PASS. 최초 untracked 신규 문서 링크 검사 FAIL은 staging 후 rc0로 정정; HEAD 범위 syntax 선택은 제출 exact commit에서 다시 확인.
- source blob `a0136d597df0d0a897d78dfb5801c607d7cb7ad8`; 변경 범위 기존 1 함수, 신규 시험 3개 및 기존 CI 선택. 추가 product/DB/schema/privilege 변경 없음.
- RJ01~12 전체 NOT_RUN/BLOCKED 또는 기존 planned; P2 39/235, 147 TEST_DEFERRED/88 BLOCKED 및 MP/PS/RL 원장 불변. 이 국소 시험으로 기존 그룹 PASS 승격 금지. 전체 CPU/GPU/P9/운영 NOT_RUN.

## 5. 다음 행동 및 차단 해소

먼저 exact 제출 CI 및 원격 head 대조. 체크 2의 실제 기존 journal 소비/쓰기 경계에서 필요한 국소 내구성 개선(독립 기존 결함)과 full authority를 분리하고 R-03 접근/권리 및 P2 실제 contract 해결 조건을 재평가한다. 현 범위에서 full store/authority/fake executor를 먼저 만들지 않는다. P3.2~3.5 미착수. 기존 Alzeo 이력/운용 호환 보존. 누락은 [Task](../../../../../task.md), [plan](implement_plan.md), [세션](../../../workflow/SESSION-LOG-P3.1-01.md) 연결.

2026-12-27 제출 actual head `33b410260ba5bba91217dff4af8f828b1402257c` / [CI 52111634277](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52111634277) SUCCESS policy 161135776990 필수 36/36, 선택 2 SKIPPED. 부모/tree/원격 branch 및 PR Head 동일, syntax 제출 검사 rc0. [체크 2-A](CHECK-2-A-LEGACY-JOURNAL.md) 독립 기존 진단 reader 보완 진행.

2026-12-27 후속 [2-D 원본 접근 부분 해소](CHECK-2-D-REFERENCE-READINESS.md): R03 공개 ref 404였으나 운영자 관리 private 보존본 exact 5/5 contents 확인. 이전 404/미확인 판정은 당시 공개 접근 이력이며 현재 mirror 원문 읽기는 가능. G7/복원/채택 UNKNOWN/BLOCKED 유지.
