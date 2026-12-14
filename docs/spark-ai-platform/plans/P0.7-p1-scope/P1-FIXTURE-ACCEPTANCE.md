# P0.7-4 — P1 두 엔진 Fixture 및 기술 수용시험 명세

상태: DESIGN_SPECIFIED / SOURCE_ONLY. 입력 `719be9fcef2a70b0d4359c58b127e7c4ae8c0bf6`, platform-ci 49368565824 SUCCESS. P0.7-4 정적 설계 범위의 수용 문서이며 모든 아래 시험은 NOT_RUN. [P0.7 계획](implement_plan.md), [P1 계획](../P1-core/implement_plan.md), [P1 위험 및 게이트](P1-GATES-AND-RISKS.md). 실제 P1 착수는 P0.8 수용·통합 후.

## 1. 엔진 선정 및 기존 근거

첫 두 distinct engine fixture로 **vLLM(CA02)** 및 **llama.cpp(CA03)**를 선정한다. [C-03](../../research/comparisons/ENGINE-COMPARISON.md), [C-07](../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md), [ADR-0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [Lane 지도](../../audits/LANE-CONTRACT-MAP.md), [Adapter 지도](../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md)의 기존 근거에 따른다. 동일 모델 계열의 두 기존 Lane이라도 format/quant/engine/draft와 인자 의미가 달라 immutable identity를 별도 검증할 수 있다. 실제 Flash-Next 모델의 교환 가능성, 성능, 운영 적합성을 주장하지 않는다.

| 비교 조합 | 판단 |
|---|---|
| vLLM + llama.cpp | 채택: HF repo/revision 기반 Safetensors와 split GGUF, engine-specific argv 및 KV/context/concurrency/draft/file identity의 차이를 최소 두 fixture로 검증 |
| vLLM + SGLang | 후속 확장 후보: 서로 다른 엔진이나 HF/컨테이너 계열의 공통점이 많아 첫 slice의 format/파일형식 차이를 보여주기에는 상대적으로 제한적 |
| vLLM + TensorFold | 후속 후보: view generation/RO blob mount 등 특수 경계는 유지하되 첫 slice에 실제 view promotion/권리 미확인 artifact를 도입하지 않음 |
| Ollama 포함 | 후속 engine 후보; 기존 Lane 없음. Ollama protocol adapter는 P4와 구분 |

### 직접 재조회 근거 (입력 SHA 고정)

| 기존 파일 | blob SHA / 줄 | 기술 설계 입력 |
|---|---|---|
| `systemd/qwen38-flash-local.service.template` | b99527a37efde5ff4ab83863289b876ca0ed0b90 / 77–120 | vllm serve MODEL, revision, served-model-name, max-model-len, max-num-seqs, GMU, FP8 KV, MTP/b12x/PLE; 별도 middleware; shell/docker 실행은 복사하지 않음 |
| `lanes/install-flash-local.sh` | be99cb7a26c2a3953b51efa677df41952a338731 / 95–135 | 고정 image digest, model revision, MTP replacement identity; 실제 모델/PLE/hash/권리는 별도 |
| `systemd/qwen38-flash-unsloth.service.template` | b9303893feb06e2b84dc6e76bb8b1c58f04a0115 / 72–91 | -m, --alias, -c, slots/KV/YaRN/load, -md, spec-type, api-key-file; GGUF checker와 RO mount. 실행/secret 파일 접근 제외 |
| `lanes/install-flash-unsloth.sh` | 679fd52e4d775f73f0c9afb18c3fc5a1b885e236 / 99–139 | Q4/IQ3 별 4개 GGUF part, PATH=SHA256:SIZE, 별도 draft repo/revision/file, image digest |

4/4 blob은 [P0.6 지도](../../audits/LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md)와 [Lane 지도](../../audits/LANE-CONTRACT-MAP.md)의 원본과 일치한다. 기존 SA-03/07의 P0.7-2 분석을 재사용한다. 새 제품 코드·실제 이미지/가중치 다운로드·실제 엔진 실행 없음.

## 2. 합성 Fixture 정의

Fixture 식별자는 테스트 전용이며 실제 repo/model/image의 권리 또는 실행 가능성을 나타내지 않는다. 자체 작성 JSON/bytes 및 가짜 image/model identity, injected clock/observation/transport/executor를 사용한다. 합성 manifest는 파일 바이트에서 실제 SHA-256을 계산해 golden/변조 검증에 사용하되 모델 파일 형식 자체의 실물 파싱은 요구하지 않는다. 아래 값은 설계 예시이며 장비 운영값이 아니다.

| 필드/의미 | FX-VLLM-01 | FX-LLAMACPP-01 |
|---|---|---|
| 엔진 family / 참조 Lane | vllm / flash-local | llamacpp / flash-unsloth 및 iq3 variant |
| backend | fake container descriptor | fake container descriptor |
| model | 합성 repo/revision, safetensors, 별도 index/manifest 및 shard | 합성 repo/revision, gguf, 4-part manifest와 첫 part 경로 |
| quant / draft | test-only NVFP4 표현, 선택적 MTP descriptor; replacement provenance 별도 | test-only GGUF Q4/IQ3 표현, 별도 draft repo/revision/part 및 algorithm descriptor |
| context/concurrency | 예시 4096/2, typed max_model_len/max_num_seqs | 예시 4096/2, typed context/slots (총 context와 slot별 의미 별도) |
| resource | 고정 합성 GPU profile 및 engine extension; GMU/PLE/ATS는 선언·estimate 입력, 실제 admission 아님 | 고정 합성 GPU profile 및 GGUF lazy/load/host cache extension; vLLM GMU와 동치 아님 |
| plan argv 구조 | vllm, serve, MODEL, --revision, REV, --served-model-name, ALIAS, --max-model-len, CTX, --max-num-seqs, N 등 허용 typed 옵션 | llama-server의 논리 실행자, -m, FIRST_PART, --alias, ALIAS, -c, CTX, typed slots, -md, DRAFT 등 허용 typed 옵션 |
| port/bind/auth | 합성 loopback backend/port, secret ref만 | 합성 loopback backend/port, secret ref만 |
| observation | scripted image/manifest presence, process/generation identity, health/generation 응답 | scripted 동일 공통 관측 + missing part/draft 및 variant 차이 |

두 fixture의 capability matrix는 합성 테스트 선언이다. streaming/tools/embeddings/vision/speculative decoding/PLE/context/logprobs 및 kind별 항목을 SUPPORTED/UNSUPPORTED/UNKNOWN으로 표현한다. 두 family에 대해 일부 지원/미지원/미확인 및 고의로 서로 다른 capability 값을 주입하여 dispatch/validation 차이를 시험한다. 실제 엔진의 해당 기능을 인증하는 표가 아니다. SGLang/TensorFold/Ollama/native/CPU/비텍스트를 삭제하지 않으며 전체 22 Lane 선언 회귀는 별도 책임 P1.3/P1.4. 미등록/미구현 engine은 명시적 UNSUPPORTED/UNKNOWN; 동일 generic fake 하나에 family 문자열만 바꿔 두 엔진으로 세지 않는다.

## 3. Recipe Schema 및 canonical digest 기술 조건

[RECIPE v0](../../contracts/RECIPE.md), [ADR-0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md) 요구를 유지한다. 구현 세부 필드 이름/모듈 경로는 P0.7-5 및 P0.8-5.1에서 확정하고 schema 버전과 canonicalization 버전의 정확한 알고리즘·golden vector를 P1.1 계획에 명시한다.

| 영역 | 최소 계약 |
|---|---|
| identity | schema version, canonicalization version, immutable recipe ID/revision, trust class, provenance, canonical digest; public alias 및 mutable 관측과 구분 |
| model/engine | repo+immutable revision 또는 승인된 canonical owned local path; format, quant, file manifest/hash, tokenizer/draft/PLE/view identity(해당 시); adapter version, platform, immutable image digest 또는 native runtime identity |
| settings | typed context/concurrency, explicit native/default 의미, structured argv/env/mount/port 및 allowlisted engine-specific extension; extension의 명시적 타입/단위/범위; secret ref만 |
| resources/capabilities | GPU/host/disk/weights/KV/draft/PLE 등 engine별 policy/estimate, observed/estimated/unavailable 분리, capability 및 orchestration policy/verification plan |
| digest | 검증 후 versioned canonical serialization의 UTF-8 bytes에 SHA-256. 객체 키/무의미한 JSON 공백·직렬화 순서에 독립, 배열/argv 순서 보존. digest 필드 자체·외부 관측/evidence receipt는 self-reference 방지를 위해 identity body에서 분리; 검증 계획/정책은 identity에 포함. 숫자 표현·Unicode·default/absent 처리 규칙을 명시하고 동일 canonical body는 동일 digest, identity 변경은 다른 digest. 구현 P1.1에서 정확한 알고리즘/독립 golden bytes/hash를 고정; 부동소수/NaN/Infinity/duplicate key의 모호성 거부 또는 버전 규칙으로 명시. |
| fail closed | unknown schema/field/extension, 타입 coercion, 누락/이동 ref, 임의 shell/hooks/credential template, secret literal, 승인 root 이탈, 미승인 mount/env/remote-code, 권리 UNKNOWN/BLOCKED의 실제 채택 거부. 합성 fixture trust는 실제 승인 아님. |

## 4. 수용시험 명세 — Recipe (P1.1/P1.4)

모든 케이스는 NOT_RUN. 하나의 ID가 여러 입력 variant를 포함하면 각각 assertion 및 결과를 남긴다.

| ID | 시험 입력/조건 | 기대 결과 |
|---|---|---|
| RC-01 | 두 합성 정상 Recipe; explicit native/default, typed extension | strict validation 성공, immutable body 및 digest 반환; 다른 format/engine identity 구분 |
| RC-02 | key 순서/공백만 변경, 동일 canonical body | 동일 digest/bytes, 독립 golden vector 일치 |
| RC-03 | revision/image/model hash/quant/draft/tokenizer/PLE/context/argv 순서/정책·verification plan 중 하나 변경 | 각각 새 digest; 이전 evidence는 해당 변경 영향에 대해 재사용 불가 |
| RC-04 | 기존 activated revision 수정 요청, digest 불일치 또는 외부 receipt 변경 | in-place 변경 거부; 새 revision 필요. digest 불일치 거부; 별도 receipt는 identity를 바꾸지 않음 |
| RC-05 | unknown schema/key/중첩 key/extension namespace, duplicate key, 누락 필수 필드 | 명시 검증 오류; 임의 무시/기본값 강제 금지 |
| RC-06 | int 필드 bool/float/string, 음수/0/범위 초과, NaN/Infinity | 필드별 타입/범위 및 비유한 수 거부 |
| RC-07 | branch/tag/latest-only, missing/empty/dangling revision, 잘못된 digest | 거부, fallback/write 0 (SA01-F16/F25; 기존 SA08-F05 회귀 유지) |
| RC-08 | 잘못된 format/manifest, same-size corruption, wrong revision, missing shard/part/draft, empty index, unreadable | integrity/identity 실패 또는 UNKNOWN; READY 불가 (SA04-F10/F14) |
| RC-09 | 경로 traversal/symlink escape, 외부 root, 임의 mount/env/secret 값/credential template/shell/hook/remote-code | 거부 또는 권리/승인 BLOCKED; 실행/파일 변경/secret 로그 0 |
| RC-10 | alias 같고 revision/quant/engine 다름; legacy native 생략 및 1m/64 profile 의미 | alias와 digest 분리, 기존 선택 의미 보존; 실제 레거시 기본값을 임의 변경하지 않음 |
| RC-11 | upstream-reported, heuristic, 미실행/실패 evidence; mismatched engine/model/hardware/test version | 검증 수준 자동 승격 금지; V0~V8 기존 의미와 영향 무효화 유지 |

## 5. 수용시험 명세 — Engine Adapter (P1.2/P1.4)

[ENGINE v0](../../contracts/ENGINE.md)의 10개 연산을 양 fixture에서 각각 시험한다. 다음 12개 ID는 엔진별 정상·부정 시나리오 그룹이며 실제 실행 결과가 아니다. 모든 plan은 immutable typed data, 외부 호출은 injected fake만 사용한다.

| ID / 연산 | 입력·고장 주입 | 기대 결과 |
|---|---|---|
| EA-01 discover | 정상 descriptor, unknown/unsupported family, missing image, 조회 오류/timeout | declared와 observed 분리; PRESENT/ABSENT/UNKNOWN 명시, lookup 실패를 존재/ready로 승격 금지 |
| EA-02 capabilities | 서로 다른 fake capability, 미지원/미확인 옵션 | 명시 상태 및 오류; 공통화하면서 옵션 조용히 삭제 금지 |
| EA-03 validate_recipe | 정상 각 fixture, 다른 family extension/format, RC 부정 입력 | 해당 engine typed 검증, 잘못된 입력 거부 및 mutation 0 |
| EA-04 estimate_resources | 서로 다른 context/KV/draft/PLE/host profile, unsupported GPU mode, 부족/unknown 입력 | typed estimate/estimated/unavailable 상태, cgroup cap ≠ GPU reserve, admission 승인 아님 |
| EA-05 build_launch_plan | 각 family 정상 input, escaped path/unknown flag/missing artifact | immutable image/model refs, structured argv/approved scoped mounts/port/secret ref; vLLM와 llama.cpp 인자 구조 차이 검증, invalid 거부; 실제 launch 0 |
| EA-06 observe | synthetic image/container/service/start/generation, stale/malformed/omitted/missing identity | 관측 provenance·age·UNKNOWN·stale 구분. legacy running yes만으로 owner/READY 확정 금지 |
| EA-07 health | healthy/unhealthy/timeout/malformed HTTP-like fake 응답 | health 결과와 generation evidence 독립; TCP/active/models 또는 HTTP OK만으로 serving READY 불가 |
| EA-08 generation_probe | 정상 bounded fake reply, malformed output, timeout/cancel, target mismatch, health-only, launch 후 오류 상태 | 응답/identity/timeout 오류 구분, 잘못된 generation에서 readiness 증거 없음; probe가 launch/restart/restore하지 않음 |
| EA-09 stop_plan | current expected identity, stale/wrong owner/unknown/missing identity | 승인 Runtime이 사용할 scoped plan 또는 차단 결과만, 이름/포트만으로 실행 계획 승인 금지; stop/kill 0 |
| EA-10 collect_metrics | 정상 fake metrics, missing/malformed/stale/timeout | typed metrics와 unavailable, zero와 unknown 구분; 실제 성능/GB10 검증 주장 금지 |
| EA-11 cross-family | 동일 alias/일부 공통 설정, 잘못된 GGUF part, vLLM 전용 extension을 llama.cpp에 전달 | 서로 다른 engine/format/identity/argv; unsupported의 명시 오류 및 실제 실행 금지 |
| EA-12 side effects | 모든 연산 성공/실패 경로에 fail-on-call executor/network/host write/credential spy | fake 관측만 허용, real subprocess/docker/systemd/network/download/install/fetch/prepare/cleanup/secret read/host mutation 0; 테스트 자체 합성 temp file 생성은 격리 허용 |

실제 Runtime의 start/stop/switch/reconcile/journal/lease, admission, crash/rollback은 P2/P3/P5/P8에서 기존 계약대로 검증한다. EA-08의 launch 후 오류는 fake scripted observation 입력이지 실제 launch 시험 아님. EA-05/09는 실제 실행권한을 부여하지 않는다.

## 6. 기존 Lane 호환 회귀 — P1.3/P1.4

| ID | 시험 | 기대 결과 |
|---|---|---|
| LG-01 | registry 22 Lane/29 switch target/CA01~08의 frozen baseline 비교 | ID/kind/engine/port/alias/provider/target/64GB 선언 보존; 중복/누락/묵시적 rename 금지 |
| LG-02 | GPU switch 18, GPU OCR side 1, CPU side 3 및 비텍스트 분류 | CPU/native/비텍스트를 text Docker adapter로 강제하지 않음; OCR 병행 승인 또는 자원 수용 주장 금지 |
| LG-03 | 27b/flash 기존 2 Lane/1 engine/9 builtin profile 및 native/1m/64, root installer 9 target 대 전체 29 | 기존 선언·예약 ID·pin/variant/alias/default 의미 보존; 22개 모두 기존 Recipe 지원이라고 승격 금지 |
| LG-04 | FX 참조 Lane의 immutable pin/typed argv/variant 및 explicit revision fallback 부정 회귀 | flash-local과 flash-unsloth(-iq3) distinct mapping 및 existing explicit revision guard 유지; unknown/unsupported 명시 |
| LG-05 | 기존 boot/installed/pending/serving/health 분리, legacy wrapper disabled default | 기존 unit/installer/client 및 운영 경로의 기본 동작 유지; 신규 authority 및 real mutation 0 |
| LG-06 | immutable plan/recipe evidence mismatch 및 과거 FAIL/NOT_RUN/SKIP 보존 | local fixture 결과를 실제 engine/model/V3~V8/운영 인증으로 승격하지 않음 |

## 7. 책임·종료 및 제한

| 기술 단위 | 수용시험 그룹 / 이후 상세 |
|---|---|
| P1.1 | RC-01~11 schema/digest/trust/identity |
| P1.2 | EA-01~12 두 distinct fixture, adapter contract; RC 관련 engine validation |
| P1.3 | LG-01~05 및 RC-07/10, EA-05/12의 계승 경계 |
| P1.4 | RC/EA/LG 전체 관련 정상·부정·회귀 및 증거 수용, LG-06 |

총 29개 기술 시험 그룹(11 RC + 12 EA + 6 LG). 모든 variant의 case count/명령/파일/환경 및 정확한 canonical algorithm은 P0.8-5.1 상세 실행 계획과 P1 구현에서 구체화한다. 각 P1 변경의 관련 L0~L3 시험 및 platform-ci, 실제 Phase 수용과 전체 CPU/GB10/운영/Release 별도 게이트 유지. [시험 규약](../../workflow/TESTING-STANDARD.md), [검증 게이트](../../workflow/VERIFICATION-GATES.md), [권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md). 4개 직접 위험 모두 REVIEW/NOT_RUN, B 후보 및 실제 채택 G1~G8 유지. 어떠한 실제 fixture 파일/제품 코드도 이번 단계에 작성하지 않는다.

정적 검토 환경: GitHub connector 고정 SHA 원격 조회, 기존 원본 4개 blob/줄 및 기존 계약/ADR/비교/지도 검토. 시험 실행·로컬 shell/exit code 해당 없음. P0.7-4 DONE은 기술 명세 산출물에 한정. 다음 P0.7-5 기술 구현 단위·모듈 경계, P0.7-6 설계 결정/이관, P0.8-5.1 상세 child별 실행 계획. 신규 제품 시험 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.
