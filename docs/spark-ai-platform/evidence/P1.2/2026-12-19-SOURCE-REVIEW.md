# P1.2 체크 6 — 소스 검토와 원본 계승 수용

2026-12-19 KST / SOURCE_ONLY. 입력 `aadf354b31692871df96110546c6aca8d1f1c557`, tree `b9f21c01d8a13f82ef96dd51568cbc24e39f86c1`; develop `7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c`. [최종 평가](../../plans/P1-core/P1.2-engine-contract/FINAL-EVALUATION.md), [ADR-0005](../../adr/ADR-0005-ENGINE-EXTENSIBILITY.md), [ENGINE](../../contracts/ENGINE.md), [5R 판정](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R3-DISPOSITION.md).

## 실제 검토 결과
| 경로 / 실제 함수 | 좁은 수용 및 소비 제한 |
|---|---|
| `core/contracts/engine.py`: descriptor_from_recipe, validate_engine_recipe, ExpectedIdentity, match_generation, freshness, build_synthetic_launch_plan, build_stop_plan | frozen typed 값/정확 recipe·engine·manifest·plan/generation identity, 재검증 및 synthetic scope, check registry snapshot/hash/count/size, allowlisted argv/loopback/secret refs. 실제 서명/TOCTOU/owner authority 아님. StopPlan은 실행 없는 plan. |
| `core/contracts/engine_ports.py`, `engines/base.py`: _boundary, _guarded, discover_engine, observe_engine, _probe, health_probe, generation_probe, collect_metrics | 10연산 protocol과 명시 주입, pre/post deadline/cancel/clock domain·regression, provider 예외 redaction, reply kind/identity/freshness 및 bounded shape. false health와 generation/READY 분리. 동기 provider 강제 interrupt/실제 token count/protocol 아님. |
| `engines/vllm/{extension,adapter,plugin}.py`, `engines/llama_cpp/{extension,adapter,plugin}.py` | 각각 독립 validator/flags/launch_tokens/descriptor/factory, GMU·max_seq와 GGUF/slots/draft 차이. 공통 profile helper는 exact 선언 비교뿐, unit/semantics 자동 변환 없음. CA02/03 synthetic 전용. |
| `engines/registry.py`: PluginCatalog.describe/resolve/new_recipe_validators/historical_validators | immutable exact family/adapter version·schema·contract·eligible state, factory descriptor/10연산 검사, no fallback/auto import; retained parser와 new admission 분리. 저수준 AdapterRegistry와 직접 adapter API는 권한 게이트가 아니며 신규 composition은 catalog 사용. |
| `core/contracts/artifact_formats.py`, `core/contracts/identity.py`: _registry/_handler/_completeness/_manifest/_verify_one/verify_artifacts | 기존 형식 의미 보존, trusted scope/format/role/metadata bound 및 redacted callback 오류, strict parse/pin/path/stream bytes/hash/size/identity와 close 책임은 공통 유지. Handler는 reader나 실행자를 받지 않음. Unknown fail-closed. P1.1 golden/evidence 의미 유지. |
| `engines/sglang_synthetic/{extension,format,adapter,plugin}.py`, `EngineExtensionKey`, `validate_extension_resources` | 자체 format/typed namespaced optional capability/resource profile, 정확 adapter version 및 historical/disabled/retired 검증. common 9 필수 capability/기존 두 adapter 불변, 실제 SGLang 지원 아님. |
| `.github/workflows/platform-ci.yml`, `tests/test_layout.py` | 기존 CI triggers/permissions/검사 보존, Engine 2개 좁은 test step 추가; layout engines root만 추가. |

Git tree 1,242→1,322 blobs, 173 paths, 80 신규/93 수정/0 삭제. 기존 비문서 4개만 수정; 기존 실행 및 legacy 경로, RC 원장 보존. 새 source import는 stdlib 및 계약/명시 엔진 모듈, 실제 executor/transport/secret writer/engine install/network download 경로를 추가하지 않는다. 5C 기존 Core/Engine/Fixture 및 시험 불변의 단계 증거, 5D 기존 374/374 및 원장 7/7 blob 일치 기록 유지. 이번 평가에서 원장 선언 59/59 source/golden blob 재대조 일치. 기존 관련 9 P1.3 source pins 일치. 외부 참고 채택 없음.

## 실제 최신 CI

[CI 50409669486](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50409669486) SUCCESS; policy job 155532619287 step 3~12 success, history-evidence/p03-runner-probe skipped. 실제 로그에는 다음 테스트 모두 OK (128 method, 0 실패/오류/skip).
| 단계 | 명령(환경 PYTHONDONTWRITEBYTECODE=1) | 결과 |
|---|---|---|
| 9 | `python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v` | 58 tests / 0.254s |
| 10 | `python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -v` | 56 tests / 0.251s |
| 11 | `python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -v` | 14 tests / 0.266s |
| 3~8, 12 | 문서/경로·정책/layout·인벤토리·명시 리비전 guard·변경 소스 문법 | SUCCESS, SA08-F05 15 refusal cases 및 valid/omitted revision OK |

[이관 검증](2026-12-19-EA-TRANSFER.md)은 110 EA semantic rows/128 code methods 차이를 유지. [CI 50178988604](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50178988604), [50234254558](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50234254558) FAIL과 [50235248135](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50235248135) mock setup 정정 PASS, 이후 5B-2/3, 5C, 5D 실제 CI 역사 보존. 현재 별도 로컬 재실행, full CPU, 전체 P9 variant, 실기/실제 provider 모두 미실행(전체 CPU SKIPPED_BY_POLICY, P9 NOT_RUN). Raw protected log hash, runner 상세 version/arch 및 전체 case deadline proof는 미확보.

## SA·권리·검토 마감

SA-03/07/11의 계약/원본 근거, SA-04의 owner/manifest/observed 경계, SA-08의 명시 revision guard를 좁은 SOURCE_ONLY 결과로 대조. [5R 원본 재평가](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md) 및 37/37 후속 child 계획 검토 근거 유지. SA01-F25/SA04-F10/F14/SA01-F16/SA08-F05와 원 EA·RC trace는 [원 EA](../../plans/P1-core/P1.2-engine-contract/ORIGINAL-EA-TEST-PLAN.md), [이관](../../plans/P1-core/P1.2-engine-contract/TRANSFER-AND-CONSUMER-HANDOFF.md) 참조. 기존 87 REVIEW/NOT_RUN 및 SA08-F05 제한 수용, G1~G8/R-03 UNKNOWN/G7/B02/ds4 DEFER, 원본 보존/권한 경계 유지. 실제 외부 코드/모델 채택이나 인증 없음. Agent 자체 검토, 독립 승인 아님; review/thread 0/0 및 clean mergeable, develop protected=false 관측. 차단 검토나 최신 필수 CI 실패 발생 시 통합 금지. 
