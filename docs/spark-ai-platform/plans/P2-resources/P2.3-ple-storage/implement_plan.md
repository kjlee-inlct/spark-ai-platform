# P2.3 — PLE·ATS·Storage 및 예약/반환 계약

**GOV-04 원격 관측 기준:** PR #16 MERGED (5/5 원본 패치 범위, PS/RL 48 BLOCKED). [CURRENT](../../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

상태 DONE 5/5 (원본 누적 패치 SOURCE_VERIFIED + TEST_DEFERRED, 48 BLOCKED; PR #16 통합 확인 대기) (SOURCE_ONLY, [체크 1 원문 비교](CHECK-1-INPUT-REVIEW.md)); 기존 P0.8-5.2 부분 C 계획. 입력 fea588cb464715d84bc16ccf06b8de503136545e / platform-ci 49682165571 SUCCESS. 선행 P2.2 SOURCE_VERIFIED/이관 기록/실제 통합 CI, P2.1 관측 계약. 예약 branch feat/p2.3-ple-storage, PR [P2.3] feat: PLE·ATS·저장 공간, base develop. PR #16 Draft 실제 생성; 체크 1 완료, 제품/fixture/실기 NOT_RUN. 체크 2-A [원본 PLE 경로·교체 pin 최소 패치](CHECK-2-ORIGINAL-PLE-PATCH.md) 46/46 PASS; [체크 2-B snapshot/shared scope](CHECK-2-B-PLE-SNAPSHOT-SCOPE.md) 56/56 PASS; [2-C writer](CHECK-2-C-PLE-WRITER-BOUNDARY.md) 62/62 PASS; [2-D ATS·pin·관측](CHECK-2-D-PLE-CAPABILITY-AND-PIN.md) 141 PASS/2 XFAIL, D-P23-08 caller 복구 이력; 신규 처분은 아래 참조, 체크 1~5 원본 소스 한정 수용 완료, [범위 처분](SOURCE-SCOPE-DISPOSITION.md) 및 [최종 평가](FINAL-EVALUATION.md), CI 실패/원복 근거 2-D 정정 참조.

## 1. 목적·범위·입력
[상위 P2](../implement_plan.md), [P2.1](../P2.1-resource-observation/OBSERVATION-CONTRACT.md), [P2.2](../P2.2-memory-policy/MEMORY-POLICY-CONTRACT.md), [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [P1.2](../../P1-core/P1.2-engine-contract/implement_plan.md), [공통 경계](../../P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md), [교차 의존](../../P0.8-phase-closure/CROSS-PHASE-BOUNDARIES.md), [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [C-04](../../../research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md), [F01/F02/F11](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md).
목표: engine-specific PLE/ATS capability와 artifact/경로/파일시스템 identity 검증, 물리/논리/상주 용량 분리, 정확한 디스크/인덱스/참조 회계, P2.2와 합성한 admission proposal, immutable 예약 전이 및 release evidence 계약. P3 단일 authority가 실제 commit/mutation 담당. 비목표: 실제 download/copy/unlink/mount/trim/kill/cache flush, 설치 정책/권한 변경, durable journal/lease 소유권 발급(P3), 신규 Registry revision/activation(P5), 운영 복구/정리(P8), 실제 실기 시험(P9 승인). P2.3은 pure 계산·검증 및 read-only adapter 계약, 실제 파일 변경 없음. 실제 준비 artifact writer가 필요하면 P3/P5/P8의 소유 경계로 이관.

## 2. 고정 HEAD 소스 검토 (9개 blob)
| 경로 / blob | 줄 / 현재 관측 및 보강 |
|---|---|
| lanes/flash-ats-check.sh / d9f5e43919383884d2c241ee1a70908f204ae828 | L19–32 첫 GPU, HMM/None 거부, 미보고/timeout rc0; 정확 device 및 UNKNOWN 차단 |
| lanes/ple-table.py / 0dc953032a773a4019c4c8d39a5d5862a29016b8 | L61–112/129–136/165–215/245–335: shard mapping, 복사 경로·manifest, replacement containment, size-only mounts, SHA/fsync/rename, fixed .part와 stale unlink; source/dest/ownership/revision·reader/writer 검증 |
| lanes/lanes.sh / d75c47ba8ab76d76bab06bbda481a70a25d92814 | L810–876/963–1049: ref/exists 기반 checkpoint·draft, apparent size 차감, df -BG 단위/unknown, device별 합산; 정확 manifest/physical/inode/quota 회계 |
| dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | L368–406/428–461/464–584/587–623: refs/keep, inode once, shared store, scan error 생략, deletion/lock/.refs; read-only inventory 재사용 개념, 삭제 승인 아님 |
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | L8474–8526/8534–8577: image ID/digests/stopped containers, registry query, DockerRootDir fallback, nonzero/timeout 및 재확인; inventory 오류≠absence |
| lanes/engine-preflight.sh / e0087ccea2029c0754867fb1420b5a9ae82f1f67 | L35–48/152–220: remnant/orphan 추정, N/A 제외, 대기/timeout/외부 안내; release 증거 및 ownership 불충분 |
| systemd/qwen38-flash-launch.sh.template / 38440b0eabdeab14eb31db0ea190176063650d1f | L27–64: sparse table boot rewrite, wildcard 제거, 96 GiB floor 미달 후 launch; 별도 소유/prepare scope 및 fail closed |
| docs/flash-lane.md / 4b02193cf8f4fedd6dba42f1c41a6066a4d38b41 | L65–86: page-cache folio, 8 budget/47.7 GiB sparse 및 rewrite 보고; 정책값·파일 크기≠상주량/실제 할당 |
| docs/flash-local-lane.md / 2d1b52b305b78904766e06ac8fa22a68991b6430 | L69–96/172–179: in-place vs local seven-file copy(32 GB, PLE 26.8 GiB와 다른 shard 범위), io_uring 제한 seccomp, unified memory 사례. UPSTREAM_REPORTED, 일반 보장 아님 |
R-01/02/03 기존 [C-04](../../../research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md) 참조. 타 저장소 직접 재조회/실기 재현 없음. Spark Studio prelaunch/pressure, Orchestration lease/headroom 개념만 연결; R09/G7/B02 차단 유지. 기존 Alzeo 호환 동작/소스 미변경. 고정 값 60초/2048 MiB/16 GiB, 96 GiB/180초, 1 GiB 디스크 여유는 원본 동작 기록으로만 보존. 새 실제 threshold는 확정하지 않는다.

## 3. 세부 계약
- [PLE-STORAGE-CONTRACT.md](PLE-STORAGE-CONTRACT.md): engine-specific capability, artifact identity/path, PLE 생성/복사/in-place, manifest/참조 그래프, FS별 bytes/inodes/quota, failure.
- [RESERVATION-RELEASE-CONTRACT.md](RESERVATION-RELEASE-CONTRACT.md): immutable ledger view, full proposal, CAS transition, release stable window/receipt, memory/storage 별도 반환, P3 authority 및 경합/복구.

## 4. 과거 예정 구현 파일 및 현재 순서
아래 파일 후보는 계획 이력이며 독립 신규 구현 지시가 아니다. [체크 1](CHECK-1-INPUT-REVIEW.md)의 원본 actual caller/REUSE/EXTEND/DEFER 판단이 우선한다. PS/RL 및 기존 권한 조건은 유지한다.
| 구분 | 예정 경로 / 책임 |
|---|---|
| 신규 | core/storage/__init__.py, artifact_identity.py, path_policy.py — typed scoped locator/manifest/identity 및 검증 |
| 신규 | core/storage/ple_policy.py — capability/PLE plan/demand, prepare/mount evidence only |
| 신규 | core/storage/inventory.py, accounting.py — typed refs/FS/disk bytes/inodes/quota, pure budget |
| 신규 | core/resources/reservation.py, release.py — immutable transitions/stable evaluator |
| 확장 예정 | core/resources/admission_ports.py (P2.2), memory_policy.py, P2.1 observation ports — 합성 proposal/typed release input, 기존 API와 호환 확인 |
| 신규 | tests/unit/test_ple_policy.py, test_storage_accounting.py, test_artifact_identity.py, test_reservation.py, test_release.py; tests/contract/test_resource_admission_contract.py; tests/fixtures/p2/storage 및 tests/fixtures/p2/reservations |
| 문서 | 관련 SA/위험/F01/F02/F11 및 P3.1~3.3/P5/P8 소비 계약, 시험 이관 register |
- [x] 최신 P2.1/2.2 소스/CI 및 type/ownership/revision/estimate/plan/clock 확인, SA-04/05/01/02 및 F01/F02/F11·권리·원본 delta 대조. [실제 근거](CHECK-1-INPUT-REVIEW.md).
- [x] scoped path/manifest/inventory reader 계약, capability 검증과 PLE 전략·read-only 계획, logical/allocated/resident 분리 — 기존 caller 최소 패치 및 관측 계약 소스 범위. [2-A](CHECK-2-ORIGINAL-PLE-PATCH.md), [2-B](CHECK-2-B-PLE-SNAPSHOT-SCOPE.md), [2-C](CHECK-2-C-PLE-WRITER-BOUNDARY.md), [2-D](CHECK-2-D-PLE-CAPABILITY-AND-PIN.md) 141 PASS/2 XFAIL; D-P23-08 caller pin 보강의 과거 동결 충돌 원복 이력, [2-D 정정](CHECK-2-D-PLE-CAPABILITY-AND-PIN.md#5-동결-충돌-정정-및-재검증-2026-12-21). actual backend/device/manifest/reader/ownership 및 actual allocated/resident는 BLOCKED/TEST_DEFERRED, 3/4 및 5 P9 이관. 전체 PS 시험 PASS 아님. [D-P23-08/10 처분](PIN-DISPOSITION-D-P23-08-10.md) CI 51928825336 SUCCESS; 기존 source patch 범위 수용, actual/P9 미인증.
- [x] FS별 disk/inode/quota 및 image/cache/staging/rewrite budget, partial/unknown/duplicates/refs 보호, no cleanup credit — 기존 caller의 SOURCE_VERIFIED + TEST_DEFERRED 한정. 실제 quota/inode/namespace·allocation·staging/rewrite/rollback·exact reader/writer/TOCTOU 및 권한은 이관, 전체 PS-05~07 PASS 아님. [3-A Registry device/inode](CHECK-3-A-REGISTRY-DEVICE-INODE.md) D-P23-05 부분 33/33 PASS, [3-B 가용량](CHECK-3-B-DISK-AVAILABILITY.md) D-P23-04 공유 helper 부분 62 PASS; [3-C1 기존 소비자](CHECK-3-C1-DISK-CALLERS.md) 121 PASS/3 XFAIL(D-P23-10 Switch pin BLOCKED), [3-C2](CHECK-3-C2-INSTALLER-DISK-ROOM.md) 독립 installer 가용량 100 PASS; [3-D1](CHECK-3-D1-HF-CACHE-CREDIT.md) HF metadata/credit 97 PASS; [3-D2A](CHECK-3-D2A-HF-FALLBACK-CREDIT.md) fallback 104 PASS(로컬, 제출 CI FAIL); [3-D2B1](CHECK-3-D2B-SHELL-HF-CREDIT.md) Text/vLLM 및 단위 시험 정정 284 PASS/3 XFAIL (CI 50932417905 SUCCESS); [3-D2B2](CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 멀티모달 292 PASS/3 XFAIL (CI 50940263516 SUCCESS); [3-D3A](CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) Registry partial/alloc 101 PASS (CI 50946783483 SUCCESS); [3-D3B1](CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) root/snapshot/caller unknown 188 PASS, CI 51874325734 SUCCESS; [3-D3B2](CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) refs/plan/hub 131 PASS; [3-D3C](CHECK-3-D3C-PLE-SIZE-BOUNDARY.md) PLE 66 PASS/2 XFAIL; [4](CHECK-4-RESERVATION-BOUNDARY.md) authority BLOCKED, [5](CHECK-5-PS-RL-TRANSFER.md) 13 그룹 예비 이관; 소스 CI 51926000510 SUCCESS, [D-P23-08/10 처분](PIN-DISPOSITION-D-P23-08-10.md) 좁은 수정/5 XFAIL 정상 해소, CI 51928825336 SUCCESS; 다음 [3-E](CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video SOURCE_VERIFIED, 213+129 PASS/CI 51979245304 SUCCESS; [3-F](CHECK-3-F-H3-SWITCH-CREDIT.md) H3 SOURCE_VERIFIED, 127+56 PASS/CI 52030412223 SUCCESS; 체크 3 기존 소스 수용(TEST_DEFERRED), 다음 체크 4 authority BLOCKED 및 [체크 5-A](CHECK-5-PS-RL-TRANSFER.md) 13/77 의미 원장(29 TEST_DEFERRED/48 BLOCKED, 5-A CI 52042087944 SUCCESS, 5-B 교차 위험 7개·정적 8+대표 67 PASS, CI 52042775311 SUCCESS·권한 순환 의존 BLOCKED); 최종 수용 미완료.
- [x] 기존 reservation/release caller·read-only 및 권한 경계 대조·관련 회귀, 미구현 proposal/pure CAS/stable evaluator의 실제 책임 인계. [4](CHECK-4-RESERVATION-BOUNDARY.md), [범위 처분](SOURCE-SCOPE-DISPOSITION.md): 기존 preflight 42/42 PASS, 실제 권한/48 BLOCKED 유지. P2.2 D1~D5 HOLD 불변.
- [x] 원본 패치 핵심 시험·전체 PS/RL 명세/P9 이관, SA·결함·권리·검증 근거 및 [최종 평가](FINAL-EVALUATION.md). PS/RL 13/77, 29 TEST_DEFERRED/48 BLOCKED, 정적 9+대표 67 PASS, CI 52043213471 SUCCESS, 전체 P9 NOT_RUN. 최종 head CI/검토/실제 통합 확인 뒤 P2.4.

## 5. 시험 명세 및 실행 시점 (NOT_RUN)
[구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). PS-01~08, RL-01~05는 신규 계획 trace ID 후보. 기존 RO/MP/위험 ID 보존. 상세 variant P9.1/2, 실제 GB10/PLE/성능 P9.3/4, 저장소 설치/복구 P9.5 별도 승인. 개발 중 최소 대표 및 해당 변경의 필수 안전 검사 수행. 아래 전체 조건은 P9 합격 기준, 소스 수용에는 최소 및 이관.
| ID | 원 시험 조건 | 개발 중 최소 대표 |
|---|---|---|
| PS-01 | exact device/backend ATS/HMM/NONE/UNKNOWN/unsupported, stale/partial/multiple device, no rc0 bypass | wrong device/UNKNOWN 차단 |
| PS-02 | in-place/copy/rewrite and logical/allocated/resident, no sparse guarantee or PLE double-count | sparse/full demand와 residency 분리 |
| PS-03 | pinned revision/manifest/index/replacement mapping/hash/size/corrupt/wrong artifact | 동일 size wrong hash 거부 |
| PS-04 | path traversal, symlink/hardlink/approved external mount, missing target, TOCTOU, writer/reader | escape 및 replaced path 차단 |
| PS-05 | FS/mount identity, shared roots, separate disk, byte/inode/quota, rounding/overflow/unknown | 같은 FS 한 번, 부족/UNKNOWN 차단 |
| PS-06 | partial/download/image layer compressed/unpacked/copy staging/rewrite+rollback peak, no unsupported credit | staging peak/중복 차감 방지 |
| PS-07 | HF refs/shared store/inode/content distinct, partial scan/lock/unknown owners, protected resources | 동일 content≠동일 allocation, unknown 보호 |
| PS-08 | manifest/prepare/mount/reader status, no file mutation, P2.2 gate conjunction, scope/cancel/deadline | memory eligible + disk blocked → blocked |
| RL-01 | CAS revision/owner/gen/plan/boot/idempotency/duplicate key/all resources atomic | 경쟁 stale proposal 거부 |
| RL-02 | pending/active/releasing/blocked/released, no expiry credit, reconciliation/restart and failed side effects | timeout/crash retains liability |
| RL-03 | stable fresh distinct samples across window, absence proof, pressure/residual/threshold/boot/cancel/timeout | stale/unstable resets; exact stable synthetic |
| RL-04 | memory vs storage independent release; persistent artifact not freed; foreign/unknown/reader locks | external/reference/partial prevents credit |
| RL-05 | P2.1/2.2 + P2.3 → P3 minimum port, preflight before drain/post-release re-eval, no authority bypass | conditional vs committable, spies=0 |
예정 repo root isolated CPU Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, fake reader/clock/authority view 및 tempdir synthetic bytes only. 예정 `python3 -m unittest discover -s tests/unit -p 'test_ple*.py' -v`, `-p 'test_storage*.py'`, `-p 'test_artifact*.py'`, `-p 'test_reservation*.py'`, `-p 'test_release*.py'`, `python3 -m unittest discover -s tests/contract -p 'test_resource*.py' -v`, 관련 P2 memory/resource 및 P1 identity tests; `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py` (각 120s; 축약 패턴은 같은 unittest discover 명령의 인자로 실행, 실제 파일/명령·SHA 확정). 기존 legacy 관련 안전 회귀는 실제 소스와 격리 조건 확인 후 선별. P9 전체 rc0/13 그룹 지정 variant/RO·MP/관련 P1/legacy 회귀, side effect 0. 최소 case 실제 선택과 결과, 전체 이관 ID/variant/명령/환경/기대/실패/목적지/권리·승인 기록; empty suite/skip/FAIL PASS 금지.

## 6. 위험·권리·수용·복구
[위험·권리 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리 게이트](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md): SA04-F03→PS-01, F04/F12→PS-03/04, F05/F13→PS-04/06/07/08, F07/F08→PS-07/08/RL-04, F10/F14/F15→PS-03/04/08, F11→PS-05/06, F02/F09 및 SA05-F04→RL-01~05. SA02-F06/F07/F10 및 SA01-F13/F23/F24의 실제 mutation/복구 책임 유지. R03 G1/G3/G6 조건부, B03 G3/G8 BLOCKED; 관련 R08/R09/B02 및 G7 차단 유지. 외부 코드 복사/신규 artifact 채택 없음.
소스 수용: PLE/ATS/storage/read-only inventory/transition 계약 및 핵심 필수 시험 PASS, 원 명세/이관 register, P3 소비 가능 경계, exact platform-ci/권리/검토/충돌. 실패 시 owned 소스 non-force revert; 실제 rollback/cleanup/restore 실행은 P3/P5/P8의 별도 승인, 파일 삭제/서비스 변경 금지. 실제 장비/전체 시험 NOT_RUN, 운영 NOT_CERTIFIED. [Git](../../../workflow/GIT-WORKFLOW.md), [검증](../../../workflow/VERIFICATION-GATES.md), [자율 전환](../../../workflow/AUTONOMOUS-DEVELOPMENT.md). 다음 P2.4 fake acceptance harness 및 P2 상위 계획 수용; -5.2 미체크, 5/16 유지.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### 5R-2B1 구체 인계 (계획, 기존 TODO 유지)
[원본 계승·최소 보강 및 회귀](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P2-RESOURCES.md). PLE/table·ATS·fetch·registry 참조 및 회계 기능 우선 재사용. P1G-02/03 strict manifest 정책 단일 소비, logical/allocated/resident 및 FS/inode/reader 구분. PS/RL 원 조건, pure CAS/settlement만, 실제 writer P3/P5/P8. 실제 착수 직전 선행 통합/CI/READY 및 source delta 대조.

## P1 실제 소스 연계 보완 (2026-12-19)
[재평가 및 최소 검사 후보](../P1-TO-P2-READINESS.md). 공통 parse_recipe/verify_artifacts 및 ArtifactFormatRegistry/canonical_json_bytes/digest 재사용. 합성 artifact verification을 실측 FS/owner evidence로 취급하지 않으며 proposal/conditional accounting은 P3 durable 권한과 별도. 원 체크리스트/시험/권리 유지. 구현·시험 NOT_RUN.

2026-12-20 P2.1 실제 소비자 경계 인계(아직 이 child TODO): [구현 근거](../P2.1-resource-observation/CHECK-4-CONSUMER-CONTRACT.md). 독립 required CollectionRequest 및 select_current_sources로 exact source/scope와 freshness 검증, original SourceObservation 보존. FS/root/mount/PLE/ATS 원 provenance 및 field availability를 구분. FS domain/namespace/quota 및 manifest/content/actual residency는 추가 검증, GB10/platform·필수 capability가 불명확하면 BLOCKED. 실제 파일/장치/운영 접근 및 release는 별도 승인·P3 authority; 단순 source complete/empty는 실행 또는 반환 승인 아님. 기존 Task ID/범위/검증 게이트 유지, 실제 구현 및 시험은 이 child 착수 후.

2026-12-20 인계(아직 TODO): [P2.2 누적 패치 계약 정합화](../P2.2-memory-policy/CHECK-3-PATCH-CONTRACT-ALIGNMENT.md). 사용자의 Alzeo 누적 패치 목표에 따라 실제 caller/기존 기능·시험과 검증된 참고 코드 비교를 우선하고 이 계획의 기존 추상 타입/파일 후보를 독립 재개발 지시로 해석하지 않는다. 실제 차이만 기존 경로에 보강; 기존 ID/시험·안전·권리/의존성 유지. 실제 구현/브랜치 착수 금지.

2026-12-21 P2.2 [최종 소스 수용](../P2.2-memory-policy/FINAL-EVALUATION.md) 및 [실제 caller 인계](../P2.2-memory-policy/CHECK-5-MP-TRANSFER.md#3-p23-후속-조건부-착수-입력-재검토): P2.3 TODO, 실제 merge/develop CI 이후 착수. D1~D5 HOLD와 33 MP BLOCKED를 제품 API/ledger 준비 완료로 취급 금지. 기존 ATS/PLE/storage/registry 경로·시험 및 외부 참고 실제 원문·권리 우선 재검토. 독립 관리자를 선행 설계하지 않으며 원 PS/RL 및 승인 범위 유지.
