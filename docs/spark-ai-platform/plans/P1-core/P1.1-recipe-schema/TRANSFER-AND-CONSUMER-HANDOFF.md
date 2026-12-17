# P1.1 — 체크 4B 시험 이관 및 소비 계약

2026-12-18 KST, SOURCE_ONLY. [계획](implement_plan.md), [4A 구현·시험 근거](../../../evidence/P1.1/2026-12-17-RECIPE-EVIDENCE.md), [P9 등록부 계약](../../P9-validation/P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md), [원 그룹 인벤토리](../../P9-validation/TRANSFER-GROUP-INDEX.md), [원 시험 명세](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md).

## 1. 실제 이관 원장 및 경계
[JSON 원장](../../../../../tests/manifest/p9/p1.1-rc-transfer.json) schema_version 1: 원 RC-01~11 11/11, 64 semantic variant records(P9.1 54, P9.2 10), 47 records에 대표 method/기존 회귀 근거 연결. 원 ID/원 행/상세 계획 행/정확 commit/blob/line 보존, stable variant_id는 owner+group에 종속. 원장 Commit 2844443c7abfbf0007488d63f7595320d8db0b3c, blob 24d458fb04788b6e9f4a93a940805d4297b445b8. 원격 재조회 JSON parse 및 그룹/variant/route/NOT_RUN/43 method count 일치 확인. 등록 수는 실제 수집 test 수가 아니며 P9 full assertion/selector 대조 및 실제 실행은 NOT_RUN. JSON 계약 validator와 runner는 P9.1 구현 범위. 현재 원장은 그 입력 산출물이며 최종 schema/validator PASS가 아니다.
- 원장 크기 약 179 KiB(문자 수 기준): 반복 근거 및 의미 단위 구조화 JSON으로, P9의 machine-readable 조회·검증을 위해 단일 파일 유지. Markdown 요약/인덱스와 분리하며 이후 P9 schema·분할 정책 확정 시 원본 blob 및 식별자 보존. 
- 시험 source commit 18d8bbbf9e233cde83cae57a1d72e2c9eff027b4, tree a47eeb2c352b3865c9923f35b16b9a3168d1be68. CI 50078666862 / policy job 154393111273 step 9: 43 methods PASS, 0.221s; step 8 기존 revision 회귀 PASS. 실제 43 method ID 및 source/test/fixture/workflow blob SHA, 명령/환경/로그 locator 보존. raw log hash 및 상세 Python 버전은 별도 확보되지 않았음을 기록.
- P9.1 전체 단위/계약/부정, P9.2 integration/legacy/provider/registry/consumer 등 실제 구현 후 교차 검증. 모든 P9 결과 NOT_RUN, 기존 43 method의 역사적 PASS는 해당 source head에서만 적용. 미작성 상세 variant는 selector_state VARIANT_ASSET_REQUIRED, P9에서 실제 테스트/명령/독립 수집/timeout 및 assertion을 확정; 대표 selector는 full coverage로 승격하지 않음. 기존 권리/승인 및 기존 FAIL 이력 보존. 실제 장비/외부 소스 권리 검증은 포함하지 않음.
- 원장 자체의 state는 생성 시점 CHECKPOINT_4_PENDING으로 보존한다. 이 문서와 최신 계획의 체크 4 수용 기록은 별도 decision 근거이다. 체크 5~6에서 source review/SA/최종 CI 및 source acceptance evidence를 연결하고 동일 PR에서 final exact head 평가. 현재 SOURCE_VERIFIED 최종 판정 전, 운영 NOT_CERTIFIED. P1.4 전체 29 그룹 대조, P9.1/2 실제 집중 실행 유지.

