# P0.5-4 E1c — 모델·데이터·자산 후보 통합

2026-12-14 P0.5-4 E1c: 입력 a616a27dd37da2df5f1441368860315eca90a950, platform-ci 49176182032 SUCCESS. 기존 E1a/E1b 및 A/B/D 감사 근거의 모델·데이터·자산 후보를 통합하고 E2/E3/E4 인계 목록을 기록했다. E1 인벤토리 범위 완료, 권리 수용은 미완료. 다음 E2 모델·토크나이저·파생물 권리. 3/8 유지, 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

범위: SOURCE_ONLY. 기존 고정 근거 문서의 교차 대조이며 외부 원본 재다운로드, 실제 모델/데이터 해시 검증 및 라이선스 신규 확정이 아니다. 아래 행은 인계 그룹이며 전체 모델 수 또는 전체 파일 수로 합산하지 않는다.

## E2 — 모델 및 파생물 권리

| 후보 | 기존 근거 | 다음 확인 |
|---|---|---|
| Orchestration 다운로드 모델 20개 고유 ID | [E1a](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1a.md) | 명시 ID별 공식 model card, LICENSE 원문, revision 및 파일 범위. 두 선언 pin의 실제 존재 및 적용 여부 |
| Config alias 18개 선별 및 주석 후보 | [E1b](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1b.md) | alias와 실제 repo ID 분리, local path 미확정 유지; 주석 후보는 활성으로 계산 금지 |
| myllmbox 모델 및 draft 4개 | [D3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3b.md) | benthecarman/Qwen4-35B-A3B-uncensored-NVFP4, RadixArk/Qwen4-35B-A3B-NVFP4, Qwen/Qwen4-35B-A3B-FP8, RadixArk/Qwen4-35B-A3B-Dflash2 각각 별도 권리 |
| Qwen hybrid/MTP, PLE HashK, DFlash, GGUF/mmproj, local EXL3 | [E1a](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1a.md), [E1b](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1b.md), [D3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3b.md) | 원본-변환-파생 checkpoint 연결, 별도 tokenizer/template/remote code 권리 |
| TensorFold 모델 및 tokenizer | [D2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2a.md), [D2b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2b.md) | Kimi, NVIDIA OpenMDW, Tencent Hy, GigaChat, GLM/LFM/Qwen 및 기타 release/fixture 원본별 조건; 14개 LICENSES 경로는 모델 14개를 의미하지 않음 |
| Kolibri 및 Alzeo 모델 제한 | [D3e](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3e.md), [A1](EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md) | 코드와 checkpoint/tokenizer 권리 분리, 계승 제한 기록을 원문과 대조 |

E1a의 20개 ID와 E1b의 18개 alias 및 D3b의 4개 선언은 서로 다른 집계 단위다. 중복 및 미확정 local 후보 때문에 합산하지 않는다. 다운로드 선언 pin과 local snapshot revision 문자열, source commit 및 image digest를 구분한다.

## E3 — 데이터 및 fixture

| 후보 | 기존 근거 | 다음 확인 |
|---|---|---|
| MMLU CSV 및 HumanEval 데이터 | [A1](EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md), [A2](EXTERNAL-SOURCE-AUDIT-P0.5-4-A2.md) | 코드 MIT/Apache 고지와 데이터 권리 분리; 원본 및 변환 경계 |
| Typed Decisions | [D3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3c.md) | Apache-2.0 고지, 400건 변환 및 선언된 원본/변환 SHA256의 독립 확인; 실제 wheel 구성 미확인 |
| ToolCall-15, GSM8K, MMLU-Pro, IFEval, MMLU | [D3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3c.md) | 방법론/코드/데이터 개별 권리; 데이터 revision 및 실제 선택 split |
| TensorFold encoder/chat/grammar fixture, IN22-Gen, tiny Inkling, GigaChat | [D2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2a.md), [D2b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2b.md) | 원본 및 파생 데이터 출처, IN22-Gen attribution, tiny fixture 미표기 및 GigaChat 별도 제한 유지 |
| Spark Arena 결과 | [D3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3c.md) | 외부 로그인/업로드 승인 및 대응 소스·배포 조건; 자동 실행 금지 |

## E4 — 이미지/폰트/아이콘/상표

| 후보 | 기존 근거 | 다음 확인 |
|---|---|---|
| Lobe SVG 8개 | [A2](EXTERNAL-SOURCE-AUDIT-P0.5-4-A2.md) | tag→commit 및 package 무결성, 상표 사용 범위; 두 비교 SVG의 최초 버전 미확인 |
| Ornith, 자체 제작 보고 로고 | [A1](EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md) | 원본 변환 및 상표권, 자체 제작 보고와 실제 소유권 구분 |
| Qwen 생성 이미지 및 GitHub avatar | [A1](EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md) | 생성물/초상·이미지 이용 허가 미확인, 신규 배포 보류 |
| Studio vendor 133개 파일 | [B1](EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md), [B2](EXTERNAL-SOURCE-AUDIT-P0.5-4-B2.md), [B 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md) | Font Awesome 8개 폰트 blob 불일치, Fontsource/Monaco/기타 추가 고지 및 실제 artifact 연결 |
| tool-eval-bench 폰트 | [D3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3c.md) | OFL 원문/SOURCES 및 wheel 포함 파일 대조 |

## 판정 및 재개

E1c는 기존 선별 감사 결과의 인계 목록 작성 범위에서 완료. C1 기타 미조회 파일 및 새로 발견되는 repo ID는 채택 전 확인 대상으로 유지한다. 모든 모델·자산·데이터의 전수 조사 완료 또는 권리 확인을 뜻하지 않는다. P0.5-4 체크박스는 유지한다.

다음 E2: 먼저 E1a의 20개 직접 ID를 고정 선언과 대조하고 공식 model card/LICENSE/revision 근거를 후보별로 확보한다. 조회 실패/접근 제한/권리 미표기는 UNKNOWN 또는 BLOCKED로 기록하고 alias만으로 repo를 확정하지 않는다. 이후 E1b/D3b 및 TensorFold의 파생물과 Alzeo 제한 근거를 연결한다. E3/E4는 위 인계 목록을 사용한다. 실제 다운로드·설치·실행·배포 금지. 신규 제품 시험 NOT_RUN.
