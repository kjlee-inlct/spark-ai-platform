# P0.8-7 C2 — P2 실행 가능성 검증

상태 REVIEWED_WITH_LIMITATIONS (계획 정적 검토 4/4 P2 child, C 누적 8/41). 입력 f79fd589b6da87f64677927f9219bc95a20f2361, PR #9 Draft, platform-ci 49975069001 SUCCESS (exact head). [전수 인덱스](PLAN-VERIFICATION-INDEX.md), [C1](EXECUTION-VERIFICATION-P1.md), [P2 계획 수용](../P2-resources/P2-PLAN-ACCEPTANCE.md), [B2 원본](SOURCE-VERIFICATION-P2.md). GitHub recursive tree truncated=false, 4 child 계획, 4 상세 계약, 기존 명령 경계 및 P9 등록부 대조. 제품/fixture/실기 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 경로/선행 조건

| Child / 선행 | 신규 예정 경로 수 / 현재 존재 | 책임 |
|---|---:|---|
| [P2.1](../P2-resources/P2.1-resource-observation/implement_plan.md) / P1 수용·통합/READY | 11 / 0 | observation/ports/freshness/ownership |
| [P2.2](../P2-resources/P2.2-memory-policy/implement_plan.md) / P2.1 | 10 / 0 | memory type/estimate/accounting/admission port |
| [P2.3](../P2-resources/P2.3-ple-storage/implement_plan.md) / P2.2 | 16 / 0 | storage package 포함(기존 15+1), reservation/release |
| [P2.4](../P2-resources/P2.4-resource-acceptance/implement_plan.md) / P2.3 | 4 / 0 | harness 및 synthetic manifest/integration |

정정 전 40개, package 명시 후 41개 예정 경로(파일 36, fixture 디렉터리 5). 현재 모두 부재. P1 선행 산출물 core/contracts/engine.py 및 P1 acceptance 등도 미생성; 실제 P1 통합 이후 API/경로 확인. P2.3은 P2.2 admission_ports.py/memory_policy.py 및 P2.1 observation_ports.py 확장, 새로운 소유권 writer 아님. P2.4는 선행 unit/contract/fixture를 소비, 별도 중복 작성 금지.

- P2.1: `core/resources/__init__.py`, `core/resources/observation.py`, `core/resources/observation_ports.py`, `core/resources/parsers.py`, `core/resources/freshness.py`, `core/resources/ownership.py`, `tests/fixtures/p2/observations`, `tests/unit/test_resource_observation.py`, `tests/unit/test_resource_freshness.py`, `tests/unit/test_resource_ownership.py`, `tests/contract/test_resource_observation_contract.py`
- P2.2: `core/resources/memory_types.py`, `core/resources/memory_estimate.py`, `core/resources/memory_accounting.py`, `core/resources/memory_policy.py`, `core/resources/admission_ports.py`, `tests/unit/test_memory_estimate.py`, `tests/unit/test_memory_accounting.py`, `tests/unit/test_memory_policy.py`, `tests/contract/test_memory_policy_contract.py`, `tests/fixtures/p2/memory`
- P2.3: `core/storage/__init__.py`, `core/storage/artifact_identity.py`, `core/storage/path_policy.py`, `core/storage/ple_policy.py`, `core/storage/inventory.py`, `core/storage/accounting.py`, `core/resources/reservation.py`, `core/resources/release.py`, `tests/unit/test_ple_policy.py`, `tests/unit/test_storage_accounting.py`, `tests/unit/test_artifact_identity.py`, `tests/unit/test_reservation.py`, `tests/unit/test_release.py`, `tests/contract/test_resource_admission_contract.py`, `tests/fixtures/p2/storage`, `tests/fixtures/p2/reservations`
- P2.4: `tests/p2_acceptance.py`, `tests/fixtures/p2/acceptance`, `tests/integration/test_p2_resource_acceptance.py`, `tests/integration/test_p2_evidence_acceptance.py`

