# P2.2 체크 2 부분 B — 구성요소 수명·중복·상한 계산

2026-12-20 / SOURCE_ONLY / PR #15 Draft. [계획](implement_plan.md), [계약](MEMORY-POLICY-CONTRACT.md), [부분 A](CHECK-2-ARITHMETIC-IDENTITY.md). 입력 d3001e929efd02469f707a05b8d731120212b162, CI 50508127555 SUCCESS; base develop 3037677434886a569dd64232cde22311cc80db23.

## 구현 및 결정
- memory_types.py: immutable MemoryComponent/ComponentKind/ComponentSemantics, OverlapProof, DemandEstimate. 단위는 명시적으로 bytes인 upper_bytes; source/assumption/lifetime reference는 canonical digest. 모든 11종 구성요소에 applicable bound 또는 explicit excluded evidence; 중복 ID/상충 적용성 거부, weights 필수, draft manifest 존재 시 draft weights 필수. unknown applicable bound는 BLOCKED, known zero는 유효. provenance는 P1 EstimateState 재사용; MEASURED 자체가 upper bound의 보장을 의미하지 않는다.
- memory_estimate.py: summarize_demand 순수 연산. 표준 7 phases 및 명시된 backend phase, unknown lifetime은 전체 phase 동시 적용. 좁은 phase에는 lifetime evidence ref 필요; 명시되지 않은 phase 또는 다른 domain은 INVALID. 세부 phase/중복 증거를 허위 검증하거나 실기 측정으로 승격하지 않는다. 선택된 UMA domain 하나만 계산.
- 같은 backing_id만으로 dedup 금지. SHARED는 명시 overlap proof, 동일 non-null backing 및 exact profile/plan/member digest 일치 시 phase별 max. INCLUSIVE는 parent가 모든 child의 lifetime과 phase별 동시 상한 합을 포함하는 경우에만 parent 1회. 그룹 중첩/다단계, unknown bound 또는 증거 미확인 inclusive는 안전하게 INVALID/BLOCKED; 불필요하게 추정하여 차감하지 않는다. Shared proof가 없는 ADDITIONAL은 각각 합산. 복합 중첩이 필요한 경우 후속 명시 contract/검증 전까지 지원하지 않는다.
- peak=max(phase totals), margin=max(abs, ceil(peak*bp/10000)), required=checked peak+margin. OS reserve/pressure floor는 budget 책임으로 이 함수에서 중복 차감하지 않음. 입력 값·합계 overflow INVALID. 결과 immutable이며 policy/profile/plan/scope 및 components/proofs 유지. 직접 생성된 DemandEstimate는 권한이 아니며, 후속 소비자는 검증된 입력에서 재계산/대조 필요.
- 이 단계는 synthetic evidence reference의 구조 및 exact binding만 검사한다. 외부 원문/측정/engine-specific coverage의 진위·upper-bound 타당성은 체크 3/4 및 승인된 P9 책임. mode dispatch, engine knobs, actual budget/ownership/reservation/proposal은 아직 미구현. legacy/ledger/authority 변경 없음.

## 실제 시험
격리 partial checkout, Windows Python 3.13.15, PYTHONDONTWRITEBYTECODE=1, 2026-12-20. 모두 rc0.
| 명령 | 결과 |
|---|---|
| python -m unittest discover -s tests/unit -p 'test_memory*.py' -v | 14/14 PASS (신규 7 methods) |
| python -m unittest discover -s tests/unit -p 'test_resource*.py' -q | 49/49 PASS |
| python -m unittest discover -s tests/contract -p 'test_resource*.py' -q | 7/7 PASS |

MP-03 lifetime/unknown/inclusive/shared 및 MP-05 단일 domain/peak/margin/overflow, MP-08 안전 여유 관련 일부; MP-01/02/08 부분 A 7 methods 보존. 전체 MP 원 시험 PASS 아님. 새로운 필수 CI는 기존 memory suite로 실행; 본 head CI 확인 후 체크 2 수용. 전체 CPU SKIPPED_BY_POLICY, P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED.
