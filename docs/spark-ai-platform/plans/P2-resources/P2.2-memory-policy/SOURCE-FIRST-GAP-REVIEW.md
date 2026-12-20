# P2.2 원본 계승 실제 구현 재점검

2026-12-20 / SOURCE_ONLY / 사용자 지적: 원본을 확장해야 하나 신규 개발처럼 보임. [원본 계승 원칙](../../../workflow/AUTONOMOUS-DEVELOPMENT.md), [기존 계승 계획](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P2-RESOURCES.md), [P2.2 계획](implement_plan.md).

입력 PR #15 Draft head `8c98d59239021e1a93061cab9f9aea8d5ddc36ce`, develop `3037677434886a569dd64232cde22311cc80db23`, [CI 50558845485](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50558845485) SUCCESS, compare ahead 6/behind 0. 실제 변경 경로 20개: 제품 Python 신규 2개(memory_types/estimate), 신규 시험 2개, CI 1개, 문서 15개. 기존 lane/dashboard 및 P1 compatibility 소비 경로 수정 없음. 체크 1/2의 합성 검증 근거 유지(2/5), 전체 원본 계승 수용 아님.

## 원본 기능 및 실제 차이
| 원본/현재 | 실제 기능 | 판정 및 연결 계획 |
|---|---|---|
| lanes/boxmem.py L74–112, install.sh/lanes.sh callers | MemTotal → 기존 64/128 class 및 lane/target fit | KEEP/REUSE. 별도 class/fit 정책 금지. 기존 class는 선언 적합성, P2.1 관측과 P2 budget은 동적 적합성; 기존 override·forced class를 물리 용량으로 승격 금지. |
| dashboard/recipes.py L72–106, profile_from_text/builtin/context_mode_of/validate | SGLang flags, native/1m/64, context/요청수/dtype/page/PLE, drift | REUSE 기존 parser/validator 및 선언. 승인된 고정 템플릿의 read-only 입력으로 소비; 기존 flag table 복제 금지. 원본 float fraction은 의미 보존 및 검증된 단위 변환, 암묵적인 vLLM GMU 변환 금지. |
| core/compatibility/legacy_catalog.py load_catalog; legacy_profiles.py load_profile_rules/resolve_profile/check_recipe_context; legacy_provider.py | P1.3 기존 Lane/target/state와 context/concurrency/출처 pin, synthetic RecipeProvider | REUSE/EXTEND. 새 catalog/recipe/schema/selection 금지. legacy provider는 합성 fixture 전용이며 실제 alias는 UNKNOWN/차단 유지. 값 누락 시 기존 타입에 최소 보강만 검토. |
| dashboard/lifecycle.py L840–884 pool_key/record_pool/pool_shortfall/pool_spread | 모델 대상별 KV pool 기록 및 부족/편차 표시 | KEEP/EXTEND. 기존 이력/UX를 소비; 신규 history DB 금지. 출처 및 exact identity 부족한 기록은 legacy diagnostic 전용, profile 상한으로 승격 금지. pool 기록 수집과 admission 결과 구분. |
| dashboard/lifecycle.py L1262–1278 decide_mem_floor | MemAvailable 기반 실행 중 요청 보호 판단, cooldown | KEEP. 별도 압력/중지 supervisor 금지. read-only 정책 결정과 runtime action 분리. 기존 no-reading 동작 그대로 보존, managed admission에서는 unknown 차단. |
| lanes/engine-preflight.sh, systemd/qwen38-flash-launch.sh.template | 외부 사용/잔여 감지와 기존 start floor | KEEP/EXTEND. 기존 호출/실제 서비스 변경 금지. 분리된 managed admission 소비 경계에서 P2.1 exact 관측 및 P2.2 차단 사유 검토; rc0/대기 종료 자체는 안전 증거 아님. |
| core/resources/memory_types.py / memory_estimate.py | 신규 typed bound, phase/overlap/margin 계산 | NEW의 최소 필요 부분은 유지 가능: 원본에 동일한 single-pool phase upper bound 조합 없음. 그러나 현재 caller는 합성 시험 중심이며 실제 기존 recipe/profile를 공급받는 경로가 없음. 원본 계승 연결 검증 전 확장 범위 동결. |

