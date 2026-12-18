# P1.2 — 최종 평가 및 통합 전 merge 근거

2026-12-19 KST / SOURCE_ONLY. 평가 입력 `aadf354b31692871df96110546c6aca8d1f1c557`, tree `b9f21c01d8a13f82ef96dd51568cbc24e39f86c1`, [platform-ci 50409669486](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50409669486) completed SUCCESS. develop `7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c`, PR #11 OPEN/Draft, 35 commits ahead/0 behind, mergeable/clean. [계획](implement_plan.md), [상시 Git 정책](../../../workflow/GIT-WORKFLOW.md), [구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). 이 판정은 소스 산출물 수용이고 최종 종료 문서 CI 및 실제 통합은 별도 게이트이다.

## 1. 체크포인트별 평가

| 체크 | 근거 및 산출물 | 판정 |
|---|---|---|
| 1 | [착수 근거](START-READINESS.md), P1.1 통합 및 원본·권리·SA 재검토 | PASS(입력) |
| 2 | [공통 contract/ports](../../../evidence/P1.2/2026-12-18-COMMON-PLANS-PORTS.md), immutable plan/identity/typed observation·estimate | PASS(합성) |
| 3 | [vLLM](../../../evidence/P1.2/2026-12-18-VLLM-ADAPTER.md), 독립 extension/validator/builder/fixture | PASS(합성 CA02) |
| 4 | [llama.cpp](../../../evidence/P1.2/2026-12-18-LLAMACPP-ADAPTER.md), distinct GGUF/draft/slots/typed plan | PASS(합성 CA03) |
| 5 | [확장성](ENGINE-EXTENSIBILITY.md), [5R 판정](SOURCE-FIRST-5R3-DISPOSITION.md), 5A~5D/제3 합성·format·원장 및 실패 정정 | PASS + TEST_DEFERRED |
| 6 | 본 평가, [소스 검토](../../../evidence/P1.2/2026-12-19-SOURCE-REVIEW.md), 동일 PR 종료 문서 및 merge 조건 | DONE(산출물); 통합 별도 |

## 2. 정확 시험, 이관 및 권리

- PR head와 실제 checkout `cb76fba0c0d96357ffc8482724c4c284a81366de` tree 동일. policy job 155532619287 step 3~12 SUCCESS. Recipe 58/58 (0.254s), Engine 56/56 (0.251s), 교차 계약 14/14 (0.266s), 총 128 test method 실제 OK(FAIL/ERROR/SKIP 0); 정확 명령은 workflow와 상세 근거 참조. SA08-F05 15 refusal cases + valid ref/omitted revision 검사 OK. history-evidence 및 p03-runner-probe 조건부 skipped. 별도 로컬 재실행 NOT_RUN; 전체 CPU SKIPPED_BY_POLICY.
- [원 EA](ORIGINAL-EA-TEST-PLAN.md) EA-01~12, 70 원 variant + 40 확장 variant = 110, P9.1 93/P9.2 17. [이관](TRANSFER-AND-CONSUMER-HANDOFF.md), [정적 검증](../../../evidence/P1.2/2026-12-19-EA-TRANSFER.md), [원장 index](../../../../../tests/manifest/p9/p1.2-ea-transfer.json), [RC crosslinks](../../../../../tests/manifest/p9/p1.2-rc-crosslinks.json). 기존 RC 11/64는 원 owner/원장 불변(55 EA 연결/9 원 책임). 59/59 source/golden Git blob, 7/7 원장 및 과거 128 method/FAIL 2 기록 보존. 원장 생성 당시 IN_PROGRESS/PENDING은 역사적 입력, 본 평가가 소스 수용 근거. 전체 P9 variant 실행 NOT_RUN, raw log hash/runner 세부 증명은 P9 보완. 
- 기존 [5R 권리·위험 판정](SOURCE-FIRST-5R3-DISPOSITION.md), [권리 게이트](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md) G1~G8, R-03 UNKNOWN/G7/B02, ds4 DEFER, 87 REVIEW/NOT_RUN 및 SA08-F05 제한 CLOSED/PASS_SOURCE_ONLY 유지. 외부 원본·artifact 채택, 실제 모델/provider/engine/GB10 검증 없음. 기존 실제 기능/레거시 실행 경로는 유지. 운영 NOT_CERTIFIED.