## 2. P1.2 / P1.3 및 후속 소비 계약 (실제 P1.1 signature)
| 제공 경로 / API | 소비 시 경계 |
|---|---|
| core.contracts.recipe: Result[T], ResultStatus, ValidationIssue, RecipeBody, SchemaRecipe, ValidationPolicy, ValueRule, ExtensionValidators, validate_recipe_schema(raw, policy, extensions) | SchemaRecipe는 선언 digest 구문만 검증. policy 및 exact family/version callback은 trusted composition 주입, callback은 RecipeBody -> bool(정확히 True만 수용). P1.2 concrete validator는 모든 extension 필드/교차값/argv-symbolic refs/typed selection을 검사. stub을 제품 adapter로 사용 금지. |
| core.contracts.identity: canonical_json_bytes(value), canonical_bytes(body), recipe_digest(body), parse_recipe(raw, policy, extensions) -> Result[ValidatedRecipe] | untrusted bytes는 parse_recipe로 전체 검증; canonical serializer 자체는 권한/검증 아님. ValidatedRecipe(body, digest, manifest), artifact byte 존재·권리·compatibility와 별도. Plan body digest에는 canonical_json_bytes를 사용하되 plan schema를 별도 검사. |
| ArtifactDescriptor, ComponentManifest, ArtifactManifest, ArtifactRequest, ArtifactRead, ArtifactReader, ArtifactCheck; verify_artifacts(manifest, reader, policy) -> Result[ArtifactCheck] | scoped read state 및 observed exact identity, streamed size/hash. P1.2 plan builder는 artifact check와 exact manifest binding 필요. P2/P5 실제 root/symlink/no-follow/ownership/TOCTOU 및 bounded provider 책임. |
| core.verification.evidence: VerificationLevel, EvidenceIdentity, EvidenceExpectation, EvidenceScope, EvidenceProvenance, EvidenceOutcome, NotApplicable, Receipt, ReceiptMatch; bind_recipe_identity(...), match_receipt(expected, receipt) | engine_digest는 engine descriptor 전체 canonical hash, plan_digest 및 workload/owner/generation exact. V2 plan 이상/V3~V8 generation scope라는 보수적 선택. aggregate 인증은 별도 P6/P9 책임; MATCHED FAIL 유지, upstream/heuristic/synthetic-to-local/unknown은 PASS 아님. 기대 identity는 receipt 복사 금지, 신뢰된 현재 관측/plan에서 독립 생성. |
| core.contracts.recipe_provider: RecipeProvider.resolve(alias), get_by_digest(digest) -> Result[ValidatedRecipe]; guard_revision(active, candidate, policy, extensions) -> Result[RevisionDecision] | no write/activation/lease. Alias collision 명시 오류, exact digest 반환 또는 실패. P1.3 legacy fake, P5 durable atomic guard/실제 현재 revision 재확인 및 history uniqueness. IDENTICAL/NEW_REVISION은 승인 아님. |

P1.2 [계획](../P1.2-engine-contract/implement_plan.md), P1.3 [계획](../P1.3-lane-adapters/implement_plan.md), [모듈 경계](../../P0.7-p1-scope/P1-MODULE-BOUNDARIES.md). 실제 consumer를 작성하는 시점에 위 signature와 기존 계약을 대조하고 필요한 변경은 근거/영향/시험 기록. P1.2 착수 전 P1.1 최종 PR merge 및 develop CI 필수. 기존 실행 경로 변경·실제 model/image/download/권리 해제 없음.

## 3. 체크 5 변경 및 검증 보충

[보충 실행 원장](../../../../../tests/manifest/p9/p1.1-rc-review-receipt.json) 및 [소스 검토](../../../evidence/P1.1/2026-12-18-SOURCE-REVIEW.md): 8ea0fea6eb925451bcfa0beafa83a7d53384e795 / CI 50089669007 SUCCESS / 48 methods OK. 원 64 variants 및 역사적 43 method 기록 불변. ArtifactReader 반환 ArtifactRead의 chunks 및 별도 iterator 정리 책임은 verifier에 있으며, invalid response type 및 반환 전 resource는 provider 책임. 미진입 generator body에 이미 획득한 resource 해제를 의존하지 않는다. 실제 provider는 이 계약과 bounded read/no-follow/TOCTOU를 별도로 검증한다. 신규 5개 method는 RC-03/04/08/09/11에 대표 근거로만 연결하며 전체 variant PASS나 운영 승인을 뜻하지 않는다.

## 4. Child 소스 수용 결정

[최종 평가 및 merge 근거](FINAL-EVALUATION.md)에서 평가 입력 cfa1da8ad9e7cc6901a2e0557e5c342741a87d58 / tree dee1e78a0edbd50baf2e629913053ea59f564bf4 / CI 50094903398 SUCCESS, 48 tests OK 기준으로 SOURCE_VERIFIED + TEST_DEFERRED 수용 결정. 원장 및 보충 원장의 원래 state/attempt는 이력으로 그대로 보존하며 이 결정은 별도 근거이다. 정확 종료 head CI/merge/push CI는 별도 확인, P9 64 variants 전부 NOT_RUN. 실제 최종 통합 후 P1.2 소비 계약을 사용할 수 있다.