## P1~P2.2 누적 구현 후속 재평가
P1.1~P2.2 전체 실제 변경 파일 및 대표 원본/시험 blob 비교와 재사용·중복 후보·독립 기능 분류는 [종합 평가 및 SR 추적](../../../audits/P1-P2.2-SOURCE-REUSE-REASSESSMENT.md)으로 확장했다. 아래 체크 3 재개 조건을 유지하며 SR-03 source-backed recipe/profile 연결부터 순차 수행한다. P1/P2.1 기존 합격 이력 유지, 영향 받은 결함은 기존 Git 정책으로 추적 수정한다.

## 체크 3 재개 조건 (CHANGE_REQUIRED → READY)
1. 실제 원본 recipe/템플릿/target에서 기존 parser 및 P1.3 profile 경로를 통한 읽기 전용 입력 흐름을 trace. 원본이 가진 native 생략, 64/1m, quantization, SGLang pool page/ceiling 의미를 보존. 최소 변경 위치와 함수/caller를 확정하고, 필요 근거 없는 신규 module/manager/engine registry 금지.
2. 원본 대표 target의 실제 선언을 테스트 fixture로 소비하는 hermetic source-level 연결 시험(원본/고정 SHA 및 provenance 확인, 실행·다운로드 없음). 기존 class/recipe/target 설정 결과와 기대값 일치 및 변경된 값/unknown 차단을 함께 입증. 기존 provider가 합성에 한정될 때 이를 운영 Recipe로 표시하지 않음.
3. 이미 구현한 memory estimate가 위 기존 입력을 받는 경로를 연결하고, 필요한 보강만 구현. Fixed는 기존 recipe 설정/제약의 검증을 먼저, Adaptive/Profiled는 기존 pool 이력/엔진 sizing 근거의 증분 활용부터. 일반 full attention 계산은 기존 engine별 증거로 지원되는 선택적인 helper; 현재 Alzeo QSA/Mamba/hybrid/PLE 등에는 무리하게 범용 수식 적용 금지. 참고 R-02/R-03의 권리/검증 조건 불변.
4. 기존 tests/test_boxmem.py, tests/test_lane_registry.py, dashboard/tests/test_lifecycle.py 및 실제 recipe 관련 기존 회귀에서 영향 범위 선택·실행(환경·side-effect 검토). 신규 시험으로 기존 기대값을 대체하지 않음. 기존 API/UI/launcher 회귀 및 원본 사용 경로의 검증 근거가 없으면 체크 3 완료 금지.
5. 이 연결의 영향에 따라 기존 핵심 계산은 재사용하거나 중복이면 축소/refactor한다. 기존 체크 2의 시험 합격 기록은 보존하되 원본 계승 연결을 통과하지 않은 신규 제품 완료라는 해석 금지. 실제 운영 전환/서비스 mutation은 별도 승인 정책 불변.

판정: P2.2 전체 IN_PROGRESS 2/5, 체크 3 착수 계획 정정(CHANGE_REQUIRED). 바로 신규 mode/knob 계층을 만들지 말고 위 1–2부터 처리. 원본 기반 연결 검증이 P2.2-3/5 수용 필수. 새 Task ID/별도 PR 없이 현재 계획에 등록. 이번 문서 검토에서는 새 제품 코드 또는 시험 실행 없음.

## SR-03 부분 A — 원본 27B recipe 입력 연결 (2026-12-20)
입력 head `691a43c3a46333746212c3bd5abc23bba09aca35`, [CI 50561226714](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50561226714) SUCCESS. P1.3의 기존 `load_profile_rules → resolve_target → resolve_profile`에서 catalog/7개 원문 pin을 대조한 뒤 기존 `dashboard.recipes.parse_assignments → builtin → validate`를 직접 호출한다. 기존 `check_recipe_context` 및 concurrency 일치 검사를 적용하고, P2.2 기존 `core/resources/memory_estimate.py::resolve_legacy_memory_input`에서 `memory_types.LegacyMemoryInput`으로 읽기 전용 전달한다. 신규 module/registry/schema/parser 없음; 원본 dashboard, shell, template, P1.3 코드 수정 없음. 기존 source pin은 Alzeo `103a56670a436a339d0247bfe6af5f758fbdd4b0` 기준.

