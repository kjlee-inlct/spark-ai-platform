# P1.2 5B-3 — 공통 Capability/Resource 및 선택적 확장 구현 근거

상태 DONE(5B-3 SOURCE_ONLY) / 로컬 및 exact platform-ci PASS / 2026-12-18. 공식 4/6, PR #11 Draft. 착수 head 7e4d5d8bc51400b16e42b29bc6c4d17ee584bdf5, tree 300210f143b7de4af7412bdd76a0d87f30b6a106, [CI 50245419760](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50245419760) SUCCESS, develop 7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c (29 ahead/0 behind). [계획](../../plans/P1-core/P1.2-engine-contract/ENGINE-EXTENSIBILITY.md), [5R-3](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R3-DISPOSITION.md), [ADR-0005](../../adr/ADR-0005-ENGINE-EXTENSIBILITY.md), [ENGINE](../../contracts/ENGINE.md), [RESOURCE](../../contracts/RESOURCE.md).

## 1. 실제 입력·원본 의미와 소비 경계
| 고정 입력 | blob | 결정 |
|---|---|---|
| core/contracts/recipe.py | a0de8c3830f0fee984a8b154c1ff9b84dbaca785 | KEEP _resources, CAPABILITIES, strict v1, 실제 family extension validator |
| core/contracts/engine.py | 11f15905b4c9611e08ceac5574cff55823342cd0 | KEEP CapabilityMatrix 공통 필수 9, ResourceEstimate 14 unit, ExpectedIdentity/SampleTime 및 원 plan/metric/probe; ADD optional keyed typed schema/profile |
| core/contracts/engine_ports.py | 354dc50b92df5e41e8ce68c296f0ae0852aeb31e | KEEP 10 operation 및 공통 estimate tuple signature |
| engines/base.py | 588b7d58e12213ae3f35759e5637d41388c9150e | KEEP observe/health/probe 등 기존 공통 forwarding, ADD exact profile comparison |
| engines/vllm/adapter.py | 08c1122614592924860981564e74da764982459f | REUSE family validator·profile report, 동일 비교만 공유 |
| engines/llama_cpp/adapter.py | 9819c3bbf8a1cee2d70cdd31c4d3e26087ee83ac | REUSE total context/slots·draft 의미, 동일 비교만 공유 |
| engines/vllm/extension.py | 2d3391025dd5c78372545f9bbeea91d51d81c70e | KEEP 독립 family flags, GMU basis points, fp8 KV 및 좁은 synthetic capability |
| engines/llama_cpp/extension.py | 2e64ddbd77bafcae15043a71661efc05aea85d44 | KEEP GGUF/draft/slots/total context/cache flags, GMU/PLE 불허 |
| tests/unit/test_engine_contract.py | f3ffb51c29cf47fca2b9cead98770e8e67384b2d | KEEP 공통 supports/unknown/identity/time/unit |
| tests/unit/test_engine_vllm.py | 3197e5ef7146bf4cc9603293bb61bac6fefbfe5b | KEEP 실제 synthetic validator/profile/plan |
| tests/unit/test_engine_llama_cpp.py | 873bea1b01709c5ffbed2d0c0d28665de78d875b | KEEP 실제 synthetic validator/profile/plan |
| tests/contract/test_engine_fixture_contract.py | 38241944d78632b1143ccbe1a0a0e752534b9ec1 | KEEP 양 family cross contract/receipt 및 부작용 guard |

