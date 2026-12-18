# P1.2 5C — 제3 자체 합성 Engine/Format 독립 통합

- 2026-12-18, SOURCE_ONLY / **5C DONE**, 로컬 및 원격 exact CI PASS.
- 입력 head `ef82939c99dd893e1334cd59aaaed32f9f9ddd81`, tree `bd9d73769b364c7a87272c7dd3b6595e91503f26`, [CI 50247086546](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50247086546) SUCCESS; develop `7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c`, 31 ahead/0 behind. [PR #11](https://github.com/kjlee-inlct/spark-ai-platform/pull/11) Draft.
- 기준: [5C 원 조건](../../plans/P1-core/P1.2-engine-contract/ENGINE-EXTENSIBILITY.md), [P1G-05](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [5R-1B1](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1B1-ENGINE-ARTIFACT.md), [5R-1B2](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1B2-SERVICE-BOUNDARIES.md), [5B-2](2026-12-18-TRUSTED-FORMAT-HANDLERS.md), [5B-3](2026-12-18-NAMESPACED-CAPABILITY-RESOURCE.md). 원 CA01의 native/text 및 1m/64·static fraction/DFLASH 차이는 설계 근거이며 vendor 정확성 증거가 아님.

## 구현 및 불변 경계

- 신규 패키지 `engines/sglang_synthetic/` 5개 파일: 자체 합성 family `sglang-synthetic` (실제 `sglang`과 별도), native descriptor 가짜 pin, text common 9/14 유지; `sglang-fixture` 및 `--fixture-*` 논리 토큰만. context 1,000,000/slots 64는 합성 선언, 실제 capacity 추론 금지. DFLASH/CPU unknown, static fraction 7250 basis points는 GMU가 아님. optional key는 exact descriptor/kind/schema, declaration identity 및 값/state/source를 별도 가족 method로 재검증; 공통 10연산 변경 없음.
- `plugin.py`: 1 ACTIVE, 2 EXPERIMENTAL, 같은 extension schema 1 / 개별 validator와 factory / profile revision 1 또는 2 exact. 기존 두 등록과 합성 plugin의 composition은 시험에서만 명시 생성. disabled/deprecated/retired 차단, retained parser historical read-only, metadata-only tombstone에서 parser/factory 없음. 기존 raw low-level API는 권한 게이트 아님. durable registry 및 운영 권한은 후속 P3/P5.
- `format.py`: model 전용 `synthetic-sglang-v1` exact index+weights/128B metadata bound; 자체 작성 toy bytes와 index membership, 공통 hash/pin/path/cleanup. 기본 registry에 자동 추가 안 함. 동일 이름의 별개 registry snapshot에서 작성한 transient proof 재사용 거부. 실제 safetensors/GGUF/vendor format 별개, 지원 주장 없음.
- 신규 Fixture 3 파일 `tests/fixtures/p1/engines/fx-sglang-synthetic-01{,-bytes,-plan}.json`, 신규 `tests/contract/test_engine_sglang_synthetic_contract.py` 8 methods. 기존 Core·Engine source, 이전 fixture/test, CI workflow 수정 없음(기존 파일은 영구 문서만 수정). 실제 외부 소스/SDK/이미지/model/download/runtime/설치/서비스/secret 접근 없음.

### 입력 불변 근거 (Git blob)
| 경로 | 입력 blob |
|---|---|
| `core/contracts/engine.py` | `4c1ebd2c09766c35509cada2519e3687eb940986` |
| `core/contracts/engine_ports.py` | `354dc50b92df5e41e8ce68c296f0ae0852aeb31e` |
| `core/contracts/recipe.py` | `a0de8c3830f0fee984a8b154c1ff9b84dbaca785` |
| `core/contracts/identity.py` | `d735bad8f21288e170cb837460150648b2d8d7d1` |
| `core/contracts/artifact_formats.py` | `22d506f407987307b380a64f9841521fee017dde` |
| `engines/base.py` | `dd4a23246883bfa7aebae65ee8cf46aa65b1bebb` |
| `engines/registry.py` | `b35f19841400042618d5f7e06995da8ad43adc45` |
| `engines/vllm/adapter.py` | `7f9e9a3da0547f1b7c07de8f8326c344dd1f8e1f` |
| `engines/llama_cpp/adapter.py` | `d5381ccc3839d53430bb52675e14a3b86433cc12` |
| `engines/vllm/extension.py` | `2d3391025dd5c78372545f9bbeea91d51d81c70e` |
| `engines/llama_cpp/extension.py` | `2e64ddbd77bafcae15043a71661efc05aea85d44` |
| `tests/contract/test_engine_fixture_contract.py` | `38241944d78632b1143ccbe1a0a0e752534b9ec1` |

## 합성 검증 (로컬 CPU, 정확 입력의 관련 소스 45 files + 신규 9)
| 시험 | 결과 |
|---|---:|
| `python3 -m unittest discover -s tests/unit -p 'test_recipe*.py'` | 58/58 |
| `python3 -m unittest discover -s tests/unit -p 'test_engine*.py'` | 56/56 |
| `python3 -m unittest discover -s tests/contract -p 'test_engine*.py'` | 14/14 (기존 6 + 신규 8) |
| 합계 | 128/128 |
| 신규 golden: 독립 stdlib JSON sorted compact/SHA256 재계산 | 4/4 |
| 신규 파일 compileall | PASS |

8 methods: 3개 family explicit composition + 기존 plan golden, 동일 family exact 1/2/schema/opt-in/중복/contract version 거부, 수명주기/과거 parser/tombstone, format scope/manifest/byte/bounded metadata 및 snapshot, optional capability/resource exact identity/단위/상태/값, 엄격 family 선언/unsafe/native/GMU, golden+receipt stale/운영 승격 차단, 10 연산(+optional) 및 외부 효과 mock(파일/프로세스/소켓/동적 import 호출 없음). 최초 로컬 신규 receipt assertion enum `MATCH` 오기(`MATCHED`가 실제 API) 정정 후 전체 통과; 실패 은폐 아님. Mock은 지정 API 경계 검증, 실제 sandbox/권한/장비 증거가 아님.

### 독립 합성 Golden
| Identity | SHA-256 |
|---|---|
| Recipe | `2fb5e9afd35c475ae02fccdbca603ca81a8e924729cd2837b8ce53c5973230bd` |
| Engine | `08c0fa9567ca73a1e3d7a0c5caa3f8ecf8392197599b2a29720dde2f1bf99c13` |
| Model manifest | `62f0c1d47e09adca2f3c4cfcc8f17c6db897e465b595cb8904966cf3ad2ce501` |
| Launch plan | `2251ee9e5ffac0203c33d9e091ad384dded9a9b7e662638bad7ca1c39fc27013` |

2 artifacts / 78 bytes / SYNTHETIC scope. v2 recipe/engine/plan digest 분리(동일 model manifest). 같은 runtime label로도 receipt STALE, local provenance UNKNOWN.

## 수용 경계
원 5C 수용: exact CI 및 원격 delta 확인 후 DONE; 공식 P1.2 4/6 유지. 5D는 원 EA-01~12·RC 및 확장 variant stable ID와 source/receipt/환경/결과/권리 P9.1/2 이관; 기존 P1.1 원장 불변. 6 최종 평가/통합은 이관 및 exact CI 이후. P9 actual NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, R-03 G7/B02 UNKNOWN, ds4 DEFER, 운영 NOT_CERTIFIED.

## 원격 exact CI 및 delta 판정
- 구현 head 6ce003f7c1630af6e067068dd6494dd3b894f328, tree a6e4ff4293c2bd0bc0680aa43389cdcc40286ec2, [CI 50249128524](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50249128524) SUCCESS, policy job 154979921076 step 3~12 SUCCESS; Recipe 58/58, Engine 56/56, 교차 계약 14/14(기존 6+신규 8), 문법 PASS. history-evidence/p03-runner-probe skipped. job logs에서 신규 8개 method 이름과 각각 ok, 58/56/14 전체 OK 확인. exact PR event 기준. 전체 장비/운영 시험을 대체하지 않는다.
- 부모 ef82939c99dd893e1334cd59aaaed32f9f9ddd81 → 구현 6ce003f7c1630af6e067068dd6494dd3b894f328 compare: ahead 1 / behind 0 / 21 files. 신규 package 5, fixture 3, 계약 test 1만 added; 기존 Core/Engine/Fixture/test/workflow modified 0, 영구 문서 11 modified 및 근거 1 added. 외부 신규 코드 채택 없음. 기존 공식 6개 checkpoint 및 원 시험 보존.
- 수용 5C DONE, 5D 한정 READY. 최종 문서 commit exact CI는 별도 확인 필요; PR Draft/Merge 및 실제 실행 보류.
