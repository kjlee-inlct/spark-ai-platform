# P1.1 — 2A Strict JSON 입력 경계

2026-12-17 KST / SOURCE_ONLY / 부분 구현, 시험 결과 미확인. 입력 d28a924582f535024e647364dbb1a819abbc102b, develop c2dec65c7f8aafb47badaa0d9eb4407be21effdd, PR #10 Draft, 입력 platform-ci 50057373267 SUCCESS, ahead 1 / behind 0. [계획](../../plans/P1-core/P1.1-recipe-schema/implement_plan.md), [계약](../../contracts/RECIPE.md), [ADR](../../adr/ADR-0003-UNIVERSAL-RECIPE.md).

- core/contracts/recipe.py: JSON UTF-8 bytes만 허용, duplicate key, BOM, 비정수/비유한 수, signed 64-bit overflow, NFC/surrogate 오류, 크기/depth/node/string 제한. 문자열 밖 container 깊이를 decoder 전에 검사. 키 포함 node count, root 객체만 허용. 원문을 오류에 포함하지 않는 typed ValidationIssue. MappingProxyType 및 tuple 기반 방어적 snapshot; ParsedDocument는 schema-validated Recipe나 실행 허가가 아니다.
- tests/unit/test_recipe_schema.py: 7개 test method, immutable nested, duplicate/escape/오류 redaction, 정수 경계, Unicode, malformed, 제한, quoted bracket. RC-05/06 구문 일부, RC-01 불변 snapshot 일부. 자체 literal 입력만 사용. Boolean, null 및 문자열의 field-level 거부는 2B 책임.
- tests/test_layout.py: ROOT_DIRS에 core만 추가, 기존 exact 검증 유지. platform-ci: 기존 job에 좁은 recipe suite 추가, 기존 검사와 trigger 유지.
- 검증 명령: PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v. 합격: exit 0, 7 method 및 subtests 전부 성공. 원격 CI의 동일 명령 결과 확인 필요. 로컬 git ls-remote는 DNS 오류(exit 128); checkout 미확보로 직접 Python 실행/전체 layout 검증 NOT_RUN. 신규 CI 결과 미확인. 실제 제품/실기/외부 접근/권리 검증 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.
- 2B 잔여: RecipeBody, policy/extension validation, nested strict field rules/typed errors, 자체 valid/invalid envelope fixture. 이어서 3번 canonical/digest/artifact, 4번 evidence/provider, 관련 최소 RC와 P9 이관. 2번 체크 미완료. R-03 UNKNOWN/G7 및 기존 위험 유지. 기존 서비스 변경 없음.

## 원격 실제 검증 결과 (후속 확인)

2A 입력 구문 검증 PASS: head b4cabd8b06661f4cea7fe61a7a43b0490fd35460, platform-ci 50067195412 SUCCESS, policy job 154352933451 step 9 SUCCESS, 7 tests in 0.050s / OK. 기존 layout/링크/정책/명시 revision/문법 검사 SUCCESS. 2B 및 이후 RC 잔여. [CI run](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50067195412). Ubuntu 24.04 CI에서 지정 명령 실행, step SUCCESS(실패 시 job 실패), 로그에서 7개 test method 모두 ok 확인. 이 결과는 2A 범위만 해당하며 RC 전체/Recipe schema/실제 운영 수용 아님. 로컬 직접 실행 NOT_RUN, 기존 제한 유지.
