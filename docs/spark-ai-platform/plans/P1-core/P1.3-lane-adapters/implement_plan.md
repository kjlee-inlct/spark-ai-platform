# P1.3 — Legacy Lane Adapter 및 호환성

상태 TODO / P0.8-5.1 부분 C 계획, 실제 구현 NOT_RUN. Parent P1; P1.2 수용·통합 및 P0.8 종료/READY 선행. SOURCE_ONLY. 입력 d8d390adbb4f73793e50f34d04d9cb13e14b03a3, PR #9 Draft, platform-ci 49658244071 SUCCESS. 예약 branch refactor/p1.3-lane-adapters, PR 제목 [P1.3] refactor: 기존 Lane Adapter, base develop; 실제 선행 P1.2 PR 번호/통합 SHA는 착수 시 확인. 신규 구현 branch/PR 미생성.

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
Python 3.12 stdlib, frozen dataclass/tuple, P1.1 Result/ValidatedRecipe/RecipeProvider 및 P1.2 EngineDescriptor/ExpectedIdentity/Observation 공통 타입을 실제 선행 구현과 대조한다. 구체 signature/enum은 계획 제안; 후속 소비 요구와 P0.8-6/7에서 검토. 신규 core가 기존 shell/cockpit runtime/registry DB를 import하지 않도록 source reader를 composition에서 주입.
- LegacyLaneDescriptor(lane_id, unit, installer, flags, engine_family, kind, adapter_group, execution_group, b12x, targets, heavy_64, served, provider, declared_ports, fits_64, title, source_sha, source_blob). 원본 선언의 순서/None 보존, immutable snapshot.
- LegacyCatalog(lanes tuple, target_index, provenance) 및 load_catalog(source: DeclarationReader) -> Result[LegacyCatalog]. 고정 source의 LANES 및 TEXT_PORT를 제한된 AST literal evaluator로 읽는 독립 경로 후보: top-level 지정 assignment만, dict/tuple/str/int/bool/None 및 명시 TEXT_PORT 이름 허용; import/exec/eval/call/attribute/comprehension 실행 금지; duplicate dict/target 검출 후 실패, malformed/unavailable은 UNKNOWN/INVALID. 파일 길이·depth 제한은 P1.1 공통 기준 활용. 실제 checkout에서 source blob과 독립 golden inventory를 비교. 기존 registry module은 수정하지 않음. 실제 제품 read-only 주입 연결은 후속 composition까지 비활성.
- resolve_target(target: str, catalog) -> Result[LegacyTargetDescriptor]; exact case-sensitive public switch target만, lane_id와 target namespace 별도. 미등록/empty 거부; no implicit stock/default. resolve_alias(alias, explicit_target=None) -> Result[CandidateIdentity]에서 복수 target/같은 served name은 AMBIGUOUS(공통 INVALID 또는 UNKNOWN + reason), explicit target/profile/pin 없이 임의 선택 금지. alias, target, recipe_digest는 별도.
- LegacyProfile(context_mode, memory_class, selection_kind, context_tokens, concurrency, source, completeness), context_mode NATIVE/ONE_M/CLASS_64/UNKNOWN, selection_kind EXPLICIT/LEGACY_DEFAULT/UNSPECIFIED. root bare switch는 target 없음(usage, no switch); install default stock은 installer의 명시 규칙, 공통 resolver fallback 아님. 기존 recipe에서 context_length 생략은 native 의미 보존; explicit null/zero/invalid 및 읽기 실패는 native로 강제하지 않음. 1m는 기존 lane별 template/옵션과 실제 범위 확인, 단순 token 값만으로 전체 engine profile 판정 금지. 64GB는 기존 profile/class/target 제한이며 physical capacity 아님. flash-unsloth default iq3와 명시 flash-unsloth Q4 target 분리; 실제 source default는 pinned input에 연결, 다른 default로 silent fallback 금지.
- LegacyRecipeProvider(RecipeProvider): resolve(alias) 및 get_by_digest(digest)는 immutable fixture map에서만 조회. flash-local/flash-unsloth(-iq3) 관련 synthetic recipe는 P1.1/1.2 strict validation, exact engine/model/quant/revision/profile/artifact, no real pin substitution. 기존 manifest 불완전/actual unverified → UNKNOWN/BLOCKED, 미구현 family/kind/target → UNSUPPORTED. 두 fixture가 22 Lane 지원을 뜻하지 않으며 provider write/activate/refresh network 없음. P5 durable registry가 동일 port를 제공하고 P3/P4가 읽기 전용 소비.
- LegacyObservationReader.read(lane, expected, deadline) -> Result[LegacySnapshot]; injected fake evidence only. declared_ports 및 display_ports 별도, observed endpoints는 identity/source/time/generation과 결합한 PortEvidence(value, state, provenance, freshness). DISPLAY_FALLBACK은 UI 표시 전용, observed UNKNOWN 유지. unit 부재/permission/error, empty flag, 두 주석/override/drop-in 우선순위 모호, multiple port, stale/owner mismatch, invalid range → typed UNKNOWN/INVALID/STALE, actual route/stop 불가. 제한된 parser는 literal 선언만 분석하고 shell 실행/expansion 금지. verified effective systemd configuration 및 actual socket identity는 P3/P7 책임.
- LegacySnapshot(installed, prepared, desired, boot_enabled, pending, process_presence, health, generation, observed_endpoints, identity, source, time) 각 상태 별도 typed PRESENT/ABSENT/UNKNOWN 또는 명시 domain state; no note/empty/damaged/partial prepare 및 mismatched generation 구분. active process/TCP/health/old log/declared port만으로 READY/owner 판정 금지; serving generation은 P3 authority만. raw note/path/secret 원문 저장 금지.
- compatibility facade는 read-only query/translation만. 기존 CD01~12(install/switch/prepare/foreground/proof/systemd 등)의 부작용 호출을 wrapping하여 observe로 이름만 바꾸지 않는다. no execute/mutate method, 관리 경로 default disabled; 실제 migration MG02~08 및 승인 별도. P08-C02/C03은 P3/P7/P8에서 추가 검증 전 해소 선언 금지.

