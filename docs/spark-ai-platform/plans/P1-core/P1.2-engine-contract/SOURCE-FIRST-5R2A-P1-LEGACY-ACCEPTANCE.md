# 5R-2A — P1.3 계승 연결·P1.4 및 P9 수용 계획

상태: 계획 검토 완료 / SOURCE_ONLY / 2026-12-18 KST. 부모 [P1 계약·최소 보강](SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), 동일 고정 입력 및 CI·권리 제한 적용. 실제 구현 및 시험 NOT_RUN, 후속 child 착수 아님.

## 3. P1.3 연결 최소화 및 대표 수용

[기존 계획](../P1.3-lane-adapters/implement_plan.md), [Legacy interfaces](../P1.3-lane-adapters/LEGACY-INTERFACES.md). 기존 공개 선언은 원본에서 읽고 immutable snapshot만 작성. 제한 AST reader는 직접 import의 부작용 회피 및 정확 source/blob 대조용; 실제 원본 조회는 생략하거나 정적 사본으로 교체하지 말 것. 기존 dashboard recipe의 profile_from_text/builtin/context_mode_of/validate/drift/presence와 registry의 snapshot_complete/gguf_complete/parse_pins 의미를 먼저 재사용 검토. pure helper를 부작용 없는 composition에서 사용할 수 있으면 중복 parser를 만들지 않고, side-effect/fallback/다른 신뢰 경계는 typed translation 또는 기존 helper의 최소 분리 후 확장. 새 managed path는 기본 비활성.
- 원본 source → LaneDescriptor/target/profile/declared ports/read-only observation → exact target+profile+pin 후보 → RecipeProvider.resolve/get_by_digest → trusted parse/manifest/catalog selector → synthetic plan/receipt. declaration/alias 중복이나 실제 pin/byte/identity 미확인으로 strict recipe를 만들 수 없으면 typed error, 기존 원본 실행 기능은 계속 해당 기존 경로에 남음. 신규 managed path를 실패 시 legacy 실행으로 자동 fallback 금지.
- 22 Lane/29 target/CA8 및 root 9/builtin 9와 side 분리(18 GPU switch + 1 GPU OCR + 3 CPU), 각 필드/순서/None/64 flags/권한 보존. 기존 두 synthetic mapping(flash-local, flash-unsloth 및 -iq3 distinct) 유지; 5C 결과가 준비되면 CA01 27b/flash profile의 별도 synthetic mapping을 보강. 실제 stock/FP8/DFLASH/PLE 등 미제공 지원을 선언하지 않음.
- CA04–08 및 CA03 transcribe 대표 read-only projection은 다음 표. 현재 모든 실기/실제 정규화·실행 NOT_RUN.

| 대표 source | P1.3 추가 semantic variant(계획 ID, 원 LG/EA/RC 유지) | 기존 회귀 우선 연결 |
|---|---|---|
| CA01 27b/flash native·1m·64, pin 및 default | LG-03.legacy-sglang-profile / LG-04.legacy-sglang-synthetic (5C 조건부); exact alias/profile, missing evidence 거부 | test_lane_registry.py, test_boxmem.py, test_prepare_load_wait.py, test_switch_native_restore.py |
| CA02 flash-local, CA03 flash-unsloth/-iq3 | LG-04 기존 variant 불변: quant/draft/argv/pin/hash 구분, strict 선택 | test_switch_fetch_only.py, test_ckpt_whole.py, test_engine_inputs.py |
| CA03 transcribe | LG-02.legacy-transcribe-kind: audio와 text family 분리, mmproj 선언 한계/별도 port/UNKNOWN | test_transcribe_lane.py |
| CA04 qwen4-35b-fp8/cyber-frost | LG-02.legacy-view-kind: derived view/RO/manifest 미확인 시 BLOCKED, existing files 유지 | test_tensorfold_lanes.py |
| CA05 image/image-turbo, image-h3, video | LG-02.legacy-diffusion-kind: native, variant/partition, job/output, no token probe/launch | test_image_lane.py, test_image_turbo_switch.py, test_video_lane.py |
| CA06 embeddings/clipstral | LG-02.legacy-embed-kind: CPU/side/vector/multimodal, no switch target or GPU inference | test_embed_lane.py, test_lane_registry.py |
| CA07 ocr | LG-05.legacy-ocr-members: declared front/engine ports, member unavailable/identity mismatch no READY | test_ocr_lane.py, dashboard/tests/test_lifecycle.py |
| CA08 speech | LG-05.legacy-speech-members: native ASR/TTS/ports/flags=False, no switch, no partial group READY | test_speech_server.py |
| 공통 switch/pending/state | LG-05 기존 variant + LG-05.legacy-declared-vs-observed; missing/empty/damaged notes, default port display only, old unit/identity/failures | test_switch_unchanged_unit.py, test_engine_inputs.py, dashboard/tests/test_cockpit_http.py |

