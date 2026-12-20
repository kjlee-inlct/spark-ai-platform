# P2.2 체크 2 부분 A — 정수 상한 및 정책·프로파일 identity

2026-12-20, SOURCE_ONLY, PR #15 Draft. [계획](implement_plan.md), [계약](MEMORY-POLICY-CONTRACT.md), [체크 1](CHECK-1-INPUT-REVIEW.md). 공식 체크 2 미완료.

## 구현
- `core/resources/memory_estimate.py`: checked_add/mul, ceil_div, align_up, ceil_basis_points; strict int(0..2^63-1), bool/float/음수/overflow 금지. divmod 방식으로 ceil의 중간 overflow 방지. 공개 산술 helper는 잘못된 입력 ValueError; 후속 Result 경계에서 INVALID로 변환.
- `core/resources/memory_types.py`: frozen/slots MemoryMode, MemoryPolicy, MemoryProfileKey. P1 digest/is_uint/is_id/PlanScope와 P2.1 FreshnessPolicy/SourceKind 재사용. policy digest는 set 의미의 required source 및 architecture를 정렬해 canonicalize; version/threshold/freshness/approval 모두 포함. source-level required_fields는 부분 A 구현(세부 관측 field 및 pressure/owner 등 강제는 체크 4에서 별도, 현재 값 자체는 admission 근거 아님). SYNTHETIC 및 exclusive=True만 허용. profile key explicit None draft, recipe/engine/version/model/driver/backend/allocator/quant/KV/execution digest, platform/device class. execution_config_digest는 아직 검증된 typed knobs의 산출/대조와 연결되지 않음(체크 3). identity exact equality만 제공; profile 선택/검증 구현 전.
- `tests/unit/test_memory_estimate.py` 7 methods 및 CI narrow suite 추가. legacy/ledger/authority 변경 없음.

## 실제 검증 기록
격리 partial checkout Windows / Python 3.13.15 / PYTHONDONTWRITEBYTECODE=1, 실행 2026-12-20, 모두 rc0.
| 명령 | 결과 |
|---|---|
| python -m unittest discover -s tests/unit -p 'test_memory*.py' -v | 7/7 PASS |
| python -m unittest discover -s tests/unit -p 'test_resource*.py' -q | 49/49 PASS |
| python -m unittest discover -s tests/contract -p 'test_resource*.py' -q | 7/7 PASS |

MP-01 identity digest 변경 및 strict profile 검증, MP-02 add/mul/ceil/align 및 overflow, MP-08 bp 범위/exclusive/scope/정책 변경 관련 일부만 검증. 전체 MP 그룹 PASS 아님. 신규 exact CI 별도 확인. 실제 GPU/서비스/모델/운영 변경 없음.

## 남은 체크 2
MemoryComponent 종류/phase/provenance/semantic 및 explicit coverage, DemandEstimate, upper bound unknown 처리, proof-bound shared/inclusive dedup 및 conservative 합산, checked peak+margin. 명시 overlap 증거 없는 동일 backing은 따로 합산. 다음 최소 시험: 불명확 lifetime/범위, 누락/unknown≠0, overflow/상한, 증거 없는 overlap, inclusive cover 및 중복 증거 거부, peak/margin. 전체 MP 및 P9 register는 체크 5. 실제 admission 및 engine-specific mode 후속. 
