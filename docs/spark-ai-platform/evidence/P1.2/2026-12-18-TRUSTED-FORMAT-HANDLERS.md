# P1.2 5B-2 — Trusted Format Handler 구현 근거

상태 DONE(5B-2 SOURCE_ONLY) / 로컬 및 exact platform-ci PASS / 2026-12-18. [계획](../../plans/P1-core/P1.2-engine-contract/ENGINE-EXTENSIBILITY.md), [5R-3](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R3-DISPOSITION.md), [ADR-0005](../../adr/ADR-0005-ENGINE-EXTENSIBILITY.md), [RECIPE](../../contracts/RECIPE.md), [ENGINE](../../contracts/ENGINE.md). 공식 4/6, PR #11 Draft. 착수 head 6d904b6ec2ac2bd3d758234f5022979e37fe0907, tree 3e1bae6dc64719a95d08841b81bec12f2325330b, [CI 50235468684](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50235468684) SUCCESS, develop 7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c(27 ahead/0 behind).

## 1. 실제 입력·원본 계승 대조
| 고정 입력 경로 | blob | 결정 |
|---|---|---|
| core/contracts/identity.py | 07b111cb84d84f4f9052e59c50bb1d9c6f5c968d | KEEP canonical/schema pin/path/duplicate/empty/byte size/hash/read identity/close; REFACTOR 두 format 분기 및 index role 고정 검사만 |
| core/contracts/recipe.py | 1e7b261a588e4261365a96bed9dad07f28b023d7 | KEEP v1 schema/역할/pin 및 trusted allowlists; ValidationPolicy trailing optional registry |
| core/contracts/recipe_provider.py | c430dd10896686a0f7a6d277787b9aa3fb2882d3 | KEEP guard_revision이 동일 policy로 두 선언 reparse 및 snapshot 비교 |
| core/contracts/engine.py | 321b11e2636a09c8769c62a4a4552a0671ddcb02 | KEEP reparse 및 exact plan/receipt binding; explicit format snapshot 불일치 거부 추가 |
| engines/vllm/adapter.py | 08c1122614592924860981564e74da764982459f | KEEP family validator/builder, policy 전달 |
| engines/llama_cpp/adapter.py | 9819c3bbf8a1cee2d70cdd31c4d3e26087ee83ac | KEEP 독립 family validator/builder, policy 전달 |
| tests/unit/test_recipe_identity.py | 89e0c74eb3ce99e11d4519968d0d7f1116a43a2f | KEEP golden/reader/error/cleanup 15 method |
| tests/unit/test_recipe_evidence.py | a779e3212e7886c530cd2e8a53a76901ad108296 | KEEP revision/evidence |
| tests/unit/test_engine_plans_ports.py | 4f904442d5828a78986cb075c80086d081bc1a5b | KEEP forged manifest/receipt/plan guard |
| tests/contract/test_engine_fixture_contract.py | 38241944d78632b1143ccbe1a0a0e752534b9ec1 | KEEP 양 family 6 교차 계약 |

