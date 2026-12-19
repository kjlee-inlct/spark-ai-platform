# P1.3 체크 2 — Legacy Lane 선언 Catalog

상태 체크 2 DONE / SOURCE_VERIFIED (Catalog 핵심 범위), exact PR CI SUCCESS. 기준 head 234fc8908e1d687f64bb3bb981532b73f8d41a66, tree 34143f03dd7247d320b63278b7b204fb8603bafd, [선행 CI 50413491830](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50413491830) SUCCESS. develop 103a56670a436a339d0247bfe6af5f758fbdd4b0. [계획](../../plans/P1-core/P1.3-lane-adapters/implement_plan.md), [9개 고정 pin](../../plans/P1-core/P1.3-lane-adapters/START-READINESS-SOURCE-PINS.md), [계약](../../plans/P1-core/P1.3-lane-adapters/LEGACY-INTERFACES.md), [SA 인덱스](../../audits/source-analysis/README.md).

## 계승 및 구현 판단
- 9/9 source pin SAME_BLOB 확인. 원본 [lane_registry.py](../../../../lanes/lane_registry.py)의 TEXT_PORT/LANES L17~204, [boxmem.py](../../../../lanes/boxmem.py) L45~112, switch/installer와 기존 recipe의 public target/group 의미를 그대로 투영. R-01 29a2c976035821a37375cc1d2d5e3a07f80fcca8 README-only, R-02 6062680394b43e487a175c55c877350929fad2b6 동일, R-03 404 UNKNOWN/G7/B02, ds4 DEFER. 신규 외부 채택 없음.
- [Catalog](../../../../core/compatibility/legacy_catalog.py): 호출자가 고정 commit/path/blob을 제공하는 SourceProvenance, DeclarationReader.read(expected)로 bytes 주입. Git object hash 일치 후 AST 제한 평가. 실제 Git commit/path 증명의 책임은 trusted composition에 있고 여기서 조회하지 않음. SHA-1은 Git blob 식별용, 보안 인증/권한 아님.
- TEXT_PORT/LANES 단일 순차 assignment와 원본 두 helper 선언(본문 무시), optional docstring만 허용. literal dict(string keys)/tuple/str/int/bool/None 및 TEXT_PORT 참조, duplicate dictionary/target 검사, UTF-8·1MiB·AST depth32/node100000·string65536/int64 제한. import/eval/exec/passthrough 없음; 오류에 원문/경로/예외 세부 노출 금지. INVALID/STALE/UNKNOWN/FAILED/UNSUPPORTED 분리.
- frozen slot descriptor/tuple, CA map/target index mappingproxy, 대상은 exact switch target만; 13개 original field(순서·값·None·speech flags=False), 22 Lane/29 target/8 CA, 18 GPU switch/1 GPU side/3 CPU side, 30000 shared text port, 별도 non-text ports, FITS_64/heavy 정책 보존. CA는 engine/kind 규칙으로 도출; 두 번째 제품 registry/실행기 없음. 64GB 선언은 실제 admission/identity/state가 아님.
- [Golden](../../../../tests/fixtures/p1/legacy/lane-inventory.json): 원본 선언/지도 수동 대조 후 별도 작성한 test-only 22행, 전체 13 field 및 CA/실행 분류/9 root·builtin. 제품 parser로 생성하지 않음. 원본 switch 및 boxmem 순서·정책과도 독립 대조. 원본 4개 관련 파일 blob + registry 자체 blob 확인.

