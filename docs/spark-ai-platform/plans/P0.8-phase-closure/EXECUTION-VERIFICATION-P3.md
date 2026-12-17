# P0.8-7 C3 — P3 실행 가능성 검증

상태 REVIEWED_WITH_LIMITATIONS (정적 계획 검토 P3 5/5, C 누적 13/41). 입력 4b21a164b4df0884f8bc01d94083be1bd2d83086, PR #9 Draft, platform-ci 49977849942 SUCCESS (exact head). [전수 인덱스](PLAN-VERIFICATION-INDEX.md), [C1](EXECUTION-VERIFICATION-P1.md), [C2](EXECUTION-VERIFICATION-P2.md), [P3 수용](../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [B3 원본](SOURCE-VERIFICATION-P3.md). recursive tree truncated=false, 5개 child 계획/4개 상세 계약 및 기존 경로·시험·이관 대조. 제품/fixture/실기 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 예정 경로 및 책임

| Child / 선행 | 신규 예정 경로 / 현재 존재 | 책임 |
|---|---:|---|
| [P3.1](../P3-orchestration/P3.1-runtime-journal/implement_plan.md) / P2 수용·통합/READY | 17 / 0 | journal/authority, package 2 포함 |
| [P3.2](../P3-orchestration/P3.2-lifecycle-manager/implement_plan.md) / P3.1 | 12 / 0 | lifecycle/preflight/readiness/drain/recovery |
| [P3.3](../P3-orchestration/P3.3-admission-queue/implement_plan.md) / P3.2 | 15 / 0 | queue/admission/policy/coordinator, package 1 포함 |
| [P3.4](../P3-orchestration/P3.4-pin-ttl/implement_plan.md) / P3.3 | 10 / 0 | pin/priority/ttl/schedule |
| [P3.5](../P3-orchestration/P3.5-runtime-acceptance/implement_plan.md) / P3.4 | 5 / 0 | test-only harness, integration/manifest |

원 56개 + package 3 = 59 경로(파일 54/fixture 디렉터리 5). 현재 모두 부재. P1/P2 선행 산출물도 아직 부재. P3.2는 P3.1 lifecycle/ports.py 필요 시 확장, P3.3은 journal schema/store/reducer 확장, P3.4는 기존 orchestration policy/ports/types/scheduler/coordinator와 journal schema/store/reducer 확장. 신규 writer/DB 생성 책임 아님. P3.5는 선행 assets 소비. P3.1의 journal/recovery.py와 P3.2 lifecycle/recovery.py는 다른 계층이며 중복 replay/authority 금지.

- P3.1: `core/journal/__init__.py`, `core/journal/types.py`, `core/journal/schema.py`, `core/journal/store.py`, `core/journal/reducer.py`, `core/journal/recovery.py`, `core/lifecycle/__init__.py`, `core/lifecycle/authority.py`, `core/lifecycle/ownership.py`, `core/lifecycle/leases.py`, `core/lifecycle/ports.py`, `tests/unit/test_runtime_journal.py`, `tests/unit/test_runtime_ownership.py`, `tests/unit/test_runtime_leases.py`, `tests/unit/test_runtime_recovery.py`, `tests/contract/test_runtime_authority_contract.py`, `tests/fixtures/p3/journal`
- P3.2: `core/lifecycle/manager.py`, `core/lifecycle/transitions.py`, `core/lifecycle/preflight.py`, `core/lifecycle/readiness.py`, `core/lifecycle/drain.py`, `core/lifecycle/recovery.py`, `tests/unit/test_lifecycle_transitions.py`, `tests/unit/test_lifecycle_manager.py`, `tests/unit/test_lifecycle_readiness.py`, `tests/unit/test_lifecycle_rollback.py`, `tests/contract/test_lifecycle_ports.py`, `tests/fixtures/p3/lifecycle`
- P3.3: `core/orchestration/__init__.py`, `core/orchestration/types.py`, `core/orchestration/ports.py`, `core/orchestration/policy.py`, `core/orchestration/admission.py`, `core/orchestration/queue.py`, `core/orchestration/scheduler.py`, `core/orchestration/coalescing.py`, `core/orchestration/coordinator.py`, `tests/unit/test_admission.py`, `tests/unit/test_orchestration_queue.py`, `tests/unit/test_orchestration_scheduler.py`, `tests/unit/test_orchestration_cancel.py`, `tests/contract/test_orchestration_ports.py`, `tests/fixtures/p3/admission`
- P3.4: `core/orchestration/pin.py`, `core/orchestration/priority.py`, `core/orchestration/ttl.py`, `core/orchestration/schedule.py`, `tests/unit/test_runtime_pin.py`, `tests/unit/test_orchestration_priority.py`, `tests/unit/test_orchestration_ttl.py`, `tests/unit/test_orchestration_schedule.py`, `tests/contract/test_residency_policy.py`, `tests/fixtures/p3/residency`
- P3.5: `tests/p3_acceptance.py`, `tests/fixtures/p3/acceptance`, `tests/integration/test_p3_runtime_acceptance.py`, `tests/integration/test_p3_request_acceptance.py`, `tests/integration/test_p3_evidence_acceptance.py`

