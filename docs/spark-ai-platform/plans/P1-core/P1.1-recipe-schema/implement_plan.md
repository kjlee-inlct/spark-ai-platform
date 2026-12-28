# P1.1 — Recipe schema 및 Digest

**GOV-04 원격 관측 기준:** PR #10 MERGED (6/6 소스 범위). [CURRENT](../../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

상태: DONE 6/6 / SOURCE_ONLY / SOURCE_VERIFIED + TEST_DEFERRED (산출물 수용; PR #10 통합 전). [최종 평가 및 merge 근거](FINAL-EVALUATION.md). Parent P1. 선행 P0.8 PR #9 MERGED, develop c2dec65c7f8aafb47badaa0d9eb4407be21effdd, CI 50051010946 SUCCESS, READY. feat/p1.1-recipe-schema, PR 제목 [P1.1] feat: Recipe 스키마 및 Digest, base develop. [착수 근거](START-READINESS.md). 2A strict JSON 7 tests OK, 2B schema/policy/extension 및 두 자체 envelope fixture 작성. PR #10 Draft. 2A/2B CI 50069957334 SUCCESS, 20 tests OK, 체크 2 완료. 체크 3 CI 50073174535 SUCCESS / 32 tests OK, 완료. 4A CI 50078666862 SUCCESS / 43 tests OK, 4B RC 원 ID/64 semantic variant 이관 및 소비 계약 전달 완료. 체크 5 RV01/02 정정, 48 tests OK / CI 50089669007 SUCCESS, SA-03/07/11 및 원본/계약 대조·보충 원장 완료. [검토 근거](../../../evidence/P1.1/2026-12-18-SOURCE-REVIEW.md). [이관](TRANSFER-AND-CONSUMER-HANDOFF.md). [4A 근거](../../../evidence/P1.1/2026-12-17-RECIPE-EVIDENCE.md). [3번 근거](../../../evidence/P1.1/2026-12-17-RECIPE-IDENTITY.md). [2B 근거](../../../evidence/P1.1/2026-12-17-RECIPE-SCHEMA.md).

2026-12-16 [구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용: 필수 최소 검사 후보 — RC-01/02 정상·golden, RC-05/06 strict 입력, RC-07 pin/no fallback, RC-08/09 무결성·scope·no side effects, RC-11 evidence mismatch 대표 case 및 변경 관련 필수 안전 시험. 전체 원 명세/명령/합격 조건은 P9.1/2로 이관하며 기존 필수 CI 및 실제 변경 관련 안전 시험 유지. 아래 전체 variant PASS는 P9 판정 기준. 실제 child SOURCE_VERIFIED + 명시 TEST_DEFERRED register, 원 FAIL/권리/승인 보존. P9 상세 계획 -5.9; 실제 실행 NOT_RUN.

## 1. 범위 및 근거
[상위 P1](../implement_plan.md), [P0.7 기술 모듈](../../P0.7-p1-scope/P1-MODULE-BOUNDARIES.md), [29 시험 그룹](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md), [게이트](../../P0.7-p1-scope/P1-GATES-AND-RISKS.md), [RECIPE v0](../../../contracts/RECIPE.md), [ADR-0003](../../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [공통 경계](../../P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md), [SA-03/07/11 인덱스](../../../audits/source-analysis/README.md), [F01/F07](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [C-03](../../../research/comparisons/ENGINE-COMPARISON.md), [C-07](../../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md). 기존 R-01/02/03 pin/보존 상태는 [보존 상태](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md) 및 [갱신 경계](../../P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md) 참조. 실제 채택/포팅 없음.
기존 원본 재조회: systemd/qwen38-flash-local.service.template blob b99527a37efde5ff4ab83863289b876ca0ed0b90, 77–120행(vLLM revision, context, concurrency, GMU/PLE와 secret file); lanes/install-flash-unsloth.sh blob 679fd52e4d775f73f0c9afb18c3fc5a1b885e236, 99–139행(4-part GGUF, 별도 draft pin 및 variant/default). 두 blob은 P0.7 명세와 일치. 입력에서 tests/test_layout.py의 ROOT_DIRS는 core를 포함하지 않음. 최초 root package 추가 시 해당 정책 검사를 좁게 보강해야 함(아래). 원본 shell/manifest/외부 코드 복사 금지.
목표: strict envelope, immutable identity, canonical bytes/digest, artifact 검증 경계, trust/evidence 및 읽기 전용 Recipe Provider port. 비목표: fetch, registry/activation, 실제 engine/GPU 실행, 제2 controller, 외부 권리 해제, 기존 installer/unit/CLI 변경. P1.2가 concrete engine validator를 제공하고 P1.3이 legacy 조회 구현, P5가 durable registry를 제공한다.

## 2. 예정 인터페이스 및 설계 규칙
다음은 P0.8 계획 수준의 제안 signature/필드이며 기존 v0 문서와 모순되지 않는 최소 구현안; P0.8-6/7 및 후속 -5.n의 소비 계약과 대조 후 조정 가능. 실제 기능·schema 릴리스 아님.
- Python 3.12 표준 라이브러리, frozen dataclass + tuple/immutable mapping 또는 canonical bytes 기반 방어적 snapshot. 입력 bytes 이외 mutable 객체를 저장하지 않는다. core.contracts는 concrete adapter/registry/test import 금지.
- parse_recipe(raw: bytes, policy: ValidationPolicy, extensions: ExtensionValidators) -> Result[ValidatedRecipe]; ValidationIssue(code, field_path, safe_message), 실패 시 value 없음, INVALID/UNSUPPORTED/UNKNOWN/STALE/BLOCKED/FAILED 구분. 검증 error에는 원문 credential/입력값 포함 금지. extension validator는 명시적으로 등록된 family/schema 버전에 대한 순수 함수 port, 미등록 거부. P1.1 테스트의 두 독립 validator stub은 P1.2 actual fixture 구현을 대체하지 않는다.
- RecipeBody 필수 필드: schema_version=1, canonical_version=1 (이번 구현 schema 후보, 계약 v0와 구별), recipe_id, revision, trust_class, provenance, model, engine, settings, resources, capabilities, orchestration, verification_plan, extensions. envelope는 body와 선택적 declared_digest; digest mismatch 실패. 표시 alias 및 별도 receipt는 body 밖에서 관리; 실제 served alias 등 실행에 영향을 주는 설정은 body에 포함한다. body 변경은 새 digest/revision; 동일 활성 revision의 변경 거부는 P5 저장소의 책임이며 P1에서는 pure compare/guard로 테스트.
- ModelIdentity: source(kind=repo 또는 owned_local), immutable_revision, format, quantization, artifacts tuple, tokenizer/draft/PLE/view descriptors(필요 시). repo revision은 exact 40/64 lowercase hex, tag/branch/latest 거부. local은 approved root ID + 상대 경로 + manifest digest, resolver가 확인하기 전 UNKNOWN. engine identity family/adapter_version/platform, image_digest 또는 native_runtime_digest 명시적 union. native/default는 enum/명시 값이며 missing/null/zero와 구별. 소스에서 확인하지 못한 actual model 권리·존재를 identity 선언만으로 입증하지 않는다.
- settings: positive context_tokens/concurrency, argv의 순서 있는 typed token 배열(실행명/옵션 allowlist; 임의 raw argv 거부), allowlisted env key와 typed values, scoped mount(root_id, relative_path, target_id, read_only), port 1..65535, bind policy enum, secret_ref ID만. 실제 secret resolution 없음. policy/profile/default 적용 후 fully resolved body를 canonicalize; invalid override는 fallback하지 않는다. resources는 bytes 단위 nonnegative int, token/slot 등 별도 typed field, optional estimate와 missing/unknown 분리; 실제 예약 아님. non-integral 값 필요 시 typed integer scaled units(예 GMU basis points 0..10000) 사용; 부동소수 입력 coercion 금지.
- ArtifactDescriptor(role, path, size_bytes, sha256, revision), roles include index/shard/part/draft/tokenizer/PLE/view; format별 completeness, 중복 경로/역할 충돌 및 empty index 거부. verify_artifacts(manifest, reader: ArtifactReader, policy) -> ArtifactCheck, reader는 검증된 scope에서 bytes 또는 explicit absent/unavailable을 반환하고 실제 fetch/secret 접근 없음. size + streamed SHA-256, expected revision 및 role 검사; missing/corrupt = invalid, unreadable/uncertain path = UNKNOWN, unapproved root/symlink escape = BLOCKED. 실제 path provider는 P2/P5에서 canonical ownership 및 no-follow/TOCTOU 경계를 구현; P1은 injected fake와 격리 temp fixture만. 실제 evidence 없으면 verified로 승격 금지.
- canonical_bytes(body: ValidatedBody) -> bytes; recipe_digest(body) -> 'sha256:' + lowercase hex. version 1: UTF-8 strict JSON, duplicate keys 및 surrogate codepoints, NaN/Infinity/float/decimal literal 거부, integer signed 64-bit 범위 후 field별 범위 제한. strings NFC 요구(비정규화 입력은 거부, 암묵 변환 금지); 키는 Unicode codepoint ascending, separators comma/colon, ensure_ascii=false, no BOM/newline, JSON control escapes, 배열 순서 보존. body 전체 포함, 외부 digest/receipt/조회 alias 제외. default/absent 차이는 명시 schema 규칙으로만 해소; unknown nested keys 거부. 입력 최대 1 MiB, depth 32, aggregate nodes 100000, string 65536 codepoints 후보 제한; parser RecursionError/UnicodeError는 안전한 typed error. canonicalization version 변경은 새 identity, 자동 downgrade 금지.
- 골든 primitive serialization 예: 입력 { "b": ["x", false], "a": 1 } → UTF-8 exact bytes {"a":1,"b":["x",false]}, SHA256 051e8179ebf94d018d1658fc06f7096ba7994b36bb0cc0888414724407212a3e (계획 작성 환경 Python hashlib 계산, 제품 시험 아님). full valid body 2개 golden bytes/hash는 P1.1에서 독립 literal 및 hashlib/sha256sum으로 고정; 테스트 대상 함수로 expected 값을 생성하지 않는다. Unicode/array ordering/default/negative corpus 별도.
- EvidenceIdentity(recipe_digest, engine_digest, model_manifest_digest, hardware_id, test_version, environment_id), Receipt(scope, identity, result, level, provenance); match_receipt(expected, receipt) -> MATCHED/STALE/INVALID/UNKNOWN, receipt 변경은 digest 불변. V0~V8 기존 의미 보존; synthetic scope와 actual evidence 분리, upstream-reported ≠ local PASS. immutable candidate와 read-only RecipeProvider Protocol resolve(alias) -> Result[ValidatedRecipe], get_by_digest(digest) -> Result[ValidatedRecipe]; ambiguous/missing/unavailable 명시, no write/activation/lease. P1.1 port만 제공, P1.3 legacy fake provider, P5 durable provider 구현; P3/P4의 소비와 -5.3/-5.4/-5.5에서 대조.

교차검토 보강: plan-dependent Receipt에는 plan_digest, generation-dependent scope에는 workload/owner/generation 필수; recipe-only scope는 해당 없음(reason), 누락 wildcard 금지. receipt는 recipe body/digest 밖. family ID vllm/llamacpp, package llama_cpp와 구분. native/default/numeric context typed selection, invalid/missing 숫자 fallback 금지. [계획 수용](../P1-PLAN-ACCEPTANCE.md) 및 LG-06 대조.

## 3. 파일 및 순서
아래 경로는 repo-relative 계획 경로. 2A/2B 생성 경로는 각 근거 참조. Markdown 링크로 취급하지 않는다.
| 예정/기존 | 경로 / 역할 |
|---|---|
| 신규 | core / __init__.py, contracts / __init__.py — package |
| 신규 | core / contracts / recipe.py — immutable body, policy, validation, extension port |
| 신규 | core / contracts / identity.py — canonicalization/digest/artifact descriptors |
| 신규 | core / contracts / recipe_provider.py — read-only interface |
| 신규 | core / verification / __init__.py, evidence.py — evidence identity/match |
| 신규 | tests / unit / test_recipe_schema.py, test_recipe_identity.py — RC-01~10 |
| 신규 | tests / unit / test_recipe_evidence.py — RC-11 및 binding |
| 신규 | tests / fixtures / p1 / recipe/ — 자체 생성 JSON, golden bytes, synthetic bytes/manifest |
| 기존 검토/필요 수정 | tests / test_layout.py — core root 추가만 반영, 기존 exact layout/링크 검사 보존; tools / platform_ci.py 정책/문법 검사 영향 확인 |
| 기존 문서 | RECIPE 계약/ADR-0003는 의미 변경 발생 시 기존 규약에 따라 기록; SA-03/07/11 상세, task/계획/상태/로그 |
- [x] 최신 SHA/선행 수용, SA-03/07/11 및 F01/F07, 권리·원본 delta를 해당 범위에서 재검토한다. layout 정책 변경 전 root/링크 회귀 확인.
- [x] package/immutable types, strict JSON, typed error, policy/extension validation과 자체 schema fixture 작성.
- [x] canonicalization/golden, manifest identity/injected reader, no-side-effect/invalid tests 작성 및 실행.
- [x] evidence binding/RecipeProvider port 및 pure revision guard, 관련 RC 최소 필수 검사 실행, 전체 variant P9.1/2 이관. P1.2 전달할 signature/제약 기록.
- [x] 관련 L0~L3/문법/기존 명시 revision 회귀, diff review 및 SA 마감·추적 갱신. 실패 수정 또는 BLOCKED 기록.
- [x] 해당 PR 최종 head에 수용 근거와 task/계획/CURRENT/status/log/라우팅/인수인계 반영(산출물 수용). 최종 head 필수 CI·검토 후 non-force merge, 실제 develop SHA/CI 확인은 별도 통합 게이트; 통합 확인 후에만 P1.2 착수.

## 4. 시험 명세 (원 전체 variant 수용 전; 2A/2B 부분 PASS는 근거 참조)
기존 [RC 상세](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md)의 모든 variant 유지, 그룹 수 11(실제 case 수는 구현 시 기록).
| ID | 추가 구체화 / 합격 판정 |
|---|---|
| RC-01 | FX-VLLM-01 및 FX-LLAMACPP-01에 대응하는 독립 synthetic envelope와 stub validators, native/default/missing 차이, immutable snapshot 및 digest 성공 |
| RC-02 | 순서/공백 permutation, 위 primitive 및 full body 독립 golden, NFC/escape/array order 테스트 |
| RC-03 | revision/image/format/quant/draft/tokenizer/PLE/view/context/argv/verification policy 각 1필드 변경 → digest 변경, 이전 receipt STALE |
| RC-04 | 동일 active ID/revision 변경 pure guard 거부, envelope digest mismatch 거부, 별도 receipt 변동 digest 동일 |
| RC-05 | root/nested unknown, duplicate key, unsupported version/extension, missing required, size/depth/node limit → typed error |
| RC-06 | bool/string/float→int coercion 거부, overflow/negative/zero/NaN/Infinity, range/invalid UTF8/NFC/surrogate |
| RC-07 | mutable/missing/dangling pin, bad digest; synthetic resolver unknown/absent, fallback 및 write spy=0, 기존 SA08-F05 회귀 유지 |
| RC-08 | wrong revision/format/hash, same-size corruption, missing shard/part/draft, empty index, unreadable→UNKNOWN 또는 invalid; no ready |
| RC-09 | traversal/symlink/outside root, arbitrary mount/env/argv/shell/hook/remote-code/credential template/secret literal, deny; redacted error, real calls/write=0 |
| RC-10 | alias collision → explicit ambiguous, immutable lookup by digest, native/default/1m/64 distinct profile 의미 보존(P1.3에서 실제 매핑 검증) |
| RC-11 | upstream/heuristic/NOT_RUN/FAIL/identity mismatch, V0~V8 승격 금지, hardware/test/environment 변경 stale; unrelated evidence는 body 불변 |

예정 실행: repo root, Python 3.12/stdlib, CPU isolated checkout, network 및 subprocess/docker/systemd/secret access fail-on-call spy, tempdir 자체 생성 bytes만, PYTHONDONTWRITEBYTECODE=1. 명령은 파일 생성 이후 실행한다. `python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v` (timeout 120s); `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tests/test_patch_yarn.py`, `python3 tests/test_patch_kv.py` (각 timeout 120s); `python3 tools/platform_ci.py --syntax --base <verified-base-sha>` (실제 SHA 치환). CI는 platform-ci exact head; 관련 단위시험은 isolated CPU에서 직접 실행, timeout/skip/failure 별도 기록. 기대 exit 0, 모든 11 그룹의 지정 variant assertion 성공, side effect 0, 실제 count/명령/환경/rc/sha 보존. 이번 계획 커밋은 명령 미실행, 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 5. 위험/수용/복구
SA01-F16/F25, SA04-F10/F14 (REVIEW/NOT_RUN) → RC-07/09, RC-08, RC-03/11; 기존 SA08-F05 CLOSED/PASS_SOURCE_ONLY 변경 금지. R01/R05/I01/I02/D02/D05/B01/B03/B08 및 연계 R09/B02 G7 유지. G1~G8 적용 후보 실제 채택 전에 권리·pin·보존/복원·검증; 독립 표준 라이브러리와 합성 fixture 경로, 실제 model/image/third-party source 미사용. [차단 판정](../../../audits/P0.8-BLOCKER-DISPOSITION.md) 및 [위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md) 유지. P08-C01~04 후속 책임 유지. 실제 운영/다운로드/실기/외부 전송/삭제 금지.
Child 소스 수용: RC 핵심 필수 검사 및 전체 RC-01~11 variant 이관 근거, immutable/no-side-effect, exact head platform-ci, 관련 시험 및 검토, no blocking diff/conflict. P1.4 소스 수용/29 그룹 manifest 및 P2 계획 평가, 전체 실행 P9.1/2 별도. P1.1 6/6 산출물 DONE(평가 head 48 tests PASS, RC 이관 및 SA/원본·계약 검토, 최종 수용 근거). 실제 merge 및 develop CI는 원격 확인; 이전 결과로 최종 head CI를 대체하지 않음. [2A 구현 근거](../../../evidence/P1.1/2026-12-17-STRICT-JSON.md). 실패 시 잘못된 candidate/receipt 반환 금지, no activation; 기존 파일과 서비스 보존, owned 변경 non-force revert, 실패/부분 증거 유지. [자율 판단](../../../workflow/AUTONOMOUS-DEVELOPMENT.md), [Git 정책](../../../workflow/GIT-WORKFLOW.md), [시험 규약](../../../workflow/TESTING-STANDARD.md), [검증 게이트](../../../workflow/VERIFICATION-GATES.md).

## 6. 계획 증거 및 재개
P0.8-5.1 부분 A: P1.1 계획 문서 작성, 고정 입력에서 계약/기술 명세/위험/기존 2개 blob/ROOT_DIRS 확인. 설계 수치와 signature는 독립 계획 제안이며 -6/-7 및 구현 전 계약/호환 재검토. 실제 full golden/fixture, 제품 시험 NOT_RUN. P0.8-5.1 미체크; 다음 P1.2 상세 계획 → P1.3 → P1.4 → P1 상위 29 그룹/10 연산/9 모듈 및 4 child 정합성 수용. 실제 구현 재개는 P0.8 통합/READY 이후 첫 체크박스.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)
