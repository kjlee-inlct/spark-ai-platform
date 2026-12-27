# P2.2 — 원본 메모리 관리 구조 우선 재평가 및 구현 보류

2026-12-20 사용자 명시 지시: D1 구현 전 신규 구조 자체의 중복 여부를 판단하고 개발 절차와 구현 방향을 수정한다. SOURCE_ONLY. 입력 PR #15 head `2e0553282be7af4613a9c34b9b353afe4d9b9e94`, [CI 50584002745](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50584002745) SUCCESS, develop `3037677434886a569dd64232cde22311cc80db23`. 기존 [A~C](CHECK-3-SR03-C-ENGINE-DECLARATIONS.md), [D 전수 조사](../../../audits/source-analysis/SA-04-P2.2-ALL-LANE-MEMORY.md), [참고 코드 후보](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md)와 기존 2/5 수용 및 실패 이력은 보존한다. **D1~D5 자동 구현 HOLD; 체크 3 CHANGE_REQUIRED.**

최신 판정: **체크 3 원본 패치 범위 수용(3/5 제출), D1~D5 독립 합성 자산 DEFER/HOLD**. 맨 아래 최종 처분 및 선행 exact CI 근거 우선; 이전 CHANGE_REQUIRED 상태는 이력.

## 1. 제품의 실제 권한/호출 경로를 먼저 본 결과

R-01 고정 baseline `103a56670a436a339d0247bfe6af5f758fbdd4b0` 대비 현재 원본 경로 동일 blob. Registry 22 Lane 및 29 전환 target은 이미 원본 제품에서 지원한다(개별 실기 인증 의미 아님). 기존 코드에서 원본 설정/회귀가 실제로 쓰이는 경로:

| 단계 | 실제 기존 source → caller/소비 | 신규 구조에 대한 판정 |
|---|---|---|
| 기동 전 기종/모델 허용 | `boxmem.py::mem_class/fits/target_fits` → `switch-model.sh` L175–176, L429–430 및 원본 installer | KEEP/REUSE. 새 class/target registry 및 64/128 판정 중복 금지. |
| 기존 메모리 설정 | installer → systemd template → engine; `dashboard/recipes.py::builtin/validate` (27B/Flash) 및 원본 Lane 고유 조건 | KEEP. P2.2 `resolve_legacy_memory_input`의 재투영은 선언 검증 자산일 뿐 engine 설정의 새 권한/필수 입력 아님. 전 Lane 재투영 의무 철회. |
| 기동 전 회수 검사 | `lanes/engine-preflight.sh::gpu_holders/orphan_gib/avail_gib` 및 L188 이후 wait/refuse loop → 기존 engine unit ExecStartPre, OCR beside 분기 → cockpit `lifecycle.parse_preflight` | KEEP. 실제 prior engine remnant/orphan/driver hang만 차단; 다른 프로그램 점유까지 임의 차단하면 기존 의미 변경. 별도 preflight/collector/stop 경로 금지. |
| 엔진 native pool sizing → 요청 제한 | `servers/keepalive-proxy.py::vllm_pool_facts/tensorfold_pool_facts/_vllm_facts/pool_tokens` L3185–3275 (llama.cpp props/context, SGLang server info), `prompt_limit` L1224 → L10118–10136 actual guard, `systemone_guard` L5330–5345/L10342 | KEEP/REUSE. 원본 engine이 프로파일한 token pool/window와 request cap을 별도 신규 bytes 추정기로 대체하지 않는다. |
| 부팅 이력 및 client auto-fit | `lifecycle.py::pool_key/record_pool/pool_shortfall/pool_spread` L840–886 → cockpit L4677/L4705–4707. `clients/oc-fit-limits.py::fit/v2_fit` → cockpit `_oc_fit/autofit_pair/maybe_autofit/fit_verdict` L2941–3157, action L5638 | KEEP/REUSE. postboot token fit과 exact physical upper bound는 다른 의미. 기존 history를 새 DB로 복제 금지. |
| 실행 중 MemAvailable 부족 | `lifecycle.decide_mem_floor` L1262–1278 → cockpit L2201, `/proxy/stop` L1313 → proxy `floor_refusal` L5799, handler L7630/L10110. 기존 cooldown/idle/unknown/episode 보호 | KEEP. 신규 pressure controller/stop/hold 중복 금지. 입력 일치 개선은 실제 결함과 기존 caller에서 좁게 검증. |
| Unified Accounting 필요 가능성 | 기존은 부팅 시 native sizing, 토큰 pool/client guard 및 실행 중 pressure 제어. exact prelaunch physical upper bound/예약 ledger/공유 backing identity를 직접 제공한다고 입증되지 않음 | UNKNOWN/설계 후보 유지. 이는 원본 대체 명분이 아니다. P2/P3 요구에 실제 남는 차이, 구체적 caller, 권한, 엔진별 검증 가능성을 먼저 증명. |

