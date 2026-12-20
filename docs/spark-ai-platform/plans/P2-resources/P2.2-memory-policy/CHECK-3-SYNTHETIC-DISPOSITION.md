# 체크 3 — 기존 합성 메모리 산출물별 재평가

2026-12-20 / SOURCE_ONLY / PR #15 Draft. 입력 head `beaf92dde0161b90ac5114f4087bf6df60084acb`, CI 50593701874 SUCCESS, develop `3037677434886a569dd64232cde22311cc80db23`, ahead 27 / behind 0. [구조 보류](SOURCE-FIRST-ARCHITECTURE-HOLD.md) / [기존 Fit/Floor](CHECK-3-ORIGINAL-FIT-FLOOR.md). 공식 2/5, 체크 3 CHANGE_REQUIRED, D1~D5 HOLD.

## 1. 실제 소비 확인

입력 Git tree 1588 entries, non-truncated. develop→PR head 변경 Python 11/11 exact blob 원문 검사(부분 checkout 또는 connector 원문). 새 memory_estimate/types 및 함수/형 이름 참조는 두 파일 자체, tests/unit/test_memory_estimate.py, tests/unit/test_memory_components.py, tools/platform_ci.py의 동결/경로 정책, tests/test_platform_ci.py의 동결 회귀뿐이다. 변경 cockpit/lifecycle/기동 전 시험 및 cockpit 시험에는 참조 없음. 전체 저장소 모든 파일 내용 검색은 아님; 변경 Python 및 아래 실제 호출 경로·계약에 한정. 통합 브랜치에는 두 신규 모듈 없으며 현재 P2.3/P3 계약은 계획이지 구현 caller 아님.

| 원본 경로 / 권한 | 기존 기능 | 판단 |
| --- | --- | --- |
| installer/render_unit + dashboard/recipes.py + P1.3 legacy_profiles | 엔진별 기본 선언/선택 및 native 설정 | KEEP/REUSE. 기존 선언이 authority; A~C 투영은 격리 검증 자료. |
| lanes/engine-preflight.sh, boxmem.py 및 실제 ExecStartPre/switch-model.sh | 기동 가능 기종/Target, 회수 대기 및 실패 거부 | 기존 경로 KEEP, 필요한 관측 검증만 EXTEND. |
| servers/keepalive-proxy.py blob bc2de50ed1c94f623475da4e550037740924ba8d L3185–3276, vllm_pool_facts/tensorfold_pool_facts/_vllm_facts | 엔진마다 측정된 token pool/window 사용 | REUSE; bytes와 tokens를 혼합하지 않음. |
| dashboard/lifecycle.py / cockpit.py / clients/oc-fit-limits.py | 기존 KV history, Floor, client fit 및 제한 적용 | KEEP/EXTEND. 별도 runtime memory manager 불필요. |

## 2. 개별 산출물 판정

동결 대상 memory_types.py blob `5f417b497580dd6dd1db92a1efa123048f3529f4`, memory_estimate.py blob `3059c9ad2c9148fca0e801b4886b760367b628ac`. 구현/시험 이력과 tools/platform_ci.py P22_HELD_BLOBS 유지. 물리 파일 삭제/이동·제품 API 확대 없음.

| 산출물 | 판정 / 이유 | 향후 적용 조건 |
| --- | --- | --- |
| LegacyMemoryInput / resolve_legacy_memory_input (A~C) | KEEP_AS_EVIDENCE; 제품 선언을 중복 투영, 실제 caller 없음. 12/29는 검증 범위이며 개발률 아님. | 추가 Target 투영 의무 없음. 실제 원본 소비 차이가 있는 경우만 좁게 보강. |
| MemoryMode FIXED/ADAPTIVE/PROFILED + MemoryPolicy | SYNTHETIC_ONLY → 제품 정책 채택 보류. mode는 digest/output 식별값; summarize_demand에 mode별 분기·native knob 제어 없음. 원본 launcher/native sizing/fit와 겹침. | 기존 fixed recipe/engine-specific adaptive/profiled 측정과 남는 기능의 필요성, 권리 및 실제 caller 증명 전 독립 mode/manager 금지. |
| MemoryProfileKey | KEEP_AS_CANDIDATE, actual profile store/lookup 없음. P1 ExpectedIdentity/ResourceEstimate와 exact revision 일부 중복. | P6/P9 측정 profile identity 및 P2.3/P3 실제 필요 재검토; P1 identity 확장 우선, 단독 새 registry 금지. exact key도 측정 인증 아님. |
| checked_add/mul/ceil_div/align_up/ceil_basis_points | KEEP_AS_CANDIDATE, 단위/overflow 유틸은 기존 A~C llama.cpp context 곱셈 및 합성 계산에서 사용. | P2.3의 실제 storage/PLE bound 필요가 확인되면 최소 함수만 재사용/이관 검토. 일반 엔진의 sizing을 대체하지 않음. |
| MemoryComponent, OverlapProof, overlap_member_digest, phase accounting | KEEP_AS_TEST_ASSET / 이관 후보. synthetic backing/lifetime/coverage 검증이며 외부 source proof 인증 없음. | P2.3 PLE resident/page cache/storage 구별과 동일 backing 측정 근거가 실제로 필요할 때 재검토. P9 actual coverage 미확인. |
| DemandEstimate / summarize_demand | SYNTHETIC_ONLY / 채택 보류. phase max+margin 계산은 증명 입력을 가정하며 실제 engine/layout/manifest 및 observation join 없음. | P2.3/P3가 실제 필요로 하는 authority-bound demand가 별도로 입증되면 기존 입력을 먼저 사용. 결과를 실제 reservation/READY로 전달 금지. |

