# P1.3 — Legacy Lane Adapter 및 호환성

상태 DONE 6/6 (SOURCE_VERIFIED + TEST_DEFERRED; PR #12 MERGED·통합 CI SUCCESS) / SOURCE_ONLY. P1.2 PR #11 MERGED, develop 103a56670a436a339d0247bfe6af5f758fbdd4b0 / CI 50411576964 SUCCESS. [착수 근거](START-READINESS.md), [소스 pin](START-READINESS-SOURCE-PINS.md). 예약/생성 branch refactor/p1.3-lane-adapters, base develop, PR #12 Draft, 착수 CI 50413333895 SUCCESS, 체크 3 DONE, 마감 CI 50426289555 SUCCESS, 체크 4 DONE, CI 50449192095 SUCCESS, 체크 5 DONE, 마감 CI 50451501706 SUCCESS, 체크 6 DONE / PR #12 MERGED / push CI 50451962177 SUCCESS. 계획 원본 P0.8-5.1 부분 C, 입력 d8d390adbb4f73793e50f34d04d9cb13e14b03a3, PR #9 Draft, CI 49658244071 SUCCESS. 착수 당시 신규 제품/시험 NOT_RUN; [체크 2 근거](../../../evidence/P1.3/2026-12-19-LEGACY-CATALOG.md), [체크 3 근거](../../../evidence/P1.3/2026-12-19-LEGACY-PROFILE-PROVIDER.md).

2026-12-16 [구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용: 필수 최소 검사 후보 — LG-01 exact frozen 22/29/8 정적 대조, LG-03/04 native/profile/pin 대표, LG-05 fallback/note/ownership 실패, RC-07/10·EA-05/12 관련 핵심 경계 및 변경 관련 필수 회귀. 전체 원 명세/명령/합격 조건은 P9.1/2로 이관하며 기존 필수 CI 및 실제 변경 관련 안전 시험 유지. 아래 전체 variant PASS는 P9 판정 기준. 실제 child SOURCE_VERIFIED + 명시 TEST_DEFERRED register, 원 FAIL/권리/승인 보존. P9 상세 계획 -5.9; 실제 실행 NOT_RUN.

## 1. 목적·입력·비목표
[P1.1](../P1.1-recipe-schema/implement_plan.md), [P1.2](../P1.2-engine-contract/implement_plan.md), [상위 P1](../implement_plan.md), [ENGINE](../../../contracts/ENGINE.md), [RECIPE](../../../contracts/RECIPE.md), [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [ADR-0001](../../../adr/ADR-0001-ALZEO-BASE.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../../../adr/ADR-0003-UNIVERSAL-RECIPE.md). [Lane 지도](../../../audits/LANE-CONTRACT-MAP.md), [실행 지도](../../../audits/LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md), [CA/CD 지도](../../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [migration MG01](../../P0.6-lane-mapping/MIGRATION-ROLLBACK.md), [P0.7 모듈](../../P0.7-p1-scope/P1-MODULE-BOUNDARIES.md), [LG/RC/EA](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md), [위험·권리](../../P0.7-p1-scope/P1-GATES-AND-RISKS.md), [공통 경계](../../P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md), [기능 추적 F01/F03](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). SA-03/07/11, SA-01/02/05/09의 기존 근거 재사용.
목표: 기존 공개 ID/target/alias/provider/ports/engine/kind/profile/pin 및 제어권 보존, 22 Lane/29 target/8 CA 선언의 immutable read-only projection, P1.1 RecipeProvider와 P1.2 adapter 연결의 최소 합성 경계. 비목표: 22개 실제 Recipe/engine 지원 승격, root installer/CLI/systemd/client/daemon 변경, 기존 실행 경로 자동 전환, actual prepare/fetch/proof/boot/launch/stop, 실제 장비 조회 및 외부 채택. 관리 경로 기본 비활성. 선언과 실제 identity/상태를 구분.

## 2. 실제 입력 대조와 변경 판단
고정 입력에서 아래 파일 본문·blob을 직접 확인했다. 기존 지도/SA의 source anchors를 재사용한다.
| 기존 경로 | blob 및 범위 / 입력 의미 |
|---|---|
| lanes/lane_registry.py | 2359d5456e19f589bab3fd5ccf46c2060ee0772a, L48~204 LANES, targets/fields; 선언 인벤토리(실제 runtime 미사용) |
| lanes/boxmem.py | 510af274be3da0048c212d9b0c6d81d41d958f26, L45~112 Lane/target/64 정책 및 forced class |
| switch-model.sh | 2bc44c0102b505e117d60dc056b3b7416575848f, L79~122 target allowlist, bare switch는 usage/exit 2, fetch/clients 별도 부작용 |
| install.sh | 392533e641cc49e04a7970b43ee2d03f89946a2a, L314~326 root MODEL_CHOICE 9 target/default stock |
| dashboard/recipes.py | 8b76892e26c1f36a56c33ddb992df54b184cc5cb, L31/152/242~248/351~355/422~424 context modes, 9 builtin, native 생략 의미 |
| dashboard/cockpit.py | 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4, L1778~1788 embed_port fallback, L4801~4831 lane_prepared 및 L4887~4950 pending 관련 함수 |
| dashboard/lifecycle.py | 39671d1ecb574593fca4513692d44f77fc282439, L132~134/239~242/347~351 latest boot 로그 분리 |
| tests/test_lane_registry.py | 875251e11333786589b94d1f236deafc9a4a88c6, L886~927/1338~1340/1350/1401, 기존 선언/경로/port/64GB 회귀 |
| tests/test_boxmem.py | 30e983112362a83ecba16fbd06410c4d9ffa145c, L54~118 memory class/target 정책 회귀 |
JavaScript 원문 정적 추출 결과: registry 22 Lane, 29 target→lane pairs, boxmem TARGETS와 순서까지 EXACT, switch allowlist 29 target EXACT, root MODEL_CHOICE 9 target과 recipes.BUILTIN_IDS 9개 EXACT. 제품 import/실행 없음. 실제 환경/권리 미확인. P1.1/1.2의 4개 reference blob 및 pin/manifest 근거 재사용, 이번에는 중복 재감사하지 않음.
P08-C02 직접 관련: 현재 cockpit embed_port가 unit 읽기 실패/flag 미검출 시 선언 포트 fallback을 반환함. 기존 UX 보존 대상이며 신규 managed identity의 증거로 사용할 수 없음. [차단 판정](../../../audits/P0.8-BLOCKER-DISPOSITION.md) R01-DELTA-01/C02 및 R01-DELTA-02/C03: 신규 upstream 포팅은 미승인; 독립 read-only projection만 설계. C03의 missing note/empty/damaged/prepared 구분은 본 단계 관측 입력으로 보존, 실제 prepare/reconcile/rollback은 P3/P8 책임. 기존 위험 ID 및 상태 유지.

## 3. 호환 선언 및 범위
원본 표의 모든 필드 및 순서를 유지하며 다음 8군을 중복 없이 매핑한다.
| CA | Lane | 실행 그룹 및 P1.3 처리 |
|---|---|---|
| CA01 | 27b, flash, lfm25, inkling, qwen4-35b | GPU switch 5; 선언만, SGLang actual adapter UNSUPPORTED |
| CA02 | kolibri, nemotron, nemotron-super, flash-local, ornith-122b, lfm3 | GPU switch 6; flash-local synthetic mapping만, 다른 target은 선언 유지 |
| CA03 | flash-unsloth, transcribe | GPU switch 2; flash-unsloth/-iq3 synthetic mapping; transcribe 별도 audio kind |
| CA04 | qwen4-35b-fp8, cyber-frost-35b | GPU switch 2; view/RO manifest 의미, actual adapter 미지원 |
| CA05 | image, image-h3, video | GPU switch 3; native venv, non-text |
| CA06 | embeddings, clipstral | CPU side 2; no switch target, embed kind |
| CA07 | ocr | GPU side 1; no switch target, front/engine 30032/30034 별도 |
| CA08 | speech | CPU side 1; no switch target, 30024/30025 별도, flags=False 보존 |
18 GPU switch/1 GPU side/3 CPU side. shared text port 30000은 선언 기본값이며 실제 listen/ownership/동시 실행 증거 아님. fits_64 True 27b/nemotron/speech, heavy_64 fp8/uncensored-fp8 제외; actual admission 아님. CPU도 자원/ownership 책임 적용; OCR beside는 승인 예외 후보. served/provider None은 미지원/빈 alias와 동일시 금지. Ollama는 기존 Lane 없음, P4 protocol과 분리.

## 4. 예정 구현 타입·인터페이스
[상세 계약 및 자료형](LEGACY-INTERFACES.md)으로 분할했다. 분할 전 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/68dd8026f7cae8bf5d0d7134e7cba8aa6f3aec59/docs/spark-ai-platform/plans/P1-core/P1.3-lane-adapters/implement_plan.md), blob fab6ef2cc0410d2e97ff674712b920ff3b60482b, L39~49. 동일 디렉터리 원문 이동, 재결합 EXACT. 실제 구현/시험 NOT_RUN.

## 5. 예정 파일 및 구현 순서
repo-relative 예정 경로(착수 당시 계획; 실제 체크 2 구현은 근거 참조).
| 구분 | 경로 / 책임 |
|---|---|
| 신규 | core / compatibility / __init__.py, legacy_catalog.py — declaration reader, immutable projection 및 CA map |
| 신규 | core / compatibility / legacy_profiles.py — target/profile/alias 분리와 pin guard |
| 신규 | core / compatibility / legacy_provider.py — RecipeProvider, 합성 immutable lookup |
| 신규 | core / compatibility / legacy_observation.py — injected state/port/identity/error projection |
| 신규 | tests / fixtures / p1 / legacy/ — source-bound golden inventory 및 자체 작성 fake note/unit/observation, 실제 secrets 없음 |
| 신규 | tests / unit / test_legacy_catalog.py, test_legacy_profiles.py, test_legacy_observation.py |
| 신규 | tests / contract / test_legacy_provider_contract.py, test_legacy_compatibility.py |
| 기존 확인 | lanes / lane_registry.py, lanes / boxmem.py, switch-model.sh, install.sh, dashboard / recipes.py, cockpit.py, lifecycle.py — 변경 없는 호환 baseline |
| 기존 회귀 | tests / test_lane_registry.py, test_boxmem.py, test_patch_yarn.py, test_patch_kv.py, test_layout.py; 검사 변경은 실제 필요 근거가 있을 때만, P1.1/1.2 root package 허용 상태 재확인 |
| 문서 | SA-03/07/11 상세·Lane/CA/CD 지도 변경 근거, task/plan/CURRENT/status/log/라우팅/인계 |
- [x] 선행 P1.2 실제 통합/CI 및 P1.1/1.2 타입·권리/SA/F01/F03, 최신 source pins/delta 확인. 기존 22/29/8 기준에서 변경이 있으면 원인·영향 기록, 기준을 silent overwrite하지 않음. [실제 착수](START-READINESS.md).
- [x] immutable declaration reader/CA map/target index, source provenance 및 독립 golden inventory 작성.
- [x] profile/alias/target resolver, P1.1/1.2 strict synthetic provider 및 typed unsupported/unknown 경계 구현.
- [x] read-only observation projection 및 P08-C02/C03 fallback/note/identity 부정 시험 구현.
- [x] LG-01~05 전체 명세 및 핵심 variant, RC-07/10 및 EA-05/12 관련 필수 회귀·기존 registry/boxmem/layout/명시 revision 검사, diff/no-side-effect 검토, 상세 실행 P9.1/2 이관.
- [x] SA 마감 및 실제 증거/실패/미완료 기록, 동일 PR 최종 head에서 task/plan/status/CURRENT/log/라우팅/인계 갱신. 필수 CI/검토/충돌 충족 시 non-force merge, develop SHA/CI 확인 후 P1.4.

## 6. 원 시험 계획 (착수 당시 전부 NOT_RUN)
기존 [LG 명세](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md)의 그룹 및 variant 유지.
| ID | 입력/기대 결과 |
|---|---|
| LG-01 | 22/29/8 exact ordered map 및 각 field, source/blob·독립 golden 비교; duplicate/missing/rename/unknown field/malformed AST/reader error 명시 실패; 64 flags 및 alias/provider None 보존 |
| LG-02 | 18 GPU switch/1 GPU OCR/3 CPU side, non-text kind 및 별도 ports, side-service target 없음; 실제 GPU 병행/자원 승인 없음 |
| LG-03 | root 9/builtin 9 vs total 29, native 생략/default stock(install only)/bare switch no target/1m/64/forced class/FP8 heavy exclusion/iq3 default 및 explicit Q4 구분; malformed/unknown profile 거부 |
| LG-04 | flash-local 및 flash-unsloth/-iq3 distinct synthetic recipe/digest/typed argv/quant/draft/manifest, explicit revision missing/dangling/alias ambiguity/wrong digest 및 cross-family mismatch; no fallback/write/actual launch |
| LG-05 | boot/installed/prepared/pending/desired/process/health/generation 각각 조합; missing/empty/damaged note, unit unavailable/malformed/empty port/comment/drop-in/multiple/invalid/stale, declared/display fallback ≠ observed endpoint, old generation not ready; real execution/write/network/secret spy 0, legacy default unchanged |
관련 RC-07/10, EA-05/12 재실행, LG-06 및 전체 29 그룹 manifest/harness는 P1.4 책임, 전체 실행 P9.1/2. repo root isolated CPU checkout, Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, tempfile/fake source reader/observation, no actual network/docker/systemd/subprocess mutation. 예정 명령: `python3 -m unittest discover -s tests/unit -p 'test_legacy*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_legacy*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -v`, `python3 tests/test_lane_registry.py`, `python3 tests/test_boxmem.py`, `python3 tests/test_patch_yarn.py`, `python3 tests/test_patch_kv.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py` (각 timeout 120s; 실제 기존 시험 소스/환경 확인 후 안전한 격리 조건에서만 실행); `python3 tools/platform_ci.py --syntax --base <verified-base-sha>` (치환). 기대 rc=0, 모든 지정 variant, 22/29/8 및 9/9, spy=0; 실제 case count/환경/명령/exit/SHA/skip/fail 기록. 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 7. 위험·수용·재개
SA01-F16/F25 → LG-03/04 및 RC-07/10, EA-05/12, SA04-F10/F14 → manifest/identity 및 LG-04/05; SA02-F01/F03/F05, SA05, SA09 관련 권한/관측은 원래 책임 유지. SA08-F05 기존 CLOSED/PASS_SOURCE_ONLY 보존, 나머지 위험 REVIEW/NOT_RUN 유지. [권리 게이트](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [차단 판정](../../../audits/P0.8-BLOCKER-DISPOSITION.md) 및 R01/R05/I01/I02/D02/D05/B01/B03/B08/R09/B02 G7 유지. [보존 상태](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [갱신 경계](../../P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md). R01 기존 MIT/NOTICE 보존; 신규 upstream source 포팅 미승인. 실제 model/image 권리/복원/운영 승인 별도.
Child 소스 수용: LG-01~05 및 관련 RC/EA 핵심 필수 검사 PASS/상세 이관, exact head platform-ci, no unexpected legacy diff/side effect, 권한/충돌/검토 조건 충족. P08-C02/C03 actual dispatch/prepare resolution은 후속 담당; 현재 설계로 위험 해결 승격 금지. 실패 시 fail-closed, 기존 service/installer/client/identity 유지, owned source 변경만 non-force revert. [Git](../../../workflow/GIT-WORKFLOW.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [자율 판단](../../../workflow/AUTONOMOUS-DEVELOPMENT.md).
계획 당시 기록: 입력 고정 SHA 원문 정적 대조 22/29/9/9 및 기존 8 CA 지도. JS 정적 검사 범위이지 제품 시험 PASS 아님. 실제 구현/fixture/시험 NOT_RUN. P0.8-5.1 부분 C, 다음 P1.4 상세 계획 및 P1 상위 29 그룹/10연산/9 모듈/4 child 정합성 수용. P1.3 실제 체크박스 전체 미체크.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 계승 기반 재평가 선행 (2026-12-18)
[5R](../P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)에서 기존 lane_registry.py/launcher/installer/systemd와 Recipe/Plugin의 실제 기능 및 중복·연결을 대조하여 22/29/CA01~08 호환 보강을 정한다. 단순 선언 보존은 원본 기능 연결 완료가 아니다. 기존 수용 및 보류·권리 불변, P1.2 통합/READY 후만 착수.

### 5R-2A 구체 인계 (계획, 기존 TODO 유지)
[계승 연결 및 대표 CA별 수용/회귀](../P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md) 3절을 착수 시 적용. 실제 기존 lane_registry/recipes/profile/registry pure helper를 우선 재사용하고 중복 builtin/target 원장 금지. 기존 두 fixture 및 22/29/8/9 유지, 조건부 CA01 합성 mapping, CA03 audio·CA04~08 read-only/typed unsupported 및 기존 회귀. P1.2 exact 통합/판정 후 실제 착수; 원 LG/RC/EA·권리 및 관리 경로 기본 비활성 불변.

2026-12-19 체크 1 실제 착수·검증 완료: [착수 근거](START-READINESS.md), PR #12 Draft, 1/6, exact CI 50413333895 SUCCESS. 다음 체크 2 한정 READY(마감 문서 exact CI/최신 delta 확인 후).

2026-12-19 체크 2 DONE / 2/6, CI 50418856195 SUCCESS, 165 methods. [구현·검증 근거](../../../evidence/P1.3/2026-12-19-LEGACY-CATALOG.md). 다음 체크 3 profile/alias/target resolver 및 strict synthetic provider 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후).

2026-12-19 체크 3 마감: P1.3 3/6 / PR #12 Draft. 구현 head aad1aaf96be4c6a674ad125d166a96941780e2b9, tree abd647f26017d2a1e212f1cae4778913665bfc46, [CI 50421809311](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50421809311) SUCCESS; policy job 155573708425 step 3~15 SUCCESS. 실제 checkout a6363d112f24dd9d058976d7d06194c08e096a7f tree 및 두 부모 exact; Recipe 58/Engine 56/교차 14/Legacy unit 31/Legacy contract 9/boxmem 15 = 183 methods OK, SA08-F05 guard PASS. 다음 체크 4 read-only observation projection 및 P08-C02/C03 fallback/note/identity 부정 시험 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후). P9 NOT_RUN / 운영 NOT_CERTIFIED. [체크 3 근거](../../../evidence/P1.3/2026-12-19-LEGACY-PROFILE-PROVIDER.md).

2026-12-19 체크 4 구현 제출: 체크 4 read-only observation projection 및 LG-05 대표 13개 로컬 PASS / exact PR CI PENDING (3/6 유지). 다음 exact CI 및 체크 4 마감; 체크 5 보류. 선행 마감 head 7a04df7c1692da034ac82b6902df22501adda7ed, [CI 50426289555](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50426289555) SUCCESS, 183 methods, tree exact. 기존 실행 경로·권리·FAIL/운영 미검증 유지. [체크 4 근거](../../../evidence/P1.3/2026-12-19-LEGACY-OBSERVATION.md).

2026-12-19 체크 4 DONE(합성 관측 범위), P1.3 4/6, PR #12 Draft; CI 50449081535 SUCCESS, 196 methods. 다음 체크 5 LG-01~05 및 관련 RC/EA 필수 기존 회귀·diff/no-effect·P9 원 명세 이관 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후). [근거](../../../evidence/P1.3/2026-12-19-LEGACY-OBSERVATION.md).

2026-12-19 체크 5 교차 계약 3개 추가·로컬 관련 184 methods PASS, 기존 35 Lane Registry method 경량 CI 추가, exact PR CI PENDING(4/6 유지). 다음 CI/기존 회귀 판정 및 P9 이관 등록. [근거](../../../evidence/P1.3/2026-12-19-LEGACY-REGRESSION.md).

2026-12-19 **체크 5 DONE(필수 회귀/이관 범위), CI 50450965294 SUCCESS(주요 234 methods), LG-01~05 47 variants(P9.1 33/P9.2 14) 등록, P9 NOT_RUN. 다음 체크 6 최종 SA/수용 검토 한정 READY(마감 head exact CI 확인 후). P1.3 5/6**, PR #12 Draft. 구현 head `11d9018b2ee7d209a862bd0b21e16bced969ec7e`, tree `425244730696488bba53599702caa9e09b238237`, [CI 50450965294](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50450965294) SUCCESS; policy job 155668773702 step 3~16 SUCCESS. 실제 checkout `47244e99c2a6b2c85ee60264443f0be0ce8d1ac9`, tree 및 develop/head 부모 exact. [회귀 근거](../../../evidence/P1.3/2026-12-19-LEGACY-REGRESSION.md), [P9/소비 인계](TRANSFER-AND-CONSUMER-HANDOFF.md). 체크 6 전 source acceptance/Merge 금지. 마감 문서/원장 head exact CI 대기.

2026-12-19 **P1.3 산출물 DONE 6/6, SOURCE_VERIFIED + TEST_DEFERRED, PR #12 최종 gate 대기. 체크 5 마감 head 534dd2da7598d59a32da618740e7f34a10f5d6e8 / CI 50451501706 SUCCESS(주요 234 methods).** 평가 head `534dd2da7598d59a32da618740e7f34a10f5d6e8`, tree `8d29863993103a685657c0fa35075d35faff695c`, [CI 50451501706](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451501706) SUCCESS, policy job 155670466709, 실제 checkout `0f4439ee56db2c3eea4397fc56706a89915336e0`, tree 및 develop/head 부모 exact. [최종 평가](FINAL-EVALUATION.md), [SA 소스 검토](../../../evidence/P1.3/2026-12-19-SOURCE-REVIEW.md). 체크 6 산출물 완료; 이 최종 문서 포함 exact head CI/검토/충돌 조건 충족 후 non-force merge 및 develop SHA/CI 확인. P1.4 조건부 READY, 아직 branch/PR 생성·구현 없음.

2026-12-19 **실제 통합 확인:** P1.3 DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #12 MERGED, 최종 head fec034cf05ad341af7fe6a6a51fa7b45b8273e34 / [PR CI 50451866306](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451866306) SUCCESS, develop e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5, tree 43a34cc7fd20f1d6b3cd0e0856f92295c6521e04, [push CI 50451962177](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451962177) SUCCESS(주요 234 + 별도 34 unittest methods, SA08-F05 guard PASS). 실제 checkout/부모 exact. P1.4 PR #13 Draft 준비. 기존 체크 6 판정 및 P9/권리/운영 제한 불변.
