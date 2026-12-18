# P1.2 체크 5 — Engine 확장성 보강

상태 DONE 6/6 (산출물, 통합 전) / SOURCE_ONLY / 2026-12-18 사용자 승인. 입력 adc88b76710159f027b81375f4b932c0eb1e70aa, tree b88b4f4c5cc936e8a9c9202ea655b67f6056e99e, [CI 50177385991](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50177385991) SUCCESS. [상위 계획](implement_plan.md), [ADR-0005](../../../adr/ADR-0005-ENGINE-EXTENSIBILITY.md), [ENGINE](../../../contracts/ENGINE.md), [기존 EA 원 명세](ORIGINAL-EA-TEST-PLAN.md), [5A](../../../evidence/P1.2/2026-12-18-CROSS-FAMILY-CONTRACT.md). 기존 6개 공식 체크포인트 및 EA/RC 원 조건/Task ID/권리 보존. 기존 5B 이관은 5D로 이동.

## 입력 소스 검토
- core/contracts/engine_ports.py: EngineAdapter 10연산, 주입 Clock/Inventory/Probe/Metric; runtime 실행 없음. engines/base.py: AdapterRegistry exact family/version이지만 generic instance registry와 ExtensionValidators 등록이 분리. engines/vllm/adapter.py 및 engines/llama_cpp/adapter.py는 별도 validator/builder이며 공통 forwarding/estimate 검사가 유사.
- core/contracts/recipe.py: _engine은 family 문자열과 image/native identity union, _settings symbolic refs 및 caller allowlist, RESOURCE_UNITS와 CAPABILITIES 고정; ExtensionValidators는 family/schema version만으로 dispatch. adapter version을 명시적으로 결합해야 같은 family의 두 버전을 안전히 선택 가능.
- core/contracts/identity.py: _completeness에서 safetensors/GGUF 분기, _verify_one에서 index payload 검증 고정. 다른 format은 UNSUPPORTED. 공통 path/pin/stream/hash/cleanup 불변, format-specific completeness/index 검사만 주입 경계 후보.
- core/contracts/engine.py: immutable plan SYNTHETIC/loopback 및 고정 common capabilities/estimates. 다양한 actual backend/비텍스트/새 의미는 계약 변경 없이 모두 지원한다는 주장을 하지 않는다.

