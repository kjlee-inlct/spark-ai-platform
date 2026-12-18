# P1.2 5R — 원본 계승 우선 개발 중간 재평가

상태: DONE (5R 계획/종합 판정; 5B-1 PASS, 5B-2 한정 READY) / SOURCE_ONLY / 2026-12-18 사용자 지시. 입력 3bacda72be77a5db8ad34aa2de05abd63ad8b9af, tree e0a686801657d8196c26101fc0f92c1596f71dae; PR #11 Draft, develop 7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c; 4/6. [상위 계획](implement_plan.md), [확장성](ENGINE-EXTENSIBILITY.md), [ADR-0001](../../../adr/ADR-0001-ALZEO-BASE.md), [ADR-0005](../../../adr/ADR-0005-ENGINE-EXTENSIBILITY.md), [자율 개발 3절](../../../workflow/AUTONOMOUS-DEVELOPMENT.md).

## 목적·근거
Alzeo 기준선 d4d82c196e378133670f1c8825537845974c0ce5의 기존 구현을 개발 출발점으로 삼고 참고 R-02/R-03 기능을 선별 반영한다. 기존 P0 분석/권리/안전/실패 및 P1.1 통합과 P1.2 체크 1~4/5A PASS를 보존한다. 전체 재작성/무조건 KEEP/모든 Engine 즉시 구현 금지. [D-03](../../../research/decisions/SOURCE-REUSE-CANDIDATES.md), [F01~F12](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [SA](../../../audits/source-analysis/README.md), [R/C/D](../../../research/README.md), [통합 매트릭스](../../../INTEGRATION-MATRIX.md). 현재 두 synthetic Adapter/PluginCatalog는 기존 Lane 기능 연결의 증거가 아니며 P1.3 선언 보존/P1.4 두 fixture 수용 범위와 실제 CA 요구 사이 차이를 검토한다.
기존 SGLang 소스 확인: lanes/sglang-lane.sh blob 2168737865e247b8d1fe946211b8799081131cc7 L22~72 (auth/patch/cache), systemd/qwen38-sglang.service.template blob 8def25df64d5b5d9a3f0b2c32ed69de98c0a6305 L48~81 (launcher/static fraction/prefill/draft/request limit), lanes/lane_registry.py blob 2359d5456e19f589bab3fd5ccf46c2060ee0772a L47~203 (22 Lane). R-02 고정 6062680394b43e487a175c55c877350929fad2b6 tree의 engine_images.py/runners.py/docker_recipe.py 확인, 구현 세부·권리 검토 잔여. R-03 기존 분석 기록 및 현재 접근 UNKNOWN/G7/B02 유지. [SA-03](../../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md), [기존 CA 지도](../../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [SOURCE-REFERENCES](SOURCE-REFERENCES.md). 전수 caller 확인/기능 인증 아님.

## 기존 기능 전수 검토 입력
| CA | 기존 Lane 수 | 검토 차이 |
|---|---:|---|
| CA01 SGLang text | 5 | pin/auth/static fraction, PLE/ATS, DFLASH, launcher |
| CA02 vLLM text | 6 | GMU/KV/model/draft/PLE, middleware |
| CA03 llama.cpp | 2 | GGUF split/draft/mmproj, text/audio |
| CA04 TensorFold | 2 | model/drafter/tokenizer view, RO mount |
| CA05 Diffusion | 3 | image/video, native venv, job/poll/cancel |
| CA06 CPU embedding | 2 | vector/multimodal, CPU side service |
| CA07 GPU OCR | 1 | SGLang+front+PDF helper, composite ownership/ports |
| CA08 CPU speech | 1 | ASR/TTS, process group, ports |
| 참고 확장 | 별도 | Ollama 및 다른 참고 기능; 원본 Lane과 구분 |

22 Lane/29 target과 8 CA 기준은 기존 지도에서 보존. 서비스 유형, Engine, 모델 format, 실행 수단, 자원, protocol/권한의 의미를 구분하고 실제 기존 기능 요구로 판단. 대표 구현 추가는 대조 결과로 선정. 모든 대상 실제 구현/지원 인증 아님.

## Phase별 재평가 범위
| Phase | 기존 자산 및 참고 차이 |
|---|---|
| P1 | lane_registry/recipes/helpers/systemd 및 Studio runner/recipe, 신규 계약/Plugin/format 중복·연결 |
| P2 | GB10 preflight/memory/PLE/ATS/download/storage 및 adaptive memory |
| P3 | lifecycle/switch/systemd/restore 및 admission/priority/pin/TTL, 단일 authority |
| P4 | keepalive-proxy 및 clients, 추가 protocol/route/auth |
| P5 | 기존 Lane/model/recipe/pin, Studio Forge/Registry/import |
| P6 | 기존 bench/eval/tests, Studio Bench/Lab/Auto-Fix/Optimizer |
| P7 | Cockpit/CLI/Handler/auth, Studio UI |
| P8 | installer/update/uninstall/diagnosis/backup 및 recovery |
| P9 | 기존 시험 자산 및 신규/참고 커버리지, 실제 승인과 원 이관 조건 |

상위 계획 비교로 범위를 식별한 초기 기록. 이후 관련 37/37 child 계획 검토 완료(구현 TODO). 현재 Phase/Task ID/의존성/원 수용 조건 유지, 후속 조기 구현 금지.

## 내부 순서 (공식 6개 유지)
- [x] 5R-0 Agent 규칙/정책/템플릿/ADR/상위 계획·상태 동기화, 문서 검토 및 실제 CI 결과 기록. 정책·활성 계획/Architecture·ADR·연구·P1~P9 상위 계획 반영. 문서/경로/구조 검사 PASS 관측(아래 정확 CI), 전체 CI FAIL; 5B-1 기존 실패는 별도 차단으로 보존. 최종 문서 번호 정정 head 8be8d2f9e15f5a400b28596a30b4a54f861aac22 / CI 50182285806 문서 step 3~5 SUCCESS, 전체 FAIL. 5R-0 문서 반영 범위 완료(제품 수용 아님). 상세 평가 전 제품 구현 보류.
- [x] 5R-1 기존 CA01~08/22/29의 actual source·caller/기능·시험, 참고 R-01~03 및 현재 P1.1/1.2 대조. 기능별 KEEP/REUSE/REFACTOR/EXTEND/ADAPT/ADOPT/NEW/DEFER/REJECT/BLOCKED/UNKNOWN와 근거/최소 변경·연결/권리/회귀 기록. 기존 registry와 PluginCatalog, 기존 모델 검증과 신규 Format Registry, 비텍스트/CPU/native/composite 요구 포함.
  - [x] 5R-1A [기존 22/29 선언 및 등록/Recipe 책임 부분 대조](SOURCE-FIRST-5R1A-LANE-INVENTORY.md), 선택 68 blob SAME_BLOB. [신규 원본 ds4/23/30 delta](UPSTREAM-DELTA-2026-12-18.md) 별도 검토.
  - [x] 5R-1B CA01~08 helper/launcher/artifact/서비스 유형 및 새 ds4 요구와 실제 caller/시험 대조.
    - [x] B1 [대표 Engine helper/caller 및 artifact·ds4 차이](SOURCE-FIRST-5R1B1-ENGINE-ARTIFACT.md).
    - [x] B2 [대표 비텍스트/CPU/복합 서비스 및 계약 차이](SOURCE-FIRST-5R1B2-SERVICE-BOUNDARIES.md).
    - [x] B3 [root install/switch/prepare/lifecycle/proxy 실제 caller와 29 target 정적 대조 및 기존 회귀 연결](SOURCE-FIRST-5R1B3-CALLER-BOUNDARIES.md). 구조 대조 범위 완료, 각 variant 상세/실기 및 실제 구현 연결 검증 잔여.
  - [x] 5R-1C [R-02 실제 구현 및 R-03 보존 근거·권리 비교](SOURCE-FIRST-5R1C-REFERENCE-ADOPTION.md). 계획용 비교 범위 완료; R-03 직접 조회 404/G7/B02, 신규 채택 차단 유지.
- [x] 5R-2 P1~P9 영향 및 관련 child 구체 계획·수용 정정, P1.2/1.3/1.4 최소 구현/대표 대상 및 원 회귀/P9 확정(계획 범위; 5R-3 판정·실제 구현/검증 미완료). P1.1 선행 정정 필요 시 기존 절차/별도 추적. 신규 Phase 착수 없음.
  - [x] 5R-2A [P1.1/P1.2 계약 gap·기존 연결/중복·최소 변경](SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [P1.3/1.4 구체 수용 및 대표 회귀](SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md). 계획 범위 완료, 구현 CHANGE_REQUIRED 및 5R-3 선행. 원 조건 보존.
  - [x] 5R-2B P2~P9 영향 및 관련 child 계획·원본/참고 근거와 의존성 정정(37/37 Child 계획 범위; 실제 구현 TODO).
    - [x] 5R-2B1 [P2 자원](SOURCE-FIRST-5R2B1-P2-RESOURCES.md) 및 [P3 Runtime](SOURCE-FIRST-5R2B1-P3-RUNTIME.md): 9/9 child 계획 검토, 44/44 source/test 참조 blob 일치, 기존 시험/권한·수용 조건 유지. 구현 TODO.
    - [x] 5R-2B2 [P4 Gateway](SOURCE-FIRST-5R2B2-P4-GATEWAY.md)/[P5 Registry](SOURCE-FIRST-5R2B2-P5-REGISTRY.md): 9/9 child 계획, project 24/24 + external 12/12 고정 참조 일치; 원 그룹/권한/수용 유지. 구현 TODO.
    - [x] 5R-2B3 [P6 Lab](SOURCE-FIRST-5R2B3-P6-LAB.md)/[P7 Cockpit](SOURCE-FIRST-5R2B3-P7-COCKPIT.md): 9/9 child 계획, project 39/39 + Studio 16/16 고정 참조 일치, 원 104/90 그룹/권리/수용 유지. 구현 TODO.
    - [x] 5R-2B4 [P8 Release](SOURCE-FIRST-5R2B4-P8-RELEASE.md)/[P9 Validation](SOURCE-FIRST-5R2B4-P9-VALIDATION.md): 10/10 child 계획, 68/72 참조 일치·4 변경 참조 대조, 원 572/134 그룹/권리/수용 유지. 구현 TODO.
- [x] 5R-3 [종합 판정](SOURCE-FIRST-5R3-DISPOSITION.md): 5B-1 정정 exact CI 50235248135 SUCCESS, 5B-2 한정 READY(최종 문서 exact CI·delta 확인 후), 기타 보강 CHANGE_REQUIRED/운영 BLOCKED. 5B-2/3·5C는 결과에 따라 최소 보강, 기존 5D/6 원 조건 유지.

## 실제 CI 제한
[50178988604](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50178988604) FAILURE, policy job 154746591564 step 9 Recipe 48/48 OK, step 10 Engine Ran 46 failures=1, 45/46; step 11/12 skipped. test_catalog_does_not_import_or_execute_plugin_by_name: importlib.import_module mock이 이후 patch getter(pkgutil.resolve_name)를 차단해 AssertionError: dynamic import; 본문 제품 검증 미실행. 원 실패 보존, 소유 시험 구성 정정 및 exact rerun 필요. 문서 작업에서 코드/시험 정정하지 않음. Merge 차단, 실제 Engine/GB10/운영 NOT_RUN/NOT_CERTIFIED. 현재 4/6, 상세 검토 전 후속 구현 보류.

## 5R-0 문서 반영 검증 기록 (2026-12-18)
문서 전용 3개 commit: d45f5da422c9ce3302df3d99c7e5e9e80ea57d12 / CI 50181605987, 186710bed93f58c8d059b3812b583b310235cf61 / CI 50181966472, b77c22d968697d6585356b059ce74e3640bc9a08 / CI 50182073877. 세 run 필수 문서/경로·정책·구조/링크 step 3~5 SUCCESS, step 6~9 SUCCESS, step 10 FAILURE, 11/12 skipped. 최신 job 154757311469 로그: 같은 test_catalog_does_not_import_or_execute_plugin_by_name, AssertionError: dynamic import, Ran 46 tests, failures=1. 신규 문서 결함으로 인한 실패는 관측되지 않음; 전체 CI FAIL 유지. GitHub compare로 이전 3bacda72be77a5db8ad34aa2de05abd63ad8b9af 대비 44개 Markdown만 변경 확인. 정책 중복 절 번호를 3.1/3.1.1/3.1.2로 정정하고 기존 3절 제목/4절 이력 보존. 기존 TASK-BRANCH-PR-MAP.md 18,208 bytes(16 KiB 검토), 안정적인 표/이력과 기존 링크 보존을 위해 이번에는 소량 append만 유지, 분할은 별도 정리 검토. 5R-0의 최종 문서 검증 결과 확인 후 5R-1; 상세 감사 진행은 SOURCE_ONLY, 제품/시험 변경 및 Merge 금지 상태 유지.

2026-12-18 5R-1A 입력 8be8d2f9e15f5a400b28596a30b4a54f861aac22 / CI 50182285806 FAILURE, job 154758051071 step 3~9 SUCCESS, 10 동일 기존 실패, 11/12 skipped. 5R-0 문서 범위 DONE, 5R-1 부분 진행. 다음 5R-1B. 신규 source delta 발견은 실제 채택이 아님.

2026-12-18 5R-1B1/B2 입력 4ad8602f0c9034106275f0718b3ed06589915323 / CI 50184671313 FAILURE, job 154766197070 step 3~9 SUCCESS, 10 동일 기존 mock failure, 11/12 skipped. 대표 구조 대조 완료; 5R-1B3 및 C 잔여. 원본 기존 22/29 및 ds4 후보 별도, 제품 변경 없음.

2026-12-18 5R-1B3 입력 984d45a546c093120d325d23894927a1b4046bf9 / CI 50186372642 FAILURE, job 154772049265 step 3~9 SUCCESS, 10 동일 기존 mock failure, 11/12 skipped. CA01~08 구조/대표 호출 및 전체 target 집합 대조 범위 B 완료, 기존 기능을 대체하는 신규 시스템 필요성 낮음. 다음 5R-1C, 전체 5R-1 미완료. 실제 source/시험 변경 및 원본 채택 없음.

2026-12-18 5R-1C 입력 3cdf002166c539183b2a96f62a205575340d018d / CI 50187592149 FAILURE, job 154776264750 step 3~9 SUCCESS, 10 기존 mock failure, 11/12 skipped. R-01/02 main 동일, R-03 main/pinned 404. 기존 CA01~08 및 신규 ds4 후보, R-02 실제 대표 소스, R-03 historical evidence/rights로 계획용 비교 범위 마감. R-03 재감사·권리/실제 채택 및 전수 실기 미완료. 다음 5R-2A. 기존 4/6, 제품·시험 변경 없음.

2026-12-18 5R-2A 입력 801ec990d1506c541ea5af366c31650e798167ac / CI 50189094732 FAILURE, job 154781459574 step 3~9 SUCCESS, 10 기존 mock setup FAIL, 11/12 skipped. P1.1/1.2 실제 API/소스 및 legacy 소비 대조, P1G-01~06 및 최소 보강·P1.3/1.4 원 회귀·P9 연결, 실제 P1.1 정정 조건 기록. 5R-2A 계획 검토 완료(실제 보강/시험 미실행), 다음 5R-2B. 4/6 유지, Merge 차단.

2026-12-18 5R-2B1 P2/P3 9/9 child 계획 검토 범위 완료. 입력 0ac956aec731d6722e224fba402c6e05af9abdca, CI 50199438109 FAILURE, policy job 154816748057 step 3~9 SUCCESS, step 10 기존 mock setup FAIL(Recipe 48/48, Engine 45/46), 11/12 skipped. 기존 source/test 참조 44/44 SAME_BLOB(25 unique), 대표 본문/회귀 직접 대조; P2 strict observation/UMA/PLE/storage/pure reservation 및 P3 단일 writer/lease·기존 실행 진입점/queue/TTL/회귀 보강. 기존 31+8 및 52+10 그룹/권리/P1 조건 유지. 5R-2B 전체 미완료, 다음 5R-2B2 P4/P5, 4/6, 제품·시험 변경 없음, Merge 차단. [P2](SOURCE-FIRST-5R2B1-P2-RESOURCES.md), [P3](SOURCE-FIRST-5R2B1-P3-RUNTIME.md).

2026-12-18 5R-2B2 P4/P5 9/9 child 계획 검토 범위 완료. 입력 cbf7963e49427ea9fbd936b1b8d3afda6729a366, CI 50202031233 FAILURE, policy job 154825451945 step 3~9 SUCCESS, step 10 기존 mock setup FAIL(Recipe 48/48, Engine 45/46), 11/12 skipped. project source/test 24/24 SAME_BLOB(17 unique), external SparkRun/Studio 12/12 fixed tree SAME_BLOB; 대표 본문/시험 선언 직접 대조. P4 기존 native auth/transport/NDJSON·P3 단일 lease, P5 legacy reader/P1 canonical/불변 alias CAS 및 external proposal-only. 원 80/74 그룹 및 권리·R-03 차단 유지. 전체 5R-2B 미완료, 다음 5R-2B3 P6/P7, 4/6, 제품·시험 변경/실제 채택 없음, Merge 차단. [P4](SOURCE-FIRST-5R2B2-P4-GATEWAY.md), [P5](SOURCE-FIRST-5R2B2-P5-REGISTRY.md).

2026-12-18 5R-2B3 P6/P7 9/9 child 계획 검토 범위 완료. 입력 b21ac4192b6b2a1b46b4ae5cf7ea9b7cdaec4071, CI 50230822619 FAILURE, policy job 154920151407 step 3~9 SUCCESS(구조 8/8, Recipe 48/48), step 10 기존 mock setup FAIL(Engine 45/46), 11/12 skipped. 직전 문서 오인 정정 후 구조 PASS. Project 39/39(38 unique), Studio 16/16(11 unique) fixed refs SAME_BLOB, 대표 source/test 선언 대조. 기존 BM/EV receipt, AF/OP proposal-only 및 Cockpit/relay/CLI 단일 control API, P3 권한 및 P8/P9 이관. 원 104/90 그룹·권리/차단 유지. 5R-2B 전체 미완료, 다음 5R-2B4 P8/P9, 4/6, 실제 채택/제품·시험 변경 없음, Merge 차단. [P6](SOURCE-FIRST-5R2B3-P6-LAB.md), [P7](SOURCE-FIRST-5R2B3-P7-COCKPIT.md).

2026-12-18 5R-2B4 P8/P9 10/10 child 계획 검토 범위 완료. 입력 16eb1c289d3da40c2ae50e2a98ba1bc149716c8f, CI 50232137133 FAILURE, policy job 154924427684 step 3~9 SUCCESS(구조 8/8, Recipe 48/48), step 10 기존 mock setup FAIL(Engine 45/46), 11/12 skipped. Project 72 fixed refs(55 unique): 68 SAME_BLOB, 4 CHANGED_CURRENT(2 unique), old/current platform-ci 3 step 추가·layout ROOT_DIRS core/engines 대조. P8 existing helpers/approval/backup & restore proof, P9 existing runner/isolated scope, 원 572/35 child qualified groups 및 별도 134, 11 nested test files explicit collection/5D actual ledger 예정. P8 94 원 그룹 유지, 권리/차단 유지. B1~B4/5R-2 계획 대조 완료, 다음 5R-3, 공식 4/6, 제품·시험 변경/실제 채택 없음, Merge 차단. [P8](SOURCE-FIRST-5R2B4-P8-RELEASE.md), [P9](SOURCE-FIRST-5R2B4-P9-VALIDATION.md).

2026-12-18 5R-3 [종합 판정](SOURCE-FIRST-5R3-DISPOSITION.md) DONE. 시험 정정 head 89ee67cabb9c633437a5f643e05d109a02135582, tree 4f8500f609e5e92c139c80d14be9fa6ed937c32e, [CI 50235248135](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50235248135) SUCCESS, policy job 154934598527 step 3~12 SUCCESS. Recipe 48/48, Engine 46/46(기존 실패 method OK), 양 family 교차 계약 6/6, 변경 소스 문법 PASS. 전체 CPU SKIPPED_BY_POLICY, history-evidence/p03-runner-probe skipped, 운영 NOT_CERTIFIED. 5B-1 DONE; 5B-2 한정 READY(최종 문서 CI/delta 확인 후), 5B-3/5C/5D/6 미완료, 4/6, Draft 유지. 제품/Fixture/workflow 및 운영 변경 없음.
