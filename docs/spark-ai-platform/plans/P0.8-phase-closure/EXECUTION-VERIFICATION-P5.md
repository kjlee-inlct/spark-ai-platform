# P0.8-7 C5 — P5 실행 가능성 검증

상태 REVIEWED_WITH_LIMITATIONS (정적 계획 검토 P5 4/4, C 누적 22/41). 입력 9061f7fade48581aa8fc97028b290d73aafac05d, PR #9 Draft, platform-ci 49979349270 SUCCESS (exact head). [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [C4](EXECUTION-VERIFICATION-P4.md), [B5 원본](SOURCE-VERIFICATION-P5.md), [P5 수용](../P5-registry/P5-PLAN-ACCEPTANCE.md). recursive tree truncated=false, 4 child 계획/3 상세 계약/기존 회귀 후보 및 P9 등록부 대조. 제품/fixture/실제 parser/DB/장비 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 경로/선행 책임

| Child / 선행 | 신규 예정 경로 / 현재 존재 | 책임 |
|---|---:|---|
| [P5.1](../P5-registry/P5.1-registry/implement_plan.md) / P4 통합·READY | 14 / 0 | immutable registry/store/provider, package 1 |
| [P5.2](../P5-registry/P5.2-sparkrun-import/implement_plan.md) / P5.1 | 12 / 0 | strict parser/import preview, package 2 |
| [P5.3](../P5-registry/P5.3-recipe-forge/implement_plan.md) / P5.2 | 12 / 0 | Forge/staging/activation/snapshot, same registry writer |
| [P5.4](../P5-registry/P5.4-registry-acceptance/implement_plan.md) / P5.3 | 5 / 0 | test-only runner/integration/manifest |

40+package 3 = 43 경로(39 파일/4 fixture 디렉터리), 모두 부재. P1~4 선행 산출물 미생성, 실제 ports/signatures 확인 필요. P5.2 registry/import_preview.py 및 P5.3 activation_journal.py는 P5.1 store의 writer/transaction 소비, 중복 DB writer 금지. P5 registry DB와 P3 runtime journal 별도이며 cross-store atomic claim 금지.

- P5.1: `registry/__init__.py`, `registry/recipes.py`, `registry/models.py`, `registry/engines.py`, `registry/store.py`, `registry/schema.py`, `registry/provider.py`, `registry/ports.py`, `registry/provenance.py`, `tests/unit/test_registry_store.py`, `tests/unit/test_registry_identity.py`, `tests/unit/test_registry_provider.py`, `tests/contract/test_registry_contract.py`, `tests/fixtures/p5/registry`
- P5.2: `integrations/__init__.py`, `integrations/sparkrun/__init__.py`, `integrations/sparkrun/importer.py`, `integrations/sparkrun/mapping.py`, `integrations/sparkrun/parser_port.py`, `integrations/sparkrun/policy.py`, `registry/import_preview.py`, `tests/unit/test_sparkrun_import.py`, `tests/unit/test_sparkrun_mapping.py`, `tests/unit/test_sparkrun_parser.py`, `tests/contract/test_sparkrun_import_contract.py`, `tests/fixtures/p5/sparkrun`
- P5.3: `registry/forge.py`, `registry/proposals.py`, `registry/staging.py`, `registry/activation.py`, `registry/snapshots.py`, `registry/activation_journal.py`, `tests/unit/test_forge.py`, `tests/unit/test_registry_staging.py`, `tests/unit/test_registry_activation.py`, `tests/unit/test_registry_rollback.py`, `tests/contract/test_forge_activation_contract.py`, `tests/fixtures/p5/forge`
- P5.4: `tests/p5_acceptance.py`, `tests/fixtures/p5/acceptance`, `tests/integration/test_p5_registry_acceptance.py`, `tests/integration/test_p5_activation_acceptance.py`, `tests/integration/test_p5_lab_handoff.py`

기존 project 9/9 경로 확인:
- `dashboard/recipes.py` — blob 8b76892e26c1f36a56c33ddb992df54b184cc5cb
- `dashboard/registry.py` — blob 14c9f22c35d28bbb8ec873b2a8e95482d46ad202
- `dashboard/tests/test_recipes.py` — blob 0aa34d59b41cbefd7c30a6feb039528c4d21ee89
- `dashboard/tests/test_registry.py` — blob a4d582806ea34cd011719d9a73b64894a1f6e0f7
- `lanes/lane_registry.py` — blob 2359d5456e19f589bab3fd5ccf46c2060ee0772a
- `tests/test_lane_registry.py` — blob 875251e11333786589b94d1f236deafc9a4a88c6
- `tests/test_layout.py` — blob bfa3409f34da9f6624ca4d23babb0ca2863c7728
- `tests/test_platform_ci.py` — blob 365c0fbe91c0a57d949a531ea37d475f731a5af8
- `tools/platform_ci.py` — blob a74bd42c07d7979cc1b7d9d1ffc0a096ee514002

