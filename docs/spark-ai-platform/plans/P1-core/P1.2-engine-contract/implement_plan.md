# P1.2 — Engine 계약 및 독립 합성 Fixture

상태 IN_PROGRESS 1/6 / P0.8-5.1 부분 B 상세 계획, 실제 구현 진행 중. Parent P1; P1.1 수용·통합 및 P0.8 종료/READY 선행. SOURCE_ONLY. 입력 68bbe8e2c86b0b86285a452eb5160c71ecb51197, PR #9 Draft; CI 49490370878 FAILURE(task.md 행 형식), 본 checkpoint에서 정정. 예약 branch feat/p1.2-engine-contract, PR 제목 [P1.2] feat: 엔진 계약 및 Fixture, base develop, 선행 P1.1 PR 번호는 실제 착수 시 확인. (계획 당시 신규 branch/PR 미생성). 2026-12-18 P1.1 통합 검증 완료, 실제 branch 생성 및 착수 입력 확인. [착수 근거](START-READINESS.md). PR #11 Draft, 체크 2A 시험 PASS, 체크 2B CI PENDING.

2026-12-16 [구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용: 필수 최소 검사 후보 — 두 fixture distinct validator/plan 대표 정상(EA-03/05), wrong family/extension(EA-11), owner/generation/health mismatch(EA-06/07/08/09), EA-12 side effect 및 변경 관련 필수 안전 검증. 전체 원 명세/명령/합격 조건은 P9.1/2로 이관하며 기존 필수 CI 및 실제 변경 관련 안전 시험 유지. 아래 전체 variant PASS는 P9 판정 기준. 실제 child SOURCE_VERIFIED + 명시 TEST_DEFERRED register, 원 FAIL/권리/승인 보존. P9 상세 계획 -5.9; 실제 실행 NOT_RUN.

## 1. 범위와 근거
[P1.1](../P1.1-recipe-schema/implement_plan.md), [상위 P1](../implement_plan.md), [ENGINE v0](../../../contracts/ENGINE.md), [RECIPE](../../../contracts/RECIPE.md), [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [P0.7 모듈 경계](../../P0.7-p1-scope/P1-MODULE-BOUNDARIES.md), [수용시험](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md), [위험/게이트](../../P0.7-p1-scope/P1-GATES-AND-RISKS.md), [공통 구현 경계](../../P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md), [F01/F03/F07](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [C-03](../../../research/comparisons/ENGINE-COMPARISON.md), [C-07](../../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md), SA-03/07/11.
이번 원본 직접 재조회: systemd/qwen38-flash-unsloth.service.template blob b9303893feb06e2b84dc6e76bb8b1c58f04a0115, 72–91행(GGUF -m/-c/-md, slots/KV/RO mount/secret ref); lanes/install-flash-local.sh blob be99cb7a26c2a3953b51efa677df41952a338731, 95–135행(immutable image/revision, GMU, MTP replacement hash/provenance). P0.7 고정 근거와 일치. 나머지 두 blob은 P1.1 재조회 기록을 재사용. [보존 상태](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md) 및 [갱신 경계](../../P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md) 유지.
목표: ENGINE 10개 연산, vLLM(CA02) 및 llama.cpp(CA03)의 독립 validator/plan builder 및 synthetic fixture, immutable plans, capability/resource estimate/health/generation/metrics. 비목표: 실제 launch/stop/probe/network/engine package 설치, GPU/모델 다운로드, admission/reservation, Runtime READY 판정, registry write/activation, 기존 서비스/installer/CLI 수정. 나머지 엔진 실제 지원 및 외부 권리 해제 아님.

## 2. 예정 자료형·안전 계약
Python 3.12 stdlib, frozen dataclass 및 tuple/immutable snapshot. P1.1 Result[T]/ValidationIssue/ValidatedRecipe/ArtifactCheck/EvidenceIdentity 공통 타입 재사용(실제 구현 시 의미 유지하며 signature 대조). INVALID/UNSUPPORTED/UNKNOWN/STALE/BLOCKED/FAILED 구분, 실패 value 없음, zero/absent/unknown 별도. safe_message에 원본 secret/body/argv 전체 금지. core.contracts는 concrete adapter/registry/test import 금지; validator는 명시 등록·주입.
- EngineDescriptor(family, adapter_version, platform, backend_kind, immutable engine identity), CapabilityMatrix(kind, version, 항목별 SUPPORTED/UNSUPPORTED/UNKNOWN). text generation/streaming/tools/embeddings/vision/speculative/PLE/context/logprobs 분리. 미지원 요청은 UNSUPPORTED, 미확인은 UNKNOWN/BLOCKED, silent drop 금지.
- ExpectedIdentity(recipe_digest, engine_digest, model_manifest_digest, plan_digest, workload_id, owner_id, generation_id). plan 전 미할당 runtime identity와 실제 관측에 필요한 identity 구분. 누락/불일치면 UNKNOWN/STALE/BLOCKED. 이름/포트만으로 owner 증명 금지.
- ResourceEstimate: 항목별 value int 또는 None, unit(bytes/tokens/slots/basis_points), source_id, ESTIMATED/MEASURED/UNAVAILABLE, observed_at_utc, monotonic age/deadline context, assumption. P1 합성 profile/관측만, 실제 reservation/admission 아님. zero는 실재 값, unknown은 None+reason. cgroup cap ≠ GPU reserve; slots/max_num_seqs/GMU 의미 분리. P2 실제 accounting 및 PLE/ATS/stale 기준 담당.
- LaunchPlan: recipe/engine/model identity, schema_version, argv tuple[str,...], scoped env/mount/port descriptors, secret_ref IDs, policy_id, artifact evidence scope, plan_digest. versioned body를 P1.1 canonical bytes로 digest(자기 digest 제외), immutable, arbitrary shell/hook/raw flags/remote-code/mount/secret literal 금지. 실제 실행권 없음. StopPlan: exact workload/owner/generation 및 matching fresh observation, reason 및 plan identity, 실제 stop/kill 명령·실행자 없음.
- Observation(expected/observed identities, PRESENT/ABSENT/UNKNOWN, source/time/age/status), HealthEvidence(identity,bounded health result), GenerationEvidence(identity,bounded synthetic reply validation,cancel/timeout,scope), MetricSample(name,value,unit,source,time,identity,state). finite typed values, unknown ≠ 0, health ≠ generation ≠ READY.
- Injected ports: InventoryReader.read(expected, deadline), ProbeTransport.request(request, deadline, cancel), MetricReader.read(expected, deadline), Clock.monotonic_ns()/utc_now(), CancellationToken.is_cancelled(). 실제 network/subprocess adapter 없음. monotonic ns 같은 clock domain 내에서만 비교, UTC 기록용. deadline 및 cancel 전후 확인, blocking unbounded provider 금지. 합성 timeout 기본 1s/최대 5s, request 4 KiB/response 64 KiB/max tokens 16 후보 제한; 후속 P3/P4 소비 계약과 대조. 실제 protocol P4 책임.

교차검토 보강: family ID vllm/llamacpp와 package llama_cpp 구분, P1.1 family/schema validator port. GMU 공통 scaled field와 vLLM positive range 구분, native/default 임의 숫자 fallback 금지. Plan-dependent receipt에는 plan_digest, generation-dependent에는 workload/owner/generation 필수. P1.1 receipt 및 P1.4 LG-06 대조. [계획 수용](../P1-PLAN-ACCEPTANCE.md).

## 3. ENGINE 10개 연산
EngineAdapter Protocol 및 immutable explicit family dispatch. 다음 signature는 계획 제안, P1.1 실제 자료형 및 P0.8-6/7 대조. 전 연산 Result[T], 오류·identity mismatch·side-effect spy 적용.
| 연산 / 예정 signature | 출력 및 책임 |
|---|---|
| discover(query, inventory, deadline) | DiscoveryResult: declared descriptor와 observed presence/error 분리 |
| capabilities(descriptor) | CapabilityMatrix: kind/version별 typed capability |
| validate_recipe(recipe, policy) | EngineValidatedRecipe: family/format/extension 및 digest 검증 |
| estimate_resources(validated, profile) | ResourceEstimate: synthetic estimate/unit/provenance/unknown |
| build_launch_plan(validated, artifact_check, scope) | LaunchPlan: immutable refs 및 structured argv; missing/unknown artifact 차단 |
| observe(expected, inventory, deadline) | Observation: identity/source/freshness/presence |
| health(expected, transport, deadline, cancel) | HealthEvidence: fake bounded reply, readiness 판정 금지 |
| generation_probe(expected, request, transport, deadline, cancel) | GenerationEvidence: identity-bound fake reply/timeout/cancel |
| stop_plan(expected, observation, policy) | StopPlan: exact owner/generation 검증, 실행 없음 |
| collect_metrics(expected, reader, deadline) | MetricSample tuple: typed units/age/state/error |
P1.3 legacy 선언/읽기 전용 provider, P2 estimate/observation, P3 single Runtime authority/actual launch/stop/lease, P4 capability·kind·generation, P5 artifact/registry, P6 metrics/receipt, P7 typed state, P8 migration. P08-C01 raw rewrite 미채택, media UNKNOWN/UNSUPPORTED와 P4 구조적 route 검증 연결; P08-C02/03 fallback/prepare 상태는 P1.3/P3/P8 책임, C04 실제 artifact 채택 차단.

## 4. 독립 Fixture 설계
| 구분 | FX-VLLM-01 | FX-LLAMACPP-01 |
|---|---|---|
| family/format | vllm/safetensors synthetic revision, index 및 2 shard | llamacpp/gguf 4 part 및 별도 draft descriptor |
| extension | max_model_len, max_num_seqs, gmu_basis_points, kv_dtype, optional mtp/ple_mode | context_tokens, slots, kv_type_k/v, load_mode, optional draft/spec_type |
| 예시 | context 4096, concurrency 2, GMU 8000 bp, synthetic fp8 KV | total context 4096, slots 2, per-slot 의미 명시, synthetic q8 KV |
| argv token 계획 | vllm, serve, MODEL_REF, --revision, REV, --served-model-name, ALIAS, --max-model-len, 4096, --max-num-seqs, 2 | llama-server, -m, FIRST_PART, --alias, ALIAS, -c, 4096, --parallel, 2, -md, DRAFT_REF(해당 시) |
| 고유 부정 | invalid index/hash, unsupported PLE mode, MTP mismatch, GMU invalid | missing/corrupt part, wrong draft, unsupported spec type, vLLM extension |
위 argv는 synthetic 논리 token이며 운영 명령 아님. 허용 enum 및 positive int context/concurrency/slots, GMU 1..10000 bp 범위; family별 검증 및 allowlisted field→token builder만. arbitrary option passthrough 금지. 실제 vendor capability/slot guarantee 아님. 2 shard/4 part/draft 자체 생성 bytes, 독립 hashlib expected manifest 및 corruption/missing 변형; 실제 format parsing 인증 아님. 서로 다른 concrete validator와 builder, 공통 값/ports만 공유. 합성 namespace는 다운로드 대상이 아니며 scripted observations/transport 및 fail-on-call real executor/network/secret/write spies 사용. 두 capability matrix는 의도적으로 서로 다른 SUPPORTED/UNSUPPORTED/UNKNOWN을 포함.

## 5. 예정 파일·구현 순서
경로는 repo-relative 계획; 공통 계약 파일 구현, family별 구현은 후속.
| 구분 | 경로 / 책임 |
|---|---|
| 신규 | core / contracts / engine.py — Protocol, common types |
| 신규 | core / contracts / engine_ports.py — injected inventory/transport/clock/metric/cancel |
| 신규 | engines / __init__.py, base.py — explicit dispatch, pure guards |
| 신규 | engines / vllm / __init__.py, adapter.py, extension.py — CA02 |
| 신규 | engines / llama_cpp / __init__.py, adapter.py, extension.py — CA03 |
| 신규 | tests / fixtures / p1 / engines/ — 자체 fixture, scripted providers, spies |
| 신규 | tests / unit / test_engine_contract.py, test_engine_vllm.py, test_engine_llama_cpp.py |
| 신규 | tests / contract / test_engine_fixture_contract.py — 10연산 및 부정/side-effect |
| 기존 필요 수정 | tests / test_layout.py — engines root 추가, 기존 검사 유지(core는 P1.1); tools / platform_ci.py 검사 영향 확인, 결함 입증 없으면 수정 금지 |
| 문서 | ENGINE/RESOURCE/RUNTIME 실제 계약 변경 필요 시 근거·ADR·소비 영향; SA-03/07/11 및 영구 상태 문서 |
- [x] P1.1 실제 통합/CI 및 타입·권리/SA/F01/F03/F07·CA02/03 재확인. [근거](START-READINESS.md).
- [ ] 공통 contract/ports/immutable plan/observation/estimate/evidence 및 dispatch 구현.
- [ ] vLLM 독립 validator/builder 및 자체 fixture 구현과 관련 RC/EA 실행.
- [ ] llama.cpp 독립 validator/builder 및 자체 fixture 구현과 관련 RC/EA 실행.
- [ ] 양 fixture 10연산/12 EA 명세·asset 완성, 핵심 cross-family/negative/no-side-effect, 관련 RC/기존 layout/명시 revision 필수 검사, 상세 variant P9.1/2 이관.
- [ ] SA 마감, 실제 결과/제한/차단 기록, 같은 PR 최종 head에서 task/plan/CURRENT/status/log/라우팅/인계 반영; exact CI/검토/충돌 조건 충족 시 non-force merge, develop SHA/CI 확인 후 P1.3.

## 6. 예정 시험 (NOT_RUN)
[기존 EA 명세](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md)의 12 그룹 및 관련 RC variant를 모두 유지. 양 fixture에서 각 연산 검증.
| ID | 정상/부정 및 기대 결과 |
|---|---|
| EA-01 | descriptor+presence, unknown family, missing image/error/timeout → declared/observed 분리 |
| EA-02 | distinct matrix, unsupported/unknown option → 명시 오류, silent drop 없음 |
| EA-03 | 두 정상 format, wrong family/extension, RC 부정 → typed error, mutation 0 |
| EA-04 | context/KV/slots/draft/PLE/profile, unsupported GPU mode, unknown → units/provenance/state; admission 아님 |
| EA-05 | 양 argv exact sequence, invalid flag/path/missing or corrupt artifact → blocked, immutable digest, launch 0 |
| EA-06 | matching observation, omitted/malformed/stale/wrong owner/generation → UNKNOWN/STALE, no ready |
| EA-07 | healthy/unhealthy, malformed/timeout/cancel → health evidence만 |
| EA-08 | correct bounded reply, mismatch/malformed/timeout/cancel/scripted post-launch error/health-only → explicit outcome, restart/restore 0 |
| EA-09 | current exact owner, wrong/missing/stale/unknown → stop candidate 또는 blocked, actual kill/stop 0 |
| EA-10 | valid/zero sample, missing/malformed/stale/timeout/wrong unit → typed metrics/unavailable |
| EA-11 | same alias/different digest, cross-family ext/format, missing GGUF part → distinct plan/identity, reject incompatible |
| EA-12 | 10연산 × 양 fixture × 정상/오류 spies: actual subprocess/docker/systemd/network/download/secret/write/start/stop/restore 0; temp bytes 허용 |
실행 예정: repo root isolated CPU checkout, Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, fake clock/transport/inventory/metrics/cancel 및 tempfile. 실제 engine/SDK/model 미설치. `python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v`, `python3 tools/platform_ci.py`, `python3 tests/test_platform_ci.py`, `python3 tests/test_layout.py`, `python3 tests/test_patch_yarn.py`, `python3 tests/test_patch_kv.py`(각 timeout 120s), `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`(SHA 치환). 기대 rc=0, 모든 지정 variant, 양 fixture별 10연산/12 그룹 및 관련 RC 유지, spies 0. 실제 count/환경/명령/exit/SHA 및 실패/skip 기록. 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 7. 위험·수용·재개
SA01-F25 → EA-03/05/11/12, SA04-F10/F14 → EA-01/04/05/06/08/10, SA01-F16/SA08-F05 → RC-07 및 EA-05/11 pin guard. 기존 REVIEW/NOT_RUN 및 CLOSED 범위 유지. R01/R05/I01/I02/D02/D05/B01/B03/B08, R09/B02 G7 등 [권리 게이트](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md) 유지, 독립 synthetic path 우선. [차단 판정](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [위험·권리 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md). 소스 수용: 양 family distinct 구현 및 10연산/12그룹/관련 RC 명세·필수 핵심 검사 PASS/상세 이관, platform-ci exact head, diff/권한/충돌/차단 검토; P1.4 전체 29 그룹 manifest, 실제 전체 실행 P9.1/2 별도. 실패 시 fail-closed 및 owned 변경만 non-force revert, 기존 legacy/identity/실패 증거 보존. [Git](../../../workflow/GIT-WORKFLOW.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [자율 판단](../../../workflow/AUTONOMOUS-DEVELOPMENT.md).
계획 증거: 고정 입력에서 두 원본 blob 재조회 일치 및 10연산/12 EA/2 fixture/직접 위험 연결. signature 및 제한은 후속 소비 요구와 검토할 제안. 실제 구현/시험 NOT_RUN. P0.8-5.1 부분 B, 다음 P1.3 상세 계획, 이후 P1.4/상위 정합성. P1.2 실제 체크박스 전부 미체크, P0.8 통합·P1.1 수용 이후 착수.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 추적
P08-C01/R01-DELTA-05: EA-02/03/05/11 media capability/UNKNOWN/UNSUPPORTED, no raw rewrite. P4 구조적 mapping 책임. [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md). 기존 시험 variant, NOT_RUN.

2026-12-18 체크 1 DONE(착수 입력). 다음 체크 2. 신규 제품 구현/시험 NOT_RUN; PR #11 Draft.

2026-12-18 체크 2A 부분 진행: [공통 값 및 주입 경계](../../../evidence/P1.2/2026-12-18-COMMON-VALUES.md). 체크 2A 공통 값/identity/freshness/port/dispatch 및 9개 단위시험 작성, CI PENDING(신규 head 미조회). 다음 2B immutable LaunchPlan/StopPlan, artifact binding, health/generation/metric 자료형 및 10연산 Protocol/guard 구현·검증. 체크 2 미완료, 전체 1/6.

2026-12-18 체크 2B: 체크 2A CI 50161673418 SUCCESS (Engine 9, Recipe 48 tests OK). 체크 2B 공통 plan/evidence/10연산 Protocol 및 guarded provider 구현, 신규 12개 method 작성; exact CI PENDING. 전체 1/6, 체크 2는 2B 필수 CI 확인 후 수용. 다음 체크 3 vLLM. [2B 근거](../../../evidence/P1.2/2026-12-18-COMMON-PLANS-PORTS.md).
