# 체크 4 — 기존 예약·반환 경계 대조

2026-12-26 KST, SOURCE_ONLY, PR #16 입력 038b9496f48c28cbcbdc854fb2d9f6b3e4698c74. [계약](RESERVATION-RELEASE-CONTRACT.md), [원본 근거](SOURCE-REFERENCES.md), [P2.2 최종 수용](../P2.2-memory-policy/FINAL-EVALUATION.md), [체크 1 실제 참고 소스](CHECK-1-INPUT-REVIEW.md). 상태: **SOURCE_REVIEWED / BLOCKED**, 체크 4 미체크.

## 기존 실제 코드와 책임
| 실제 경로 / 입력 blob | 확인 경계 및 판단 |
|---|---|
| lanes/engine-preflight.sh 0c094bf43729ae76a727399c3b5fa450aec2233d / R01 원본 e0087ccea2029c0754867fb1420b5a9ae82f1f67 | gpu_holders, orphan_gib, timeout 루프 L163~268. P2.2 보강의 remnant/host invalid/duplicate bound는 유지. 한 차례 정상 조건 rc0는 기존 start preflight일 뿐 연속 distinct sample, exact stop/generation 또는 durable release receipt 아님. systemd 재시도는 reservation retry와 별도. beside 동작 보존. |
| core/resources/collection.py 6c45bd1db65a0104d78816aa864387537d0eed54 / ownership.py 772b8f2fa699d20f8ff64f3930959c982593c224 | collection은 관측, ownership match는 diagnostic(ownership.py L244). complete/empty 자체로 authority/정확 반환 인정 금지. |
| dashboard/lifecycle.py 2961937f14f705d81efedcb80027a41c24d34a10 / servers/keepalive-proxy.py 947017ea615e3cf13562db653a24f92a35040e63 | P2.2의 기존 fit/floor/active pool 경계. durable ledger 아님. Cockpit 기존 job/image/video lock과 lane unit Conflicts=도 전역 CAS/실제 ownership 증명 아님. |
| R02/R03 | 체크 1에서 실제 source 확인된 gpu_admission/recipe_tool 및 stable wait concept을 대조. R03의 timeout proceed/권리 미승인과 실제 owner 증명 부족으로 도입 불가. 복사 없음. |

P2.2 D1~D5 HOLD, 33 MP BLOCKED(30 TEST_DEFERRED), frozen synthetic memory types/estimate 및 실제 consumer 없음. **새 reservation view/ledger/CAS/release evaluator를 standalone으로 작성해 제품 준비 상태로 간주하지 않는다.** 이는 이전 합성 구조 중복 방지 결정과 일치한다. 기존 legacy preflight를 자동 승인 또는 다중 engine 수용으로 승격하지 않음. P3.1의 single authority/generation/ownership/durable journal 및 P2.2의 실제 소비 계약 확정 뒤 exact scope에서 구현; P5 cache writer/reader/ref settlement, P8 실제 artifact/recovery/rollback, P9.3/4 calibration 및 P9.5 승인된 real storage를 각각 연결. Storage persistent allocation은 artifact owner에 이관하고 free bytes credit 아님. RL-01~05 및 PS-08 미구현/미증명은 BLOCKED, 전체 P9 NOT_RUN. 기존 source guard를 유지하고 mock 시험만 별도 확인.

## 다음
[체크 5 예비 이관](CHECK-5-PS-RL-TRANSFER.md). 핀 D-P23-08/10에 대한 명시 처분과 authority 계약 의존 해결 없이는 P2.3 완료/merge 불가. P2.4는 아직 TODO.

기존 `PYTHONDONTWRITEBYTECODE=1 python3 tests/test_engine_preflight.py -q` 42/42 PASS(rc0, 53.5s, fake /proc, nvidia-smi, Docker 및 격리 tempdir). 실제 stable release, CAS 및 전체 RL variant는 NOT_RUN. 코드 변경 없음.

2026-12-26 최신 [D-P23-08/10 처분](PIN-DISPOSITION-D-P23-08-10.md): 두 결함 과거 원복·FAIL 이력 보존. 실제 기존 수정본 복구 및 pin 출처 검증, 5 XFAIL 로컬 정상 PASS; exact CI 대기. root install/Video Switch 잔여 및 P2.2/P3 authority 보류와 실제 PS/RL NOT_RUN 불변.