외부 원본은 B5 고정 확인 및 기존 P5.2 SparkRun 6/P5.3 Studio 6 blob 근거 재사용, 이번 C5에서 별도 원본 재조회/코드 복사/실행 없음. R-03 converter 기존 404/접근 및 복원 UNKNOWN, 사유 추정 금지.

## 2. 명령·환경·fixture·기대

repo root 격리 Git checkout Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, tempdir/owned local DB/fake ports/clock/fault injection, 각 명령 외부 120s bound. C1~4 guards: exact base 객체, actual selector/count/rc/expected/actual/SHA/env/evidence, nonempty minimum, skip/FAIL 보존. 실제 외부 network/host/model/GPU/production DB/credentials/서비스·설치 금지. YAML dependency는 별도 pin/rights/승인 전 설치하지 않는다.

| Child | 예정 선택 명령 | 최소 검증과 원 조건 |
|---|---|---|
| P5.1 | unittest discover unit test_registry*.py, contract test_registry_contract.py, 관련 P1/P3/P4; dashboard/tests test_recipes.py/test_registry.py 및 tests/test_lane_registry.py | IR01~18 대표 및 변경 관련 필수, immutable identity, idempotency, DB schema/fault/CAS/ABA/read snapshot, visibility, rights, protected refs, legacy parity |
| P5.2 | unit test_sparkrun*, contract test_sparkrun_import_contract.py, 관련 registry/P1 및 legacy recipe/lane | SI01~20 대표, strict version/JSON/YAML/limits, exact source/typed engine mapping, reject hooks/includes/env/commands, dry-run no effects, approval-bound register only |
| P5.3 | unit test_forge.py/test_registry*, contract test_forge_activation_contract.py, 관련 P5.2/P1~4 및 legacy recipe/lane | FA01~22 대표 및 변경 안전, typed proposals, staged approval/manifest/root/ownership, same-FS publication, CAS/history, crash/reconcile, new rollback epoch, no automatic runtime/cleanup |
| P5.4 | integration test_p5*acceptance.py **and** test_p5_lab_handoff.py, child unit/contract 및 관련 P1~4/legacy | RA01~14 대표, 74 group manifest, exact evidence/P6 proposal-only handoff, cross-store held state, no false PASS |

공통 layout/platform-ci/syntax --base 원 명령 유지. [Registry](../P5-registry/P5.1-registry/IMMUTABLE-REGISTRY-CONTRACT.md) P1 sole canonicalization, local SQLite short transaction, FK/epoch/idempotency/append-only history, read-only unavailable≠empty, no GC. [Import](../P5-registry/P5.2-sparkrun-import/SPARKRUN-IMPORT-CONTRACT.md) explicit format/version, preconstruction YAML bounds, no arbitrary parser/hooks/templates, raw vs canonical digest, preview no write, approved registration separate. [Forge](../P5-registry/P5.3-recipe-forge/FORGE-ACTIVATION-CONTRACT.md) separate register/stage/activate/rollback/runtime intents, immutable same-FS stage + manifest/fsync/rename, DB CAS publication separately, uncertain receipt/refs retained. 실제 local FS durability, parser/version/rights, actual artifact/engine 미검증.

정적 기존 코드 확인: dashboard/registry.py L587–625 실제 rmtree/unlink/ref rewrite 경로, dashboard/tests/test_registry.py L210–211/262–279/299/323–324/349–350 자체 temp root/정리 및 unlink 사용, L397–398 sys.path 조작. dashboard/tests/test_recipes.py L16/29/471–472/783–786/823–828/897–904/981–988 경로 조작, bash -c/-n 및 temp 파일 사용. 모든 legacy 시험 동작을 전수 확인한 것은 아님. 실제 구현 시 selected test의 fake/owned roots, Bash availability, 환경 격리와 no real fetch/service 확인. tests/test_layout.py exact ROOT_DIRS와 ROLE (C4 확인) 유지.

## 3. 발견 및 보강