고정 기준 blob:
| Path | Blob SHA | baseline 대조 |
|---|---|---|
| `switch-model.sh` | `2bc44c0102b505e117d60dc056b3b7416575848f` | 동일 |
| `lanes/boxmem.py` | `510af274be3da0048c212d9b0c6d81d41d958f26` | 동일 |
| `lanes/engine-preflight.sh` | `e0087ccea2029c0754867fb1420b5a9ae82f1f67` | 동일 |
| `dashboard/recipes.py` | `8b76892e26c1f36a56c33ddb992df54b184cc5cb` | 동일 |
| `dashboard/lifecycle.py` | `39671d1ecb574593fca4513692d44f77fc282439` | 동일 |
| `dashboard/cockpit.py` | `5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4` | 동일 |
| `servers/keepalive-proxy.py` | `bc2de50ed1c94f623475da4e550037740924ba8d` | 동일 |
| `clients/oc-fit-limits.py` | `164c4260b2e419849735713fdc5c03bc144ab5d2` | 동일 |
| `tests/test_engine_preflight.py` | `48ed04f2f1f38b72fa238d58294a668814686121` | 동일 |
| `tests/test_oc_fit_limits.py` | `5d0ccb8c0e4f94b924dca4f45163e9cb5cef7476` | 동일 |
| `tests/test_proxy_floor_stop.py` | `bcd037d504d13640d526614705c322f8142a3ea7` | 동일 |
| `tests/test_proxy_memory_ceiling.py` | `5972e91577a3d06282a9ce10cbcde1ae2b429248` | 동일 |

## 2. 신규 구현 평가와 구현 방향 정정

현재 head에서 기준 대비 추가/변경된 비시험 Python/Shell/JS 제품 경로 19개(현재 tree 기준, core/compatibility 및 core/resources) 및 기존 대표 실제 caller 위 여덟 경로, 신규 core/engines 파일의 정적 symbol 참조를 확인했다. `resolve_legacy_memory_input`, `summarize_demand`, `LegacyMemoryInput`, `MemoryPolicy`, `MemoryProfileKey`, `DemandEstimate`는 확인한 비시험 파일 중 정의/내부 사용만 존재하며 실제 기존 caller에서 연결되지 않았다. 두 P2.2 함수 사이에도 실제 소비 경로 없음. 이 정적 확인은 동적 플러그인/모든 언어 호출의 전수 인증이 아니다. 원본 runtime에 해당 모듈이 공급된다는 증거는 없다.

| 기존 신규 산출물 | 판정 / 조치 |
|---|---|
| A~C `LegacyMemoryInput/resolve_legacy_memory_input` | **KEEP_AS_EVIDENCE / HOLD**. 원본 소스 검증 일부 재사용, 설정 재투영은 중복 가능성이 높고 실제 제품 caller 없음. 12/29 투영률을 제품 개발률/요구로 사용하지 않음. D1~D5는 조사 목록으로 보존, 채택 필요성부터 다시 판단. |
| `MemoryPolicy` FIXED/ADAPTIVE/PROFILED | **SYNTHETIC_ONLY / HOLD**. mode는 현재 identity 값이며 실제 mode-specific 동작 없음. 원본 native sizing/fit/guard와 겹치는 독립 정책을 제품 구현으로 자동 승격 금지. |
| checked integer, overlap/phase accounting, exact key | **KEEP_AS_CANDIDATE / HOLD**. 실제 P2.3/P3의 회계/소유권/물리 bounds 차이를 기존 원본과 대조 후 필요한 최소 유틸·계약만 선별. 무조건 폐기 또는 유지·확장하지 않음. |
| `summarize_demand` | **SYNTHETIC_ONLY / HOLD**. 실측/실제 engines/legacy input 연결 없음. 일반 phase 합성 근거만 보존. 단일 authority 또는 운영 decision으로 채택 금지. |
| P1/P2.1 기존 계약·관측 | 기존 SOURCE_VERIFIED/TEST_DEFERRED 이력 보존. 좁은 후속 수정만 실제 caller 및 원본 REUSE 근거를 갖춰 검토. |