Fixed: 기존 installer/recipe의 선언 KEEP(물리 byte bound로 승격 금지). Adaptive: native engine sizing, 기존 Fit 및 preflight는 서로 다른 단계로 KEEP. Profiled: 기존 token pool history KEEP, 물리 peak upper bound와 다름; actual P6/P9 evidence UNKNOWN. 독립 구현은 불필요/미입증. P2.3/P3 계획의 memory reservation interface는 아직 미구현 후보, 본 합성 결과를 의무적으로 소비할 이유 없음.

## 3. 원본 및 참고 코드

- R-01: 상기 actual caller 및 source를 우선; 기존 lifecycle.pool_tokens를 CLI에서도 재사용(아래).
- R-02 Spark-Studio `6062680394b43e487a175c55c877350929fad2b6` runners.py blob `23585a37785ffaaf291061fd02d0def14c40d9b0` L511–585 직접 재조회: _preflight_memory의 실제 회수 대기 및 pool-filling engine fraction×total final fit. launch guard라 postboot token fit/phase upper bound에 직접 ADAPT하지 않음.
- R-03 Orchestration Stack `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`, llama-swap/scripts/launch-vllm-auto.sh compute_gmem L173–230 blob `59fc57b56de991d621ef7a046221bd71f2273620` 기존 고정 근거: vLLM adaptive GMU는 engine별 launch 후보이며 범용 정책/정확 profile upper bound가 아님. 금회 원문 재조회하지 않음; G7/R09/B02 직접 복사 차단 유지. 직접 ADAPT 없음.

## 4. 기존 CLI 실제 하위 결함 보강

clients/oc-fit-limits.py::main 입력 blob `164c4260b2e419849735713fdc5c03bc144ab5d2` L464: int() coercion으로 bool/float/음수 허용, malformed string 예외, non-object/invalid served 예외. 기존 dashboard/lifecycle.py::pool_tokens blob `3abc27b7c1663e84f190e40d1b1282318a728a24` 직접 재사용(기존 importlib file loader 방식, repo 상대 경로). invalid pool/object/model이면 return 1, fit/merge/restart 미호출. 정상 int/decimal string, 기존 supported model, output formula/boot margin/ceiling/window 동작 유지. 실제 설치 caller install.sh L5603/5962/6121/6148 및 cockpit button/auto job의 동일 함수 경로에 효과. 새로운 manager/engine/module 없음. malformed window/context/ceiling, same-lane stale generation 및 check/job race는 잔여.

## 5. 검증

- exact 입력 7개 주요 소스/시험 blob local hash 일치. 신규 test_reported_pool_and_model_boundary: 11 negative + 2 positive variants; RED standalone rc1(7개 실패/예외), 기존 CLI mock subprocess/temp HOME. GREEN `python tests/test_oc_fit_limits.py` rc0 OK(13 variants 및 기존 전체 standalone). 변경된 CLI와 기존 cockpit fit 경로만 대상.
- `python -m unittest dashboard.tests.test_lifecycle dashboard.tests.test_cockpit_opencode_config -q` 328/328 PASS; `python -m unittest tests.unit.test_memory_estimate tests.unit.test_memory_components -q` 26/26 PASS, 기존 보류 자산 무변경; py_compile PASS. 전체 CPU/coverage/fuzz/GB10/P9 NOT_RUN, 운영 NOT_CERTIFIED. 신규 구현 exact CI SUCCESS (원격 근거 아래), 실제 OS 서비스/모델/GPU 실행·설정 변경 없음.
- P2.2 contract, P2.3 reservation, P3.3 admission 계획의 구현 전제에 합성 결과 비승격 명시. 본 분류 완료, 실제 코드 이관/삭제/새 mode 구현/보류 해제 아님.

## 6. 재개 위치

체크 3 CHANGE_REQUIRED, 2/5 유지. 다음은 실제 proxy pool guard 경계 및 same-lane stale/engine switch/job race와 window/ceiling 검토를 원본 호출 경로에서 우선. 실질적인 제품 차이 존재 여부 및 참조 재사용 검토 후, P2.3/P3의 겹치는 제안 계약을 실제 Alzeo path/authority와 다시 정합화. 기존 위험 및 MP/P9 근거 보존. D1~D5 HOLD.

## 7. 원격 검증 결과

2026-12-20 원격 검증: 구현 head `f456e5a5af4e769ded9266b357473bd84a494fce`, tree `4dd8c76543f1573cb01b7486c536b462e52a0943`, [CI 50596329805](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50596329805) SUCCESS, policy job 156121092617 모든 필수 검사 SUCCESS(원본 Context 자동 조정 포함), 선택 2 SKIPPED. 입력 대비 ahead 1/behind 0, 변경 16/16 원격 blob SHA exact, PR #15 head exact/Draft. develop `3037677434886a569dd64232cde22311cc80db23` 유지. 기록 commit CI 별도 확인. 2/5, 체크 3 CHANGE_REQUIRED, D1~D5 HOLD, 다음 proxy/fit 경계 및 계약 정합화.