| stock 선언 | native/128 | 1m/128 | 64/64 |
|---|---:|---:|---:|
| context_length | 생략 | 1010000 | 생략 |
| max_running_requests | 8 | 8 | 4 |
| mem_fraction (bp) | 5000 | 7600 | 6500 |
| max_mamba_cache_size | 96 | 96 | 12 |

FP8 target의 `kv_cache_dtype=fp8_e4m3`는 원본 builtin의 치환 결과를 그대로 사용한다. 미선언 page_size/max_total_tokens/KV dtype에는 값을 채우지 않는다. SGLang fraction의 bp 변환은 단위 표현일 뿐 capacity/GMU/byte upper bound가 아니다. 명시 target/class, provenance, 변경/누락 원문, context/요청수 불일치, 과도한 fraction 정밀도 및 비27B 경로를 차단. 반환 serve/switches는 immutable mapping; alias/운영 상태/실측/manifest 및 exact profile key로 승격 금지.

로컬 부분 checkout(Windows, Python 3.13, 원문 pin bytes): 메모리 19/19(기존 14 + 연결 5), Legacy 31/31(최초 4 ERROR는 partial checkout boxmem.py/switch-model.sh 누락으로 보충 후 재실행), 원본 Recipe 선별 ParseAssignments/Builtins/KvCacheDtype/ContextModeRecipes/Validate 25/25 PASS. 원본 boxmem 15 ERROR(Windows rm cleanup 부재), Linux platform-ci에서 재검증. 기존 recipe 선별 5 class를 경량 CI에 연결. 이번 head의 CI는 원격 확인 전 PASS로 기록하지 않는다.

공식 2/5 유지, 체크 3 CHANGE_REQUIRED. SR-03 부분 A만 구현; 다음은 실제 flash lane의 tier/page/PLE 및 기타 lane의 지원 범위/기존 입력 검토, SR-01/02 필요한 provenance/exact identity 보강, SR-05의 기존 계산 소비 경로 및 UNKNOWN 차단. 실제 model manifests/engine identity/byte 근거 없이는 summarize_demand의 합성 결과를 실제에 사용할 수 없다. lifecycle/pool 이력 및 SR-04/06 후속, 전체 CPU/P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED. 실제 실행/설정/배포/삭제 없음.

2026-12-20 CI 확인: 구현 head `7769d02cf9eb03e66d0b62d28acd95f5508e3c75`, tree `3ab04e08a8799b0bc841e740863ff8c82aacb136`, [CI 50562133080](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50562133080) SUCCESS; policy job 156014901539 checkout 5c3b5ae0 (해당 head → develop 3037677434886a569dd64232cde22311cc80db23), 필수 steps 전체 성공, 선택 2 SKIPPED. 메모리 19/19, Legacy 31/31, 원본 Recipe 선별 25/25 및 boxmem 15/15 PASS(Linux), 변경 11/11 원격 내용 exact. Windows cleanup ERROR는 기존 환경 한계로 기록 유지. 신규 제품 수용은 SR-03 부분 A에 한정.

2026-12-20 사용자 추가 지시: [참고 코드 재사용·ADAPT 규약](../../../workflow/REFERENCE-REUSE-STANDARD.md)과 [P2 상세 후보](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md) 적용. R-03 보존 pin adaptive launcher/compute_gmem 및 stable helper, R-02 preflight/reclaim 실제 원문 대조. SR-03 부분 A CI SUCCESS. 다음 SR-03 flash/기타 기존 입력 → SR-05 실제 계산 연결 및 선택된 ADAPT 후보(권리·안전·정확 증거 충족 시), SR-04/06 순서 보존. R-03 직접 복사는 G7/R09/B02 조건 해소 전 BLOCKED, 외부 시험 실행 NOT_RUN. 공식 2/5/CHANGE_REQUIRED 유지.

