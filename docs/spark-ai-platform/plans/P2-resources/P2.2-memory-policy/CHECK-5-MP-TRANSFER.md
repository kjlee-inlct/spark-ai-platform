# 체크 5 A — MP 시험 이관 및 후속 의존 경계

2026-12-21 KST / SOURCE_ONLY / PR #15 Draft / 입력 `39d2ffc7949763aa0e40812998a853ca5aa4f46a` tree `cad6064a3da194434e84f90b1dc58960f5c432ce`, [CI 50681115563](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50681115563) SUCCESS. develop `3037677434886a569dd64232cde22311cc80db23`, Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5`. 정규 4/5 유지; 이관 원장과 SA 처분 후보 제출, 이 head의 exact CI 및 최종 검토 후 체크 5 소스 수용/통합 여부 결정. [계획](implement_plan.md), [체크 3 처분](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md), [체크 4 처분](CHECK-4-ORIGINAL-PRESSURE-BOUNDARY.md).

## 1. 원 명세 및 이관

[MP index](../../../../../tests/manifest/p9/p2.2-mp-transfer.json), MP-01~10 별 10 JSON shard, 원 그룹 [P9 그룹 인벤토리](../../P9-validation/TRANSFER-GROUPS-P1-P4.md), [원장 계약](../../P9-validation/P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md). 원 행/기대조건의 의미상 변형 63(48 P9.1/15 P9.2); **17 기존 패치/읽기 전용 관측, 13 동결된 합성 foundation, 33 미구현 기능/증거 BLOCKED.** 각 의미 항목의 증거/fixture/selector가 모두 구현되었다는 뜻이 아님. 기존 선언 stale 검사도 제품 policy가 아니라 합성 범위로 분류했다.

| 원 ID | 의미상 등록 | 경계 |
|---|---:|---|
| MP-01 | 6 | exact key identity 합성만, actual fixed profile store/lookup & fallback 차단 |
| MP-02 | 7 | checked arithmetic/rounding 합성만, actual KV/dtype/capacity/split estimator 차단 |
| MP-03 | 7 | overlap/phase 합성, hybrid/MLA/PLE/physical proof 차단 |
| MP-04 | 6 | 실제 peak/profile provenance, censored/failed/mismatch/coverage 검증 필요(전부 차단) |
| MP-05 | 9 | 기존 preflight/pool/fit 및 합성 reserve; durable liability/actual bound 차단 |
| MP-06 | 7 | 기존 typed freshness/ownership 및 pressure guard; 신규 automated owner/pressure 차단 |
| MP-07 | 5 | reservation/expiry/release/race/replay 실제 authority 부재(전부 차단) |
| MP-08 | 6 | 기존 native knobs/fit, 합성 declaration; fixed override/새 policy 범위 차단 |
| MP-09 | 5 | 기존 P1/P2.1 read-only 및 동결된 합성; proposal/lease/mutation 경계 차단 |
| MP-10 | 5 | 기존 floor episode/회귀; 신규 초과 판정/추천 side effect 경계 차단 |

모든 63의 P9 결과 NOT_RUN; 30 TEST_DEFERRED(동결 13은 제품 adoption 금지), 33 BLOCKED(기능/권한 검증 전 runner 배정 금지). 실제 별도 GB10/peak/pressure P9.3/4 승인 유효성은 별도. 전체 원 합격조건 보존, 향후 독립 expanded inventory/fixture digest/selector/argv와 소유자 및 timeout/isolation 재검증 필요. 신규 정확 fixture가 없으므로 required_fixtures=[] 및 command_argv=null, 기존 파일/inline 예제는 representative_example_refs로 구분. 43 Git blob pin은 정확한 입력 source tree에서 resolve, 원 행 및 test refs를 검토했으나 기존 시험의 성공을 개별 variant PASS로 승격하지 않는다. 사전 명시한 120초는 P9 runner 설계 ceiling이지 실제 강제 timeout 실행 증거 아님.

