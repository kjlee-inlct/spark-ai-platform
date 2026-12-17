# P0.8-7 B1 — P1 원본 및 분석 근거 전수 확인

상태 VERIFIED_WITH_LIMITATIONS (계획 근거 범위). 입력 fc5eec63ff6d99ca3fa3d6195769769af16fe03b, CI 49944500328 SUCCESS. [전수 검증 인덱스](PLAN-VERIFICATION-INDEX.md), [P1 수용](../P1-core/P1-PLAN-ACCEPTANCE.md). 실제 제품 구현/시험 NOT_RUN.

## 1. 범위 및 객체 확인

5개 계획과 전용 SOURCE-REFERENCES.md를 읽어 고정 URL을 파싱하고 repo/ref/path별 recursive tree(truncated=false)를 대조했다. 선언된 blob, D의 SAME_BLOB 및 B의 SAME_BLOB 표기 확인. 접근 가능한 원본은 exact blob 단위로 줄 범위를 중복 제거하여 직접 조회했다. D 동일 blob은 동일 내용 증거로 사용; B 비교 파일의 다른 blob에 동일 줄/기능을 가정하지 않는다. A=d4d82c196e378133670f1c8825537845974c0ce5, B=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D=1ad0392948e5b0516bf3be62e5cc53f64f5460d6; Studio=6062680394b43e487a175c55c877350929fad2b6. 비교 B의 전체 delta 검토 또는 외부 코드 채택 아님.

| 근거 문서 | URL 발생 | 접근/blob 확인 | UNKNOWN | 상대 경로 |
|---|---:|---:|---:|---:|
| [P1](../P1-core/SOURCE-REFERENCES.md) | 26 | 24 | 2 | 28 |
| [P1.1](../P1-core/P1.1-recipe-schema/SOURCE-REFERENCES.md) | 13 | 11 | 2 | 28 |
| [P1.2](../P1-core/P1.2-engine-contract/SOURCE-REFERENCES.md) | 15 | 13 | 2 | 28 |
| [P1.3](../P1-core/P1.3-lane-adapters/SOURCE-REFERENCES.md) | 27 | 27 | 0 | 27 |
| [P1.4](../P1-core/P1.4-core-acceptance/SOURCE-REFERENCES.md) | 16 | 16 | 0 | 27 |
| 합계(입력 문서 기준) | 97 | 91 | 6 | 138 |