## 5. 예정 파일 및 구현 순서
repo-relative 예정 경로(신규 파일 미생성).
| 구분 | 경로 / 책임 |
|---|---|
| 신규 | core / compatibility / __init__.py, legacy_catalog.py — declaration reader, immutable projection 및 CA map |
| 신규 | core / compatibility / legacy_profiles.py — target/profile/alias 분리와 pin guard |
| 신규 | core / compatibility / legacy_provider.py — RecipeProvider, 합성 immutable lookup |
| 신규 | core / compatibility / legacy_observation.py — injected state/port/identity/error projection |
| 신규 | tests / fixtures / p1 / legacy/ — source-bound golden inventory 및 자체 작성 fake note/unit/observation, 실제 secrets 없음 |
| 신규 | tests / unit / test_legacy_catalog.py, test_legacy_profiles.py, test_legacy_observation.py |
| 신규 | tests / contract / test_legacy_provider_contract.py, test_legacy_compatibility.py |
| 기존 확인 | lanes / lane_registry.py, boxmem.py, switch-model.sh, install.sh, dashboard / recipes.py, cockpit.py, lifecycle.py — 변경 없는 호환 baseline |
| 기존 회귀 | tests / test_lane_registry.py, test_boxmem.py, test_patch_yarn.py, test_patch_kv.py, test_layout.py; 검사 변경은 실제 필요 근거가 있을 때만, P1.1/1.2 root package 허용 상태 재확인 |
| 문서 | SA-03/07/11 상세·Lane/CA/CD 지도 변경 근거, task/plan/CURRENT/status/log/라우팅/인계 |
- [ ] 선행 P1.2 실제 통합/CI 및 P1.1/1.2 타입·권리/SA/F01/F03, 최신 source pins/delta 확인. 기존 22/29/8 기준에서 변경이 있으면 원인·영향 기록, 기준을 silent overwrite하지 않음.
- [ ] immutable declaration reader/CA map/target index, source provenance 및 독립 golden inventory 작성.
- [ ] profile/alias/target resolver, P1.1/1.2 strict synthetic provider 및 typed unsupported/unknown 경계 구현.
- [ ] read-only observation projection 및 P08-C02/C03 fallback/note/identity 부정 시험 구현.
- [ ] LG-01~05 전체 variant, RC-07/10 및 EA-05/12 관련 회귀·기존 registry/boxmem/layout/명시 revision 검사, diff/no-side-effect 검토.
- [ ] SA 마감 및 실제 증거/실패/미완료 기록, 동일 PR 최종 head에서 task/plan/status/CURRENT/log/라우팅/인계 갱신. 필수 CI/검토/충돌 충족 시 non-force merge, develop SHA/CI 확인 후 P1.4.

