# 체크 3 — SR-03 부분 C: vLLM/llama.cpp 원본 선언 연결

2026-12-20 / SOURCE_ONLY / P2.2 IN_PROGRESS 2/5, 체크 3 CHANGE_REQUIRED.
입력 PR #15 head `8dfc57e96d04c7228b99ad043470bae5989b0828`, [CI 50571500272](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50571500272) SUCCESS, develop `3037677434886a569dd64232cde22311cc80db23`. [원본 계승 보완](SOURCE-FIRST-GAP-REVIEW.md), [참고 ADAPT 규약](../../../workflow/REFERENCE-REUSE-STANDARD.md), [P2 후보](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md).

## 실제 소스 및 재사용 판단

R-01 Alzeo 고정 `103a56670a436a339d0247bfe6af5f758fbdd4b0`:
- KEEP/REUSE `lanes/install-flash-local.sh` blob `be99cb7a26c2a3953b51efa677df41952a338731` L105/112, L408–433 render_unit: GMU/SEQS/maxlen 치환. 1m은 YaRN override 성공 조건, 캐시 미존재/기존 선택 거절 시 native 가능. 설치 상태로 해석 금지. 대응 template `systemd/qwen38-flash-local.service.template` 현재 blob `b99527a37efde5ff4ab83863289b876ca0ed0b90` L109–111.
- KEEP/REUSE `lanes/install-flash-unsloth.sh` blob `679fd52e4d775f73f0c9afb18c3fc5a1b885e236` L178–233, L249–254, L310–345 render_unit: target 슬롯/KV 선택, shared=0, 1m overrides, -np n, -c c*n, -ctk/-ctv 및 YaRN. 대응 template `systemd/qwen38-flash-unsloth.service.template` 현재 blob `b9303893feb06e2b84dc6e76bb8b1c58f04a0115` L86.
- REUSE 기존 P1.3 `load_profile_rules → resolve_target → resolve_profile` pin/target/class/요청별 context/concurrency 검증과 `dashboard.recipes.parse_assignments` 기존 parser. EXTEND 기존 P2.2 `resolve_legacy_memory_input` / `LegacyMemoryInput`만. vLLM/llama.cpp를 SGLang builtin 호출로 대체하지 않음. 외부 ADAPT 없음: R-02 runner 옵션/메모리 preflight는 SR-05 비교 후보이며 원본 installer에 이미 있는 설정 투영에 중복 적용하지 않음. R-03 adaptive compute_gmem은 SR-05 후보, G7/R09/B02 권리 조건 미충족 직접 포팅 차단. [P2 상세 후보](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md).

## 선언 projection (고정 원문; 실기 값 아님)

| target / mode | 요청별 context | 요청수 | 엔진별 선언 |
|---|---:|---:|---|
| flash-local native | 262144 | 16 | max_model_len 262144, max_num_seqs 16, GMU 8000 bp |
| flash-local 1m | 1048576 | 16 | 위와 같되 max_model_len 1048576, context_conditional=true |
| flash-unsloth native | 262144 | 2 | ctx_size 524288, parallel 2, KV flag 생략 |
| flash-unsloth-iq3 native | 262144 | 4 | ctx_size 1048576, parallel 4, K/V q8_0 |
| 두 unsloth 1m | 1048576 | 1 | ctx_size 1048576, parallel 1, K/V q8_0, YaRN scale 4/orig 262144 |

GMU와 SGLang mem_fraction 별도 optional field, llama.cpp 양쪽 미정의. 기존 SGLang 반환 호환. 원본 native KV 생략은 명시 f16로 강제하지 않는다. template 바인딩은 기존 시험에서 정적 대조(7개 P1.3 pin은 installer/profile 선언 검증; template 실행/설치 확인 아님). source stale/누락/잘못된 mode/class, 비정상 GMU 정밀도/범위, shared 및 FP8 거절. byte bound/실제 manifest, profile identity, engine availability, load mode/cache RAM 등의 전체 실행 knob 목록은 제공하지 않으며 runtime 설정으로 사용 금지.

## 검증 및 다음
Linux Python 3.12.16 원격 고정 head의 부분 checkout: memory 25/25(기존 21 + 4), legacy 44/44(unit discovery), 기존 Recipe 선별 39/39, boxmem 15/15 PASS. 초기 로컬 checkout에서 lane_registry.py 누락 및 tests/layout.py 누락으로 각각 ERROR, 원격 동일 파일 보충 후 재실행 PASS. 엔진 실행/렌더 설치/외부 시험 없음. 구현 head의 CI 확인은 아래 근거 참조. P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

공식 2/5, 체크 3 CHANGE_REQUIRED 유지. SR-03 A/B/C 대표 target 입력 완료(나머지 원본 lanes의 P1.3 미지원 선언 및 실제 metadata/knob 범위는 별도 확인 필요). 다음 SR-01/02 정확 provenance/identity의 필요한 범위 및 SR-05 기존 estimate 실제 소비 경로, fixed/adaptive/profiled UNKNOWN 차단; 단일 authority와 SR-04/06 회귀 후 체크 3 수용 판단. 원본 shell/dashboard/template 수정 없음.


2026-12-20 원격 검증: 구현 head `4b7b9e8eaaf58e6ef272c87ce33a53b85b49c1bd`, tree `a514b034ba80a622447851bf327841ea5b0effc8`, [CI 50583069663](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50583069663) SUCCESS, policy job 156080294728 필수 step 전체 SUCCESS, 선택 job 2 SKIPPED. PR #15 draft head 및 변경 파일 10/10 원격 exact 확인. 공식 2/5/CHANGE_REQUIRED 유지. 이 검증 기록 커밋 자체의 CI는 원격 확인 전 미확인.
