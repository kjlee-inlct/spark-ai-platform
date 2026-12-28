# P2.2 — GB10 메모리 정책 및 자원 회계

**GOV-04 원격 관측 기준:** PR #15 MERGED (5/5 원본 패치 범위, D1~D5 HOLD). [CURRENT](../../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

최신 [최종 평가](FINAL-EVALUATION.md): P2.2 5/5 DONE (원본 패치 SOURCE_VERIFIED + TEST_DEFERRED, D1~D5 HOLD, 33 BLOCKED; PR #15 통합 확인 대기); MP 10/63, 입력 CI 50687673051 SUCCESS. 이전 [체크 4 SR-04-D/E](CHECK-4-ORIGINAL-PRESSURE-BOUNDARY.md): 기존 floor/단일 pool 관측 보강, 관련 6+361 PASS, exact CI SUCCESS. 공식 4/5, D1~D5 DEFER/HOLD, 체크 5 이관/최종 수용 다음. CI 50680729275 SUCCESS. [이전 SR-04-A/B/C](CHECK-4-ORIGINAL-GPU-OBSERVATION.md) 근거 보존.

상태 DONE 5/5 (통합 확인 대기) / SOURCE_ONLY / [확장 참조 선행 및 중간 운용 호환성 필수](../../../workflow/REFERENCE-REUSE-STANDARD.md) 체크 2 합성 계산 완료; 체크 3 원본 패치 범위 DONE / [D1~D5 HOLD](SOURCE-FIRST-ARCHITECTURE-HOLD.md)(SR-03 A 27B CI SUCCESS, B Flash 연결 CI SUCCESS, [C vLLM/llama.cpp](CHECK-3-SR03-C-ENGINE-DECLARATIONS.md) CI 50583069663 SUCCESS); [보완 근거](SOURCE-FIRST-GAP-REVIEW.md); [원본 preflight 회계 결함](CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md) (host 회계 및 remnant UNKNOWN 부분 결함 수정, 전체 보류 유지); [원본 Pool 이력 재평가](CHECK-3-ORIGINAL-POOL-HISTORY.md) (기존 경로 보강); [Fit/Floor 보강](CHECK-3-ORIGINAL-FIT-FLOOR.md) (로컬 328/328 PASS, CI 50593539794 SUCCESS); [합성 구조 분류/CLI 보강](CHECK-3-SYNTHETIC-DISPOSITION.md) (동결 유지, 로컬 328+26 PASS, CI 50596329805 SUCCESS); [Proxy Pool/Window](CHECK-3-ORIGINAL-PROXY-POOL.md) (로컬 98/98 PASS, CI 50597774621 SUCCESS); [Proxy 세대 경계](CHECK-3-ORIGINAL-PROXY-POOL.md#6-후속-in-flight-세대-경계) (Proxy in-flight 세대 경계 보강, 104/104 관련 회귀 및 45/45 경량 selector PASS, CI 50613690499 SUCCESS); [AutoFit 세대 경계](CHECK-3-ORIGINAL-FIT-FLOOR.md#후속-autofit-동일-lane-활성화-경계) (AutoFit 활성화/관측 재검증, 334/334 관련 회귀 PASS·CI 50627047465 SUCCESS); [TensorFold 관측 경계](CHECK-3-ORIGINAL-PROXY-POOL.md#7-후속-tensorfold-관측-경계) (TensorFold 관측 경계 보강, 관련 452/452 PASS, CI 50629052273 SUCCESS); [누적 패치 계약 정합화](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md) (원본/후속 중복 경계 검토 및 한정 최종 처분, CI 50632332424 SUCCESS); [착수 입력](START-READINESS.md). 합성 기반 소스/시험 부분 구현; 실제 실기 NOT_RUN. 선행 P2.1 SOURCE_VERIFIED/이관 register/통합 CI 및 P1 전체 소스 수용. 입력 89b684f81067336096bc28d0e1bd8ff926f57580 / platform-ci 49676815393 SUCCESS. 예약 branch feat/p2.2-memory-policy, PR [P2.2] feat: 메모리 정책, base develop, 실제 P2.1 PR/HEAD 확인 후 시작. 이번 구현 branch 최신 develop에서 생성, PR #15 Draft 생성 확인.

[체크 5 A: MP 이관 및 후속 경계](CHECK-5-MP-TRANSFER.md): 원 10 group/63 의미 항목(48/15), 17 기존 경계/13 합성 HOLD/33 BLOCKED, 전체 P9 NOT_RUN. 4/5 유지, exact CI·최종 수용/통합 잔여.

## 1. 목적 및 범위
[상위 P2](../implement_plan.md), [P2.1 관측 계약](../P2.1-resource-observation/OBSERVATION-CONTRACT.md), [P1.2 엔진 계약](../../P1-core/P1.2-engine-contract/implement_plan.md), [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [공통 경계](../../P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md), [교차 의존](../../P0.8-phase-closure/CROSS-PHASE-BOUNDARIES.md), [F01/F02](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [C-04](../../../research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md), [R-01](../../../research/repositories/ALZEO-ANALYSIS.md), [R-02](../../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md).
목표: Fixed / Adaptive / Profiled 정책, 엔진별 bounded demand 및 GB10 단일 unified pool 회계, 안전한 admission proposal와 최소 reservation/release 소비 계약. 관측·추정·예약·실제 실행 분리, exclusive 기본. 비목표: 실제 allocation/launch/stop/kill, durable ledger mutation(P2.3 pure accounting / P3.1 authority), 실기 profile 수집(P6/P9), PLE/storage 검증·release 안정화(P2.3), 자동 tuning/override/다운로드/변경/운영 승인. 64/128 class 및 legacy profile/GMU 호환은 보호하되 다른 모델의 설정으로 자동 확대하지 않는다.

## 2. 고정 근거 검토
| 경로 / blob | 줄 / 관찰 및 적용 |
|---|---|
| docs/gb10-memory.md / 93362b28c9d3aad6091b0c7af4789a8e90b523ad | L7–48, 27B native .50, 1m .76(autotune off), .80 concurrent 3 crash, 보고된 25–40 GB transient 및 cgroup host cap 한계. UPSTREAM_REPORTED, 일반 threshold 금지 |
| docs/flash-local-lane.md / 2d1b52b305b78904766e06ac8fa22a68991b6430 | L32–37/172–211, weights 70.32 GiB/KV 17.85 GiB, graph/activation, allocator peak 및 낮은 MemAvailable. 설정 수정 후 일부 driver refusal 계속; 정상 boot와 안전성 인증 구분 |
| docs/flash-lane.md / 4b02193cf8f4fedd6dba42f1c41a6066a4d38b41 | L28/69–83, 47.7 GiB file PLE, RSS budget 8 및 page cache 보고. logical bytes≠resident budget |
| dashboard/recipes.py / 8b76892e26c1f36a56c33ddb992df54b184cc5cb | L72–106/117–126: context/mem_fraction/requests/max_total_tokens/Mamba/page/dtype/PLE/autotune flags, pinned KV ceiling/프로파일 drift |
| dashboard/lifecycle.py / 39671d1ecb574593fca4513692d44f77fc282439 | L840–884: pool history key target or unknown, record_pool/shortfall, page tolerance 128; identity 부족 및 실제 용량/ceiling 구분 |
| lanes/lane_registry.py / 2359d5456e19f589bab3fd5ccf46c2060ee0772a | L31/172: beside GPU/CPU speech 분류 후보; 별도 물리 메모리 보장 아님 |
| systemd/qwen38-flash-launch.sh.template / 38440b0eabdeab14eb31db0ea190176063650d1f | L43–64/111–114: 96 GiB floor, 대기 후 부족해도 실행, 110g cgroup/PLE mount |
| lanes/engine-preflight.sh / e0087ccea2029c0754867fb1420b5a9ae82f1f67 | L19/152–220: partial/N/A 및 orphan heuristic, 외부 GPU 안내만; rc0≠admission |
위 8개 blob을 고정 HEAD에서 직접 조회. 원본 보고의 실측값은 해당 버전/장치/환경에 한정. R-03 고정 eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd, launch-vllm-auto.sh blob 59fc57b56de991d621ef7a046221bd71f2273620 L64–76/88–100/137–160/175–247은 기존 보존 분석(R-03) 참조; 이번 외부 원본 재조회 아님. GMU .55~.92, 4 GiB safety, 6.3 overhead, 117.81 ceiling, batch heuristic/override는 설계 참조만, 단위와 적용 범위 미확정. R-02 prelaunch/OOM/pressure 개념도 C-04 기존 분석 범위. 독립 구현, R09/G7/B02 차단 유지. 고정 수치나 shell 구현 직접 포팅 금지.

## 3. 상세 계약
[MEMORY-POLICY-CONTRACT.md](MEMORY-POLICY-CONTRACT.md): typed demand, fixed/adaptive/profiled, component provenance 및 lifetime, unified accounting 수식, admission 상태와 P2.3/P3 handoff, 예외/압력 경계, 예시. 값은 계획 후보이며 실제 임계값·실기 수용이 아니다.

## 4. 예정 파일 및 구현 순서
| 구분 | 대상 / 책임 |
|---|---|
| 신규 | core/resources/memory_types.py — immutable policy/profile/demand/budget/result |
| 신규 | core/resources/memory_estimate.py — checked component arithmetic, fixed/adaptive/profiled dispatch |
| 후보(원본 연결 검토 후 확정) | core/resources/memory_accounting.py — single-pool budget, pending liability, pressure/ownership constraints |
| 후보(원본 연결 검토 후 확정) | core/resources/memory_policy.py — pure evaluate, proposal, reasons/identity; no mutable ledger |
| 후보(원본 연결 검토 후 확정) | core/resources/admission_ports.py — read-only reservation view + proposal types; P2.3/P3에서 갱신·최종 수용 계약 대조 |
| 기존 확인 | core/contracts/engine.py 및 P2.1 관측 타입/포트(실제 선행 구현 후 경로 확인), 기존 lanes/registry/dashboard/launcher 유지 |
| 신규 | tests/unit/test_memory_estimate.py, test_memory_accounting.py, test_memory_policy.py; tests/contract/test_memory_policy_contract.py |
| 신규 | tests/fixtures/p2/memory/ — synthetic profile/config/observation/reservation view 및 edge cases |
| 문서 | SA-04/05 및 F01/F02, P2.3/3.1~3.3 소비 계약, 시험 이관 register, 상태/로그 |
- [x] 최신 P2.1/P1 실제 소스 수용/통합, source/rights/F01/F02/SA-04/05, profile/estimate/identity 단위 대조. 기존 ledger/authority 변경 금지. [검토 근거](CHECK-1-INPUT-REVIEW.md).
- [x] typed policy/demand/profile key, finite checked arithmetic/rounding 및 component lifetime/overlap 처리. [부분 A](CHECK-2-ARITHMETIC-IDENTITY.md) / [부분 B](CHECK-2-COMPONENT-ACCOUNTING.md) 구현 및 exact CI 수용 완료.
- [x] [원본 구조 재평가 및 구현 보류 해소](SOURCE-FIRST-ARCHITECTURE-HOLD.md) 선행 필수: 실제 기존 caller/권한, 남는 요구와 재사용 선정, 기존 경로 최소 변경 및 기존/추가 회귀 확정. D1~D5 자동 투영·독립 Fixed/Adaptive/Profiled 선행 금지. 필요가 검증된 정책/engine knob/unknown 경계만 구현하고 불필요한 합성 구조 유지·이관·축소 판정. 기존 [SR 근거](SOURCE-FIRST-GAP-REVIEW.md), [ADAPT 후보](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md), [전 Lane 조사](../../../audits/source-analysis/SA-04-P2.2-ALL-LANE-MEMORY.md).
- [x] single pool budget/pressure/ownership/pending liability, 순수 admission proposal 및 deadline/identity binding의 실제 차이 구현. Alzeo 기존 preflight/Proxy/Cockpit·P2.1 관측 재사용을 우선하며 미확인 ledger/upper bound는 새 자동 경로 BLOCKED, 기존 수동 동작을 합성 입력으로 차단하지 않는다. P2.3 storage/ledger/release, P3 durable authority 포트 대조. 구체적 caller 및 R-02/R-03 참조 근거 확인 후 필요한 최소 패치만. [체크 4 재개 범위](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md#5-체크-3-최종-처분-범위-한정-ready--source_only), [SR-04-A/B/C 실제 패치 및 검증](CHECK-4-ORIGINAL-GPU-OBSERVATION.md), [SR-04-D/E 및 한정 수용](CHECK-4-ORIGINAL-PRESSURE-BOUNDARY.md#5-체크-4-최종-한정-수용-source_only): 신규 자동 경로/ledger는 DEFER/BLOCKED, 실제 원본 patch만 DONE.
- [x] 핵심 필수 검증, 시험 자산/명세와 P9 이관 register; 실제 명령/환경/rc/ID/근거, SA 마감, 소스 수용, 동일 PR 상태 갱신. [최종 평가](FINAL-EVALUATION.md) 원본 패치 한정 수용, 30 TEST_DEFERRED/33 BLOCKED. exact 최종 head CI/검토/권리/충돌 충족 후 non-force merge/develop CI 별도 확인, 이후 P2.3 착수.

## 5. 시험 명세 및 실행 시점
[구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용. MP-01~10은 P2.2 신규 계획 trace ID 후보(RO 및 기존 위험 ID 변경 없음). 상세 원 variant 전체는 P9.1/2, 실제 peak/pressure/engine P9.3/4 별도 승인. 최소 검증은 변경 기능 및 안전 경계마다 실제 실행, 미충족 BLOCKED. 아래 최소 대표는 후보이며 실제 구현 시 추가 필수 검사를 선정한다.
| ID | 원 시험 범위 및 합격 조건 | 개발 중 최소 대표 |
|---|---|---|
| MP-01 | exact fixed profile key, wrong engine/model/backend/quant/context/driver/flags, unknown and no fallback | exact match + wrong digest 거부 |
| MP-02 | full attention K/V 계산, page rounding, units, int overflow/unknown dtype, capacity vs per-request, split K/V | 정상 정수 산출 + overflow/unknown 차단 |
| MP-03 | hybrid/recurrent/MoE/MLA/sliding-window/PLE estimator missing, overlapping components 및 lifetime | unsupported hybrid/unknown bound 차단 |
| MP-04 | profiled peak baseline/sampling/censored/failed/mismatch/coverage and provenance, no false certification | identity mismatch + incomplete peak 거부 |
| MP-05 | unified pool, MemAvailable vs CUDA/cgroup, pending liability and external already charged, reserve/overlap, exact bound/one-byte short | 단일 pool/경계/중복 차감 방지 |
| MP-06 | stale/partial/boot/domain/unsupported required field, external/unknown GPU, pressure/swap/reset | stale 및 외부 owner 차단 |
| MP-07 | reservation view revision/generation/snapshot/expiry mismatch, no release credit, start intent race/replay | stale view 및 미확인 release 금지 |
| MP-08 | engine knob units/ranges/rounding, fixed override unsafe, no automatic reduction of context/slots, approved exception scope | override도 보호 조건 유지 |
| MP-09 | P1 estimates/typed scope, P2.1 read-only ports, P2.3/P3 proposal not lease, no product mutation | pure evaluation/spy=0 |
| MP-10 | observed exceeded estimate, pressure/recovery recommendation, no direct kill/auto retry/READY, legacy no diff | 초과 시 blocked/reobserve 및 side-effect 없음 |
예정 환경 repo root isolated CPU Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, injected clock/snapshot/identity/profile/ledger view, synthetic fixtures/tempdir, no device/network/subprocess mutation. 예정 명령 `python3 -m unittest discover -s tests/unit -p 'test_memory*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_memory*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_resource*.py' -v`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tests/test_boxmem.py` (각 120s, SHA 치환). 실제 구현 PR은 최소 case 명령(test method selector 및 실제 파일 경로)/환경/합격 조건을 확정하고 수행, 전체 명령/variant는 P9 register로 연결. P9 전체 합격 rc0/MP 10그룹 모든 지정 variant, 관련 RO/RC/EA/legacy 회귀, spy=0. 빈 suite/skip/실패를 PASS 금지. exact SHA/환경/exit/variant/근거/이관 목적지·이유·승인 기록. 이번 실제 시험 NOT_RUN.

## 6. 위험·권리·수용·복구
[위험·권리 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리 게이트](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md). SA04-F01/F06→MP-01/05/08, F02/F09→MP-05/06/07/10, SA05-F04→MP-06/07/09, SA04-F03/F05/F10/F14/F15→MP-01/03/04/06 및 P2.3/P1/P5 기존 책임 유지. R09/D02/B02 직접 및 해당 I02/R03/B03 등 관련 G1~G8, B02/B03 BLOCKED, R09 G7 원문/권리·범위 미확인 유지. R-03 복원 UNKNOWN 유지. 실제 adoption/실기 별도 승인, 기존 위험 상태 불변.
Child 소스 수용: typed deterministic calculation, exact per-family/scope/units, no false reservation/READY, 핵심 필수 시험 PASS, 전체 MP 명세/이관 register 및 exact platform-ci/검토/권리/충돌. UNKNOWN/STALE/INSUFFICIENT은 승인 아님. 실제 상세 시험 P9; 이전 FAIL 보존, 운영 NOT_CERTIFIED. 실패 시 신규 owned 소스 non-force revert, 기존 legacy/운영·증거 보존; 실제 allocation/stop/recovery 직접 수행 금지. [Git](../../../workflow/GIT-WORKFLOW.md), [검증](../../../workflow/VERIFICATION-GATES.md), [자율 전환](../../../workflow/AUTONOMOUS-DEVELOPMENT.md). 다음 P0.8-5.2 부분 C P2.3, 이후 P2.4/상위 계획 수용. -5.2 미체크, 5/16 유지.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### 5R-2B1 구체 인계 (계획, 기존 TODO 유지)
[원본 계승·최소 보강 및 회귀](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P2-RESOURCES.md). 기존 engine-specific knob/native/1m/64 및 pool history 유지. P1G-04 단위/assumption/provenance 소비, UMA single-pool 및 기존 fixed/adaptive/profiled pure proposal; 미지원 hybrid/derived/nontext/PLE는 UNKNOWN. MP-01~10 및 기존 회귀 보존, R-03 수치 직접 채택 금지. 실제 착수 직전 선행 통합/CI/READY 및 source delta 대조.

## P1 실제 소스 연계 보완 (2026-12-19)
[재평가 및 최소 검사 후보](../P1-TO-P2-READINESS.md). ResourceEstimate 14 공통 field/단위/strict uint/UNAVAILABLE None, 선언 ExtensionResourceProfile plan_digest=None 및 exact descriptor/kind/version, validate_extension_resources/match_declared_resource_profile을 재사용. 선언을 측정 또는 plan-bound evidence로 승격 금지, UMA 단일 pool와 cgroup 상한; 중복 합산·추정 금지. 원 체크리스트/시험/권리 유지. 구현·시험 NOT_RUN.

2026-12-20 P2.1 실제 소비자 경계 인계(아직 이 child TODO): [구현 근거](../P2.1-resource-observation/CHECK-4-CONSUMER-CONTRACT.md). 독립 required CollectionRequest 및 select_current_sources로 exact source/scope와 freshness 검증, original SourceObservation 보존. pressure_hint UNKNOWN, platform UNKNOWN, CUDA headroom UNKNOWN, raw GPU compute 목록과 exact ownership 결과를 별도 검증. MemAvailable 및 SMI/cgroup/PLE 값을 중복 합산하지 않는다. 압력·GB10·필수 identity/capability 및 reservation view가 부족하면 BLOCKED. 실제 pressure evidence/threshold는 정책·승인별로 확정하며 legacy class/rc0으로 대체하지 않음. 기존 Task ID/범위/검증 게이트 유지, 실제 구현 및 시험은 이 child 착수 후.

2026-12-20 실제 통합 및 다음 착수: P2.1 DONE 5/5 SOURCE_VERIFIED + TEST_DEFERRED, PR #14 MERGED, 최종 head `11103fbde4cdd0d4679eb43e19de8749244b03e1` / [PR CI 50505882244](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505882244) SUCCESS; develop `3037677434886a569dd64232cde22311cc80db23`, tree `f7ed02b42fe7fb5a11c5f05f3293d5254015d620`, [push CI 50505974144](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505974144) SUCCESS, policy job 155839490539 checkout exact, 필수 steps 3~20 및 Resource 49+7 methods PASS. Merge 부모 63c20c902e263d1190c127bb3590768b971745fa 및 11103fbde4cdd0d4679eb43e19de8749244b03e1. P9 NOT_RUN, 운영 NOT_CERTIFIED. P2.2 0/5 착수 준비, PR #15 Draft 확인, 첫 체크 1 미착수.

2026-12-20 실제 PR #15 Draft 생성, 최초 head `eda0d20110ef35d5bccc1eace47196c9d0aff16a`, tree `93fc082ae8a24d1b91f1cd7eb3867aad60105c09`, 11/11 원격 exact. [최초 CI 50506167659](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50506167659) 진행 중. 이번 번호 정합화 head exact CI 확인 후 체크 1, 공식 0/5, 신규 제품/시험 NOT_RUN.

2026-12-20 체크 1 DONE(정적 입력·계승·권리·계약 대조), 1/5, PR #15 Draft. 입력 head `013acf94ea75217e4cc47fa4a7a6e773bf6f45ab`, [CI 50506212284](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50506212284) SUCCESS. 신규 코드/시험 NOT_RUN; 다음 체크 2 typed policy/profile/demand 및 checked arithmetic/lifetime/overlap 구현(본 문서 head exact CI 확인 후). P9 NOT_RUN, 운영 NOT_CERTIFIED.

2026-12-20 체크 2 부분 A 제출: 체크 1 head `e0d9aa433ed4e0bc41ec71d64839bd916a7e9902`, [CI 50507916535](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50507916535) SUCCESS. 새 immutable synthetic MemoryPolicy/ProfileKey 및 checked integer arithmetic, MP-01/02/08 일부 7/7 로컬 PASS, P2.1 관련 unit 49/49 + contract 7/7 PASS. 공식 1/5 유지, 부분 A exact CI 확인 후 component lifetime/overlap·demand bounds 구현. P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED. [근거](CHECK-2-ARITHMETIC-IDENTITY.md).

2026-12-20 사용자 목표 및 체크 3 인계: [누적 패치 계약 정합화](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md). 기존 Alzeo에 누적 패치 우선, D1~D5 전수 투영/새 관리 구조 자동 착수 금지. 체크 4는 실제 기존 caller의 단일 UMA 관측·권한/신규 자동 admission 차이만 검토하며 아래 상세 후보의 독립 파일/port 구조를 무조건 구현하지 않는다(원래 안전 요구 유지). 기존 보류 마지막 처분 및 exact CI 확인 전 체크 4의 제품 구현 금지.

2026-12-20 체크 3 최종 처분: **3/5 제출**. 기존 원본 경로 개선 수용/독립 합성 구조 DEFER/HOLD는 별도 상태. 위 선행 정합화 CI 50632332424 SUCCESS, 정책 9/9 PASS, 처분 exact CI 대기. 체크 4 기존 실제 차이 구현은 선행 처분 CI 이후. P2.3/P3 착수 금지.
