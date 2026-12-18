# P1.2 체크 3 — CA02 vLLM 합성 Adapter

2026-12-18 KST / SOURCE_ONLY / 구현·검증 대기. 입력 c6c680adeb8469f5fa459eea7c2191fa5a0514dd, [CI 50171874820](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50171874820) SUCCESS. policy job 154721759467 step 9 Recipe 48 tests in 0.132s OK, step 10 Engine 21 tests in 0.030s OK. [계획](../../plans/P1-core/P1.2-engine-contract/implement_plan.md), [원본 근거](../../plans/P1-core/P1.2-engine-contract/SOURCE-REFERENCES.md), [공통 계약](2026-12-18-COMMON-PLANS-PORTS.md).

## 실제 구현
- CA02 independent callback 및 exact family/version/image descriptor, synthetic repo/safetensors, numeric context/concurrency, GMU 1..10000 bp, exact declared argv/typed flags, capability matrix. P1.1 stub 재사용하지 않으며 실제 parse/plan 시 concrete callback 재검증. 허용 profile은 linux-arm64 image, fp8 KV, fixed/exclusive/loopback, MTP false 또는 미지정, PLE off 또는 미지정; 기타 extension, auxiliary components, native/default, 실제 repo 거부. 좁은 profile 제한은 실제 vLLM 호환성/성능 인증이 아니다.
- 독립 builder는 선언된 raw argv를 전달하지 않고 검증된 값에서 symbolic MODEL_REF, pin, alias, context, concurrency, GMU decimal, KV type을 구성한다. GMU 선언은 정수 basis points; 출력 logical token은 소수점 4자리. 정책에도 모든 선언 flag를 명시 등록해야 한다. ArtifactCheck exact manifest/count/size 및 recipe/plan digest 공통 검증, 실행권 없음.
- Adapter 10개 연산: family-specific discover/capabilities/validate/estimate/build와 공통 guarded observation/health/generation/stop/metrics 조합. explicit engine digest binding, injected reader/transport/clock/cancel, 실제 runtime 없음. 자원 estimate는 선언과 일치한 profile 값/단위/source/state만 반환, 누락 UNKNOWN, 실제 allocation이나 메모리 공식 없음.
- Engine fixture는 P1.1의 독립 자체 synthetic safetensors index/2 shard bytes를 참조하고 새 recipe_id와 정확 선언/독립 expected plan JSON을 제공한다. 기존 P1.1 fixture 및 golden 불변. 실제 format parsing, 실제 vendor flag/SDK/권리 검증 없음.

## 시험 및 제한
tests/unit/test_engine_vllm.py 8 method 작성, 정상 및 부정 EA-01~12 대표, RC pin/manifest/cross-family 및 no-effect spies. 전체 Engine 예상 29(21+8), Recipe 48 기존. 명령은 기존 platform-ci step 10/9. 신규 head 실제 실행 PENDING, 로컬 NOT_RUN; 작성 수는 실행 수 아님. 상세 EA variant 및 P9 이관은 체크 5. 실제 GPU/운영/외부 source 채택 없음, R-03 UNKNOWN/G7 유지. 체크 3은 exact CI 및 관련 로그 확인 전 미체크. 다음 체크 4 llama.cpp 독립 구현.

## 실제 CA02 수용

정확 head 48d36ca6a89555730d30dde48a395d25db10fd5f, [CI 50172577344](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50172577344) SUCCESS; policy job 154724217700 step 10 Ran 29 tests in 0.112s OK (신규 CA02 8/8), step 9 Ran 48 tests in 0.186s OK, 필수 step 3~11 success, 조건부 두 job skipped. 실제 로그 확인, 실패/error/skip 0(Engine/Recipe). 체크 3 DONE, 합성 profile 범위만. 전체 EA/RC variant P9 이관 및 양 family 계약 검증은 체크 5. 전체 CPU SKIPPED_BY_POLICY, 실제 엔진/GB10 NOT_RUN, 운영 NOT_CERTIFIED.
