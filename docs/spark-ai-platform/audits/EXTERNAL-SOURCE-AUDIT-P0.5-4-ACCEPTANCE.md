# P0.5-4 — 정적 감사 마감 및 E2/E3/E4 종합

2026-12-14 P0.5-4: 사용자 승인으로 감사 범위를 간소화했다. 입력 309c51959fad89ad98dbb0d9b81d901939665d78, platform-ci 49189412682 SUCCESS. E2~E4 기존 근거를 권리 분류 및 채택 전 차단 게이트로 종합. 단계 4 DONE_WITH_LIMITATIONS (정적 인벤토리·분류 범위), 4/8. 미확인 모델/데이터/자산 및 artifact 권리는 BLOCKED 또는 UNKNOWN이며 실제 채택·배포 승인 아님. 다음 P0.5-5 재사용 분류. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 사용자 승인 및 수용 범위 변경

2026-12-14 사용자는 감사 간소화 제안을 명시적으로 수락했다. 기존 A~D 및 E1의 조사 기록과 최초 수용 요구는 삭제하지 않는다. 다만 현재 단계에서 실제 채택되지 않은 모든 후보의 권리를 전수 확정하는 대신, 출처·고지·기본 분류·미확인 권리 및 채택 전 차단 조건을 기록하는 것을 수용 기준으로 한다. 기존 E1c의 전수 원문 조회 계획 중 아직 수행되지 않은 부분은 아래의 채택 전 게이트로 이관한다. 추가 하위 단계는 생성하지 않는다. P0.5-5~8 기존 순서와 독립 수용 조건 유지.

근거: [감사 인덱스](EXTERNAL-SOURCE-AUDIT.md), [E1c 후보 통합](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1c.md), [D 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-D-ACCEPTANCE.md), [Studio B 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md), [Orchestration C 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md). 입력 head에서 E1a/D2b/D3c 본문 재조회 및 직전 CI 성공 확인. 외부 모델 원문 신규 조회는 수행하지 않았다.

## E2 모델 기본 분류

아래 20개 ID는 [E1a](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1a.md)의 직접 선언 전체를 중복 제거하여 옮긴 것이다. 계열은 이름에 근거한 조사 분류이지 원본 모델 연결이나 라이선스 확정이 아니다. 직접 모델 card/LICENSE 미확인인 행은 모두 UNKNOWN / ADOPTION_BLOCKED. 이름상 공개 라이선스가 예상되어도 승인으로 추정하지 않는다.

| 직접 선언 ID | 조사 분류 | 권리 상태 |
|---|---|---|
| nvidia/NVIDIA-Nemotron-3-Nano-4B-FP8 | NVIDIA 계열 | UNKNOWN |
| unsloth/Qwen2-7B | Qwen 계열/제3자 | UNKNOWN |
| unsloth/Qwen3-Coder-Next-FP8-Dynamic | Qwen 계열/FP8 | UNKNOWN |
| HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive | Qwen 수정 후보 | UNKNOWN |
| RadixArk/Qwen3.8-27B-NVFP4 | 양자화 후보 | UNKNOWN |
| z-lab/Qwen3.8-27B-DFlash2 | draft 후보 | UNKNOWN |
| microsoft/Phi-4 | Phi 계열 | UNKNOWN |
| meta-llama/Llama-3.1-34B-Instruct | Llama 계열, ID 실재 미확인 | UNKNOWN |
| Intel/Qwen3.6-35B-A3B-int4-mixed-AutoRound | 양자화 후보 | UNKNOWN |
| rdtand/Qwen3.6-35B-A3B-PrismaQuant-4.75bit-vllm | 양자화 후보 | UNKNOWN |
| meta-llama/Llama-3.3-70B-Instruct | Llama 계열 | UNKNOWN |
| meta-llama/Llama-3.1-405B-Instruct | Llama 계열 | UNKNOWN |
| Intel/Qwen3.5-122B-A10B-int4-AutoRound | 양자화 후보 | UNKNOWN |
| sjug/Qwen3.5-122B-A10B-NVFP4-resharded | 변환 후보 | UNKNOWN |
| lmstudio-community/Meta-Llama-3-8B-Instruct-GGUF | GGUF/Llama | UNKNOWN |
| lmstudio-community/Meta-Llama-3.1-70B-Instruct-GGUF | GGUF/Llama | UNKNOWN |
| lmstudio-community/phi-4-GGUF | GGUF/Phi | UNKNOWN |
| antirez/deepseek-v4-gguf | GGUF, 선언 pin f71f23d552d664e523b422157b2befbf74040380 | UNKNOWN |
| Vtuber-plan/Qwen3.8-27B-Uncensored-NVFP4 | 수정/양자화, 선언 pin b0f5a99384f9db15e22d028a98d8302284e3748d | UNKNOWN |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | 양자화/PLE 후보 | UNKNOWN |

18개 tier 선언의 중복 1개 및 추가 3개 = 20개. 위 두 pin은 소스 선언이며 실제 모델 revision 검증이 아니다.