[P1G-04 원본 대조](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [5R-1B2 서비스 의미](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1B2-SERVICE-BOUNDARIES.md): Alzeo CA06 CPU embed/clipstral의 cpuset/threads, CA08 native speech의 taskset/threads, CA05 image/video job/output, CA07 OCR 멀티 member; ds4 disk/PLE/ATS 후보. SGLang static memory fraction과 vLLM GMU는 같은 수치 단위일 수 있으나 동일 의미 아님; llama.cpp total context와 slots는 별도이며 per-slot capacity를 추정하지 않는다. 기존 downloader/launcher 및 권한 유지. P2 resource inventory/planning, P3 runtime ownership, P4 protocol, P6/P9 서비스별 실제 proof에 연결 예정. non-text text token/generation을 강제로 표현하지 않으며, 실제 지원·실행/신규 upstream 채택 없음. 기존 22/29, R-01 ds4 DEFER, R-02 조건부 참고, R-03 G7/B02 및 P1G-03 composite gap 유지.

## 2. 구현 결정 및 제한
- 공통 v1 Schema/Hash/RECIPE/ENGINE 10 operations 유지. 기존 CapabilityMatrix 생성 signature에 trailing optional extensions=()만 추가: 필수 9 entries 그대로, demand()는 공통 전용, 대체/중복 불가. EngineExtensionKey는 exact 전체 EngineDescriptor(family, adapter_version, platform, backend_kind/digest)+kind+양의 schema version. matrix.extension(key)는 exact match만, 미등록/다른 버전/descriptor UNKNOWN(자동 fallback 없음).
- EngineCapabilityExtension은 별도 typed tuple of (local name, Support) 및 ExtensionResourceSpec. namespace는 위 key로 결정, 중복/공통 이름 충돌·raw type 거부. 동일 matrix 내 다중 schema version 허용하되 mixed descriptor 및 duplicate key 금지. 등록 개수/한 schema의 합산 필드 수 최대 64라는 bounded 선택. 이름과 선언 상태는 trusted adapter 작성, 임의 vendor/plugin discovery나 raw Recipe 확장 아님.
- ExtensionResourceEstimate/Profile: separate typed enum bytes/basis_points/threads 세 가지 최소 unit, static fraction과 common gmu 별개 이름/키; 이름·unit·integer/None·source_id·assumption_id·SampleTime·EstimateState, basis point 0..10000, unavailable None만. Profile은 exact key 및 recipe/engine/model manifest ExpectedIdentity(계획/운영 generation 미바인딩) 묶음. validate_extension_resources(matrix,key,expected,profile)는 이미 검증된 선언의 기대 identity를 caller에서 받으며 다른 key/identity STALE, 미등록 UNKNOWN, 미등록 field UNSUPPORTED, 누락 UNKNOWN, 잘못된 unit/MEASURED INVALID. 결과는 선언 profile shape 일치일 뿐 freshness/실측/용량/권한 proof가 아님. 측정 운영 evidence 및 새 unit/service 의미는 후속 versioned 계약·ADR/검증.
- 5C가 자체 합성 제3 adapter에서 descriptor-bound CapabilityMatrix.extensions 및 위 optional API를 사용하여 실질 추가 검증하도록 경계 확정. 이 단계에서는 inline synthetic metadata로 구조만 검증하며 새 concrete engine/format/fixture/Python SDK 추가 없음. 기존 두 Engine optional bundle은 비어 있으므로 미확인 UNKNOWN. 기존 공통 estimate_resources(profile)에서 optional type은 INVALID; 선택적 값을 기존 resource table에 섞지 않는다.
- engines/base.py match_declared_resource_profile(): 실제 동일했던 두 adapter의 descriptor 재확인, 독립 validator 호출, exact 선언 name 집합/size/source/state/unit/value, 정렬 return 및 family별 기존 오류 code/status만 공유. engine별 flags/capabilities/resource 의미/plan builder 독립. 새로운 memory 공식·전환·할당 없음.

## 3. 시험 및 근거
신규 tests/unit/test_engine_extensions.py 10 methods:
- 공통 9/14 불변 및 optional override 없음; exact namespace/family/version/platform/backend 및 state/복수 version.
- duplicate/reserved/raw type/mixed descriptor/limit/frozen; unit/range/zero/None/provenance/typed profile.
- optional profile 성공·unknown 보존, recipe/model/key/descriptor mismatch 및 runtime plan 무바인딩 검증.
- partial/extra/unit/측정/미등록 schema fail closed; v1 Recipe unknown field 및 unit 거부.
- 실제 기존 양 adapter에서 exact profile helper 결과·기존 오류 code/status·type 검증, no-effect spies.
- optional lookup/profile 검사 import/process/network/file no-effect.

로컬 CPU Python 3.12.16, exact head 44 관련 source/fixture/test 파일을 독립 임시 디렉터리에 가져와 변경 5 파일만 적용(기존 Fixture 및 원 시험 불변). 첫 신규 시험 시 사용 fixture에 존재하지 않는 estimate 이름(gmu, context) 참조로 2회 test setup KeyError; 실제 fixture의 weights 항목으로만 test 입력 정정, 검증 기준/제품 구현 변경 없음. 최종 명령:
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -q`: 58/58 OK.
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -q`: 56/56 OK(기존 46+신규 10).
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -q`: 6/6 OK.
- 변경 5 파일 py_compile PASS. 120 methods 합산 PASS(전체 저장소 회귀 아님), exact CI 대기. 5B-3 미체크, 5C/5D/6 원 조건 유지. P1.1 DONE/원 RC-01~11/64 variants·EA-01~12 보존. 실제 운영 NOT_CERTIFIED, P9 actual NOT_RUN, 전체 CPU SKIPPED_BY_POLICY. 실제 engine/모델/이미지/장비/서비스/GPU/네트워크/삭제/배포 없음.

## 4. 원격 exact 검증 및 수용
구현 head e020a87785ef35d1c184e556bd8aaf7c21e59a78, tree 5bf9ed186883ff51f83967f9c62cbb7f2adb072f, [CI 50246890205](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50246890205) SUCCESS, policy job 154972570508 step 3~12 SUCCESS; Recipe 58/58, Engine 56/56(기존 46+신규 10), 교차 계약 6/6, 문법 PASS. history-evidence/p03-runner-probe skipped.
- 18 files(신규 2/수정 16; 제품 4, 관련 시험 1, 영구 문서 13), 기존 recipe.py/schema/independent extension validator·flags/Fixture/기존 테스트/workflow 변경 없음. 신규 10 method 모두 실제 CI 실행 PASS. 공통 resource estimate tuple과 이름/단위/identity 불변, optional 선언 profile의 안전 분리만 수용. 5B-3/P1G-04 DONE.
- 다음 5C 한정 READY(마감 문서 exact CI/최신 delta 확인 조건): CA01 근거 기반 제3 자체 합성 SGLang text 후보 및 별도 synthetic-only format. 5B-1 plugin catalog, 5B-2 trusted format registry, 5B-3 optional schema/profile의 실제 조합 경계 시험. Core 및 기존 양 Engine 소스·기존 Fixture 변경 없는 독립 추가, 정확 family/version/identity/receipt, 비활성·폐기·다중 버전; 실제 vendor 코드/model/image/download/설치/실행 아님. 기존 원 EA/RC/P9, 권리·실기 조건 변경 없음. 체크 5 미완료, 공식 4/6, PR #11 Draft/Merge 보류.