기존 20/20 경로 확인:
- `dashboard/lifecycle.py` — blob 39671d1ecb574593fca4513692d44f77fc282439
- `dashboard/cockpit.py` — blob 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4
- `dashboard/registry.py` — blob 14c9f22c35d28bbb8ec873b2a8e95482d46ad202
- `dashboard/static/js/base.js` — blob 9cbcfa809d7451f02ce48501f583d14989449cb4
- `lanes/lanes.sh` — blob d75c47ba8ab76d76bab06bbda481a70a25d92814
- `lanes/run.sh` — blob 78b89624a493a9bf4d19780db0be6f27c0b77b2f
- `lanes/engine-preflight.sh` — blob e0087ccea2029c0754867fb1420b5a9ae82f1f67
- `lanes/vllm-lane.sh` — blob 52c3ba9a792b9bd2194064e2a727e225669dfe6a
- `lanes/prepare-lane.sh` — blob a788acea32b383f0d2af3d0e6ec357466a3862dd
- `systemd/qwen38-sglang.service.template` — blob 8def25df64d5b5d9a3f0b2c32ed69de98c0a6305
- `switch-model.sh` — blob 2bc44c0102b505e117d60dc056b3b7416575848f
- `servers/keepalive-proxy.py` — blob bc2de50ed1c94f623475da4e550037740924ba8d
- `tests/test_proxy_hold.py` — blob 959383a2360950b281f05c4d2782315ae37859bd
- `tests/test_proxy_rejudge_after_hold.py` — blob f07ea9150d80613370c0f1edc8c681a18084e68e
- `tests/test_proxy_connection_ceiling.py` — blob eca0bf4ffb42809e78c22b7159d5d547c64fc3b3
- `tests/test_proxy_abort.py` — blob def241ffedf1e0b482a138bf0f30ca4fd887f327
- `tests/test_proxy_body_budget.py` — blob 559970f0b93e0f66db9354e47148ca9c53516ccc
- `tests/test_layout.py` — blob bfa3409f34da9f6624ca4d23babb0ca2863c7728
- `tests/test_platform_ci.py` — blob 365c0fbe91c0a57d949a531ea37d475f731a5af8
- `tools/platform_ci.py` — blob a74bd42c07d7979cc1b7d9d1ffc0a096ee514002

## 2. 명령·환경·fixture·합격 조건

repo root 격리 Git checkout, Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, synthetic inputs/tempdir/clock/authority view/fake executor, 각 명령 외부 120s bound. C1/C2 non-empty/필수 selector·count/exit/identity/--base 객체 확인, 변경 관련 필수 safety/negative/regression 유지. 실제 command/result/skip 및 P9 register는 구현 시 확정. no live device/network/backend/secret/서비스/데이터 mutation. 검토된 legacy localhost fake 시험만 별도 격리 허용.

