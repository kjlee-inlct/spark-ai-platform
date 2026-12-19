# P1.3 체크 3 — Profile·Alias·Target Resolver 및 합성 RecipeProvider

상태 IMPLEMENTED / 로컬 핵심 시험 PASS / exact PR CI PENDING. 입력 head d1dc2ba5cb9e9fa17b85d57f6bb7b488f3dbbb92, tree 09ab6c5ca7970a8bb731d6dd790fa9c275b2812c, [마감 CI 50419043652](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50419043652) SUCCESS(165 methods, 실제 checkout 4fcb82244a51f57691aa9a4e465da5f2f267fdfa tree exact). develop 103a56670a436a339d0247bfe6af5f758fbdd4b0, PR #12 Draft. [계획](../../plans/P1-core/P1.3-lane-adapters/implement_plan.md), [인터페이스](../../plans/P1-core/P1.3-lane-adapters/LEGACY-INTERFACES.md), [체크2](2026-12-19-LEGACY-CATALOG.md), [5R-2A](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md). SOURCE_ONLY.

## 계승 확인 및 설계 근거
- 9/9 기준 pin SAME_BLOB 및 착수 pin 표의 48개 행(중복 포함, 전체 대조) 동일. 현재 R-01 29a2c976035821a37375cc1d2d5e3a07f80fcca8 README-only, R-02 6062680394b43e487a175c55c877350929fad2b6 동일, R-03 404 UNKNOWN/G7/B02. ds4 및 신규 upstream 포팅 DEFER/NONE. 원본 제품/권리 변경 없음.
- [레거시 recipe](../../../../dashboard/recipes.py) L182~210 profile_from_text 및 L242~275 builtin, L351~355 context_mode_of, L358~424 validate: 일반 UI 비교에서 flag 추출/placeholder 허용 및 context 수치/없음 분류. UI 동작 보존. strict 경계에서는 None/읽기 실패와 native 생략을 구분하고 명시 mode/source를 요구하므로 숫자 기준 context_mode_of 재사용은 부적합. [registry.py](../../../../dashboard/registry.py) L124 parse_pins, L185 snapshot_complete, L248 gguf_complete는 실제 snapshot/path 확인 또는 일반 pin 해석 흐름; 관리 provider는 fs 읽기/추측 없이 독립 strict parser, P1.1 manifest 확인을 재사용. 실제 registry/installer/switch/GUI 수정 없음.
- [profile-pins.json](../../../../tests/fixtures/p1/legacy/profile-pins.json) 7개 원문 Git blob 고정 및 로컬 git hash-object 대조: root install.sh L314~326 (stock 및 9 target), 27B native/1m/64 template의 literal context/concurrency L73/L62,72/L77, Flash launcher L133, flash-local installer L112/L405~430, flash-unsloth installer L128/L178/L199/L222/L232/L234~257/L311~335. all EXACT. 원본 helper 실행 없음. profile 원문 경로 pin과 commit/blob을 Catalog 기준 commit에 결합; trusted composition이 commit/path 증명 책임, 제품은 bytes/blob 및 제한 literal만 대조. pin 변경은 STALE. 원본의 runtime fallback·shell 변수 expansion을 재현하지 않는다.