## 내부 순서
- [x] 5A 기존 교차 계약 6개 / CI 50177385991 SUCCESS (Recipe 48, Engine 38, 계약 6).
- [x] 5B-1: 명시적 EnginePlugin/PluginCatalog, family+adapter version 및 schema/ABI 연결, factory descriptor/10연산 검증, 수명주기/과거 parser 분리. 기존 AdapterRegistry 유지. vLLM/llama.cpp 각각 명시 등록. 8 신규 단위 method 작성, CI 50178988604 FAILURE(1 FAIL), 5R-3 mock 준비만 정정; exact CI 50235248135 SUCCESS(Recipe 48/Engine 46/교차 6). 새 admission은 catalog 소비 계약을 사용해야 하며 기존 low-level API 자체를 권한 게이트로 간주하지 않는다.
- [x] 5R: [원본 계승 재평가](SOURCE-FIRST-REASSESSMENT.md) 선행. CA01~08, 기존 등록/검증/실행 경계 및 참고 후보를 대조하고 구현·계획 영향 확정. 재평가 판정 완료; 5B-2 한정 READY, 5B-3/5C는 순차 선행 검증 필요. 원 계획·수용 조건 보존.
- [x] 5B-2: format-specific manifest/metadata 검사를 trusted format registry로 분리. 기존 safetensors/GGUF golden bytes/hash/error/reader cleanup/API 호환 및 unknown fail-closed 유지. parse/verify/revalidation/revision 경로 동일 등록 정책. P1.1 DONE 재개 아님, P1.2 내부 영향 검증. [구현 근거](../../../evidence/P1.2/2026-12-18-TRUSTED-FORMAT-HANDLERS.md): 5B-2 DONE(CI 50245164717 SUCCESS), 다음 5B-3 한정 READY.
- [x] 5B-3: common capability/resource schema와 namespaced optional extension의 경계 검토·필요 최소 보강. core 필수 9 항목/단위와 identity 보존; 미확인 항목 UNKNOWN, raw arbitrary fields 금지. 공통 adapter 중복은 실제 의미가 동일한 부분만 공통화, 독립 validator/builder 유지. 새 공통 의미/백엔드가 필요할 때 버전 변경 및 영향 시험. [구현 근거](../../../evidence/P1.2/2026-12-18-NAMESPACED-CAPABILITY-RESOURCE.md): 5B-3 DONE(CI 50246890205 SUCCESS), 다음 5C 한정 READY.
- [x] 5C: 제3의 자체 합성 Engine + 새 합성 format으로 등록/추가/비활성/폐기, 동일 family 다중 version, 정확 selector/receipt/digest, 기존 두 engine 소스와 Core 수정 없이 추가되는 경계 검증. 실제 vendor/다운로드/자동 import/설치 금지. [구현 근거](../../../evidence/P1.2/2026-12-18-SGLANG-SYNTHETIC-EXTENSION.md): 5C DONE(CI 50249128524 SUCCESS, 58/56/14); 다음 5D 한정 READY.
- [x] 5D: 원 EA-01~12 및 관련 RC, 확장성 추가 variant를 stable ID로 P9.1/2 이관, exact source/receipt/명령/환경/결과/권리 및 소비 계약; 기존 P1.1 원장 불변. 최소 필수 시험 PASS 후 체크 5 완료. [5D 원장 및 소비 계약](TRANSFER-AND-CONSUMER-HANDOFF.md): EA 12/110, RC11/64 참조, P9.1 93/P9.2 17. 원격 blob 7/7 동일, exact CI 50409344839 SUCCESS(128 method), 5D 및 공식 체크 5 DONE. 다음 6 한정 READY.
- [x] 6: [최종 평가](FINAL-EVALUATION.md) 및 종료 문서 완료. exact 종료 head CI/검토/통합 및 develop CI는 별도 원격 확인.

## 합격 조건
Core/기존 Engine 코드를 수정하지 않고 승인된 새 Engine을 등록할 수 있는 실제 합성 시험. 같은 family의 adapter version/schema 정확 선택, 중복/미등록/비호환 거부, 폐기 코드 없는 metadata 보존 및 새 실행 후보 차단. historical parser는 read-only 의미이며 실제 durable Registry/history/Runtime authority는 P3/P5 책임. 기존 92개 관련 method 및 추가 필수 시험 exact CI PASS, no-effect. 기존 권리 및 전체 P9 미실행 유지. 실제 운영 NOT_CERTIFIED.

## 5R-2A 재평가 반영 (계획, 2026-12-18)
[계약 gap 및 최소 보강](SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [계승 연결/수용](SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md). 5B-2 공통 hash/pin/path/cleanup과 format별 completeness/bounded metadata 책임 분리 및 모든 재parse 경로의 동일 trust policy; 기존 v1 결과·API/원 RC 유지. 5B-3 실제 service kind/resource의 의미를 보존, non-text/CPU/composite를 text token/GMU에 강제하지 않음. 5C 제3 자체 합성 SGLang text 후보(기존 CA01 실제 의미 근거) 및 독립 synthetic-only format, 원 5C 조건 그대로. 실제 schema/권한 변경은 별도 정정 필요성 검토. 5R-2B 및 5R-3 판정 전 구현 금지.

[5R-3 종합 판정](SOURCE-FIRST-5R3-DISPOSITION.md): DONE, 5B-1 exact CI 50235248135 SUCCESS. 5B-2 한정 READY(최종 문서 CI/delta 확인 후), 5B-3·5C 순차, 5D/6 원 조건. 5B-2 DONE(CI 50245164717 SUCCESS), 다음 5B-3 한정 READY(최종 문서 exact CI/최신 delta 확인 후).