| Child | 예정 선택 명령 | 최소 검증과 원 조건 |
|---|---|---|
| P3.1 | unittest discover unit/contract test_runtime*.py, 관련 P2 reservation/release/resource 및 P1 identity/contract, layout/platform-ci/syntax | RJ01~12 대표, SQLite atomic event/projection/reservation/idempotency, competing writers/fence, exact ownership, conditional reject, request drain CAS, crash/replay, no READY promotion, spies=0 |
| P3.2 | unit/contract test_lifecycle*.py, 관련 runtime/resource/release/engine/legacy | LM01~14 대표, preflight source untouched, gate/drain, old owner stop, stable release 후 fresh admission, durable intent, capability-specific proof, bounded cancel/rollback, side-lane 보호 |
| P3.3 | unit test_admission.py/test_orchestration*.py, contract test_orchestration*.py, 관련 선행; 영향 시 legacy proxy fake | AQ01~14 대표, immutable target, manual default, bounded queue/fairness, coalescing, single authority CAS, terminal cancel/late callback, no replay, privacy |
| P3.4 | unit test_runtime_pin.py/test_orchestration*.py, contract test_residency_policy.py, 관련 선행 | PT01~12 대표, scoped pin, priority/aging, busy/pin protection, last terminal, timer vs acquire CAS, no expiry credit, schedule off/dedup, no actual effect |
| P3.5 | integration test_p3*acceptance.py 및 관련 선행 unit/contract (runtime/lifecycle/admission/orchestration/residency/P2 RA/RL/P1); layout/platform-ci/syntax | OA01~10 대표, manifest 62 그룹, isolated writer contention/crash matrix, exact generation/receipt, no duplicate effect, failure/skip/missing reject |

[Journal/authority](../P3-orchestration/P3.1-runtime-journal/JOURNAL-AUTHORITY-CONTRACT.md): local SQLite WAL/FULL/FK, bounded busy timeout, BEGIN IMMEDIATE, leader lock/fence, same DB atomic event+projection+reservation+idempotency; no external IO during transaction. 실제 FS/lock durability 미입증, unknown schema/commit/old epoch fail-closed. [Lifecycle](../P3-orchestration/P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md): narrow injected ports, no P3.3 concrete import; conditional preflight not commit, source protection and fresh target after stable release, durable intent before effect, gate closed on ambiguity, rollback new generation. [Admission](../P3-orchestration/P3.3-admission-queue/ADMISSION-QUEUE-CONTRACT.md): same authority metadata, opaque payload only, finite quotas/deadline, no late/replayed dispatch. [Pin/TTL](../P3-orchestration/P3.4-pin-ttl/PIN-PRIORITY-TTL-CONTRACT.md): scoped pin/expiry CAS, hard gates before rank, last verified backend terminal, monotonic clock per boot, no automatic release. Synthetic thresholds not real calibration.

정적 직접 확인: lanes/run.sh L120–150은 실제 docker/systemctl/port 검사 및 docker run, systemd/qwen38-sglang.service.template L10–25/81–89는 name-based rm/stop 및 Restart=always, generation fencing 부재. 직접 실행 금지. Proxy hold/abort/connection/rejudge/body-budget 시험의 지정 앞 구간에서 localhost fake HTTP, thread/socket, 환경 조작 및 일부 subprocess/import of actual proxy 확인. 기존 test modules의 모든 호출 안전성은 이번에 전수 확인하지 않았다. 실제 관련 시험 선정 시 fake service/ephemeral port/no egress/isolated env 및 teardown을 확인. 운영 proxy/Docker/systemd를 사용하지 않는다. P3.3 test_proxy_body_budget.py 실제 경로 확인.

## 3. 발견 및 조치