[P1G-02 및 기존 연결](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [5R-1B1 engine/artifact](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1B1-ENGINE-ARTIFACT.md), [실제 caller](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1B3-CALLER-BOUNDARIES.md). 기존 Alzeo ckpt-fetch/gguf-fetch/prepare/switch downloader/launcher 및 completeness/size 증거는 유지하고 P2/P5 trusted reader에서 후속 연결; 신규 downloader/runner/manager 없음. 기존 22/29 CA 및 R-01 ds4 DEFER, R-02 조건부 참고, R-03 G7/B02 차단, P1G-03 composite/mmproj/derived view/OID 표현 차이는 보류. 외부 code 도입/복사 없음.

## 2. 구현 및 보호 경계
- NEW core/contracts/artifact_formats.py: frozen FormatHandler/MetadataRule/ArtifactFormatRegistry. exact (scope, format), role 집합·필수 callback·metadata role 및 크기(1..MAX_BYTES) 검증, 중복 거부. 모델/draft 두 범위만 등록; v1 tokenizer/ple/view opaque는 기존 scope-role 확인만 수행, 의미 검증으로 주장하지 않음. built-in safetensors/gguf 각 model/draft 4 entries, 기존 completeness/index 알고리즘과 error code 순서 이동. 등록 이름은 데이터 키일 뿐 자동 import/실행 없음.
- KEEP core/contracts/identity.py: manifest 재파싱, common pin/path/size/duplicate/stream/hash/identity/error/close. 등록 없는 model/draft는 UNSUPPORTED; invalid registry FAILED; explicit registry가 built-in 동일 key를 교체하려 하면 BLOCKED. 명시 registry에서 built-in 누락은 미지원, implicit fallback 없음. format callback은 immutable component 및 bounded verified bytes만 받음; raw 예외/잘못된 반환은 고정 FORMAT_HANDLER_FAILED, FormatIssue는 고정 코드. 맞지 않는 role/metadata 길이는 공통 거부, hash/size 우선, cleanup finally 유지. 콜백은 caller-owned trusted pure 코드이며 Python sandbox 아님.
- ADD ValidationPolicy.format_registry(default None → v1 built-ins); 기존 호출 signatures/positional fields/JSON schema/bytes/digest/error/status 유지. explicit registry는 frozen identity equality snapshot이며 ArtifactManifest/ArtifactCheck의 trailing default None transient 참조로만 연결; canonical manifest/recipe/plan body/hash에 포함하지 않음. parse, verify, guard_revision, validate_engine_recipe, 양 adapter 및 build_synthetic_launch_plan이 동일 policy를 소비하고 다른 snapshot의 선언/검증 결과를 거부. 명시 변경 시 원 canonical bytes부터 재parse/reverify 필요. 기존 기본 ArtifactCheck 3-arg 구성 호환. 참조는 in-process 신뢰 경계, durable receipt나 서명/권한 proof 아님; P5 history는 원 bytes 및 versioned 정책 별도 책임.
- 5C의 third synthetic engine/format 완전 통합은 미착수. 기존 두 family 소스/fixture 및 실제 service 변경 0.

## 3. 추가 시험(10 methods) 및 로컬 결과
tests/unit/test_recipe_formats.py:
1. exact registry shape, duplicate/frozen, invalid registry fail closed
2. unknown/scope/disabled 및 built-in override 차단
3. 기본/명시 built-in golden bytes/digests/component 동일 및 byte count/size
4. inline synthetic format, role/metadata bound, 정확 callback 및 4 no-effect spies
5. common path/pin/duplicate/owned-local digest guard (callback 미호출)
6. hash/size/observed scope 불일치 시 metadata 미호출
7. metadata 거부/잘못된 반환/예외 및 reader close, manifest callback 예외 redaction
8. opaque auxiliary 동일, 의미 callback 미호출
9. registry snapshot mismatch: reader 이전 거부, revision/Engine reparse 동일 정책
10. 실제 기존 양 synthetic adapter의 same-snapshot plan 유지, 다른 snapshot receipt 및 재parse 거부

로컬 CPU Python 3.12.16, exact head에서 내려받은 P1 관련 원본 파일과 fixture의 독립 임시 디렉터리에서 변경 파일만 적용. 기존 fixture bytes 불변. 실제 명령(2026-12-18):
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -q`: 58/58 OK (기존 48 + 신규 10).
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -q`: 46/46 OK.
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -q`: 6/6 OK.
- 전체 110 methods PASS(고유 suite별 합산); 전체 저장소 회귀 아님. remote exact platform-ci 대기, 5B-2 체크 미체크. P1.1 DONE/원 RC·64 variants/EA-01~12 및 5D 원장 조건 유지, P9 actual NOT_RUN, 운영 NOT_CERTIFIED. 실제 engine, 네트워크, 모델/이미지, 서비스, 장비/삭제/배포 없음.

## 4. 원격 exact 검증 및 수용
구현 head e473dbdc19baac368f7901b6dce264c82db59e96, tree de3ab174dfb46ea276594a70c8f5dbd6a1859df6, [CI 50245164717](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50245164717) SUCCESS, policy job 154966934534 step 3~12 SUCCESS; Recipe 58/58(기존 48+신규 10), Engine 46/46, 교차 계약 6/6, 문법 PASS. history-evidence/p03-runner-probe skipped.
- 18 files(신규 3/수정 15; 제품 4, 관련 시험 1, 영구 문서 13), 직접 기존 두 engine adapter/extension, 기존 시험/fixture·workflow 변경 0. 새 합성 format test의 의미는 독립 format registration 검증뿐이며 5C 제3 실제 합성 adapter의 전체 수용을 대체하지 않음.
- 5B-2 DONE(P1G-02), 기존 5R/5B-1 및 P1.1 DONE 유지. 다음 5B-3 한정 READY(마감 문서 exact CI/최신 delta 확인 후). P1G-04 공통 9 capability/14 units 및 immutable identity 유지, 실제 동일 의미만 공통화하고 새 unit/공통 의미 필요 시 버전·ADR/회귀 검토. non-text/GMU/PLE/ATS를 동일 의미로 치환 금지. 5C/5D/6 원 조건, P9 actual NOT_RUN, 운영 NOT_CERTIFIED, Draft 및 Merge 보류, 공식 4/6.