## 6. 시험 계획 (전부 NOT_RUN)
기존 [LG 명세](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md)의 그룹 및 variant 유지.
| ID | 입력/기대 결과 |
|---|---|
| LG-01 | 22/29/8 exact ordered map 및 각 field, source/blob·독립 golden 비교; duplicate/missing/rename/unknown field/malformed AST/reader error 명시 실패; 64 flags 및 alias/provider None 보존 |
| LG-02 | 18 GPU switch/1 GPU OCR/3 CPU side, non-text kind 및 별도 ports, side-service target 없음; 실제 GPU 병행/자원 승인 없음 |
| LG-03 | root 9/builtin 9 vs total 29, native 생략/default stock(install only)/bare switch no target/1m/64/forced class/FP8 heavy exclusion/iq3 default 및 explicit Q4 구분; malformed/unknown profile 거부 |
| LG-04 | flash-local 및 flash-unsloth/-iq3 distinct synthetic recipe/digest/typed argv/quant/draft/manifest, explicit revision missing/dangling/alias ambiguity/wrong digest 및 cross-family mismatch; no fallback/write/actual launch |
| LG-05 | boot/installed/prepared/pending/desired/process/health/generation 각각 조합; missing/empty/damaged note, unit unavailable/malformed/empty port/comment/drop-in/multiple/invalid/stale, declared/display fallback ≠ observed endpoint, old generation not ready; real execution/write/network/secret spy 0, legacy default unchanged |
관련 RC-07/10, EA-05/12 재실행, LG-06 및 전체 29 그룹은 P1.4 책임. repo root isolated CPU checkout, Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, tempfile/fake source reader/observation, no actual network/docker/systemd/subprocess mutation. 예정 명령: `python3 -m unittest discover -s tests/unit -p 'test_legacy*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_legacy*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -v`, `python3 tests/test_lane_registry.py`, `python3 tests/test_boxmem.py`, `python3 tests/test_patch_yarn.py`, `python3 tests/test_patch_kv.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py` (각 timeout 120s; 실제 기존 시험 소스/환경 확인 후 안전한 격리 조건에서만 실행); `python3 tools/platform_ci.py --syntax --base <verified-base-sha>` (치환). 기대 rc=0, 모든 지정 variant, 22/29/8 및 9/9, spy=0; 실제 case count/환경/명령/exit/SHA/skip/fail 기록. 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 7. 위험·수용·재개
SA01-F16/F25 → LG-03/04 및 RC-07/10, EA-05/12, SA04-F10/F14 → manifest/identity 및 LG-04/05; SA02-F01/F03/F05, SA05, SA09 관련 권한/관측은 원래 책임 유지. SA08-F05 기존 CLOSED/PASS_SOURCE_ONLY 보존, 나머지 위험 REVIEW/NOT_RUN 유지. [권리 게이트](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [차단 판정](../../../audits/P0.8-BLOCKER-DISPOSITION.md) 및 R01/R05/I01/I02/D02/D05/B01/B03/B08/R09/B02 G7 유지. [보존 상태](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [갱신 경계](../../P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md). R01 기존 MIT/NOTICE 보존; 신규 upstream source 포팅 미승인. 실제 model/image 권리/복원/운영 승인 별도.
Child 수용: LG-01~05 및 관련 RC/EA와 기존 회귀 PASS, exact head platform-ci, no unexpected legacy diff/side effect, 권한/충돌/검토 조건 충족. P08-C02/C03 actual dispatch/prepare resolution은 후속 담당; 현재 설계로 위험 해결 승격 금지. 실패 시 fail-closed, 기존 service/installer/client/identity 유지, owned source 변경만 non-force revert. [Git](../../../workflow/GIT-WORKFLOW.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [자율 판단](../../../workflow/AUTONOMOUS-DEVELOPMENT.md).
계획 증거: 입력 고정 SHA 원문 정적 대조 22/29/9/9 및 기존 8 CA 지도. JS 정적 검사 범위이지 제품 시험 PASS 아님. 실제 구현/fixture/시험 NOT_RUN. P0.8-5.1 부분 C, 다음 P1.4 상세 계획 및 P1 상위 29 그룹/10연산/9 모듈/4 child 정합성 수용. P1.3 실제 체크박스 전체 미체크.