기존 소스/보고/시험/도구 18/18:
- `lanes/boxmem.py` — blob 510af274be3da0048c212d9b0c6d81d41d958f26
- `lanes/engine-preflight.sh` — blob e0087ccea2029c0754867fb1420b5a9ae82f1f67
- `lanes/flash-ats-check.sh` — blob d9f5e43919383884d2c241ee1a70908f204ae828
- `lanes/ple-table.py` — blob 0dc953032a773a4019c4c8d39a5d5862a29016b8
- `lanes/lanes.sh` — blob d75c47ba8ab76d76bab06bbda481a70a25d92814
- `lanes/lane_registry.py` — blob 2359d5456e19f589bab3fd5ccf46c2060ee0772a
- `dashboard/cockpit.py` — blob 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4
- `dashboard/recipes.py` — blob 8b76892e26c1f36a56c33ddb992df54b184cc5cb
- `dashboard/lifecycle.py` — blob 39671d1ecb574593fca4513692d44f77fc282439
- `dashboard/registry.py` — blob 14c9f22c35d28bbb8ec873b2a8e95482d46ad202
- `systemd/qwen38-flash-launch.sh.template` — blob 38440b0eabdeab14eb31db0ea190176063650d1f
- `docs/gb10-memory.md` — blob 93362b28c9d3aad6091b0c7af4789a8e90b523ad
- `docs/flash-local-lane.md` — blob 2d1b52b305b78904766e06ac8fa22a68991b6430
- `docs/flash-lane.md` — blob 4b02193cf8f4fedd6dba42f1c41a6066a4d38b41
- `tests/test_boxmem.py` — blob 30e983112362a83ecba16fbd06410c4d9ffa145c
- `tests/test_layout.py` — blob bfa3409f34da9f6624ca4d23babb0ca2863c7728
- `tests/test_platform_ci.py` — blob 365c0fbe91c0a57d949a531ea37d475f731a5af8
- `tools/platform_ci.py` — blob a74bd42c07d7979cc1b7d9d1ffc0a096ee514002

## 2. 명령/환경/기대/실행 경계

공통 repo root 격리 Git checkout, Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, 자체 synthetic/tempdir, injected clock/reader/ledger view/ports, 실제 GPU/device/network/host data/서비스/파일 mutation 금지. 각 suite/기존 명령 120s 외부 bound. --base 검증 SHA 치환, 필수 variant 명시 selection과 non-empty count, skip/timeout/FAIL 차단(C1-01~03). 원 명령 및 전체 원 variant 합격 조건 유지.

| Child | 예정 선택 명령·fixture | 개발 중 최소 검사 및 기대 |
|---|---|---|
| P2.1 | unittest discover tests/unit 및 tests/contract, test_resource*.py; 관련 test_engine* 및 boxmem/layout/platform-ci/syntax | RO01 정상 bytes/unknown, RO02 partial/N/A, RO03 stale/reboot, RO04 PID reuse, RO07 timeout/partial, RO08 spy=0; 나머지 원 variant P9 |
| P2.2 | unit/contract test_memory*, 관련 test_resource*; boxmem/layout/platform-ci/syntax; synthetic profile/snapshot/view | MP01~10 최소 대표, exact key/KV bounds, unsupported hybrid, profile mismatch, UMA/one-byte short, stale/pressure, stale ledger, no fallback, pure proposal, overshoot no action |
| P2.3 | unit test_ple*, test_storage*, test_artifact*, test_reservation*, test_release*; contract test_resource*; 관련 memory/resource/P1 identity 및 기존 안전 회귀 | PS01~08/RL01~05 대표, wrong device/hash/path/FS/refs, no cleanup credit, CAS/race, stable distinct samples, independent release, spies=0 |
| P2.4 | integration test_p2*acceptance.py; 선행 unit/contract 선택 회귀, boxmem/layout/platform-ci/syntax, synthetic topology/manifest/clock/view | RA01~08 최소 대표, non-empty exact manifest, memory eligible/disk blocked, unknown/held liability, one CAS, no stale credit, mismatch/FAIL/skip 거부 |

검토 계약: [관측](../P2-resources/P2.1-resource-observation/OBSERVATION-CONTRACT.md), [메모리](../P2-resources/P2.2-memory-policy/MEMORY-POLICY-CONTRACT.md), [PLE/저장소](../P2-resources/P2.3-ple-storage/PLE-STORAGE-CONTRACT.md), [예약·반환](../P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md). monotonic deadline, cancel, partial/unknown/boot/identity scope, typed expected result; synthetic 3 distinct samples/1s gap/2s window/60s deadline 예시 및 memory 계산은 fixture 범위. 실제 threshold/coverage/peak calibration P9.3/4 승인 필요. 실제 host scan 금지.

기존 진입점 정적 직접 확인: engine-preflight.sh L35–73/152–220은 injected proc/meminfo/SMI와 default 실제 /proc·SMI·unit directory, partial row skip, orphan heuristic, bounded wait, rc0 외부 workload 안내. flash-ats-check.sh L19–32는 first GPU 및 미보고 rc0. ple-table.py L245–335는 copy/write/fsync/rename/unlink 경로 존재, launcher L27–64는 mkdir/wildcard 삭제 및 180s 후 부족해도 시작. 계획 검증에서 호출하지 않았으며 신규 admission/release/ownership 승인 근거 아님. boxmem.py L74–112의 MemTotal/class는 headroom 아님; test_boxmem.py L30–53의 자체 temp, env mock, Python -I 및 자체 temp 정리 확인. 기존 platform_ci/layout은 C1에서 확인한 동일 blob. 새 fixture port를 기존 운영 스크립트 실행으로 대체하지 않는다.

