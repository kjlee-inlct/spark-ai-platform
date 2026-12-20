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
