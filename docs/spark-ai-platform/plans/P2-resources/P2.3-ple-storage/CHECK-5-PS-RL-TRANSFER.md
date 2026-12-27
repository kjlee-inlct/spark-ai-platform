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


## 2026-12-27 체크 5-A — 실제 PS/RL 의미 변형 Manifest 구성

입력 2113b46e9c226565e14e9334daad1e6bc61caf83, tree 39a507de5bc3d577b96e2acc7a224f9f1ee5de7a, develop be3d51d89127201d07f12b0dfba8b05544e43aac, [CI 52030846912](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52030846912) SUCCESS, PR #16 Draft, SOURCE_ONLY. 체크 4는 [기존 예약·반환 경계](CHECK-4-RESERVATION-BOUNDARY.md) 그대로 BLOCKED; 독립적으로 가능한 이관 원장만 작성. source-first/기존 원장 형식 REUSE, 별도 제품 관리자·실행기·P9 runner 구현 없음. [체크 1의 실제 R01/R02/R03 원문](CHECK-1-INPUT-REVIEW.md), [PLE/저장 계약](PLE-STORAGE-CONTRACT.md), [예약/반환](RESERVATION-RELEASE-CONTRACT.md), [3-F exact 검증](CHECK-3-F-H3-SWITCH-CREDIT.md), [P2.2 MP 이관](../P2.2-memory-policy/CHECK-5-MP-TRANSFER.md)을 재사용. 기존 제품·기능·fixture 및 동결 보호 4개 변경 없음.

- [JSON 인덱스](../../../../../tests/manifest/p9/p2.3-ps-rl-transfer.json) + 13 group shards(PS-01~08/RL-01~05). 원 계획 13행의 정확한 line/blob 및 원 그룹 인덱스/계약과 대응. 각 의미 변형의 원 ID/expected assertion/primary P9.1 또는 P9.2/위험·권리·scope·prerequisites/원 결과 참조/실행 보류를 구분. 이전 5 XFAIL 및 제출 CI FAIL과 좁은 exact pin 처분의 정상 retest는 역사 결과; P9 PASS로 승격 금지.
- 77 의미 변형, P9.1 43 / P9.2 34, TEST_DEFERRED 29(기존 legacy/RO 범위), BLOCKED 48(미구현 기능/권한/증거). 별도 조건부 실기/복구 목적지 참조 P9.3 26 / P9.4 8 / P9.5 41(중복 count 아님, 승인 아님). 모든 P9 결과 NOT_RUN. 아래 분해는 현재 의미 inventory이며 P9 full expanded fixture coverage가 확정됐다는 의미가 아니다.
- 원 소스/시험/계약/과거 증거 56 Git blob pin, 기존 테스트 67 unique methods를 실제 AST에서 정확히 확인. 30개 기존 제품/시험/도구 blob의 현 작업 bytes 불변, 기존 workflow blob은 역사 checkpoint pin으로 보존하며 아래 새 정적 검사를 기존 policy step에 추가. Manifest는 P9 실행 argv=null, exact fixture=[]; 기존 예제 method refs는 **P9 selector가 아니며**, BLOCKED에는 예제 method/selector도 배정하지 않는다. 조건부 실제 시험 및 명령/환경 승인 별도. 120초는 원 계획 CPU per-case ceiling, 강제 runner 실행 증명 아님.
- 원장에는 실제 신규 제품 권한/기능을 만들어낸 것이 아니라 이전 체크 2/3 patch의 legacy 예제 범위를 인계한다. 체크 4의 단일 authority/실제 durable CAS/ledger/window/reader proof 및 P2.2 D1~D5 HOLD를 해제하지 않는다. 특히 RL 전부 BLOCKED, PS-08 실제 conjunction/authority BLOCKED. 기존 engine-preflight.sh와 P2.1 diagnostic은 관련 source 근거일 뿐 RL 실행 자산/승인 아님.

| 원 ID | 변형 | TEST_DEFERRED | BLOCKED |
|---|---:|---:|---:|
| PS-01 | 6 | 2 | 4 |
| PS-02 | 7 | 3 | 4 |
| PS-03 | 6 | 4 | 2 |
| PS-04 | 7 | 5 | 2 |
| PS-05 | 7 | 5 | 2 |
| PS-06 | 7 | 4 | 3 |
| PS-07 | 7 | 5 | 2 |
| PS-08 | 5 | 1 | 4 |
| RL-01 | 5 | 0 | 5 |
| RL-02 | 5 | 0 | 5 |
| RL-03 | 6 | 0 | 6 |
| RL-04 | 5 | 0 | 5 |
| RL-05 | 4 | 0 | 4 |
| 합계 | 77 | 29 | 48 |

### 검증 및 기록 경계