표의 회귀 경로는 tests/ 기본(별도 dashboard/ 경로 명시); [B1/B2/B3]의 blob/줄/시험 존재 근거를 재사용. 관련 테스트의 실제 격리·명령·유효 case를 실행 시 확인. 신규 variant ID는 owner+group별 stable 추가 trace이며 29 원 그룹 개수/원 variant/원 64 RC 원장 변경 아님.

## 4. P1.4 수용 및 P9 원장

[P1.4 계획](../P1.4-core-acceptance/implement_plan.md), [29 그룹/9 모듈](../P1-PLAN-ACCEPTANCE.md), [EA 원 시험](ORIGINAL-EA-TEST-PLAN.md). 원 RC11/EA12/LG6, 두 fixture 10연산/retained receipt, 4 child, 22/29/8/9 및 9모듈 하한 불변. P1.4에서 P1.2 5C 자체 합성 제3 fixture+format(후속 actual 결과 기준), exact version/폐기/역사 검증/등록 정책 일관성, P1.3의 실제 selector/identity/failure projection 및 위 CA별 대표 variant를 manifest에 추가 흐름으로 연결한다. 기존 test-only runner/independent expected manifest 재사용, 이번 검토는 새 harness/코드 생성 아님. 
- 5D P9 이관 시 EA-02/03/04/05/11 및 RC-02/03/05/08/09/11 관련 registry/format/typed resource variant, EA-01/06/07/08/09/10/12 기존 및 확장성의 normal/negative/spies를 stable ID로 P9.1(단위/계약), 연계/legacy/receipt/handler/caller/regression은 P9.2. P1.3 표 LG 추가 variant 및 service-specific 실제 증거는 해당 owner 후속 구현과 P9 범위 연결. 새 ID 예: EA-03.format-policy-consistency, EA-05.format-bounded-index, EA-11.plugin-exact-version, EA-12.third-engine-no-effect. 실제 원장 schema/selector/coverage/실행 결과는 5D/P9에서 확정; 원 ID/명세/과거 PASS·FAIL 불변.
- P1.4 최소 필수: 원 harness 실패/누락/중복/skip/mismatch, 기존 두 smoke 및 제3 synthetic 실제 수용, exact declaration sets, CA별 대표 typed read-only result 또는 명시적 BLOCKED/UNKNOWN(실제 지원 PASS 아님), no side effects 및 기존 관련 회귀. LG-06 plan/generation/member·endpoint 불일치/old evidence가 정상 판정되지 않음을 검증; composite actual proof는 P3/P6/P9 책임, 단일 generation receipt로 대신하지 않음.
- P1.4 종료에서 실제 feature 연결 여부/미지원/원본 보존 및 P2 소비 단위/provenance/unknown를 재평가, P2 READY 선행. 기존 시험 자산을 삭제/중복 재작성하지 않고 원 수용/필수 CI/독립 검토를 유지. 전수 CPU/GB10/운영 별도 승인 및 P9 집중 검증.

## 5. 검증 및 다음

정확 입력 [CI 50189094732](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50189094732) FAILURE; policy job 154781459574 step 3~9 SUCCESS(Recipe 48/48), 10 Engine 45/46 FAIL(`test_catalog_does_not_import_or_execute_plugin_by_name`, pkgutil.resolve_name에서 patch setup `AssertionError: dynamic import`, 제품 본문 미실행), 11/12 SKIPPED. 기존 실패 해결/정확 CI 전 Merge 금지. 현재 계획 검토에서 실제 제품/시험 수정·실행·원본 포팅/외부 권리 해제 없음. 5R-2A 계획 보강만 완료, 공식 4/6, 5R-2B P2~P9 child 영향·의존/원본/참고 연결 및 5R-3 판정으로 이어간다. 운영 NOT_CERTIFIED.
