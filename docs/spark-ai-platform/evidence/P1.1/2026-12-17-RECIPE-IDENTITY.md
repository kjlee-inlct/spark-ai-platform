# P1.1 — 체크 3 Canonical Recipe identity 및 artifact 검증

2026-12-17 KST / SOURCE_ONLY / 구현·시험 작성, 신규 CI 미확인. 입력 8c81e2d9a5cf5a214a560edbed09fcda979db662, platform-ci 50070333700 SUCCESS. [계획](../../plans/P1-core/P1.1-recipe-schema/implement_plan.md), [2B 근거](2026-12-17-RECIPE-SCHEMA.md), [RECIPE](../../contracts/RECIPE.md), [ADR](../../adr/ADR-0003-UNIVERSAL-RECIPE.md).

## 구현 및 설계 선택
- core/contracts/identity.py: canonical_json_bytes(typed JSON value) 및 canonical_bytes(RecipeBody), recipe_digest(body), parse_recipe(raw, policy, extensions) -> Result[ValidatedRecipe]. v1 UTF-8 no BOM/newline, Unicode NFC strict, sorted codepoint keys, compact separators, 배열 순서 보존, int64 및 기존 limit, float/NaN/surrogate 등 거부. generic serializer는 schema 검증·권한이 아니며 untrusted 입력은 parse_recipe에서 전체 schema 재검증. body digest는 sha256: prefix, 외부 declared_digest 제외 및 불일치 거부.
- ValidatedRecipe는 immutable body + digest + ArtifactManifest(모델 전체 선언 canonical digest, component별 source/revision/format/descriptor). 실제 byte/권리/장비 검증과 별도. owned_local manifest pin은 source(kind/root/relative_path), format, 순서 있는 descriptor(role/path/size/hash) canonical SHA256, 자기 manifest_digest 및 각 반복 revision 제외. root/path 및 pin 재검증; 실제 canonical ownership/no-follow/TOCTOU는 P2/P5 reader 경계.
- safetensors: 단일 weights 또는 index 1개 + shard 집합, index JSON weight_map의 nonempty path 집합과 descriptor 일치(상대 index 위치 기준). GGUF: 단일 비분할 또는 동일 prefix 및 00001-of-NNNNN 형식의 연속 split part 집합. 누락/중복/empty/wrong role/format 거부. draft 별도 source/revision/format, tokenizer/PLE/view는 명시 scope/role의 opaque byte manifest, vendor 형식 파싱 아님. 미지원 primary format은 UNSUPPORTED. 기존 compatibility 범위 확장은 P1.2/1.3 책임. 검증 단계에서 source/manifest 및 scope 재확인 후 reader 호출.
- ArtifactReader.read(ArtifactRequest) -> ArtifactRead(PRESENT/ABSENT/UNKNOWN/BLOCKED, observed exact identity, iterable bytes); 크기, streaming SHA-256, descriptor role/revision/source 비교, index membership 검사. 1MiB chunk/index 한도, empty/잘못된 chunk 거부, 조기 실패 시 generator close. ABSENT/corrupt INVALID, unreadable UNKNOWN, scope BLOCKED, identity mismatch STALE, 예외 FAILED, 안전한 필드 경로만 출력. verify_artifacts -> Result[ArtifactCheck]에는 digest/count/bytes만, actual readiness/권한/evidence 승격 없음. reader 자체는 신뢰된 주입 port이며 무한 대기/host 접근/권리/TOCTOU 방지는 실제 provider 책임, P1 synthetic only.

## 독립 Golden 및 합성 바이트
기존 두 envelope의 placeholder hash를 자체 생성 UTF-8 byte literal의 실제 SHA-256으로 교체. tests/fixtures/p1/recipe 아래 각각 *-bytes.json, *.golden.json, golden-digests.json 신규. JS 정렬/직렬화 및 독립 SHA256 구현으로 고정 파일을 생성(기존 primitive vector로 교차 확인); Python hashlib로 golden 파일의 실제 해시 독립 대조하는 시험 포함. 테스트 대상 canonical 함수로 expected를 생성하지 않음. 실제 safetensors/GGUF weights 아님.
| family | recipe digest | model manifest digest |
|---|---|---|
| vllm | sha256:5d2fcba463780e18a49010858a53938ff45088b1897c53b9158d7719a68f9b70 | sha256:329746f09138e6227f31798b8b1d2c283b898f89e13b0a8657c843fa48b9413b |
| llamacpp | sha256:c30c5547e511cd8a3d0ac190a52f91c8dd403f99501cef23864d7fb970ed0b1d | sha256:92a4a8a910e614ebddd047143b90c2306b563037b8da09908feb504e2d24a396 |

## 시험 및 잔여
tests/unit/test_recipe_identity.py 12개 method: primitive/full independent golden, permutation, digest mismatch, identity 변경, manifest completeness, local pin/policy, 두 stream 및 no-I/O spies, missing shard/part/draft, same-size corruption/size mismatch, invalid index, unavailable/scope/identity, invalid chunk/close, forged manifest. 기존 20개 포함 32 method 기대. 실행 명령: PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v. 기대 exit 0/32 OK, 신규 exact head CI/log 확인 전 NOT_RUN. RC-01/02/03/04/07/08/09 부분; evidence/revision/전체 variant는 후속. 운영 NOT_CERTIFIED, 실제 engine/GB10/권리 검증 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY. R-03 UNKNOWN/G7 유지. 다음: CI/코드 검토 후 체크 3 완료, 체크 4 evidence/provider/revision guard 및 P9 이관.
