# GOV-05 통합 선행 인계 (2026-12-28 KST)

[정식 융합 판정](../../GOV-05-p1-p2-fusion-review/CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md) 및 [#18 인계](../../GOV-05-p1-p2-fusion-review/CHECK-5-P3-HANDOFF.md): P1/P2 source DONE 유지, Phase 융합 CHANGE_REQUIRED·부분 BLOCKED. P1.5/P2.5/P2.6 별도 TODO. 이 P3.1은 Draft 1/5, 다음 독립 2-G 기존 preflight 실패/UNKNOWN과 실제 caller 검토만 재개 가능; 실제 durable authority/예약·CAS 의존 제품 구현 READY 보류. develop GOV-05 merge 7392e2b26fab86177f0054b290cc093ee76ecbee, PR CI 52235490316 SUCCESS. #18 동기화 head/CI와 develop push CI 결과는 별도 조회. 아래 종전 상세 계획·수용 이력 보존.

# P3.1 — Runtime Journal 및 단일 소유권

**GOV-04 원격 관측 기준:** 원격 #18 Draft 1/5, 2-F exact CI SUCCESS; 영향 구현 READY 보류. [CURRENT](../../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

상태 IN_PROGRESS 1/5 / SOURCE_ONLY. P3.1 IN_PROGRESS 1/5 / 체크 2-E exact CI 52182556826 SUCCESS(36/36), 체크 2-F D-P31-06 기존 설치 marker 관측 정정(9+4+10 local PASS, 제출 CI 대기). G7/복원/공개 upstream UNKNOWN 유지. durable authority CHANGE_REQUIRED/BLOCKED, P2 HOLD 유지. branch `feat/p3.1-runtime-journal`, PR #18 Draft. 다음 체크 2-G 기존 preflight 관측 실패·UNKNOWN 및 actual caller 결합. P2.4 DONE 5/5, P2 4/4 child source-only DONE, PR #17 MERGED, develop 4fb10dc7a777b7f33892d9266e8a72e372459cd5 / 최종 PR CI 52054374275 및 push CI 52054664297 SUCCESS(각 36/36, 선택 2 SKIPPED). 39/235(147 TEST_DEFERRED/88 BLOCKED), P9 NOT_RUN. [착수](START-CHECKPOINT.md). 역사 계획 입력은 아래 보존.

역사: 상태 TODO / P0.8-5.3 부분 A 계획. 입력 9535dee3c270f2d364614fb591fb5a4bd7b6129f, PR #9 Draft, platform-ci 49688808426 SUCCESS(policy SUCCESS, probe/history SKIPPED). 선행 P2 전체 SOURCE_VERIFIED/이관/실제 통합 CI 및 P3 READY. 예약 branch feat/p3.1-runtime-journal, PR [P3.1] feat: Runtime Journal 및 소유권, base develop. 현재 실제 branch/제품/fixture/시험 NOT_RUN.
## 1. 목적 및 범위
[상위 P3](../implement_plan.md), [RUNTIME](../../../contracts/RUNTIME.md), [ORCHESTRATION](../../../contracts/ORCHESTRATION.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [P2 수용](../../P2-resources/P2-PLAN-ACCEPTANCE.md), [예약/반환](../../P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md), [교차 의존](../../P0.8-phase-closure/CROSS-PHASE-BOUNDARIES.md), [SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [CD01~12](../../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [C-05](../../../research/comparisons/ORCHESTRATION-COMPARISON.md).
목표: 단일 Runtime authority, durable journal/identity/lease/idempotency/reservation CAS, restart reconciliation 및 제한된 executor 계약. P3.2가 P3.3 concrete 없이 사용할 최소 포트 및 P4 request lease 계약 제공. 비목표: 실제 launch/stop/drain/rollback orchestration(P3.2), queue/pin/TTL 정책(P3.3/4), 실제 broker 권한/서비스 전환(P8 승인), 실제 GB10/운영 인증(P9), 신규 외부 코드/의존성 채택. P1/P2 타입 및 immutable Recipe Provider 소비, 기존 legacy 실행은 변경하지 않는다.

## 2. 고정 source 검토
| 파일 / blob | 직접 확인 줄 및 기존 의미 |
|---|---|
| dashboard/lifecycle.py / 39671d1ecb574593fca4513692d44f77fc282439 | 654–721: missing state stopped 기본, BUSY/orphan guard, warning; UNKNOWN 및 exact authority 증거 아님 |
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 5574–5748/9078–9151: action allowlist/argv, LIFE_LOCK snapshot 이후 JOB_LOCK, process-local job/thread; CLI/다른 daemon과 공유 안 됨 |
| lanes/lanes.sh / d75c47ba8ab76d76bab06bbda481a70a25d92814 | 1310–1403: PID/start marker 및 rename, stale 제거, same UID/HOME 탐색 실패 생략; marker≠lease |
| systemd/qwen38-sglang.service.template / 8def25df64d5b5d9a3f0b2c32ed69de98c0a6305 | 10–25/81–89: Conflicts/After, name-based rm/stop 및 오류 무시, Restart=always; generation fencing 없음 |
| lanes/run.sh / 78b89624a493a9bf4d19780db0be6f27c0b77b2f | 120–150: service/name/port/GPU guard 후 직접 run; SMI 실패 빈 결과 및 check-to-act race |
| dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | 587–625: plan 적용 시 삭제/refs rewrite, 다단계 effect; P3 lease/P5/P8 scoped ownership 필요 |
| lanes/engine-preflight.sh / e0087ccea2029c0754867fb1420b5a9ae82f1f67 | 152–220: holder N/A skip/remnant 추정/other 안내 및 rc0; 완전 관측/소유권/안정 반환 아님 |
7개 고정 blob의 지정 줄 직접 조회. 기존 CD01~12 및 SA-02/05 근거의 대표 경계 재사용, 전수 감사/동적 재현 아님. C-05 R-01/02/03 비교 및 F03/F04/F06 설계 참조; 외부 코드 재조회/복사 없음. 실제 기존 standalone/boot/autoheal 경로 보호 및 관리 모드 migration P8 책임 유지.

## 3. 상세 계약
[JOURNAL-AUTHORITY-CONTRACT.md](JOURNAL-AUTHORITY-CONTRACT.md): 자료형, persistence/atomicity, fencing, request/reservation lease 및 reconciliation. SQLite는 Python 표준 라이브러리 기반 구현 후보, 로컬 FS 및 durability 검증 조건부. 실제 database/backend/schema migration/운영 권한 확정 아님.

## 4. 예정 파일 및 구현 순서
| 구분 | 파일 / 책임 |
|---|---|
| 신규 | core/journal/__init__.py, types.py, schema.py, store.py — immutable entries, schema/version, SQLite transaction 및 audit read |
| 신규 | core/journal/reducer.py, recovery.py — state/event validation, deterministic replay/reconciliation assessment |
| 신규 | core/lifecycle/__init__.py, authority.py, ownership.py, leases.py, ports.py — single writer/fence, exact identity, scoped lease, executor/consumer port |
| 확장/확인 | P1 core/contracts 및 RecipeProvider, P2 core/resources/admission_ports.py, reservation.py, release.py; 실제 구현 경로 대조 |
| 신규 | tests/unit/test_runtime_journal.py, test_runtime_ownership.py, test_runtime_leases.py, test_runtime_recovery.py; tests/contract/test_runtime_authority_contract.py; tests/fixtures/p3/journal/ |
| 기존 확인 | dashboard/lifecycle.py, dashboard/cockpit.py, lanes/lanes.sh, lanes/run.sh, systemd templates, dashboard/registry.py 및 기존 관련 tests; layout 검사 필요한 root만 보강 |
- [x] P2 실제 통합/CI/READY, F03/F04/F06, SA-02/05 및 CD01~12, rights, P1/P2 identity/type/proposal delta 대조. [체크 1](CHECK-1-INPUT-REVIEW.md): 제한 있는 source review 완료; full authority BLOCKED, D-P31-01 기존 local gate 보완.
- [ ] Journal/event/identity/version 및 atomic store/replay, scoped durable intent + CAS + idempotent result 구현. [2-A](CHECK-2-A-LEGACY-JOURNAL.md), [2-B](CHECK-2-B-AUDIT-CONSUMER.md), [2-C](CHECK-2-C-JOURNAL-TAIL.md), [2-D](CHECK-2-D-REFERENCE-READINESS.md), [2-E](CHECK-2-E-ACTION-IDENTITY.md), [2-F](CHECK-2-F-MARKER-IDENTITY.md): 기존 진단 복구/installer 감사 reader/writer 보완, R03 보존 원문 확인; full store/CAS BLOCKED.
- [ ] authority lock/fence/lease/ownership, P2 all-domain reservation/settlement atomic commit, request lease count/close gate, fake executor.
- [ ] crash matrix/reconciliation, no auto retry, exact observation and unknown protection, migration/backup compatibility boundary.
- [ ] 최소 필수 검사 및 원 시험 이관, SA 마감, 실제 evidence/권리/실패/상태 동일 PR 기록, exact CI/검토/통합/develop CI 확인 후 P3.2.

## 5. 시험 명세 (NOT_RUN)
RJ-01~12 신규 계획 trace 그룹 후보; 기존 P1/P2 ID 및 위험 유지. 아래 최소 대표 + 변경 관련 필수 안전/계약/회귀는 개발 중 실행, 전체 variant P9.1/2 및 실제 승인된 restart/ownership P9.3/5.
| ID | 원 시험 조건 / 합격 | 최소 대표 |
|---|---|---|
| RJ-01 | canonical IDs/schema, strict type/unsupported version, duplicate/missing/secret, immutable payload | wrong schema/identity 거부 |
| RJ-02 | transaction event/projection/reservation/idempotency atomic, disk full/IO/commit ambiguity, before-effect failure | commit 실패 시 spy=0 및 old revision |
| RJ-03 | two writers/process restart, lock/fence epoch, stale worker, daemon/context mismatch, no unsafe takeover | 경쟁 한 writer, old fence 거부 |
| RJ-04 | same scoped idempotency key/same digest vs conflict, lost reply/retry, cancelled command replay | 동일 결과 1회, conflict 거부 |
| RJ-05 | exact container/service/PID-start/boot/namespace/port identity, label-only/foreign/partial/name reuse | external/unknown 및 reused PID 보호 |
| RJ-06 | P2 proposal freshness/rights/expiry/revision, memory+storage atomic CAS, no partial credit, conditional candidate | stale/conditional 거부, 경쟁 한 commit |
| RJ-07 | lifecycle vs maintenance vs reservation vs request lease, scope/order/expiry, no automatic release | TTL/timeout retains liability |
| RJ-08 | ready generation request acquire vs drain gate race, complete/cancel exactly-once, stale completion | closed gate blocks acquire, duplicate close no underflow |
| RJ-09 | crash before/after intent, before/after external effect, result persistence/restart, incomplete observation | ambiguous intent held, no replay effect |
| RJ-10 | journal corruption/gap/projection mismatch/unknown schema, restart/boot change, backup restore stale generation | BLOCKED/read-only, no auto migrate/restart |
| RJ-11 | illegal transition, desired/boot/installed/observed vs READY, stale health/probe/receipt | no READY promotion from desired or stale evidence |
| RJ-12 | P1/P2 ports + P3.2 narrow fake, no P3.3 import, external/legacy unchanged, no actual effect/secret | side-effect spies 0, exact contract |
예정 isolated repo root Python 3.12 stdlib, synthetic evidence/clock, tempdir local SQLite, subprocess 허용은 격리된 CPU-only writer 경쟁 테스트에 한정(실제 backend/network 금지), PYTHONDONTWRITEBYTECODE=1, 각 명령 120s. 예정 명령 `python3 -m unittest discover -s tests/unit -p 'test_runtime*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_runtime*.py' -v`, 관련 P2 reservation/release/resource 및 P1 contract/identity 선택 검사, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. RJ-02/03/09/10의 해당 원 case는 자체 temp local SQLite, 별도 connection/process, bounded barrier/wait/join 및 owned child 종료·reopen으로 검증한다. 논리 fake CAS/thread-only를 독립 writer/crash durability PASS로 승격 금지. 플랫폼/lock 전제 미충족은 BLOCKED, 실제 운영 DB·backend 접근 금지. 실제 구현 시 exact selectors/paths/expected count/SHA 확정, rc0 및 최소 case PASS/non-empty/spy=0. 원 조건/variant/명령/환경/실제 결과 및 P9 목적지·이유·승인 register. 기존 관련 FAIL/필수 검사 미충족 BLOCKED, empty suite PASS 금지.

## 6. 위험·권리·수용 및 복구
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [F03/F04/F06](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). SA02-F01/F02/F03/F05→RJ-03/05/09/11, SA04-F02/F09 및 SA05-F04→RJ-05/06/07, SA05-F02/F03/F07/F08/F10→RJ-02/03/05/09/12, SA09-F03/F04→RJ-04/08/09/11. SA02-F04 및 storage refs/cleanup actual P5/P8 및 P3.2 scope 유지. F03 R02/I01/I02 G1/G6, F04 R09/I01/I02/B02 G1/G6/G7/G8, F06 I02/D01/B01/B08 G1/G2/G6/G8; 기존 B01/B02/B08 차단 및 R09 G7·R-03 복원 UNKNOWN 유지. LiteLLM/llama-swap 독립 authority 미채택, 권리 해제 없음.
소스 수용: atomic intent/result, exact ownership/fence, P2 reservation CAS, restart fail-closed, request lease 포트와 P3.2 minimum interface, 필수 최소 검사/CI/검토 및 register. 실제 release/ready는 P3.2 별도, 운영 NOT_CERTIFIED. 실패 시 신규 owned source/test non-force revert 및 원 evidence 보존, 실제 database rollback/cleanup/migration은 승인된 P8/P9 범위. [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [Git](../../../workflow/GIT-WORKFLOW.md). 다음 P0.8-5.3 부분 B P3.2 Lifecycle Manager; -5.3 미체크, 6/16 유지.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C02/C03 / R01-DELTA-01/02: RJ-05/06/10: declared port fallback 및 missing/empty/damaged note를 positive observed identity/prepared generation으로 승격하지 않는다. source note와 runtime identity 불일치, stale journal/restart 시 UNKNOWN_HELD/blocked, dispatch/변경 없음. G1/G6 전 포팅 금지. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

### 5R-2B1 구체 인계 (계획, 기존 TODO 유지)
[원본 계승·최소 보강 및 회귀](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P3-RUNTIME.md). 기존 cockpit/lifecycle allowlist·PID/start marker는 읽기 증거, durable authority 아님. 하나의 writer/fence/intent/CAS, P2 pure transition consume, external observe-only·P1 exact member/owner. RJ12 및 기존 회귀 보존. 실제 착수 직전 선행 통합/CI/READY 및 source delta 대조.

2026-12-20 인계(아직 TODO): [P2.2 누적 패치 계약 정합화](../../P2-resources/P2.2-memory-policy/CHECK-3-PATCH-CONTRACT-ALIGNMENT.md). 사용자의 Alzeo 누적 패치 목표에 따라 실제 caller/기존 기능·시험과 검증된 참고 코드 비교를 우선하고 이 계획의 기존 추상 타입/파일 후보를 독립 재개발 지시로 해석하지 않는다. 실제 차이만 기존 경로에 보강; 기존 ID/시험·안전·권리/의존성 유지. 실제 구현/브랜치 착수 금지.

2026-12-27 선행 의존 재검토: [P2.3 체크 4 순환 의존](../../P2-resources/P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md#2026-12-27-착수-순환-의존-검토) CHANGE_REQUIRED/BLOCKED. P3.1 actual authority를 P2.3 체크 4가 요구하나 본 Task 선행 P2 전체 통합/READY 조건 미충족. 기존 단일 authority/소유권 및 수용 요구는 명시적 처분 전 유지, branch 미생성/TODO, P3 구현/실기/운영 미착수.

2026-12-27 [P2.3 소스 범위 처분/48 BLOCKED 원장](../../P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): RL-01/02/04 및 PS-08/RL-03/05 협력. 단일 durable CAS/settlement 및 P2.2 HOLD 실제 소비 검토, P2 전체 source-only 통합과 READY 후 착수. 원본·참고 실제 caller 우선, 실제 기능/fixture/시험 아직 BLOCKED 또는 NOT_RUN, 권한/안전/기존 선행 착수 조건 불변.

2026-12-27 [P2 실제 입력 기반 P3 계획 평가·보강](../../P2-resources/P2.4-resource-acceptance/P3-READINESS-REVIEW.md): P3.1 7 source pins 중 5 CHANGED/2 SAME, 실제 P2 admission_ports/reservation/release 및 composed authority 미존재, D1~D5 HOLD. 예정 파일/추상 구조를 선행 구현 또는 신규 의무로 해석 금지. RL/RA actual 책임 유지; 해당 child 처음 실제 caller 및 R01~03 근거·최소 변경/권리/검증을 독립 판정하고 then READY, 기존 제품 운영 경로 보존. P2.4 실제 통합/develop CI 전 P3.1 착수 금지. 상세 구현 READY 아님.

## GOV-03 선행 융합 재평가 (추가 게이트, 미완료)
- [ ] [P1/P2 초기 재점검](../../../audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md)의 당초 due 요구·실제 참조 코드/제품 caller·권리·시험·미달을 [융합 수용 규약](../../../workflow/PHASE-FUSION-ACCEPTANCE.md)에 따라 정식 재평가, 필요한 별도 정정/책임 배치와 해소 조건 기록. 영향받는 다음 제품 구현 READY 전에 관련 미달 해소 또는 승인된 책임 재배치 확인. 기존 P3.1 작업 이력·HOLD 및 독립 source review 보존.

GOV-04 책임 보강: [GOV-05 정식 P1/P2 융합 재평가](../../GOV-05-p1-p2-fusion-review/implement_plan.md)에서 요구별 원장/처분을 담당한다. 기존 P3.1 보조 체크는 해당 결과 및 영향받는 구현 READY 확인에 유지한다. 독립 2-G 관측 검토 및 기존 #18 이력 보존.

## 체크 2-G 수동 GPU 관측 실패 차단 (2026-12-28 KST)

[실제 caller 및 D-P31-07](CHECK-2-G-PREFLIGHT-UNKNOWN.md): systemd preflight의 fail-closed guard와 달리 manual `run.sh`의 nvidia-smi rc 무시는 빈 관측으로 시작 허용. 국소 fail-closed/timeout 및 fake smi·docker 관련 회귀 추가, 경량 CI에 시험 등록. P1/P2 실제 소비/authority 융합은 계속 BLOCKED; 체크 2 전체 및 Task 1/5 유지. 이번 head CI 별도 확인.