- C3-01: P3.1 journal/lifecycle 및 P3.3 orchestration package 초기화 책임이 명시되지 않아 각 child에 init 파일을 추가. P3.1 축약 run.sh/registry.py 경로 명확화. P3.4 policy/ports/types는 P3.3 소유의 확장으로 명시하여 중복 생성 방지. 실제 파일 생성 아님.
- C3-02: RJ03/OA02/OA04의 독립 writer/프로세스·crash 검증을 fake 한 프로세스의 논리 CAS만으로 대체하면 실제 SQLite 경쟁 및 fence/reopen 경로 누락 가능. P3.1/P3.5에 temp local DB 및 별도 connection/process와 deterministic barrier, bounded wait/join, owned child teardown, 실제 isolated CPU crash/reopen 검증을 원 명세의 해당 case에 적용하도록 명확화. 최소 대표 경쟁/old fence 및 crash held/no replay는 수행, 전체 variant는 P9.1/2, 실제 운영 DB/복원은 P9.5 및 별도 승인. OS lock/SQLite 플랫폼 전제 불충족은 BLOCKED, thread-only 결과를 process durability PASS로 승격 금지. 실제 systemd/backend 호출 금지.
- C3-03: P3.5 harness 파일과 integration selector 사이 실행 연결 명확화. OA10의 empty/missing/duplicate/FAIL/skip/stale identity 검증은 test-only runner의 manifest/receipt 자체를 호출하여 확인. temp report 및 실제 selectors/count, bounded command, 원 시험/이관 유지. C1/C2 공통 guard 및 기존 proxy 회귀의 localhost-only/fake/no egress·환경/소유 자원 정리 조건을 P3 상위 계획에 연결. 별도 CLI 강제 아님.

## 4. SA/이관/권리·실패 복구

[SA 인덱스](../../audits/source-analysis/README.md), [위험 추적](../P3-orchestration/P3-RISK-TRACE.md), [이관 원표](../P9-validation/TRANSFER-GROUPS-P1-P4.md), [P3 수용](../P3-orchestration/P3-PLAN-ACCEPTANCE.md). SA-02/05 사전/마감 및 SA-06 gateway handoff; P3.3 기존 SA-06 분석 재사용. 50 위험 및 F02/F03/F04/F06, CD01~12 책임, 기존 권리 R03/R09/I01/I02/D02/B02/B03, R02/D01/B01/B08 및 G1~G8 유지; R09/G7, B02/B03 차단, R-03 복원 UNKNOWN. 신규 외부 채택 없음.

| 원 owner | 원 그룹 | 주요 목적지 | 수 |
|---|---|---|---:|
| P3.1 | RJ-01, RJ-02, RJ-03, RJ-04, RJ-05, RJ-06, RJ-07, RJ-08, RJ-09, RJ-10, RJ-11, RJ-12 | P9.1/2 | 12 |
| P3.2 | LM-01, LM-02, LM-03, LM-04, LM-05, LM-06, LM-07, LM-08, LM-09, LM-10, LM-11, LM-12, LM-13, LM-14 | P9.1/2 | 14 |
| P3.3 | AQ-01, AQ-02, AQ-03, AQ-04, AQ-05, AQ-06, AQ-07, AQ-08, AQ-09, AQ-10, AQ-11, AQ-12, AQ-13, AQ-14 | P9.1/2 | 14 |
| P3.4 | PT-01, PT-02, PT-03, PT-04, PT-05, PT-06, PT-07, PT-08, PT-09, PT-10, PT-11, PT-12 | P9.1/2 | 12 |
| P3.5 | OA-01, OA-02, OA-03, OA-04, OA-05, OA-06, OA-07, OA-08, OA-09 | P9.2 | 9 |
| P3.5 | OA-10 | P9.1/2 | 1 |

원 수용표와 등록부 owner+ID+주요 route 순서 62/62 EXACT, 5 owner, 원 52+OA10. OA01~09 P9.2, OA10 P9.1/2. 보충 route 원문 유지: P9.3 actual GB10/engine/API identity/lease/health/probe/rollback (RJ05/07/08/11, LM01~13, AQ06/07/09/13, PT04/08/09/10, OA01~03/05~07); P9.4 pressure/load/residency/fairness (LM06/07/09, AQ03/04/06/10/12, PT05~10, OA02/03/06); P9.5 persistence/crash/restore/migration/storage (RJ02/03/09/10, LM03/05/06/08/11/12, AQ11, PT11, OA04/07~09). P9.6 최종 evidence/affected rerun. 실제 variants/manifest/receipt 미생성. Fail-closed held liability, no unauthorized stop/delete/replay/release, exact source reverify 및 new generation rollback, owned source/test non-force revert, 실제 DB/service/restore 별도 승인. P4 착수는 P3 전체 실제 통합/CI 및 READY 이후.

C3 제한 명시 정적 검토 완료, 13/41. 다음 C4 P4.1~4.5(80 그룹) 실행 가능성·이관 검증. -7 미체크, C4~C9/D/E 미완료.