## 3. 정확 PR diff 및 통합 전 리뷰

비절단 Git tree: develop 1,242 blobs → 평가 head 1,322 blobs. 전체 173 변경(127 Markdown/문서, 46 비문서), 80 신규/93 수정, 삭제 0. 기존 비문서 수정 4개만: `.github/workflows/platform-ci.yml` 좁은 Engine 2개 step 추가, `tests/test_layout.py` engines root 추가, `core/contracts/recipe.py` trailing optional registry policy, `core/contracts/identity.py` trusted format dispatch/reader·pin 공통 경계 유지. 신규 42 비문서 파일(공통, engine/plugin, 자체 fixture/test, P9 원장). 기존 Lane/installer/switch/dashboard/systemd/legacy test·RC 원장 변경 없음. 원본 계승 및 새 관리 계약의 연결 책임은 P1.3 이후; 독립 실제 실행 경로 추가 없음. 상세 [소스 검토](../../../evidence/P1.2/2026-12-19-SOURCE-REVIEW.md).
- GitHub review 및 review thread 0/0, 요청 reviewer 없음, develop protected=false 관측. rules endpoint는 커넥터 제한으로 미확인. Agent 자체 검토이며 독립 승인 아님; 서버 승인/필수 검사 요구 또는 차단 의견 발생 시 우회 금지. 현재 평가 범위에서 차단 발견 없음.

## 4. P1.3 인계·준비 판정

[예약 P1.3 계획](../P1.3-lane-adapters/implement_plan.md), [원본 근거](../P1.3-lane-adapters/SOURCE-REFERENCES.md), [5R 구체 인계](SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md), [계승 연결 계약](TRANSFER-AND-CONSUMER-HANDOFF.md). 계획 2절의 9 고정 출처 blob 전부 현재 tree와 일치. 22 Lane/29 target/8 CA, root/builtin 9/9, 18 GPU switch/1 GPU OCR/3 CPU side 하한 및 순서 유지. 기존 레지스트리/프로필/원본 pure helper 우선, 중복 관리자·자동 fallback 금지. 5C 자체 합성 제3 engine/format을 CA01의 조건부 별도 synthetic mapping 검토에 이용하되 실제 SGLang/DFLASH/비텍스트 지원 승격 금지. CA03 audio·CA04~08 read-only typed UNKNOWN/UNSUPPORTED/BLOCKED, native/default/pin/alias/port/fallback/boot/pending 구분. 기존 LG-01~05, RC-07/10, EA-05/12, CA별 관련 회귀 및 P9 이관 유지. P1.4의 전체 원 29 그룹/LG-06/확장성 책임 보존. 계획 변경 차단 없음(최종 통합 입력·latest delta 재확인 조건부 READY); P1.3 TODO, 0/6 및 신규 branch/PR/코드/시험 NOT_RUN. 실제 PR #11 통합 tree와 develop push CI SUCCESS 후 예약 branch의 기존 여부 및 최신 cursor 확인부터 착수.

## 5. 최종 판정 및 merge 게이트

P1.2 산출물 DONE 6/6, SOURCE_VERIFIED + 명시 TEST_DEFERRED. P1 parent 2/4 child 산출물 수용(실제 통합은 PR 원격 상태 기준). 동일 PR에 task/plan/CURRENT/status/log/route/인수인계/SA/P9 근거를 동기화한다. **이 문서를 포함하는 최종 head**의 필수 platform-ci SUCCESS, 정확 head diff/검토/권한/충돌 확인 및 최신 base 일치 후 ready 전환, non-force merge commit. 현재 실제 merge SHA/최종 head CI/develop push CI는 생성 전이며 예측 기록하지 않는다. GitHub PR 본문과 실제 commit/Actions에서 최종 head/통합 근거를 확인하고 다음 Task는 통합 CI 이후만 시작. 실패 시 추적 정정 및 기존 실패/원본 증거 보존, 소유 변경만 non-force revert. main/릴리스/태그/운영/실제 엔진/GPU/다운로드/삭제/배포 금지.