- 신규 [정적 검사](../../../../../tests/test_p23_transfer_manifest.py) 7/7 PASS(rc0): 독립 expected keys, 원 13 행 및 group owner, 77 unique ID/route/count, 56 exact historical Git blob, 67 AST method refs, duplicate JSON/누락·중복/잘못된 owner·source, 실행 argv/fixture·PASS/selector/route 오염 거부. 실제 executor를 만들지 않으며 historical pins만 검증하여 이후 정당한 제품 변경을 동결하지 않는다. 기존 policy step 내 한 명령 추가, 기존 workflow trigger/권한/steps/검사 제거 없음.
- 관련 기존 67/67 methods PASS(6.351s, Python3.12, PYTHONPATH=tests PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v <67 explicit methods>), exact argv/rc/count/환경은 인덱스 local_representative_recheck. 변경 전 제품/기존 시험 byte pin 동일(원격 CI input 및 로컬 manifest 작성 중). PLE/ATS/legacy FS/HF/Registry synthetic tempdir 및 mock만, 실제 P9 variant 실행 아님. 최초 원장 checkpoint 이름 오타로 생성 중단 및 ATS method 이름 오타로 selector 구성 실패; 그 시도는 0 tests/미실행, 수정 후 전체 67 정상 실행. 정적 검사 7/7은 최종 정리 후 재실행.
- 정책 10/10, layout 8/8, staged 문서/Task/경로 1516개 PASS, syntax 99개 PASS(기존 SyntaxWarning 1), diff-check PASS. 새 manifest/정적 test 및 CI test 추가만, 실기/외부 write/서비스/권한 변경 없음.
- 공식 **3/5 유지**: 체크 5-A variant inventory 작성 및 정적 검증, exact PR CI 대기. 체크 5 전체는 SA 최종 평가 및 authority/체크 4 차단 해결, actual source acceptance/통합 조건 전 완료 처리하지 않는다. 체크 4/5 미체크, Merge BLOCKED, P2.4 TODO. 이후 독립적으로 가능한 잔여 SA 및 P9 route 정합 점검; P3/P2.2 authority 보류는 정책 변경/사용자 결정 없이는 우회 금지.

## 2026-12-27 체크 5-A exact 검증 및 5-B 교차 위험 추적

5-A 제출 head `6954445f91e10ce72ae66368e8c32b5ca643df4b`, tree `9d52e4bc89ab4828ba1c278752d2a2793ab2991c`, [CI 52042087944](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52042087944) policy job 160912935490 **SUCCESS 35/35**, 선택 2 SKIPPED. 37/37 blob, 독립 fetch 및 PR #16 head 일치, 30 ahead/0 behind, baseline ancestor. Clean P1 acceptance 2/2 PASS(run f882dda340ae49378baf9a613c453362, spies 12/0 attempts). 5-A 원장 작성/정적 검사 범위의 검증이며 체크 5 전체 수용 아님.

5-B: [P2 상위 수용 계획](../P2-PLAN-ACCEPTANCE.md)의 SA 매핑과 [위험·권리 인계](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [차단 처분](../../../audits/P0.8-BLOCKER-DISPOSITION.md)을 실제 원문 대조. JSON index cross_phase_trace에 세 근거와 P2.4/P3.1 계획 2건의 역사 blob(총 5 추가, 기존 56 유지), 7 risk ID 및 group link를 추가. SA02-F02 → RL-01/02/05; SA01-F13/F23/F24 및 SA02-F06/F07/F10 → PS-04/06/07/08, RL-02/04/05. 8개 해당 group shard에 정확한 cross_phase_risk_refs 반영. 실제 mutation/recovery owner P3/P5/P8 유지, 위험 해소로 승격 금지. 기존 77 variants/29 TEST_DEFERRED/48 BLOCKED/모든 NOT_RUN 및 67 대표 근거 불변. 정적 검사 8/8 PASS(기존 7 + cross-phase exact mapping/source/dependency, rc0); 제품/기존 시험/CI workflow 변경 없음. staged 문서/Task/경로 1516, policy 10, layout 8, syntax 117 (기존 SyntaxWarning 1), diff-check PASS.

**CHANGE_REQUIRED / BLOCKED:** [체크 4](CHECK-4-RESERVATION-BOUNDARY.md)의 실제 P2.2 consumer + P3.1 authority 선행 요구 ↔ [P2.4](../P2.4-resource-acceptance/implement_plan.md)의 P2.3 통합 선행 요구 ↔ [P3.1](../../P3-orchestration/P3.1-runtime-journal/implement_plan.md)의 P2 전체 통합 및 READY 선행 요구. 기존 P2.2 사용자 HOLD와 체크 4/5 합격 요구를 변경하지 않음. [해소 대안](CHECK-4-RESERVATION-BOUNDARY.md#2026-12-27-착수-순환-의존-검토) 참조. 3/5 유지, latest CI/SA 최종 수용/authority 결정 대기. P2.4/P3.1 미착수, Merge 금지.

### 5-B exact receipt (2026-12-27)
head `293fce6fbccead6ac6b08b88b29adae6b86321d5`, tree `a8b40495f5c54534d23097016f01519b3e90d698`, [CI 52042775311](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52042775311) SUCCESS, policy job 160915155617 35/35, 선택 2 SKIPPED. 29/29 blob remote SHA 일치·독립 fetch, PR #16 Draft head 일치, develop 31 ahead/0 behind, Alzeo baseline ancestor. Clean exact checkout P1 acceptance 2/2 PASS run be20274542f64ea0a4b35357de4e08cc, 4 assertions, 12 spies/0 attempts; 최초 이미 존재하는 report 경로 입력 rc2 BLOCKED, 신규 report 경로 정상 재검증. 신규 정적 8/8 PASS, 제품 동결/원본 변경 없음. 5-B evidence 수용, 3/5 유지, 체크 4/5 최종 수용·P3 의존 처분 미완료. P9 NOT_RUN/실기 NOT_RUN/운영 NOT_CERTIFIED. receipt commit 자체 exact CI는 별도 확인. Merge 및 후속 branch 금지.

2026-12-27 [최종 수용 범위 처분](SOURCE-SCOPE-DISPOSITION.md), [최종 평가](FINAL-EVALUATION.md): 입력 f0ddd2e13380cb5648121a39ec895784c7c15b09 / CI 52043213471 SUCCESS 35/35. 48 BLOCKED의 원 ID와 실제 후속 책임 및 RA8 분리, 9/9 static PASS, 기존 67 대표 및 42 preflight PASS. 체크 5 소스 이관·검증 완료, 5/5 소스 수용, 실제 P9 NOT_RUN/운영 NOT_CERTIFIED. final head exact CI 및 통합 대기.