## 로컬 핵심 검증 및 판단
Python 3.12.16, 격리 CPU 임시 checkout 일부(관련 원문을 GitHub pin과 대조한 파일), 제품/운영 명령 없음.
| 명령/시험 | 결과 |
|---|---|
| PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -p 'test_legacy*.py' -q | 22 tests / 0.137s / exit 0 / OK |
| PYTHONDONTWRITEBYTECODE=1 python3 tests/test_boxmem.py | 15 tests / 0.695s / exit 0 / OK (격리 temp meminfo/DMI, 기존 suite) |
| python3 -m py_compile core/compatibility/legacy_catalog.py | exit 0 |
| Git hash-object 7개 원본 파일(5 declaration/정책 및 recipe 계약/boxmem 시험) | EXACT |
LG-01 및 LG-02 핵심: 전체 필드·순서·64 정책, CA 5/6/2/2/3/2/1/1, switch/builtin root 29/9, no implicit alias/side target, duplicate key/field/target, invalid ports/type/fields, unsupported engine, provenance/bytes mismatch, malformed/limit/reader error, immutable map/tuple, no I/O/execute spy. 개발 중 depth fixture 구문 자체 오류로 20 methods 중 1 FAIL(실제 SOURCE_SYNTAX, 기대 DEPTH_LIMIT); fixture의 이중 쉼표를 수정 후 정당한 깊은 tuple로 22/22 PASS. 결함 상태와 정정 기록을 보존.
기존 full lane-registry 교차 자산은 체크 5에서 전체 소스·client pure main 및 CI 환경 안전성 확인 후 관련 회귀로 수행; 현재 기존 boxmem 및 독립 원문 대조 + 필수 경량 CI로 제한. 기존 필수 CI는 제거하지 않고 unit/boxmem 두 step 추가. 로컬 전체 checkout/기존 full registry/전체 CPU/P9 NOT_RUN.

## 제한 및 다음
제출 당시 P1.3 1/6 유지, 체크 2 exact head CI 확인 후만 DONE. 아래 마감 결과 참조. 체크 3 profile/alias/target resolver 및 strict synthetic provider, 체크 4 관측 경계, 체크 5 관련 회귀/원 명세 이관, 체크 6 평가·통합. LG-03/04/05 및 상세 LG/RC/EA variants 아직 미완료, P9.1/2 추적 보존. 제품 root 및 기존 runtime/installer/CLI/dashboard/서비스 변경 없음. 실제 GPU/네트워크 모델 다운로드/설치/삭제/서비스 전환/외부 포팅 없음. R03 UNKNOWN 및 P08-C02/C03 미해소, 운영 NOT_CERTIFIED, 전체 CPU SKIPPED_BY_POLICY.

## GitHub exact CI 및 체크 2 마감
구현 head b4b9ee29c277af94352826a2532db2474186b46a, tree 000492513bb8a531e2a756e1633b05cd369504d9, [CI 50418856195](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50418856195) SUCCESS, policy job 155563780325 step 3~14 SUCCESS. 실제 checkout 1687c0bd04fe5844a5d56f568ea2813054ad4e04 tree 일치, base/head 부모 exact. Recipe 58, Engine 56, 교차 14, Legacy 22, boxmem 15 = 165 methods OK, revision SA08-F05 guard PASS. 변경 17 paths(12 Markdown, 신규 제품 2, 신규 시험 1/golden 1, workflow 1), 기존 레거시 blob 변경 0/삭제 0.
- 신규 Legacy 22 tests / 0.101s; 기존 boxmem 15 tests / 0.404s. CI에서는 기존 정책 6 + layout 8 + inventory 5 + key revision 15 methods도 성공. 조건부 history-evidence/p03-runner-probe는 해당 Task 아님(SKIPPED). 기존 9/9 source pins 동일, 원본 코드·권리·이전 FAIL 보존.
- 2/6 DONE (체크 1~2, 본 Catalog 범위); P1.3 전체 SOURCE_VERIFIED/TEST_DEFERRED 아직 미판정. 다음 체크 3 profile/alias/target resolver 및 strict synthetic provider 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후). PR #12 Draft 및 Merge 보류. P9 상세/전체 CPU/운영 검증 NOT_RUN/SKIPPED_BY_POLICY/NOT_CERTIFIED.