## 선언 projection 및 합성 범위
| 입력 | 선언 context/동시성(실행/속도/용량 아님) |
|---|---|
| 27b native / 1m / 64 | context 생략/1,010,000/생략; 8/8/4 |
| Flash native | 262,144 / dynamic tier 미해석 PARTIAL |
| flash-local native / 1m | 262,144/1,048,576 per request 및 16; 1m 실제 config/YaRN 검토 전 적용 증거 아님 |
| flash-unsloth Q4 native / IQ3 native / 양자 1m | 262,144 per request (2/4 slots), 1,048,576 (1 slot); llama.cpp synthetic -c total은 Q4 524,288, IQ3 1,048,576으로 구분 |
[legacy_profiles.py](../../../../core/compatibility/legacy_profiles.py): exact case-sensitive target, served/provider alias와 target namespace 별도. alias 복수 target INVALID/ALIAS_AMBIGUOUS, 단일 alias는 UNSPECIFIED 후보일 뿐. root 및 Unsloth fresh installer의 선언 default만 별도 조회(실제 installed/env/recommended 우선순위 미관측), bare switch no target. 명시 Q4와 선언 IQ3 default 분리. 64GB/forced class는 선언 정책만, HEAVY 제외, physical capacity/admission 없음. malformed/null/zero/unknown source 및 unsupported 분리, immutable projection, default/fallback 실행 없음.
[legacy_provider.py](../../../../core/compatibility/legacy_provider.py): RecipeProvider의 resolve/get_by_digest, 합성 선택 전용 select(profile, digest, synthetic=True), trusted PluginCatalog 구조 포트 재사용. exact 명시 target/profile/class/digest, separate synthetic alias, source pin 일치, parse_recipe strict + exact descriptor/plugin/validate_recipe. Actual alias/manifest 미확인 → BLOCKED/UNKNOWN; 미지원 target/kind/family → UNSUPPORTED, alias ambiguity INVALID; actual selection은 BLOCKED. 원본 target fallback, 실제 파일, launch API 없음. 기존 Recipe/Engine schema·plugins 및 기존 artifact 포트 그대로. 
[fixture-bindings.json](../../../../tests/fixtures/p1/legacy/fixture-bindings.json) — 5개의 자체 합성 native/128 profile 예시: flash-local (vLLM NVFP4), flash-unsloth(Q4), flash-unsloth-iq3(IQ3 별도 synthetic repo/revision/parts), stock/flash(5C 준비 완료로 sglang-synthetic v1). 기존 P1.2 test-only payload와 엔진 fixture에 명시 alias/profile/quant/identity 반영. IQ3 4개 payload/revision/hash 독립, draft 유지. digest는 stdlib sort_keys·compact JSON + SHA256 독립 계산. synthetic numeric stock context(4096)는 실제 native 생략의 값을 주장하지 않으며 Flash 64 slots는 tier 미확인과 별도 synthetic 값. 기존 실제 MTP/PLE/DFLASH/YaRN/real manifest의 지원·변환은 미확인/BLOCKED; 1m/64는 선언 projection만, native 합성 예시만 Recipe 지원. 
## 검증
Python 3.12.16, 격리 CPU 관련 원문 checkout 및 pinned source, 실제 동작·장비·네트워크·다운로드 없음. 
| 명령 (PYTHONDONTWRITEBYTECODE=1) | 결과 |
|---|---|
| python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -q | 58/58, 0.331s, exit 0 |
| python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -q | 56/56, 0.397s, exit 0 |
| python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -q | 14/14, 0.392s, exit 0 |
| python3 -m unittest discover -s tests/unit -p 'test_legacy*.py' -q | 31/31(기존 22 + 신규 9), 0.196s, exit 0 |
| python3 -m unittest discover -s tests/contract -p 'test_legacy*.py' -q | 9/9, 0.207s, exit 0 |
| python3 tests/test_boxmem.py | 15/15, 0.674s, exit 0 |
합계 183 methods. 신규 [unit](../../../../tests/unit/test_legacy_profiles.py), [contract](../../../../tests/contract/test_legacy_provider_contract.py) LG-03/04 대표, RC-07/10 및 EA-05/12 관련 cross-contract 최소: known/unknown/stale/ambiguous, native omission/null/zero/malformed, 1m·64·default/Q4/IQ3, pinned missing/changed/duplicate, wrong family/quant/digest/alias/profile/revision/dangling artifact, cross-target artifact receipt, exact adapter + bytes + pure synthetic plan, no-effect spies. 기존 schema/engine/boxmem 유지. platform-ci에 contract step 1개 추가, 기존 필수 workflow 및 trigger 유지. 
제약: full legacy registry·관련 installer/cockpit 회귀는 체크5 안전 격리 후, 전체 LG/RC/EA 상세 variant P9.1/2. 체크3는 exact CI 전 미완료(2/6), 체크4 관측 projection 미착수; P08-C02/C03/권리·이전 FAIL 보존. 실제 운영 NOT_CERTIFIED, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY.
