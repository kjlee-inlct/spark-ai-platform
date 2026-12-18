# P1.3 — 착수 입력 확인 및 원본 계승 판단

2026-12-19 KST / SOURCE_ONLY. P1.2 DONE 6/6, SOURCE_VERIFIED + TEST_DEFERRED, PR #11 MERGED; 최종 head accc5bd10cc4100ffc3a0593aa4fee57a2cc028a / PR CI 50411422802 SUCCESS; develop 103a56670a436a339d0247bfe6af5f758fbdd4b0 / push CI 50411576964 SUCCESS (58 Recipe + 56 Engine + 14 교차 계약 = 128 methods). [PR #11](https://github.com/kjlee-inlct/spark-ai-platform/pull/11), [통합 CI](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50411576964), [P1.2 최종 평가](../P1.2-engine-contract/FINAL-EVALUATION.md). 실제 merge commit 두 부모 `7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c` → `accc5bd10cc4100ffc3a0593aa4fee57a2cc028a`, tree `e9ce55994223473c392eca356cfe4b6a83967ad2` (종료 head 동일), develop ref 및 CI 실제 checkout `103a56670a436a339d0247bfe6af5f758fbdd4b0` 일치. policy job 155539066786 step 3~12 SUCCESS; 실제 log 58 tests (0.245s), 56 (0.218s), 14 (0.216s), OK, SA08-F05 15 refusal cases/valid ref/omitted revision OK; 조건부 history-evidence/p03-runner-probe skipped. 기존 P1.2 12 EA/110, P1.1 11 RC/64 및 과거 실패 보존. 실제 P9 전체 NOT_RUN/전체 CPU SKIPPED_BY_POLICY/운영 NOT_CERTIFIED.

## 1. 입력·고정 원본·참고 delta

