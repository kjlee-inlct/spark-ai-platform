# 체크 5 — PS/RL 예비 이관 원장

2026-12-26 KST / SOURCE_ONLY / PR #16 / 입력 038b9496f48c28cbcbdc854fb2d9f6b3e4698c74. [원 명세 전부](implement_plan.md#5-시험-명세-및-실행-시점-not_run), [P9 원 그룹 인덱스](../../P9-validation/TRANSFER-GROUPS-P1-P4.md), [P2 수용](../P2-PLAN-ACCEPTANCE.md), [체크 4](CHECK-4-RESERVATION-BOUNDARY.md).
상태: 예비 인계 SOURCE_REVIEWED, 13/13 원 그룹 보존; 체크 5 미체크. 아래 기존 실행은 해당 source 부분 검사만이며 원 그룹 전체 P9 시험은 모두 NOT_RUN. 확정 variant/test manifest는 실제 P2.3 수용 전 작성 및 exact SHA/selector/coverage 증명.

| 원 ID | 현재 소스 근거/최소 검사 | 잔여/정확 실행 책임 |
|---|---|---|
| PS-01 | 2-D ATS 관측, tests/test_flash_ats_check.py | real exact device/backend/boot/partial UNKNOWN; P9.1/2 및 P9.3 승인 |
| PS-02 | 2-B/3-D3A/C, test_ple_table, test_registry | sparse/resident/actual allocated 및 중복 방지 P9.1/2, P9.3/4 |
| PS-03 | 2-A/B/D, PLE hash prepare; D-P23-08 XFAIL 2 | exact pin propagation/manifest/replacement wrong bytes, P9.1/2/3/5 |
| PS-04 | 2-B/C, 3-D3C copy alias/path tests | TOCTOU/writer/reader/mount/ownership P9.1/2/5 |
| PS-05 | 3-A/B/C, disk helper tests, D-P23-10 XFAIL 3 | FS/quota/inode identity & floor/failed df, P9.1/2/5 |
| PS-06 | 3-C2/D1/D2, HF cache/download credit tests | image compressed/unpacked/rewrite rollback peak, P9.1/2/5 |
| PS-07 | 3-D3A/B1/B2, test_registry_delete_repo | off-hub reader/ref/lock/partial/physical extent, P9.1/2/5 |
| PS-08 | 2-D/3-D3C, read-only PLE guards | P2.2 합성 HOLD 및 P3 admission conjunction BLOCKED, P9.1/2/3 |
| RL-01 | 4 기존 diagnostic authority 대조 | CAS/generation/idempotency/atomic all-domain BLOCKED P3.1, P9.1/2 |
| RL-02 | 4 기존 preflight (mock) | crash/timeout/liability journal & reconcile BLOCKED P3.1, P9.1/2/5 |
| RL-03 | 4 기존 bounded preflight (mock) | exact absence/continuous fresh distinct samples & calibration BLOCKED P3.1, P9.1/2/3/4 |
| RL-04 | 3-D3B2, existing read-only plan | memory/storage independent settlement/persistent transfer/reader locks BLOCKED P3/P5/P8, P9.1/2/5 |
| RL-05 | 4 RO diagnostic/source-first | actual P2.1/2.2/3 conjunction and P3 single authority BLOCKED, P9.1/2 |

명령/환경: 기존 isolated CPU Python3.12 stdlib test selectors는 각 체크 근거 참조. 아직 구현되지 않은 variant는 실행 명령·fixture/receipt를 추정하지 않음. 실기/서비스/삭제/모델/배포는 별도 승인, 이번 모두 NOT_RUN. SA04-F02/F09, SA05-F04 및 나머지 원 위험/권리/FAIL/5 XFAIL 보존. P9.1/2 primary route는 기존 인벤토리 그대로, 추가 실기 route는 원 계획 조건부. 이 문서는 이관 준비이며 소스 수용이나 완료 아님. P2.4/후속 Task 생성은 실제 merge/통합 CI 이후.

2026-12-26 최신 [D-P23-08/10 처분](PIN-DISPOSITION-D-P23-08-10.md): 두 결함 과거 원복·FAIL 이력 보존. 실제 기존 수정본 복구 및 pin 출처 검증, 5 XFAIL 로컬 정상 PASS; exact CI 대기. root install/Video Switch 잔여 및 P2.2/P3 authority 보류와 실제 PS/RL NOT_RUN 불변.

2026-12-26 [최신 source receipt](PIN-DISPOSITION-D-P23-08-10.md) CI 51928825336 SUCCESS, D-P23-08/10 5 XFAIL 정상 해소, 체크 2 SOURCE_VERIFIED(2/5). 다음 [3-E](CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video RED 및 별도 pin 처분, 체크 4 authority/5 미완료. 이전 5 XFAIL/동결 충돌은 역사, P2.2 D1~D5 HOLD/실제 P9 NOT_RUN 불변.

2026-12-27 [3-E](CHECK-3-E-ROOT-VIDEO-ROOM.md) 기존 root/Video의 byte floor·device grouped minimum/UNKNOWN 및 HF 추정 소비 로컬 213 PASS, exact CI 대기. D-P23-04 잔여 3-F H3 RED, actual FS quota/physical/reader와 P3 권한 BLOCKED, PS/RL 전체 NOT_RUN. 2/5 유지.

2026-12-27 [3-E exact receipt](CHECK-3-E-ROOT-VIDEO-ROOM.md) CI 51979245304 SUCCESS, root/Video SOURCE_VERIFIED. 체크 3 전체/H3 3-F 및 authority/PS·RL 잔여, 2/5 유지.

2026-12-27 [3-F](CHECK-3-F-H3-SWITCH-CREDIT.md): H3 Switch D-P23-04 unrelated/stale/alias credit 최소 보강, 127/127 PASS 로컬, exact Switch pin 및 원격 CI 대기. 실제 quota/physical/reader/authority/P9 미인증, P2.2 D1~D5 HOLD, 2/5 유지.

2026-12-27 [3-F exact 수용](CHECK-3-F-H3-SWITCH-CREDIT.md) CI 52030412223 SUCCESS, 체크 3 기존 소스 SOURCE_VERIFIED + TEST_DEFERRED(3/5). D-P23-04 해당 caller 소스 보강 완료, D-P23-05 actual reader/quota/physical/TOCTOU 미검증. 체크 4 authority BLOCKED 및 5 variant/최종 수용 미완료, 전체 P9 NOT_RUN.
