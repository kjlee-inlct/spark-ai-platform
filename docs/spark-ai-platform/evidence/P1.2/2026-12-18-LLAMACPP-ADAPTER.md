# P1.2 체크 4 — CA03 llama.cpp 합성 Adapter

2026-12-18 KST / SOURCE_ONLY / 구현·검증 대기. 입력 bb77cec5fce17228b0a42733f3ebba7cb9584164, 체크 3 종료 문서 head CI 50174993341 IN_PROGRESS 관측. 선행 CA02 소스 48d36ca6a89555730d30dde48a395d25db10fd5f / CI 50172577344 SUCCESS (Engine 29, Recipe 48). [계획](../../plans/P1-core/P1.2-engine-contract/implement_plan.md), [원본 근거](../../plans/P1-core/P1.2-engine-contract/SOURCE-REFERENCES.md), [CA02](2026-12-18-VLLM-ADAPTER.md).

## 구현
- CA03의 별도 family callback 및 logical argv builder. vllm 모듈 import 없음. 정확한 llama.cpp family/version, linux-arm64 image, synthetic GGUF 4-part set, 독립 synthetic draft repo와 single draft artifact 검증. P1.1 실제 manifest completeness/hash 재사용. spec_type draft/none과 draft 존재/부재 일치, optional draft 제거 시 다른 manifest/plan digest. 미지원 KV/load/spec/GMU·PLE 거부. q8/q8, lazy mmap, fixed/exclusive/loopback의 좁은 합성 profile. 실제 vendor flag/format/SDK 호환성 보장 아님.
- exact declaration으로 -m FIRST_PART, --alias, -c total context, --parallel slots, KV K/V, --mmap 및 draft -md DRAFT_REF 구성. 실제 path/secret resolve 없음. context는 total, slot count와 구별하며 per-slot 용량/메모리/예약 추론 금지. draft/KV unknown을 None으로 보존.
- 10연산 adapter: 공통 guarded providers 재사용, exact engine descriptor/generation identity 확인, family-specific validate/build 및 profile 대조. 실제 launch/stop/network/download/write 없음. 선언 profile과 일치한 estimate만 반환, 누락 UNKNOWN.
- 기존 P1.1의 자체 synthetic GGUF 4 part 및 draft byte fixture를 변경 없이 참조, 신규 CA03 recipe/golden plan 독립 JSON 추가. actual GGUF parsing 아님.
- 테스트 9 method 작성: golden, invalid ext/argv, missing/duplicate/wrong draft/parts, optional draft 및 digest, corrupt/missing bytes, permissive stub 우회 차단, capability/estimate 및 10연산 spy. 기존 CI step 10으로 Engine 38(29+9) 예상, step 9 Recipe 48. 실제 최신 head CI PENDING, 로컬 NOT_RUN. 작성 수는 실행 수 아님.

체크 4는 정확 CI·로그 확인 후만 체크. 다음 체크 5 cross-family/12 EA/관련 RC·P9 이관, 실제 전체 P9 NOT_RUN. 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED, R-03 UNKNOWN/G7 유지.

## 실제 CA03 수용

정확 head 56c6a1ebe1af45fe0b275616c84fae7740c799fe, [CI 50175432617](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50175432617) SUCCESS; policy job 154734189445 step 10 Ran 38 tests in 0.170s OK (신규 CA03 9/9), step 9 Ran 48 tests in 0.190s OK, 필수 step 3~11 SUCCESS, 조건부 두 job skipped. 실제 로그 확인, Engine/Recipe fail/error/skip 0. 체크 4 DONE, 좁은 합성 범위만. 전체 EA/RC variants 및 P9 이관은 체크 5. 전체 CPU SKIPPED_BY_POLICY, 실제 엔진/GB10 NOT_RUN, 운영 NOT_CERTIFIED.