## SR-03 부분 B — 기존 Flash 기본 Recipe 연결 (2026-12-20)
입력 `f3d5379c00c1cccaad44e90a3ce24e5c8064d48f` / [CI 50564326810](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50564326810) SUCCESS, develop `3037677434886a569dd64232cde22311cc80db23`. [참고 ADAPT 규약](../../../workflow/REFERENCE-REUSE-STANDARD.md), [P2 후보](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md) 적용. R-01 KEEP/REUSE: 고정 `103a56670a436a339d0247bfe6af5f758fbdd4b0` install.sh blob 392533e641cc49e04a7970b43ee2d03f89946a2a, systemd/qwen38-flash-launch.sh.template blob 38440b0eabdeab14eb31db0ea190176063650d1f, dashboard/recipes.py 기존 builtin/validate/profile_from_text/TIER_ARGS 및 P1.3 pin/selection. 기존 `memory_estimate.resolve_legacy_memory_input`와 `LegacyMemoryInput`만 최소 EXTEND, 별도 parser/table/manager 없음. R-02 fraction 공통화는 의미 충돌로 제외, R-03 compute_gmem은 Adaptive 후보(G7 차단 유지), 이 단계에서 외부 복사나 실행 없음.

| 고정 installer default | flash / flash-nvda / flash-uncensored |
|---|---|
| tier / context | concurrency / 262144 |
| max_running_requests / page_size | 8 / 64 |
| mem_fraction / Mamba cache | 8500 bp / 40 |
| PLE | file, offload embedding, RSS budget 8 (원본 GB 단위 명칭) |
| quantization | flash/uncensored modelopt_fp4, nvda 생략 및 moe_runner_backend 유지 |

P1.3 Flash profile.concurrency=None/partial 그대로, builtin serve의 default concurrency와 구분; 실제 installed tier/GMU/byte upper bound/manifest evidence가 아니다. 원본 tier table과 parser를 재사용해 선언 대조, missing/unknown tier의 기존 fallback을 여기서는 차단. PLE budget 원문 대조, target/lane/family, context, request type 및 fraction 일치 검증. flash-local/flash-unsloth 등 vLLM/llama.cpp 입력 분리/UNSUPPORTED, 64/잘못된 context 차단 기존대로. actual drafter/PLE resident footprint와 model/engine identity, adaptive/profiled 상한은 미확인.

로컬 부분 checkout Windows Python 3.13: memory 21/21(추가 2 methods, 기존 19), Legacy 31/31, 원본 Recipe 선별 39/39(기존 25 + ProfileFromText/FlashFamily/FlashTierParity 14). 원본 tier parity는 install.sh 원문 정적 비교, 실행 없음. Linux 경량 CI에 해당 기존 3 class 추가. 새로운 head CI 미확인; GB10/P9 NOT_RUN, 운영 NOT_CERTIFIED. 공식 2/5 유지. 다음 SR-03 나머지 엔진별 native/1m 선언의 정확 GMU/slots/flags 입력과 SR-01/02 provenance, SR-05 existing estimate 소비 연결. 새로운 독립 mode/manager 및 R-03 조건 미충족 포팅 금지.