고유 repo/ref/path 48 중 46 확인, R-03 2개 접근 UNKNOWN. 접근 가능 URL의 tree/blob 불일치 0, 상대 경로 누락 0. 13 계승 경로 A=D, 비교 B의 9 동일/4 변경; layout 1 ADAPT, project 전용 CI 2, Studio 3. 같은 파일의 A/B/D는 서로 다른 repo/ref/path로 집계. P1.3 본문에 있는 별도 역사적 문서 링크 1개는 이 표 외 직접 조회: [분할 전 계획 L39–49](https://github.com/kjlee-inlct/spark-ai-platform/blob/68dd8026f7cae8bf5d0d7134e7cba8aa6f3aec59/docs/spark-ai-platform/plans/P1-core/P1.3-lane-adapters/implement_plan.md#L39-L49), blob fab6ef2cc0410d2e97ff674712b920ff3b60482b, 11줄 일치. 네 child 계획의 초기 입력 tree에서도 기록된 경로/blob 2+2+9+3=16쌍 확인. P1.1/1.2/1.3/1.4 각각 8ab5758295992ff777b73d033e7bd75769a28648 / 68bbe8e2c86b0b86285a452eb5160c71ecb51197 / d8d390adbb4f73793e50f34d04d9cb13e14b03a3 / 32b30a0daff9f1a521240a16e2666ab4ea91eed2. 각 tree 비절단. 초기 CI 실패 등 역사 상태 보존.

## 2. 기존 고정 줄 범위 직접 확인

18개 고유 blob/anchor 전부 지정 줄 수와 blob 확인. 아래는 직접 반환된 범위의 의미이며 파일 전체 기능/안전성 시험 아님.

| 직접 원본 줄 | blob | 책임/관찰 |
|---|---|---|
| [systemd/qwen38-flash-local.service.template:77–120](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/systemd/qwen38-flash-local.service.template#L77-L120) | `b99527a37efde5ff4ab83863289b876ca0ed0b90` | P1.1/1.2 RC/EA, preflight/container flags·memory limit은 admission 아님 |
| [lanes/install-flash-unsloth.sh:99–139](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/install-flash-unsloth.sh#L99-L139) | `679fd52e4d775f73f0c9afb18c3fc5a1b885e236` | RC/EA, GGUF revision/split/draft/image 및 default 선언 |
| [dashboard/recipes.py:351–445](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/recipes.py#L351-L445) | `8b76892e26c1f36a56c33ddb992df54b184cc5cb` | RC/LG, legacy validate와 native context; 신규 strict schema 독립 |
| [systemd/qwen38-flash-unsloth.service.template:72–91](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/systemd/qwen38-flash-unsloth.service.template#L72-L91) | `b9303893feb06e2b84dc6e76bb8b1c58f04a0115` | EA, llama.cpp 별도 flags 및 readonly mount |
| [lanes/install-flash-local.sh:95–135](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/install-flash-local.sh#L95-L135) | `be99cb7a26c2a3953b51efa677df41952a338731` | EA, pin/MTP/PLE 선언과 원본 측정 주장 |
| [lanes/lane_registry.py:48–204](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/lane_registry.py#L48-L204) | `2359d5456e19f589bab3fd5ccf46c2060ee0772a` | LG, Lane/target/engine 선언 |
| [lanes/boxmem.py:45–112](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/boxmem.py#L45-L112) | `510af274be3da0048c212d9b0c6d81d958f26` | LG, mem class/target 정책 |
| [switch-model.sh:79–122](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/switch-model.sh#L79-L122) | `2bc44c0102b505e117d60dc056b3b7416575848f` | LG, bare switch 및 fetch/clients 구분 |
| [install.sh:314–326](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/install.sh#L314-L326) | `392533e641cc49e04a7970b43ee2d03f89946a2a` | LG, root MODEL_CHOICE default/allowlist |
| [dashboard/cockpit.py:1778–1788](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L1778-L1788) | `5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4` | LG, 선언 fallback은 관측 identity 아님 |
| [dashboard/lifecycle.py:132–134](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/lifecycle.py#L132-L134) | `39671d1ecb574593fca4513692d44f77fc282439` | LG, 최신 boot 설명; 실제 body 추가 확인 필요(아래) |
| [tests/test_lane_registry.py:886–927](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_lane_registry.py#L886-L927) | `875251e11333786589b94d1f236deafc9a4a88c6` | LG, 선언/필드 검증 |
| [tests/test_boxmem.py:54–118](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_boxmem.py#L54-L118) | `30e983112362a83ecba16fbd06410c4d9ffa145c` | LG, class/target/forced 정책 회귀 |
| [recipe_guard.py:1–90](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recipe_guard.py#L1-L90) | `9c456d049c6d5433087a1841afff50ec49357f18` | RC, lint/coercion과 신규 strict 구분 |
| [forge.py:1–80](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/forge.py#L1-L80) | `ef4442817c5f14d0ded166f18f68f28bec253fd9` | RC, provenance 순서 및 community metadata; heuristic 전체 인증 아님 |
| [docker_recipe.py:31–90](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/docker_recipe.py#L31-L90) | `4dd7e5a602ca44b32bba41fc9f481e631a9e5d48` | EA, normalization/free-port socket effect |
| [tools/platform_ci.py:1–75](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ad0392948e5b0516bf3be62e5cc53f64f5460d6/tools/platform_ci.py#L1-L75) | `a74bd42c07d7979cc1b7d9d1ffc0a096ee514002` | P1.4, 정책 검사와 actual ledger 구분 |
| [.github/workflows/platform-ci.yml:1–44](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ad0392948e5b0516bf3be62e5cc53f64f5460d6/.github/workflows/platform-ci.yml#L1-L44) | `78383a21827adfbb80f7ff2d8d1f5092f2c0a36e` | P1.4, CI policy/선택 job |

## 3. 의미 근거 보강 및 한계

입력의 일부 링크가 함수 선언/설명만 가리키거나 보충 줄 번호가 plain text였으므로 다음 직접 조회 근거를 연결한다. 기존 링크 및 시험 ID는 삭제하지 않는다.

- LG-03: [dashboard/recipes.py:31–31](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/recipes.py#L31-L31), [dashboard/recipes.py:152–153](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/recipes.py#L152-L153), [dashboard/recipes.py:242–248](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/recipes.py#L242-L248) 및 기존 351–445. context/native·builtin 선언과 install 기본값 구분.
- LG-05: [dashboard/cockpit.py:4801–4831](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L4801-L4831), [dashboard/cockpit.py:4887–4950](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L4887-L4950)의 준비/pending stale 판정; [dashboard/lifecycle.py:132–165](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/lifecycle.py#L132-L165), [dashboard/lifecycle.py:239–270](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/lifecycle.py#L239-L270), [dashboard/lifecycle.py:347–375](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/lifecycle.py#L347-L375)의 최근 시작 marker 이후 로그 해석. 각 기존 blob 일치. 로그 표시를 generation/health/actual readiness 증명으로 승격하지 않음. P08-C02/C03 차단 및 P3/P7/P8 책임 유지.
- LG-01/06: [tests/test_lane_registry.py:1338–1340](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_lane_registry.py#L1338-L1340), [tests/test_lane_registry.py:1350–1372](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_lane_registry.py#L1350-L1372), [tests/test_lane_registry.py:1401–1423](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_lane_registry.py#L1401-L1423)의 builtin/port/64 guard assertion 본문. 시험 실행은 NOT_RUN.
- P1.4: [layout ROOT_DIRS/ROLE](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ad0392948e5b0516bf3be62e5cc53f64f5460d6/tests/test_layout.py#L21-L22) 및 [root 검사](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ad0392948e5b0516bf3be62e5cc53f64f5460d6/tests/test_layout.py#L105), blob bfa3409f34da9f6624ca4d23babb0ca2863c7728; 전체 파일 반환 224줄(요청 1–230, 실제 EOF), core 신규 폴더 추가시 좁은 정책 보완이 필요. A 원본 layout blob 88e51ac7e72cd01bf34d8b95ef6fb2676b7b3a09와 비동일, ADAPT 유지. 기존 CI 명령/실행 가능성은 C 책임.
- Studio reference: [recipe_guard.py:121–168](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recipe_guard.py#L121-L168)의 snapshot 실제 write/prune, [forge.py:81–170](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/forge.py#L81-L170)의 YAML/fit/registry metadata, [docker_recipe.py:88–128](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/docker_recipe.py#L88-L128)의 YAML 재사용/파생 파일 write. 기존 blob 확인. P1의 신규 구현은 독립·no side effect; 원본 효과 전달 금지. Forge의 전체 heuristic/quant/MoE 구현이나 dependency 권리는 이 범위에서 전수 인증하지 않는다.

## 4. 분석·책임·권리

5개 근거 문서의 상대 링크 138개 경로 확인, 그 중 고유 audits/research/contracts/ADR 21개 직접 조회하여 제목 및 관련 근거를 대조했다. 특히 [SA-03](../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md) P0.6-2/P0.7-2 plan/effect, [SA-07](../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md) GAP01~05 및 P0.7-2 strict/presence, [SA-11](../../audits/source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md) 계약/이관, [C-03](../../research/comparisons/ENGINE-COMPARISON.md), [C-07](../../research/comparisons/RECIPE-REGISTRY-COMPARISON.md), [D-02](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [D-03](../../research/decisions/SOURCE-REUSE-CANDIDATES.md), [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)와 기존 [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md) 연결을 확인. F01/F03/F07, RC11/EA12/LG6, 10연산/9모듈 및 독립 구현/legacy 보존의 역할 대응. R01 기존 MIT 고지, R05 조건부 G1/G2/G6, I01/I02 독립, R09/B02 G7 및 기존 B01/B03/B08 제한 유지. 권리 원문/실제 dependency/운영 시험 승인 아님.

R-03: 두 고정 파일(위 6 URL 발생) Contents 직접 재조회 각각 HTTP 404. [이전 R-03 분석](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md)의 recipe_tool.py / launcher 기록을 보존, 현 접근 및 blob/줄 검증 UNKNOWN, 채택 BLOCKED. 독립 P1 schema/adapter/legacy projection에는 해당 코드 채택이 필수 아님. P2/P3/P5 관련 채택 책임에서 권리·접근·복원 확인 후 재검토, 실제 복사 금지. R-03 없는 독립 구현은 INDEPENDENT/N/A 동일 upstream, 권리 해제 아님.

결론: P1 5/5 근거 검토(제한 명시), 입력에서 직접 조회 가능한 참조의 불일치 없음. 기존 두 미접근 원본을 성공으로 세지 않음. 구체 구현 및 예정 명령/환경 검증 C, 다음 B2 P2. -7 전체 체크 미완료.