## 2. SA-04/05 및 미완료 책임

| 위험 | 이번 처분 / 다음 검증 |
|---|---|
| SA04-F01/F06 | static class/declaration/native knob/fit은 원본 호환 경계, MP-01/05/08. 독립 approved fixed/adaptive/profiled 및 모형→실제 byte 증명 BLOCKED. |
| SA04-F02/F09 | [preflight](CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md), [pool](CHECK-3-ORIGINAL-POOL-HISTORY.md), [압력](CHECK-4-ORIGINAL-PRESSURE-BOUNDARY.md) 결함 개선; MP-05/06/07/10. UNKNOWN/외부·동시 start에 대한 실제 durable authority 및 release proof는 P2.3/P3.1~3.3에 남음. |
| SA05-F04 | systemd ordering/기존 lane Job·in-flight는 전역 소유권 아님. MP-06/07/09와 P3 실제 authority, 외부 owner 보호 및 P2.3 ledger/return 조건으로 명확히 이관. |
| SA04-F03/F05/F10/F14/F15 | PLE/ATS capability, 실제 artifact identity/partial/ownership, engine input 관측 한계: MP-01/03/04/06 및 P2.3/P1/P5 기존 책임 유지. legacy rc0/size/exists를 인증으로 승격 금지. |

관련 [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [위험·권리](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md). 이 처분은 patch scope review이며 기존 위험 상태/기존 FAIL 및 권리 게이트를 CLOSED/PASS로 변경하지 않는다. R-03 UNKNOWN, R09/B02/B03 G7 BLOCKED 및 보존 권한 한계 유지. 새 외부 구현 복사 없음. D1~D5 HOLD 및 4개 pin freeze 불변. [합성 구조](CHECK-3-SYNTHETIC-DISPOSITION.md).

## 3. P2.3 후속 조건부 착수 입력 재검토

기존 [계획](../P2.3-ple-storage/implement_plan.md) 및 [참조 고정](../P2.3-ple-storage/SOURCE-REFERENCES.md)을 현재 head와 비교했다. 기존 P2.2 patch를 실제 caller에 적용하는 방향 유지, P2.3에서 독립 storage/release manager 설계로 자동 전환하지 않는다.

| 현재 실제 원본 경로 | 현 입력 / 검토 후보 |
|---|---|
| lanes/flash-ats-check.sh (d9f5e43919383884d2c241ee1a70908f204ae828), systemd/qwen38-flash-launch.sh.template (38440b0eabdeab14eb31db0ea190176063650d1f) | 기존 ATS/HMM/None/UNKNOWN 호환 정책, lanes.sh 및 launcher caller; 새 자동 서비스 승인의 exact scope와 분리. 기존 tests/test_flash_ats_check.py 유지. |
| lanes/ple-table.py (0dc953032a773a4019c4c8d39a5d5862a29016b8)::table_files/where/whole_copy/replacement/room | install-flash-local.sh check/copy/named/mounts 실제 호출; existing hash, path, shard resolution, safe read checks와 이미 있는 write path 구별. tests/test_ple_table.py, test_flash_local_stage.py, dashboard/tests/test_flash_local_lane.py 우선 검토. |
| lanes/lanes.sh (d75c47ba8ab76d76bab06bbda481a70a25d92814), dashboard/registry.py (14c9f22c35d28bbb8ec873b2a8e95482d46ad202)::scan_hf_cache/hub_bytes/repo_deletion_plan | 기존 disk/checkpoint/ref/inode 회계 및 deletion 계획을 읽기 전용 검토. tests/test_disk_checks_follow_symlinks.py, dashboard/tests/test_registry.py 및 stale/partial 회귀. 삭제 승인 아님. |
| dashboard/cockpit.py (04c76d476ebc0584598a1c479736f2af5698c6d5), lanes/engine-preflight.sh (0c094bf43729ae76a727399c3b5fa450aec2233d) | 변경된 실제 blob/legacy GPU remnant/host/PID guard 재검토; core/resources/collection.py와 ownership.py 기존 scope 재사용 후보. P2.3 storage/release 증거 자체가 durable lease/실제 반환을 발행하지 않음. |

현 시점 P2.3은 TODO: P2.2 실제 merge 및 develop exact CI, 다음 branch에서 모든 caller와 R-01/R-02/R-03 실제 참조/rights/fixture 검토를 진행해야 한다. 위 표는 착수 전 입력 확인이지 P2.3 체크 1 DONE 또는 제품 개발 시작 아님. 신규 예정 memory_policy/admission_ports는 실제 존재/consumer가 증명되지 않았으므로 구현을 당연시하지 않는다. 기존 원 PS/RL 명세 및 보호 조건 그대로 이관.

## 4. 증거와 이번 검증

- 구현 입력 `88a0c2ed25a0e1708cd6bcaef7a3a618890b320c`, tree `6829ac9ad23dc1536fb84d99688b8f54de7a20ee`, [CI 50680729275](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50680729275) SUCCESS, policy 156385474754 30/30 SUCCESS; 2 선택 SKIPPED, 기존 proxy 6/6 및 lifecycle/cockpit 361/361 PASS. 이전 RED 기록 및 exact 증거는 체크 3/4 상세 원문 유지.
- 현재 source head 39d2ffc...에서 `PYTHONDONTWRITEBYTECODE=1 TZ=UTC python -m unittest discover -s tests/unit -p 'test_memory*.py' -q` 26/26, `python -m unittest discover -s tests/unit -p 'test_resource*.py' -q` 49/49, `python -m unittest discover -s tests/contract -p 'test_resource_observation_contract.py' -q` 7/7, `python tests/test_layout.py` 8/8, `python tests/test_platform_ci.py` 9/9 각각 rc0. 이번에 합성/RO/계약만 재실행; 과거 원본 관련 회귀 결과를 새 실행으로 바꾸지 않음.
- 정적 원장 검사(Python stdlib json duplicate-key reject, Git object/line comparison, set/Counter): 10/10 원 그룹, 63/63 unique keys, 43/43 pinned blobs, 48/15 route, 17/13/33 scope 분류, 모든 NOT_RUN 및 null argv/exact fixture 미할당, BLOCKED selector/예제 참조 조건 PASS(rc0). 원 manifest source tree exact. 입증 범위는 inventory 구조/일관성; P9 runner 및 실제 variant execution 아님.
- stage 후 `python tools/platform_ci.py` 1475개 tracked path PASS, `python tools/platform_ci.py --syntax --base 3037677434886a569dd64232cde22311cc80db23` 변경 97 경로 검사 rc0, `git diff --cached --check` PASS. 기존 대형 Markdown은 세부 원문 대신 짧은 링크 갱신.
- 현재 변경은 원장/영구 문서, 제품·설치·workflow·동결 합성 코드 변경 없음. 전체 CPU/Coverage/Fuzz, P9, GB10 NOT_RUN, 운영 NOT_CERTIFIED. 신규 head 경량 CI 확인 후 최종 평가 작성, 원격 PR 검토/권리/충돌 gate 및 merge evidence 확인 전 통합하지 않음.

## 5. exact CI 및 최종 수용
원장 입력 head 5b7944f7838968a5f429c692f50c8eb68f6b7427, tree a2e1b2905148344b8279c69ef82870a1425b2232, [CI 50687673051](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50687673051) SUCCESS, policy 156407409203 30/30 SUCCESS, 선택 2 SKIPPED, checkout 44974ae76c278b9b02ac01c3f98364581099b2d1 동일 tree. [최종 평가](FINAL-EVALUATION.md)로 원본 패치 범위 5/5 DONE; 실제 통합 확인 대기. 33 BLOCKED, 30 TEST_DEFERRED, 모든 P9 NOT_RUN.