- C5-01: registry/integrations 신규 root 및 package 책임 누락. P5.1 registry/__init__.py와 P5.2 integrations/__init__.py, integrations/sparkrun/__init__.py 및 실제 해당 root 생성 PR에서만 tests/test_layout.py ROOT_DIRS 좁은 수정 계획. 기존 root 검사 완화 금지. 새 registry package와 dashboard/registry.py 동명 import 충돌 가능: legacy dashboard/tests의 sys.path 조작 확인. 각각 별도 process/명시 import 경로/실제 module.__file__ 확인, sys.modules 오염/잘못된 모듈 성공 판정 금지.
- C5-02: IR06/07/17, FA12~15/18~19, RA07/11에서 logical fake만으로 실제 local SQLite 경쟁 및 crash/reopen/파일 publication을 대체하지 않는다. 별도 connection/owned child/barrier/bounded join 및 실제 synthetic temp files same-FS rename/fsync, pre/post DB commit 및 stage publication fault/reopen의 old/new/held 상태 확인. DB·FS 간 atomic 보장 주장 금지; 실제 운영 환경 복구/FS 검증 P9.5/P8 별도 승인. 격리 환경 불충족은 BLOCKED. 실제 파일 삭제/다운로드/운영 DB 금지.
- C5-03: YAML parser G2/G6/artifact/license/security 미확정이며 JSON-only를 full import로 승격 금지. SI03 및 RA03에서 parser absent/blocked 경로 및 no-effect 필수 검사, 실제 YAML subset conformance는 승인된 pin 및 실제 parser 시험 후 판정. 축소 범위는 명시적 gate review 필요, 기존 조건 유지. P5.2 source/dialect/버전별 exact mapping과 R-03 G7 제한 유지. 외부 채택·설치 없음.
- C5-04: P5.4 harness 자체 호출 및 handoff 별도 selector 명확화. RA14 manifest/receipt empty/missing/duplicate/FAIL/skip/stale/rights/identity 부정 확인, RA12~14 lab handoff 파일은 acceptance glob에 미포함이므로 별도 명령 유지. P2 RA와 P5 RA는 owner+ID로 구별, 중복 이름을 전역 ID로 dedup 금지. 임시 manifest/report 및 actual nonzero case count; 별도 CLI 강제 아님.

## 4. SA·권리·이관 및 복구

[SA 인덱스](../../audits/source-analysis/README.md), [위험 추적](../P5-registry/P5-RISK-TRACE.md), [원 이관](../P9-validation/TRANSFER-GROUPS-P5-P8.md), [수용](../P5-registry/P5-PLAN-ACCEPTANCE.md). SA-07/10 사전/마감, 원 18 위험 및 F01/F07/원 owner 유지. R05 conditional, R09/G7/B02 blocked, R-03 restore UNKNOWN, G1~G8 및 B01/B03/B06/B08 등 기존 권리 제한 유지. 외부 SparkRun/Studio source license는 dependency/model/artifact rights 증명 아님.

| 원 owner | 원 그룹 | 주요 목적지 | 수 |
|---|---|---|---:|
| P5.1 | IR-01, IR-02, IR-03, IR-04, IR-05, IR-06, IR-07, IR-08, IR-09, IR-10, IR-11, IR-12, IR-13, IR-14, IR-15, IR-16, IR-17, IR-18 | P9.1/2 | 18 |
| P5.2 | SI-01, SI-02, SI-03, SI-04, SI-05, SI-06, SI-07, SI-08, SI-09, SI-10, SI-11, SI-12, SI-13, SI-14, SI-15, SI-16, SI-17, SI-18, SI-19, SI-20 | P9.1/2 | 20 |
| P5.3 | FA-01, FA-02, FA-03, FA-04, FA-05, FA-06, FA-07, FA-08, FA-09, FA-10, FA-11, FA-12, FA-13, FA-14, FA-15, FA-16, FA-17, FA-18, FA-19, FA-20, FA-21, FA-22 | P9.1/2 | 22 |
| P5.4 | RA-01, RA-02, RA-03, RA-04, RA-05, RA-06, RA-07, RA-08, RA-09, RA-10, RA-11, RA-12, RA-13, RA-14 | P9.2 | 14 |

원 수용표와 이관표 owner+ID+주요 route 순서 74/74 EXACT, 4 owner, 원 60+RA14. RA01~14 P9.2 (P2.4 RA와 구별). 보충 원 route: P9.3 actual recipe/parser/artifact/engine/lifecycle (IR03/10~14, SI04~13/18, FA01~03/07~13/16~19, RA01/03/06/08/10); P9.4 parser/DB/concurrency/resource/pressure (IR06~08/15, SI02/03/09/13/14, FA03/11~15, RA03/06/07/11/12); P9.5 migration/restore/rollback (IR04~07/11/17/18, SI16~19, FA12~20, RA06~07/10~13); P9.6 evidence/affected rerun. 실제 variants/manifest/receipts 미생성. Preserve old revision/history/refs/FAIL, ambiguous commit reconcile by exact receipt/op/epoch, no blind retry/reset/cleanup, catalog rollback ≠ actual runtime restore. Git owned non-force revert, actual DB/service/restore P8/P9 approval 별도. P6 read-only measurement identity and proposal-only, 실제 P5 통합/CI/READY 이후.

C5 제한 명시 정적 검토 완료, 누적 22/41. 다음 C6 P6.1~6.5(104 그룹) 실행 가능성·이관 검증. -7 미체크, C6~C9/D/E 미완료.