- P0.8 통합/READY, P1.1·1.2 수용·통합 완료; 기존 `upstream/alzeo-baseline`은 d4d82c196e378133670f1c8825537845974c0ce5 일치. 현재 project tree `e9ce55994223473c392eca356cfe4b6a83967ad2`, recursive 1,453 entries, truncated=false. [기존 계획](implement_plan.md), [원본 근거](SOURCE-REFERENCES.md), [정확 source/회귀 pin 대조](START-READINESS-SOURCE-PINS.md). P1.3 계획 9/9 현재 blob 일치; 직접 원문 구간 및 실제 기존 함수/선행 계약 재조회. 예정 core/compatibility, tests/fixtures/p1/legacy 및 신규 test_legacy*.py 아직 없음.
- [직전 5R 상세](../P1.2-engine-contract/SOURCE-FIRST-5R1A-LANE-INVENTORY.md), [caller 경계](../P1.2-engine-contract/SOURCE-FIRST-5R1B3-CALLER-BOUNDARIES.md), [참고 비교](../P1.2-engine-contract/SOURCE-FIRST-5R1C-REFERENCE-ADOPTION.md), [P1.3/1.4 인계](../P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md) 재사용. 실제 변경만 추가 재검토.
- R-01 main 새 관측 `29a2c976035821a37375cc1d2d5e3a07f80fcca8` (직전 `9255180436e10c7d47d8da339d9e6f0e18f6e9c7`, ahead 1/behind 0, 1 path README, +10/-0); [비교](https://github.com/hasso5703/alzeo/compare/9255180436e10c7d47d8da339d9e6f0e18f6e9c7...29a2c976035821a37375cc1d2d5e3a07f80fcca8), [README L83~91](https://github.com/hasso5703/alzeo/blob/29a2c976035821a37375cc1d2d5e3a07f80fcca8/README.md#L83-L91) blob 73bc2ec6ca23d02233aff442901984c0d57cc62b (이전 5ef2999c59f300d3a417b708d0565f7b2e968493). 차기 Mistral 5 Nano(개발 중)/Muse Glimmer 1.5(계획) 언급뿐이며 신규 구현·권리·성능 증거 아님. F01/F03 신규 포팅 NONE/DEFER; 기존 최신 ds4 포함 23/30은 현 project 22/29와 분리, 새 upstream 계승/보존/승인/실제 검증 없음. 이후 해당 기능·source·rights/보존 근거 있을 때 재평가. [5R 기존 delta](../P1.2-engine-contract/UPSTREAM-DELTA-2026-12-18.md), [갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md), [보존](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md).
- R-02 main `6062680394b43e487a175c55c877350929fad2b6` 동일, 5R-1C의 runners.py native discovery/flags 및 registry/recipe 후보만 참고; 기존 load/prepare/renderer와 중복 runtime/외부 registry 추가 금지. R-03 main HTTP 404 UNKNOWN, 삭제·권리 부재로 추정 금지. G7/B02 및 기존 권리/보존 제한, 참고 원문 복사/포팅 금지 유지.

## 2. 현재 정적 대조(검증 수준: 원문)

고정 원문 텍스트를 Python stdlib `ast.parse` / 지정 assignment `ast.literal_eval` (LANES 내부 TEXT_PORT만 지정 상수 치환) 및 switch/installer allowlist 문자열 추출로 대조. 제품 module import/실행, shell 실행/호출 없음. source pins와 원문이 기준이며 이 임시 검토는 실제 신규 parser/제품 시험을 대신하지 않는다.

| 항목 | 결과 |
|---|---|
| LANES 순서, targets flattened | 22 Lane, 29 고유 target; boxmem.LANES/TARGETS 및 switch allowlist 순서 포함 EXACT |
| root MODEL_CHOICE vs recipes.BUILTIN_IDS | 9/9 순서 EXACT, bare switch no choice와 install default stock 별개 |
| CA01~08 | 5/6/2/2/3/2/1/1 (22), GPU switch 18 / GPU OCR side 1 / CPU side 3 |
| 64 정책 | fits_64 27b/nemotron/speech, heavy_64 fp8/uncensored-fp8, boxmem EXACT |
| 선언 필드 | 13개: b12x, engine, fits_64, flags, heavy_64, installer, kind, ports, provider, served, targets, title, unit; 원본 순서/tuple/None/flags=False 보존 |
| 외부 latest R-01 | 23 Lane, 30 target, 신규 deepseek-v41; 기존 22 row field values 전체 EXACT. 동등 선언이지 실제 실행 호환 아님. 별도 ds4 후보 유지 |

## 3. 기능별 판단·최소 변경 경계 (F01/F03, LG/RC/EA)

| 기존 실제 원본/함수 및 caller | 결정 및 P1.3 제한 |
|---|---|
| lanes/lane_registry.py L17~204, lanes()/targets() L207~214; boxmem.py L45~112; 기존 tests/test_lane_registry.py L886~927/1871~1904, test_boxmem.py L54~118; switch-model.sh L79~122 / install.sh L314~326 | KEEP/REUSE 선언·순서·target·설치 ID와 pure filter/map 의미. 원본 읽어서 immutable projection만 NEW(신뢰 경계: 임의 Python import/exec/eval 없는 bounded AST/주입). 별도 정적 제품용 registry/builtin 복제 금지. 독립 golden은 test only. 원본 선언/호출 소스 수정 없음. CA (engine + kind)와 execution group은 원본 field 의미를 보존한 typed projection; text-port 선언 ≠ 실제 port/ownership. |
| dashboard/recipes.py L152~350 parse_assignments/profile_from_text/builtin/builtins, L351~445 context_mode_of/validate, L446~516 drift/presence; registry.py L124~258 parse_pins/snapshot_complete/gguf_complete | REUSE 의미와 호출 가능한 순수 helper 우선 검토. profile_from_text는 SGLang 고정·unknown flags 생략, context_mode_of는 1m/native 이분법, tag/default/raw env 등 strict 검증과 다름. 직접 dashboard/I/O/legacy parser import가 trusted boundary를 넘으면 source-reader/typed translation 최소 분리; v1 schema/hash/format 약화 금지. P1.3 projection은 별도 synthetic exact candidate만; 기존 27b/flash native/1m/64/unknown, flash-unsloth Q4/-iq3 pin/alias 구분. actual pin/representation absent→UNKNOWN/BLOCKED, unsupported family/kind→UNSUPPORTED. |
| lanes/prepare-lane.sh L38~157/270~308; switch-model.sh L665~727/952~997/2267~2317; dashboard/static/js/base.js L1325~1464; cockpit ACTIONS/job L5601~5748/9088~9151 | KEEP 기존 install/switch/prepare/client/unit 제어권 및 실제 경로. prepare/fetch/client/pending은 읽기 전용 operation 아님. 기존 UI action flow는 durable single Runtime authority 아님. 신규 managed path default disabled, 자동 legacy fallback 없음. 실제 migration/rollback P3/P8. |
| cockpit.py L1778~1788 embed_port, L4801~4831 lane_prepared, L4887~4950 pending_stale/pending_units/pending_target; lifecycle.py L239~242/347~351 boot log | KEEP 표시·실행 원본, EXTEND typed read-only observation projection에만. fallback port는 관측 배제, unit/empty/damaged note/base/timeout/stale/owner mismatch 및 pending/boot/health/generation 각각 구분; lane_prepared의 Docker inspect 호출을 관측으로 wrapping 금지. P08-C02/C03 실제 해소는 P3/P7/P8. typed UNKNOWN/INVALID/STALE, actual READY/stop/route 부여 금지. |
| CA01~08 | 기존 CA01의 27b/flash 별도 synthetic mapping 후보는 완료된 5C 덕분에 검토 가능(실제 SGLang 지원 아님). CA02 flash-local, CA03 flash-unsloth와 -iq3 distinct synthetic candidate. CA03 transcribe 및 CA04~08 native/nontext/composite는 선언+read-only typed unsupported/unknown; LG-02/05 및 기존 CA별 회귀. 2-port OCR/speech member identity, non-text token probe 금지. |

## 4. 선행 실제 API와 신규 경계

[RECIPE](../../../contracts/RECIPE.md), [ENGINE](../../../contracts/ENGINE.md), [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [P1.2 소비 계약](../P1.2-engine-contract/TRANSFER-AND-CONSUMER-HANDOFF.md), [LEGACY 인터페이스](LEGACY-INTERFACES.md). 새 타입은 stdlib frozen dataclass/tuple. core는 concrete adapter/legacy dashboard runtime import 금지.
- `core.contracts.recipe_provider.RecipeProvider.resolve(alias)/get_by_digest(digest)`는 exact read-only Result[ValidatedRecipe] port. plan의 별도 target/profile selector에서 explicit 후보 판단; 단일 alias/digest 매핑만 반환, ambiguity/missing typed no value. 실제 legacy declaration과 synthetic mapping 분리. parse_recipe/ValidationPolicy/ExtensionValidators/ArtifactFormatRegistry, verify_artifacts 및 exact revision guard 재사용.
- trusted composition의 `PluginCatalog.resolve(descriptor, include_experimental=...)` 및 `new_recipe_validators`와 exact family/adapter version/schema/digest; 역사 parser는 새 admission이 아님. `sglang-synthetic`과 자체 format/optional profile는 명시 synthetic policy 및 exact selector(v1 ACTIVE, v2 EXPERIMENTAL은 별도 opt-in)로 선별, 기존 actual 'sglang' declaration 대체 금지. P1.2 3 fixture/기존 원장 유지.
- `EngineAdapter` 10연산 및 `ExpectedIdentity`/Observation/SampleTime/Deadline/PlanScope.SYNTHETIC 및 exact byte check. actual owner/Generation 증거 없는 선언이나 display fallback을 관측/plan/READY/real execution로 승격하지 않는다. P1.3은 주입 fake reader 및 합성 plan까지; 실제 authority P3/registry P5.

## 5. 권리·안전·검증 계획

[SA-03](../../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md), [SA-07](../../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md), [SA-11](../../../audits/source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md), [F01/F03](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [P1 위험](../../P0.7-p1-scope/P1-GATES-AND-RISKS.md), [G1~G8](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md). SA01-F16/F25·SA04-F10/F14 기존 REVIEW/NOT_RUN 및 SA08-F05 한정 CLOSED/PASS_SOURCE_ONLY 보존. 기존 87 REVIEW/NOT_RUN, R-01 R01 MIT/NOTICE 계승만, I01/I02 독립, R05/D02/D05/B01/B03/B08, R-03 UNKNOWN/G7/B02 및 ds4 DEFER 유지; 실제 외부 source/asset 채택/복사/실기 승인 없음.
- 원 LG-01~05, 관련 RC-07/10·EA-05/12, P1.4 LG-06 및 원 29 그룹/CA별 5R 추가 variant/실패 이력 보존. 다음 체크 2에서 실제 독립 golden 및 bounded parser/duplicate/malformed/unknown/order/CA/field/target negative, 기존 lane_registry/boxmem/layout 등 변경 관련 필수 회귀 안전 격리 판정·실행/기록. 체크 3~5에서 관련 최소 검사 및 상세 P9.1/2 이관, 기존 64 RC/110 EA 원장 덮어쓰기 금지. 기존 테스트 파일 존재/핀은 별도 목록, 실제 외부 시험/기존 실기 테스트의 안전 격리 및 전체 실행 보장 아님.
- 제품 source/fixture/test/Workflow는 이번 체크 변경 없음. actual execution/install/prepare/engine/download/service/운영/삭제/배포 금지. 원본 경로 불변; 실패 시 소유 변경만 non-force revert, 기존 이력 보존.

## 6. 착수 판정 및 다음 단계

READY — 체크 1 입력 확인 완료(1/6). 최신 develop `103a56670a436a339d0247bfe6af5f758fbdd4b0`, 열린 PR 없음, 예약 branch matching-ref 없음 및 과거/현재 exact head PR 검색 없음 확인 후 `refactor/p1.3-lane-adapters` 생성. 착수 문서 commit 후 Draft PR 생성, exact CI 후 체크 2 진행. 실제 신규 legacy 구현/fixture/test NOT_RUN. 다음 **immutable declaration reader/CA map/target index, source provenance 및 독립 golden inventory**. 실제 신규 source를 별도 무단 registry/실행 경로로 만들지 않으며 P1.3 외 Task 착수 금지.

## 7. 실제 PR 생성 및 착수 CI

PR #12 Draft, 착수 head 294b3d21a09cf2b4d5f4c6b004cde291fd401f7f, tree a7af806df42fd206522c433cdf74ca035c8cf591, [CI 50413333895](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50413333895) SUCCESS, policy job 155545016222 step 3~12 SUCCESS; 실제 checkout a0d6b82860d42af4b54f852fa8d454257ee2d518 tree 일치, 128 methods(58/56/14), SA08-F05 guard PASS. 19 Markdown 변경, 삭제 0, 이력 원문 2/2 blob exact. 다음 체크 2 한정 READY(마감 문서 exact CI 및 최신 delta 확인 후). 실제 CI Recipe 58 tests (0.335s), Engine 56 (0.273s), 교차 계약 14 (0.259s), OK. 조건부 history-evidence/p03-runner-probe skipped. [PR #12](https://github.com/kjlee-inlct/spark-ai-platform/pull/12). 체크 1 DONE 1/6, 제품/fixture/test/Workflow 신규 변경 없음. 이 마감 문서 commit 의 exact CI는 push 후 원격 확인.