R-02 `runners.py::Runner._preflight_memory` 및 `_reclaim_after_teardown` (blob 23585a37785ffaaf291061fd02d0def14c40d9b0): 기존 preflight와 목적/threshold/release semantics 비교 후보; duplicate manager/자동 teardown 금지. R-03 `llama-swap/scripts/launch-vllm-auto.sh::compute_gmem` (blob 59fc57b56de991d621ef7a046221bd71f2273620): 실제 adaptive vLLM setting 후보, 원본 native sizing 부족을 **구체적인 대상과 caller**에서 입증한 경우에만 검토; 독립 P2 mode를 먼저 구현하거나 full-attention 계산을 hybrid에 강제하지 않는다. R-03 `lib-wait-mem-stable.sh` 등 stable wait 후보는 기존 preflight의 bounded wait와 먼저 비교. 외부 원문/시험/권리는 [기존 고정 후보 기록](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md) 재사용, 이번 변경에서 외부 신규 코드를 복사/실행하지 않음. G7/R09/B02 차단 유지.

## 3. 실행 가능한 보류 게이트 및 해소 절차

기존 `tools/platform_ci.py::validate_source_review_hold`를 기존 policy step에 바로 연결했다(별도 workflow/manager 없음). exact 입력 head의 `memory_estimate.py`, `memory_types.py`, `legacy_profiles.py`, `profile-pins.json` 4개 Git blob 변경/삭제/읽기 실패 및 `core/resources/` 신규 tracked path 차단. 기존 P2.1 관측 파일의 독립 수정은 허용. Git blob 해시는 보류 기간의 소스 일치 확인이며 권리/보안 인증이 아님. 다른 디렉터리의 우회 구현이나 CI gate 자체 변경을 자동 감지하는 일반 설계 검증기는 아니다; 정책 변경은 명시 코드 검토와 사용자 지시/해소 근거 대조 대상. 새로운 package나 승인 시스템은 만들지 않는다.

