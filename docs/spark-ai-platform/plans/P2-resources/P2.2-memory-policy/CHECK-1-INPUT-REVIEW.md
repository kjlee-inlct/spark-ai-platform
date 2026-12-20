# P2.2 체크 1 — 입력·계승·권리·계약 검토

2026-12-20 / SOURCE_ONLY / PR #15 Draft / 체크 1 DONE(정적 검토). [계획](implement_plan.md), [계약](MEMORY-POLICY-CONTRACT.md), [착수](START-READINESS.md), [원본 연결](SOURCE-REFERENCES.md).

## 실제 입력
- develop `3037677434886a569dd64232cde22311cc80db23`, tree `f7ed02b42fe7fb5a11c5f05f3293d5254015d620`, push CI 50505974144 SUCCESS; P2.1 원격 merge 및 49 unit + 7 contract method 수용은 [이관](../P2.1-resource-observation/TRANSFER-AND-CONSUMER-HANDOFF.md) 참조.
- PR #15 head `013acf94ea75217e4cc47fa4a7a6e773bf6f45ab`, tree `01a92d2b8995822c949df58e748f07ecafe3eda2` / [CI 50506212284](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50506212284) SUCCESS. 이 검토는 해당 입력 SHA 기준이며 이후 head CI와 구분.
- AGENTS/agent/rules/task 및 workflow/CI/검증/문서화 기준, P1 RESOURCE/RUNTIME, P2.1 실제 source·tests 및 현재 PR 계획/계약 대조.

## 소스 계승 판정
계획 §2의 8개 원본 blob 고정 입력에서 일치 확인 및 관련 줄 직접 검토.
| 원본 | 판정 및 신규 구현 경계 |
|---|---|
| docs/gb10-memory.md | L7–48 모델/장치별 fraction 및 transient 보고, 보편 임계값 금지. cgroup host RSS≠UMA capacity. |
| docs/flash-local-lane.md | L172–211 graph/activation/driver refusal 보고, 정상 boot 또는 GMU만으로 상한 입증 불가. |
| docs/flash-lane.md | L69–83 PLE logical file과 resident RSS 구분. |
| dashboard/recipes.py | L72–126 기존 typed flags/fraction/pool ceiling 유지, 신규 bounded estimator 독립. |
| dashboard/lifecycle.py | L840–884 pool history와 target/unknown key, 128 tolerance; measured usage 또는 exact profile identity로 승격 금지. |
| lanes/lane_registry.py | L155–180 beside CPU lane도 host memory 소비, 별도 물리 풀로 간주 금지. |
| systemd/qwen38-flash-launch.sh.template | L43–64 대기 후 floor 미달에서도 실행 가능한 legacy 경로, 신규 admission 근거 아님. |
| lanes/engine-preflight.sh | L152–220 부분 결과/휴리스틱 및 rc0은 exclusive ownership 증거 아님. |

기존 lanes/boxmem.py, test_boxmem.py/test_lane_registry.py 참조; 기존 legacy/launcher/ledger/authority는 변경 금지. F01 KEEP (호환), F02 독립 pure Fixed/Adaptive/Profiled. SA04 F01/F06→MP01/05/08, F02/F09→MP05/06/07/10, F03/F05/F10/F14/F15→MP01/03/04/06; SA05 F04→MP06/07/09. R09 G7, B02/B03 BLOCKED, R-03 복원 UNKNOWN, D02 조건 유지. R-02/R-03 기존 분석만 참조; 신규 외부 소스 직접 재사용/숫자 포팅 없음.

## 실제 선행 계약과 구현 방침
- P1 ResourceEstimate는 14 typed field와 단위, EstimateState 및 UNAVAILABLE=None, strict identity. ExtensionResourceProfile은 선언(plan_digest=None)과 runtime bound 분리. 선언/estimate를 실제 측정 증거로 승격 금지.
- P2.1 select_current_sources가 required source/scope/identity/freshness를 확인; raw GPU compute row≠owner, exact WorkloadInventory 별도. pressure_hint/실제 device platform/CUDA headroom UNKNOWN을 숨기지 않음. P2.2 실제 required pressure/capability/ownership/reservation 부족 시 BLOCKED.
- 체크 2: immutable policy/profile exact key 및 strict integer byte/token/bp/ns, checked add/mul/ceil/align. explicit phase coverage/lifetime; unknown applicable bound BLOCKED, explicit excluded reason; proof 없는 overlap 보수 합산, shared/inclusive coverage 근거 있을 때만 중복 차감. 단일 UMA pool; peak=max phase, margin 별도. 실제 admission/engine launch/ledger mutation 아님.
- 체크 3/4에서 engine-specific modes/knobs 및 budget/pressure/ownership/liability/proposal 계약 추가. 현재 실제 임계값/실기 profile 없음, unsupported hybrid/PLE 추정 금지.

## 검증 및 다음
정적 검토 완료; 신규 P2.2 코드/fixture/test NOT_RUN. 선행 CI 성공은 신규 구현 시험이 아님. 체크 2는 narrow synthetic unit tests (MP01/02/03/08 관련), resource regression 및 CI에 실제 실행 근거를 남긴다. P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED. 체크 2 시작 전 본 checkpoint CI 확인.