2026-12-26 [최신 source receipt](PIN-DISPOSITION-D-P23-08-10.md) CI 51928825336 SUCCESS, D-P23-08/10 5 XFAIL 정상 해소, 체크 2 SOURCE_VERIFIED(2/5). 다음 [3-E](CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video RED 및 별도 pin 처분, 체크 4 authority/5 미완료. 이전 5 XFAIL/동결 충돌은 역사, P2.2 D1~D5 HOLD/실제 P9 NOT_RUN 불변.

2026-12-27 [3-E](CHECK-3-E-ROOT-VIDEO-ROOM.md) 기존 root/Video의 byte floor·device grouped minimum/UNKNOWN 및 HF 추정 소비 로컬 213 PASS, exact CI 대기. D-P23-04 잔여 3-F H3 RED, actual FS quota/physical/reader와 P3 권한 BLOCKED, PS/RL 전체 NOT_RUN. 2/5 유지.

2026-12-27 [3-E exact receipt](CHECK-3-E-ROOT-VIDEO-ROOM.md) CI 51979245304 SUCCESS, root/Video SOURCE_VERIFIED. 체크 3 전체/H3 3-F 및 authority/PS·RL 잔여, 2/5 유지.

2026-12-27 [3-F](CHECK-3-F-H3-SWITCH-CREDIT.md): H3 Switch D-P23-04 unrelated/stale/alias credit 최소 보강, 127/127 PASS 로컬, exact Switch pin 및 원격 CI 대기. 실제 quota/physical/reader/authority/P9 미인증, P2.2 D1~D5 HOLD, 2/5 유지.

2026-12-27 [3-F exact 수용](CHECK-3-F-H3-SWITCH-CREDIT.md) CI 52030412223 SUCCESS, 체크 3 기존 소스 SOURCE_VERIFIED + TEST_DEFERRED(3/5). D-P23-04 해당 caller 소스 보강 완료, D-P23-05 actual reader/quota/physical/TOCTOU 미검증. 체크 4 authority BLOCKED 및 5 variant/최종 수용 미완료, 전체 P9 NOT_RUN.

2026-12-27 [P2.3 체크 5-A](CHECK-5-PS-RL-TRANSFER.md) [PS/RL 인덱스](../../../../../tests/manifest/p9/p2.3-ps-rl-transfer.json): 13/77 의미 변형(43 P9.1/34 P9.2, 29 TEST_DEFERRED/48 BLOCKED), 역사 56 blob/67 representative method refs; 정적 7+대표 67 PASS, exact CI 대기. 원 572 그룹 및 P9 자체 134 불변. 전체 P9 NOT_RUN, 실제 FS/reader 및 P2.2/P3 authority와 RL 차단 유지. P2.3 3/5, 체크 4/5 미완료.

## 2026-12-27 착수 순환 의존 검토

[체크 5-B](CHECK-5-PS-RL-TRANSFER.md) 실제 원문/원장 대조 결과. 체크 4의 예약/반환 실제 소비·단일 durable authority 구현을 P2.2 HOLD 해소 및 P3.1 권한 확정 뒤로 제한하는 현재 규칙과 [P2.4](../P2.4-resource-acceptance/implement_plan.md)의 P2.3 SOURCE_VERIFIED/실제 통합, [P3.1](../../P3-orchestration/P3.1-runtime-journal/implement_plan.md)의 P2 전체 통합/P3 READY가 순환한다. [상위 수용](../P2-PLAN-ACCEPTANCE.md)의 P2 pure / P3 concrete 권한 분리, 사용자 명시 HOLD와 권리/안전 책임은 유지. 계획 차이는 CHANGE_REQUIRED, 현재 착수·수용은 BLOCKED이며 3/5 유지.

- 권고안(승인 전 제안): P2.2의 원본 최소 패치 수용/실제 미구현 분리 선례에 따라 P2.3의 현재 실제 legacy source 및 무부작용 경계만 종료 대상으로 명확히 재정의하고, 미구현 RL/PS-08 책임·실제 caller·권한 계약/최소 검증/필요한 후속 정정 등은 P2.4 준비 및 P3 acceptance로 연결. P2.4 RA 시험의 필수 항목 중 actual authority 의존 항목에 대한 별도 명시 처분 필요. P3 authority/실제 RL/PS-08을 PASS 또는 단순 P9 시험 보류로 승격하지 않으며, 선행 Source-only acceptance 기준 및 P3 착수 자체가 변경되므로 정책·계획의 명시적 처분 이후만 진행.
- 대안: P2.2 실제 기존 consumer와 기존 lifecycle 구현을 추적한 선행 정정 PR/범위 재평가 후 P2.3 체크 4의 필요·책임·구현 순서를 다시 결정. 기존 HOLD 해제는 별도 명시 정책 처분 필요. 별도 synthetic reservation/authority를 만들어 순환을 우회하지 않는다.
- 판정 조건: 사용자 승인 또는 명시적인 범위/순서 처분, actual caller 및 기존 코드 우선 검토, 영향받는 Task/ADR/소스·계약/시험의 합격 범위, P3/P5/P8 권한과 검증 소유권 명확화, 관련 필수 검증 및 exact CI. 승인 전 현재 체크 4/5 미완료 및 Merge 금지, P2.4/P3.1 TODO, 실제 동작/실기/P9 NOT_RUN.

2026-12-27 최신 처분: [사용자 재개 지시 및 원본 수용 범위](SOURCE-SCOPE-DISPOSITION.md). 기존 preflight 42/42 PASS(54.616s, 격리 fake), 체크 4 소스 대조/인계 완료. 순환 착수 순서만 처분, 실제 권한 BLOCKED/P2.2 D1~D5 HOLD 불변; RL 전부 NOT_RUN. [최종 평가](FINAL-EVALUATION.md).