다음 작업 순서(보류 우선; 기존 D1~D5 및 체크 3/4 자동 착수 금지):
- [x] R-01 실제 기존 기능/호출/권한/원본 시험에 요구별 **충족/실제 차이/미확인**을 매핑하고 필요한 개선 하나를 선정한다. 전수 target projection이나 신규 mode가 목표가 아님.
- [x] R-02/R-03 해당 개선의 실제 코드·원문 시험·권리 조건과 기존 R-01 대안을 대조하고 KEEP/REUSE/ADAPT/EXTEND/NEW/DEFER를 선택한다. 기존 제품 함수 및 명확한 caller가 없으면 별도 신규 구조는 보류.
- [x] 기존 구현을 먼저 변경하는 최소 diff, 변경하지 않을 권한/동작, 사용 조건, 원본 regression 및 추가 equivalence/negative test, P9 이관을 확정한다. 신규 모듈은 기존 대안 불충분을 실제 근거로 정당화.
- [x] 기존 합성 산출물 개별 유지/축소/이관/폐기 여부와 영향 계약/호환성을 재검토하고 계획의 실제 차이 및 수용 범위를 갱신한다. [분류 결과](CHECK-3-SYNTHETIC-DISPOSITION.md) (합성 자산 보존·제품 채택 보류, 실제 이관/삭제/보류 해제 아님). 이전 합격 기록 보존.
- [x] 위 근거 및 실제 검토로 원본 패치 범위 READY를 판정하고 별도 명시 diff로 해당 범위만 보류 처분. [최종 처분](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md#5-체크-3-최종-처분-범위-한정-ready--source_only) 및 선행 CI 50632332424 SUCCESS, 정책 회귀 9/9 PASS. 이 처분 head CI 확인 후 체크 4 착수. D1~D5 합성 독립 구현은 DEFER/HOLD/동결 유지; 기존 운영·권리 게이트 유지.

## 4. 검증
Linux Python 3.12 부분 checkout. 정책 회귀 9/9(기존 6 + 3, pin 일치/독립 수정, 변경/삭제/신규 경로 차단, 읽기 실패); 실제 4개 pin 동일 확인. 기존 memory 26/26(전체 catalog 원본 Target 인식과 신규 합성 투영을 별도로 검증하도록 기존 시험 보강), Legacy 44/44, boxmem 15/15 PASS. 원본 `tests/test_engine_preflight.py -k WhatBlocksAStart` fake SMI/proc/docker 17/17 PASS. 원본 `python tests/test_oc_fit_limits.py` PASS; 최초 부분 checkout의 sudoers template, oc-merge-limits/oc-permissions, localports 및 원본 실행 mode 누락에 따른 ERROR를 동일 원본 파일/mode 보충 후 해소. 실제 엔진·운영 설정 접근 없음. 두 기존 원본 시험을 경량 CI에 편입한다.
보류 구현 CI 50586472985 SUCCESS (아래 근거). 공식 2/5, 기존 A~C 합격 보존, 새로운 제품/엔진 구현이나 실제 서비스/GB10/P9 실행 없음. 다음은 3절의 최초 실제 개선 선정이지 D1이 아니다.

2026-12-20 원격 검증: 보류 구현 head `4e3281cd6a35cca2f278cbc6ad53ce7347ce66a5`, tree `dde958eb2bb33e207e4d696a06c52bb117cf6dbf`, [CI 50586472985](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50586472985) SUCCESS, policy job 156090723445 전체 필수 검사 성공(정책 회귀 및 원본 기동 전 GPU 회수/클라이언트 Context 자동 조정 시험 포함), 선택 job 2 SKIPPED. 원격 변경 21/21 exact. D1~D5 HOLD 및 체크 3 CHANGE_REQUIRED 유지. 원본 운영 경로 변경 없음. 기록 커밋 자체 CI는 별도 확인.

2026-12-20 첫 실제 차이 부분 해소: [원본 preflight 회계 결함](CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md). 원본 `orphan_gib`의 미측정→0 오판 재현, 기존 대기/거부 경로에 한정한 R-01 EXTEND(새 모듈 없음). R-02 직접 재조회 및 R-03 기존 고정 근거 비교, 외부 복사 없음. 위 해소 체크리스트 전체 미완료; D1~D5 HOLD/공식 2/5 유지. 다음 남은 기존 guard/fit/pool 실제 차이 및 합성 구조별 유지·축소·이관 판단.

2026-12-20 기존 guard 후속 보완: [GPU remnant 사용량 UNKNOWN 구분](CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md#후속-gpu-remnant-사용량-unknown-구분-2026-12-20). 실제 기존 remnant 판정 재사용, 알려진 외부/GPU side Lane 비차단 유지, 독립 구조 추가 없음. 다음 기존 pool/fit/floor 및 합성 산출물 유지·축소·이관 판단. 구조 보류 및 전체 체크리스트 미완료.

2026-12-20 원본 Pool 이력 재평가 부분 완료: [실제 caller/결함/검증](CHECK-3-ORIGINAL-POOL-HISTORY.md). 기존 Lane/Target별 KV token 이력·편차·pin 진단 KEEP/REUSE, 입력 검증만 EXTEND. prelaunch byte bound 아님; Profiled upper bound UNKNOWN. 신규 이력 관리자 불필요. 다음 fit/floor 및 합성 산출물 유지·축소·이관 판단, D1~D5 HOLD/2/5 유지.

2026-12-20 [원본 Fit/Floor 재평가](CHECK-3-ORIGINAL-FIT-FLOOR.md): 기존 Fit/Floor 실제 경로 보강: invalid pool 및 lane 불일치 자동 조정 차단, MemAvailable 단위·값 검증. 로컬 Lifecycle+Cockpit 328/328 PASS, 원본 fit script OK; CI 50629052273 SUCCESS. 다음 합성 구조별 유지·축소·이관 판단. D1~D5 HOLD/2/5 유지.

2026-12-20 [합성 산출물 개별 분류](CHECK-3-SYNTHETIC-DISPOSITION.md): 동결 유지, 기존 CLI Pool 입력 검증 보강, 다음 실제 proxy/fit 잔여 경계 및 계약 정합화. 공식 2/5·D1~D5 HOLD.

2026-12-20 사용자 재강조: [확장 선행 및 중간 운용 호환성 불변조건](../../../workflow/REFERENCE-REUSE-STANDARD.md) 적용. 기존 Alzeo의 완성된 기본 운용 경로는 P2.2 및 후속 Task의 진행 중에도 유지해야 한다. 신규 합성 타입·정책으로 기존 엔진의 기본 실행을 차단하지 않으며, proxy/fit 등 다음 확장도 3개 참조 코드 원문/시험 비교 선행. D1~D5 HOLD/체크 3 CHANGE_REQUIRED/2/5 유지.

2026-12-20 [원본 Proxy Pool/Window](CHECK-3-ORIGINAL-PROXY-POOL.md): lifecycle strict count R-01 ADAPT(standalone 파일), expired cache 및 invalid pool/window 최소 수정. R-02/R-03 직접 원문 검토, 외부 채택 없음. 개발 중 기존 경로 보존·관련 98개 회귀 PASS, 신규 CI 대기. 공식 2/5/D1~D5 HOLD. 다음 stale generation 및 fit 경계·계약 정합화.

2026-12-20 [Proxy 세대 경계](CHECK-3-ORIGINAL-PROXY-POOL.md#6-후속-in-flight-세대-경계): 이미 감지된 invalidation 이후 늦은 cache 성공/실패 차단. R-01 기존 권한 및 R-02/R-03 원문 비교, 새 manager 없음. Proxy in-flight 세대 경계 보강, 104/104 관련 회귀 및 45/45 경량 selector PASS, CI 50613690499 SUCCESS. AutoFit job 및 기타 window 경계 잔여. 2/5·D1~D5 HOLD.

2026-12-20 [AutoFit 세대 경계](CHECK-3-ORIGINAL-FIT-FLOOR.md#후속-autofit-동일-lane-활성화-경계): 기존 lifecycle 활성화 및 job lock, 기존 fit CLI 재사용. AutoFit 활성화/관측 재검증, 334/334 관련 회귀 PASS·CI 50627047465 SUCCESS. 마지막 확인 이후 외부 변경 원자성 미보장, 다음 TensorFold metric/ceiling·계약 정합화. 공식 2/5/D1~D5 HOLD.

2026-12-20 [TensorFold 관측 경계](CHECK-3-ORIGINAL-PROXY-POOL.md#7-후속-tensorfold-관측-경계): R-01 strict count/기존 native 경로 ADAPT, R-02/R-03 원문 비교; 잘못된 pool/lanes/context 입력 과대 산정 방지. 관련 452/452 PASS, CI 50629052273 SUCCESS. 다음 P2.3/P3 계약 정합화 및 HOLD 해소 판단. 공식 2/5/D1~D5 HOLD.

2026-12-20 사용자 목표 명확화/체크리스트 부분 근거: [Alzeo 누적 패치 및 계약 정합화](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md). 실제 R-01 제품 경로/기능/잔여 차이, R-02/R-03 원문/시험 및 제외 로직, 기존 최소 보강/회귀 15/15 추가 확인에 따라 위 처음 3개 검토 항목에 체크(권리/실기/후속 기능 수용 아님). 기존 합성 분류 완료 유지. 마지막 명시적 처분/보류 해소 검토 미완료, D1~D5 HOLD, 공식 2/5. 위 Fit/Floor 기록의 CI 번호 오기 정정: 해당 구현 정확 CI 50593539794 SUCCESS, 50629052273은 TensorFold 구현 CI. 자세한 원격 SHA는 근거 문서 4절.

2026-12-20 최종 처분(별도 diff): [근거](CHECK-3-PATCH-CONTRACT-ALIGNMENT.md#5-체크-3-최종-처분-범위-한정-ready--source_only). 원본 최소 패치의 체크 3 검토를 수용하고 D1~D5 자동 투영/새 mode의 의존성을 제거하는 범위로만 READY. 합성 보호 및 신규 core/resources 경로 차단의 구현/시험 불변, 독립 제품 채택은 HOLD. 공식 3/5 제출, 처분 head CI 이후 체크 4 실제 관측/권한 차이만 기존 제품 경로에 반영. 체크 4 및 5 미완료. 원본 운영 인증/실기/권리 미승인.

2026-12-26 [P2.3 한정 pin 처분](../P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md): 기존 SOURCE_ONLY PLE caller 변경에 대해 동결 profile-pins fixture 1 row blob 및 common commit provenance를 실제 Git object로 대조 갱신. 나머지 3개 동결 blob·합성 D1~D5 HOLD·신규 resource 경로 차단·검증 알고리즘 불변. P2.2 운영/권한/신규 합성 채택 보류 해제 아님.

2026-12-27 [P2.3 3-E exact pin 처분](../P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md): root/Video source 및 공통 provenance만 좁게 갱신, 3개 합성 source blob 및 D1~D5 HOLD·신규 resource 경로 차단 불변. 실제 운영/자동 권한/별도 H3 수정 승인 아님.