## 3. 발견 및 조치

- C2-01: P2.3 core/storage 신규 package의 init 소유자 미명시. P2.3 예정 파일에 core/storage/__init__.py 추가하여 P2.1 core/resources 패키지 방식과 정합. 신규 root 없음(core는 P1.1 소유). P2.1 축약 기존 lanes/ 경로 및 P2.3 fixture 하위 경로를 명시. 실제 파일 생성 없음.
- C2-02: P2.4 harness 파일은 명시됐지만 integration 명령과 runner 소비 관계가 불명확. P2.4에서 integration test가 test-only harness의 manifest validation/집계/receipt 경로 자체를 실행하고 RA08의 nonempty/missing/duplicate/FAIL/skip/identity negative를 assert하도록 명시. 새 CLI 강제 아님. 실제 entry/selector, temp manifest/report, 외부 120s bound 및 결과/receipt 연결은 구현 시 확정. broad discovery exit0만으로 PASS 금지. P2.1~3도 C1 guard 및 실제 필수 variant 선정 적용.
- C2-03: legacy preflight/ATS/PLE/launcher에는 host read, wait, write/delete 등 동작이 존재. 계획의 기존 회귀는 안전한 fixture/정적 진입점만 선택하고 모든 host inputs 격리 여부 확인 전 실제 스크립트 실행 금지. 운영 코드 수정 또는 위험한 직접 실행으로 시험을 대체하지 않는다. P2 상위 계획에 조건 연결. 실제 동작 변경 필요 발견 시 해당 owner/권리/승인에 따라 추적.

## 4. SA·원 시험 이관·복구

[SA 인덱스](../../audits/source-analysis/README.md), [P2 원본 연결](SOURCE-VERIFICATION-P2.md), [원 이관 표](../P9-validation/TRANSFER-GROUPS-P1-P4.md), [P2 수용](../P2-resources/P2-PLAN-ACCEPTANCE.md). SA-04/05 4 child 사전/마감, P2.3 추가 SA-01/02 소비·mutation 경계. 기존 23 위험 및 F01/F02/F11, R03/R08/R09/I02/D02/B02/B03 등 G1~G8/G7 및 R-03 접근·복원 UNKNOWN 유지. 독립 synthetic만, 외부 포팅·실기·운영 미승인.

| 원 owner | 원 그룹 | 주요 목적지 | 수 |
|---|---|---|---:|
| P2.1 | RO-01, RO-02, RO-03, RO-04, RO-05, RO-06, RO-07, RO-08 | P9.1/2 | 8 |
| P2.2 | MP-01, MP-02, MP-03, MP-04, MP-05, MP-06, MP-07, MP-08, MP-09, MP-10 | P9.1/2 | 10 |
| P2.3 | PS-01, PS-02, PS-03, PS-04, PS-05, PS-06, PS-07, PS-08, RL-01, RL-02, RL-03, RL-04, RL-05 | P9.1/2 | 13 |
| P2.4 | RA-01, RA-02, RA-03, RA-04, RA-05, RA-06, RA-07 | P9.2 | 7 |
| P2.4 | RA-08 | P9.1/2 | 1 |

원 수용표와 이관표 owner+ID+주요 route 순서까지 39/39 EXACT, 4 owner, 31 원+RA8 횡단. RA01~07 P9.2, RA08 P9.1/2. 보충 실제 P9.3 GB10/device/engine/ATS/ownership/PLE/storage/admission/release, P9.4 MP04/06/10 RL03 RA03/05 관련 peak/pressure/stability, P9.5 PS03~07 RL02/04 RA06/07 관련 승인된 install/storage/recovery. 원 승인·권리·환경/threshold 및 원 variant 조건 보존. 실제 case/manifest/receipt 미생성. UNKNOWN/STALE/timeout/expiry/ambiguous side effect는 held liability/blocked, no automatic credit/cleanup/launch/kill. 실패 증거 및 기존 legacy 보존, owned source만 non-force revert. P3만 durable CAS/authority; 실제 장비/복구 별도 승인.

C2 제한 명시 정적 검토 완료, 8/41. 다음 C3 P3.1~3.5(62 그룹) 실행 가능성·이관 검증. -7 미체크, C3~C9/D/E 미완료.
