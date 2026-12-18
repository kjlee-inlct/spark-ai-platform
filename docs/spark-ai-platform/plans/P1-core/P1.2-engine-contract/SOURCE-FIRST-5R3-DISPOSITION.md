# 5R-3 원본 계승 종합 판정

상태 DONE(5R-3 판정) / 5B-1 정정 검증 PASS / 5B-2 한정 READY / SOURCE_ONLY / 2026-12-18. 입력 `57735e7d200e7d2f41b76958054aa2d8fd838a80`, tree `40b5e9c8bea0298407e1e8f3b443b83b2d551c0c`, PR #11 Draft, develop `7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c` push CI 50158413670 SUCCESS. 공식 P1.2 4/6. [상위](SOURCE-FIRST-REASSESSMENT.md), [확장성](ENGINE-EXTENSIBILITY.md), [계획](implement_plan.md).

## 1. 검토 근거 및 범위
- [1A](SOURCE-FIRST-5R1A-LANE-INVENTORY.md), [1B1](SOURCE-FIRST-5R1B1-ENGINE-ARTIFACT.md), [1B2](SOURCE-FIRST-5R1B2-SERVICE-BOUNDARIES.md), [1B3](SOURCE-FIRST-5R1B3-CALLER-BOUNDARIES.md): 기존 CA01~08 22 lane/29 target, 68 inherited blob SAME_BLOB, 정적 호출 집합 양방향 차이 0. 기존 helper/launcher/reader/manager/UI 호출 및 회귀 우선 계승; 선언/등록/실행 권한 별도 축. 실제 운영 지원 증거 아님.
- [1C](SOURCE-FIRST-5R1C-REFERENCE-ADOPTION.md): R-01 기존 기준 KEEP/REUSE/필요 ADAPT; 최신 관측 9255180436e10c7d47d8da339d9e6f0e18f6e9c7 ds4 23/30 후보 DEFER(권리/보존/delta/수용 전 자동 채택 금지). R-02 6062680394b43e487a175c55c877350929fad2b6 조건부 ADAPT 참고, 실제 채택 없음. R-03 역사 pin eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd, 최신 접근 404/G7/B02, 보고된 MIT 허락 범위 미확인 → BLOCKED/DEFER. 새 upstream 동기화 아님.
- [2A 계약](SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [P1.3/1.4 수용](SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md): P1G-01~06 책임/호환/권한/시험 보강, P1.1 DONE 자동 재개 없음.
- 2B 총 37/37 P2~P9 child 계획 완료. 아래 합산은 참조 건수(중복 포함, 고유 파일 수 아님).

| 범위 | Child | Project 동일/참조 | External 동일/참조 | 계승 및 선행 조건 |
|---|---:|---:|---:|---|
| [P2](SOURCE-FIRST-5R2B1-P2-RESOURCES.md)/[P3](SOURCE-FIRST-5R2B1-P3-RUNTIME.md) | 9/9 | 44/44 | — | 기존 자원/ownership/launcher/reconcile, P1 계약 선행 |
| [P4](SOURCE-FIRST-5R2B2-P4-GATEWAY.md)/[P5](SOURCE-FIRST-5R2B2-P5-REGISTRY.md) | 9/9 | 24/24 | 12/12 | 기존 라우팅/인증/분리 평가·catalog/identity, 별도 authority 금지 |
| [P6](SOURCE-FIRST-5R2B3-P6-LAB.md)/[P7](SOURCE-FIRST-5R2B3-P7-COCKPIT.md) | 9/9 | 39/39 | 16/16 | 기존 lab/UI 호출, service별 실제 evidence, read-only 및 승인 경계 |
| [P8](SOURCE-FIRST-5R2B4-P8-RELEASE.md)/[P9](SOURCE-FIRST-5R2B4-P9-VALIDATION.md) | 10/10 | 68/72 | — | 기존 installer/proof/guard/runner; 4 변경 참조(2 고유 경로) old/current 대조 |
| 합계 | 37/37 | 175/179 | 28/28 | 203/207 동일, 4 delta 검토 |

원 572/35 child owner-qualified 그룹(P1~8: 29+39+62+80+74+104+90+94), P9 자체 134 그룹, ID/의존성/조건/소스 보존. 실행 시험 수 아님. 원 RC-01~11/64 variants 및 EA-01~12·확장성 variant는 5D actual ledger의 stable ID/명령/환경/결과/권리로 연결. 11 nested P1 test files의 기존 수집 조건 유지(모두 실행했다는 의미 아님).

## 2. 종합 판정 및 실행 순서
| Gap / 소유 | 판정 | 최소 보강 및 수용 |
|---|---|---|
| P1G-01 / 5B-1 | PASS(시험 구성 정정, exact CI) | KEEP engines/registry.py trusted catalog 및 기존 AdapterRegistry. exact family+adapter version/state/validator/factory/10연산, historical read-only. 아래 시험 구성만 정정, 기존 8 method 및 필수 suite exact PASS 확인. |
| P1G-02 / 5B-2 | CHANGE_REQUIRED | core/contracts/identity.py 공통 _completeness pin/path/scope/size 및 _verify_one stream/hash/error/cleanup 유지. safetensors/GGUF 형식별 completeness·bounded metadata만 trusted format handler로 분리. exact scope/role/format 등록·중복/unknown fail closed. parse_recipe→verify_artifacts→guard_revision→validate_engine_recipe 및 adapter/build_synthetic_launch_plan 재parse 동일 정책. v1 canonical bytes/hash/API/status/error/opaque auxiliary(의미 proof 아님) 유지. 두 형식·reader cleanup 회귀. |
| P1G-03 / P1.1 영향 | DEFER/BLOCKED 실제 표현 부족 | composite/mmproj/derived RO view/OID vs SHA는 registry 하나로 해결 아님. v1 약화 금지. 실제 v1 수용 결함/변경 불가피 시 별도 정정 추적·ADR/권리/원 RC 검증 및 통합 선행. 현재 합성 범위에서 P1.1 재개 근거 없음. typed UNSUPPORTED/UNKNOWN/BLOCKED. |
| P1G-04 / 5B-3 | CHANGE_REQUIRED | core/contracts/engine.py 9 capability/14 unit 및 identity·assumption 유지, 필요한 namespaced typed optional proof만 추가. GMU/PLE/ATS/CPU/nontext 등을 다른 의미로 강제하지 않음. engines/base.py 공통 forwarding 재사용, 실제 동일 중복만 공통화, 독립 validator/builder 유지. 새 공통 의미는 버전/ADR/회귀. |
| P1G-05 / 5C | CHANGE_REQUIRED | CA01 자체 합성 SGLang text 및 독립 synthetic-only format, exact 등록/비활성/폐기/다중 version/identity. 기존 두 engine/core 수정 없이 추가되는 경계 검증. 실제 vendor pin/image/model/code/동적 실행 없음. |
| P1G-06 / P1.3/1.4 및 P2/P3/P4/P6 | 후속 의존 CHANGE_REQUIRED | service kind/backend/operation/declared vs observed identity/member 분리. P1.3 22/29/9 범위, P1.4 기존 두 fixture gate 및 typed observation 유지. non-text generation probe UNSUPPORTED, 실제 service-specific 증거 P6/P9. 별도 wrapper/manager 기본안 금지. |

5B-2 실제 함수/caller/test delta 재확인 → additive 호환 API → 핵심 관련 exact CI 후 5B-3, 5C 순차. 5D EA/RC/확장성 이관 및 6 최종 평가·review·통합 조건 원안 유지. 5B-2/3/5C 미구현. 다른 child는 선행 통합 및 개별 재평가 후.

## 3. 5B-1 실패와 정정
CI [50234254558](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50234254558) FAILURE, policy job 154931324509. Step 3~9 PASS, Recipe 48/48, Engine 45/46, 11/12 skipped. tests/unit/test_engine_plugins.py::PluginCatalogTests.test_catalog_does_not_import_or_execute_plugin_by_name에서 첫 string patch로 importlib.import_module 차단, 다음 string target 준비 중 pkgutil.resolve_name이 해당 함수 호출 → AssertionError("dynamic import"). 본문 미실행, 기존 run 보존.
정정: 미리 import한 builtins/importlib/socket/subprocess 객체에 patch.object 적용, mock 준비의 문자열 이름 탐색만 제거. 기존 네 side_effect, 세 status assertion과 네 assert_not_called 유지. skip/xfail/완화 없음. 제품/Fixture/workflow 변경 0, 신규 method 0. exact CI Recipe 48/48·Engine 46/46 및 교차 계약/필수 step 성공을 확인한 뒤 5B-1/5R 마감 및 5B-2 한정 READY 판정.

## 4. 보류
정정 전 CHANGE_REQUIRED에서 5B-1 및 5R-3 수용 완료로 전환, 5R 범위 DONE. 5B-2만 READY(최종 문서 head exact CI 및 최신 delta 확인 조건). 5B-3/5C/5D/6 미완료, 4/6 유지, Merge 보류. 실제 운영 BLOCKED/NOT_CERTIFIED; G1~G8, R-03 G7/B02, 87 REVIEW/NOT_RUN, ds4 DEFER 유지. 전체 CPU SKIPPED_BY_POLICY, P9 actual NOT_RUN. 실제 launch/stop/GPU/network/download/delete/deploy 없음. PR #11 Draft, develop 불변.

## 5. 실제 정정 검증 및 최종 판정
시험 정정 head 89ee67cabb9c633437a5f643e05d109a02135582, tree 4f8500f609e5e92c139c80d14be9fa6ed937c32e, [CI 50235248135](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50235248135) SUCCESS, policy job 154934598527 step 3~12 SUCCESS. Recipe 48/48, Engine 46/46(기존 실패 method OK), 양 family 교차 계약 6/6, 변경 소스 문법 PASS. 전체 CPU SKIPPED_BY_POLICY, history-evidence/p03-runner-probe skipped, 운영 NOT_CERTIFIED.
- 5R-3 DONE(계획/종합 판정), 5B-1 DONE(현 catalog 합성/무효과 시험 범위). 기존 실패는 역사 근거로 보존. 보강 구현은 아직 CHANGE_REQUIRED이지만 5B-2 착수 자체는 READY(최종 문서 commit의 exact CI SUCCESS 및 최신 입력 delta 확인 후)로 판정한다. 5B-2 actual 결과 없으므로 5B-3/5C 및 체크 5/6 완료 아님.
- 기존 `patch.object` 변경만 제품 외 시험 구성 차이; 새로운 handler/capability/engine/fixture/실제 서비스 또는 upstream 채택 없음. 5D/6 조건 불변. 다음 CURRENT: 5B-2 format handler 최소 구현. 다른 child/PR Merge 및 실제 운영 BLOCKED.