| 추가 그룹 | 기존 근거 및 분류 | 채택 상태 |
|---|---|---|
| Config alias 18개, local checkpoint/template, PLE/MTP/DFlash, mmproj | [E1b](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1b.md) — alias는 repo ID가 아니며 파생권리 별도 | UNKNOWN/BLOCKED |
| myllmbox 4개 모델 선언 및 bjk110 변환 | [D3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3b.md) — 원본/파생/tokenizer 별도 | UNKNOWN/BLOCKED |
| TensorFold Kimi, NVIDIA OpenMDW, Tencent Hy, LFM, Gemma 등 | [D2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2a.md), [D2b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2b.md) — 개별 라이선스 고지 존재, 범위 별도 | DOC_REPORTED/BLOCKED |
| GigaChat4 708B 및 37B | D2b — 708B MIT 보고와 37B 개인 비상업 제한 보고 구분 | 708B 조건부 후보; 37B 상업 채택 BLOCKED |
| Unlimited-OCR-2 및 Inkling | D2b — MIT/Apache model card 보고; LICENSE 누락 및 tiny fixture 미표기 별도 | DOC_REPORTED/BLOCKED |
| Alzeo 및 Kolibri | [A1](EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md), [D3e](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3e.md) — 코드와 checkpoint 분리 | UNKNOWN/BLOCKED |

E2 종합 완료. 원본 모델 card/license, 실제 revision, 변환 권리와 tokenizer/remote-code는 채택 전 검증으로 이관.

## E3 데이터 및 benchmark

| 대상 | 정적 분류 | 채택 전 게이트 |
|---|---|---|
| MMLU CSV / HumanEval | [A1](EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md), [A2](EXTERNAL-SOURCE-AUDIT-P0.5-4-A2.md) — harness 권리와 데이터 분리 | 데이터 LICENSE 및 출처 UNKNOWN/BLOCKED |
| Typed Decisions | [D3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3c.md) — vendor Apache-2.0 LICENSE/NOTICE 확인, 400건 및 digest DOC_REPORTED | 원본/변환 hash·attribution·배포 artifact 검증 전 조건부 후보 |
| ToolCall-15 / GSM8K / MMLU-Pro / IFEval / MMLU | D3c — 방법론 credit과 데이터 권리 분리 | 실제 split/revision 및 권리 UNKNOWN/BLOCKED |
| TensorFold fixture / IN22-Gen / tiny Inkling | D2b — IN22-Gen CC BY 4.0 보고, tiny 권리 미표기 | attribution 및 데이터 출처/해시 검증; tiny BLOCKED |
| Spark Arena CLI | D3c — GPLv2 고지, 대응 소스 미확인 및 자동 외부 업로드 | 재배포 BLOCKED, 실행/로그인/업로드 별도 승인 |

E3 종합 완료. 데이터 변환 재현 및 실제 benchmark 시험은 후속 채택 전 게이트.

## E4 자산

| 대상 | 정적 분류 | 채택 전 게이트 |
|---|---|---|
| Lobe SVG 8개 | A2 — 기존 정규화 비교 8/8, 일부 원본 revision 미확인 | 정확한 원본/패키지 및 상표권 검증 |
| Ornith 및 자체 제작 보고 로고 | A1/A2 — MIT 코드/자산 고지와 상표권 분리 | 변환 출처·표시 권리 확인 |
| Qwen 생성 이미지 및 GitHub avatar | A1/A2 — 이미지 이용 권리 미확인 | 재배포 BLOCKED |
| Studio vendor 133개 | B1/B2/B3 수용 — Font Awesome 8개 blob 불일치 및 추가 고지 미완료 | 실제 버전/폰트/NOTICE·배포 파일 연결 전 BLOCKED |
| tool-eval-bench 폰트 | D3c — package-data 선언 | OFL 원문/SOURCES/wheel 확인 전 BLOCKED |

E4 종합 완료. 기존 자산 비교의 실패 및 불일치는 보존한다.

## 이관 및 마감

| 이관 항목 | 실행 시점 | 필수 조건 |
|---|---|---|
| 실제 모델/파생물/토크나이저 | 모델·Recipe 채택 전 | 정확 ID/revision, 원문 권리 및 변환·코드 연결, 실제 artifact hash |
| 전이 의존성·이미지·native library | 관련 구현/패키징 전 | 실제 resolved 버전, source binding, SBOM/NOTICE |
| benchmark 데이터 | 관련 구현 및 배포 전 | 원본 권리, revision/split, 변환 재현 및 hash |
| UI 자산 | 자산 채택 및 배포 전 | 원본·변환·폰트 고지 및 상표권 |
| Orchestration MIT 개별 허가 | 실제 복사/공개 배포 전 | 사용자 보고 허가 원문 및 권리자 범위, 제3자 권리 |

P0.5-5에서 후보별 REUSE / INDEPENDENT / DEPENDENCY / BLOCKED 분류로 연결하고, P0.5-7에서 위 게이트를 통합 매트릭스에 연결해야 한다. 새 후보를 추가할 경우 실제 채택 시 검증하며 현재 사전 감사 범위를 다시 확장하지 않는다. 기존 LiteLLM Enterprise 제외, GPL 대응 소스 및 기타 미확인 제한 유지.

단계 4 DONE_WITH_LIMITATIONS: 사용자 승인된 인벤토리·정적 분류·차단 및 인계 문서 범위. 모든 권리 확인 완료나 전체 파일 감사 PASS를 뜻하지 않는다. 제품 변경, 실제 모델/데이터 다운로드, 신규 fixture/시험, 서비스 실행, 배포 없음. P0.5 4/8, 다음 P0.5-5.