2026-12-20 CI 확인: 구현 head `ce5e9d6a4d863824ea8aa6fb43e2cbdb1c873d5a`, tree `726a678ba09b7b12517a8466e6532871cd396622`, [CI 50571425318](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50571425318) SUCCESS, policy job 156044028535 checkout c9921661 (정확 head → develop 3037677434886a569dd64232cde22311cc80db23), memory 21/21, legacy 31/31, Recipe 39/39, boxmem 15/15 PASS, 원격 10/10 exact. 필수 경량 검사 SUCCESS. 공식 2/5, 잔여 SR-03/01/02 및 SR-05, P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## SR-03 부분 C — vLLM/llama.cpp 선언 연결 (2026-12-20)
[분할 상세 근거 및 검증](CHECK-3-SR03-C-ENGINE-DECLARATIONS.md). 원본 P1.3 pin/selection과 parser 재사용, engine-specific GMU 및 요청별/총 context 구분. 로컬 memory 25, legacy 44, Recipe 39, boxmem 15 PASS. 구현 CI 50583069663 SUCCESS. 공식 2/5, 체크 3 CHANGE_REQUIRED; 다음 SR-01/02 및 SR-05 실제 소비 연결. P9/GB10 NOT_RUN.

## SR-03 D — 전체 Lane 계승 범위 정정 (2026-12-20)
[SA-04 전수 원본/현 구현 대조](../../../audits/source-analysis/SA-04-P2.2-ALL-LANE-MEMORY.md). 7 engine family/22 Lane/29 Target, A~C 4 Lane/12 Target 선언만 연결, 17 Target/4 side 미연결. 원본 22/22 installer/unit 행 blob 동일, 엔진 자체 미지원 아님. D1~D5 범위와 R-01/R-02/R-03 선택/제외를 등록하고 전수 boundary 시험 및 기존 lifecycle 선별 60 PASS, CI 50583928261 SUCCESS. 공식 2/5 유지. 다음 D1부터 기존 구현의 필요한 부분만 EXTEND, P9/GB10 NOT_RUN.

2026-12-20 사용자 정정(위 D1 자동 재개보다 우선): [원본 메모리 구조 재평가 및 HOLD](SOURCE-FIRST-ARCHITECTURE-HOLD.md). Alzeo의 실제 preflight/pool/fit/floor 기존 호출 경로 보존; 신규 P2.2 선언/합성 함수 실제 제품 caller 미확인. 신규 투영률을 수용 기준에서 제거, D1~D5 자동 구현 보류 및 기존 정책 CI 보호. 다음 원본의 실제 차이 및 필요한 개선 선정.

2026-12-20 HOLD 중 독립적 원본 수정: [원본 preflight 회계 결함](CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md). 실제 기존 기동 전 회계 오류의 R-01 최소 EXTEND, D1~D5/합성 구조 변경 없음. 체크 3 CHANGE_REQUIRED 유지.

2026-12-20 R-01 원본 guard의 GPU remnant UNKNOWN 오판 후속 수정: [근거](CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md#후속-gpu-remnant-사용량-unknown-구분-2026-12-20). D1~D5 HOLD/2/5 유지, 다음 기존 pool/fit/floor 및 합성 구조 재평가.

2026-12-20 [원본 Pool 이력 재평가](CHECK-3-ORIGINAL-POOL-HISTORY.md): 기존 caller 확인·오염 표본 처리 최소 수정, 신규 이력 구조 불필요. D1~D5 HOLD/2/5, 다음 Fit/Floor.

2026-12-20 [원본 Fit/Floor 재평가](CHECK-3-ORIGINAL-FIT-FLOOR.md): 기존 Fit/Floor 실제 경로 보강: invalid pool 및 lane 불일치 자동 조정 차단, MemAvailable 단위·값 검증. 로컬 Lifecycle+Cockpit 328/328 PASS, 원본 fit script OK; exact CI 대기. 다음 합성 구조별 유지·축소·이관 판단. D1~D5 HOLD/2/5 유지.

2026-12-20 [합성 산출물 개별 분류/CLI 보강](CHECK-3-SYNTHETIC-DISPOSITION.md): D1~D5 HOLD, 기존 합성 통과 이력 유지, P2.3/P3.3 소비 전제 정합화; 다음 실제 proxy/fit 경계 검토.

2026-12-20 [Proxy Pool/Window](CHECK-3-ORIGINAL-PROXY-POOL.md): 원본 실제 guard 경로 및 3 source 비교 선행, standalone strict count ADAPT, invalid/expired 관측 보강. 기존 경로/수식 보존, 다음 stale generation/window 및 계약 정합화.
