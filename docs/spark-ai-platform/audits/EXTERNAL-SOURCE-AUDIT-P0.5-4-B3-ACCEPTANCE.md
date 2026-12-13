# P0.5-4 B3 및 Studio B — 정적 감사 범위 수용

2026-12-13 P0.5-4 B3 수용: 입력 128a99ec6baefc121159eb6b02e499e9092f5e70, platform-ci 49096431774 SUCCESS, PR #6 Draft. requirements.txt 18/18 선언-근거 자동 대조 일치, sse-starlette/HTTPX BSD-3-Clause 원문 재확인. 17 원문+openpyxl metadata 1(원문 재시도 이번 미실행, 보류 유지). 정적 조사 범위 B 완료, 배포 수용 아님. 다음 C Orchestration. 3/8 유지, 제품/시험/운영 변경 없음.

## 대조 근거
입력 head에서 B3a/B3b/B3c/B3d1/B3d2 5개 상세 파일과 Studio 고정 ref requirements.txt를 직접 다시 조회. blob ce58058c8c2de11561368a74fac3e77e0fc758df. Markdown 표의 선언 이름(대소문자 및 underscore/hyphen 정규화, extras 보존), 버전 제약(&lt; 복원), 미지정 버전 및 중복을 JS로 대조. Uvicorn은 B3a 실패 행을 B3b 성공 행으로 대체; 나머지 중복 없음. 결과 18개 고유 선언/18개 근거 행 일치, 누락 0, 추가 0. 원문 자체를 모두 다시 내려받은 것은 아니다.

| 원본 선언 | 최신 근거 | 상태 |
|---|---|---|
| fastapi>=0.115 | [B3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3a.md) | COMPARE_LICENSE_OBSERVED |
| uvicorn[standard]>=0.32 | [B3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3b.md) | COMPARE_LICENSE_OBSERVED |
| sse-starlette>=2.1 | [B3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3a.md) | COMPARE_LICENSE_OBSERVED |
| pydantic>=2.12.5,&lt;3 | [B3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3a.md) | COMPARE_LICENSE_OBSERVED |
| httpx>=0.28 | [B3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3a.md) | COMPARE_LICENSE_OBSERVED |
| huggingface_hub>=1.25.1 | [B3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3b.md) | COMPARE_LICENSE_OBSERVED |
| mcp>=1.28.1,&lt;2 | [B3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3b.md) | COMPARE_LICENSE_OBSERVED |
| python-multipart>=0.0.20 | [B3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3b.md) | COMPARE_LICENSE_OBSERVED |
| hf_transfer>=0.1.9 | [B3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3b.md) | COMPARE_LICENSE_OBSERVED |
| psutil>=6.1 | [B3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3c.md) | COMPARE_LICENSE_OBSERVED |
| pyyaml>=6.0 | [B3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3c.md) | COMPARE_LICENSE_OBSERVED |
| pypdf>=5.4 | [B3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3c.md) | COMPARE_LICENSE_OBSERVED |
| openpyxl>=3.1 | [B3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3c.md) | METADATA_ONLY / BLOCKED_FOR_DISTRIBUTION |
| python-docx>=1.1 | [B3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3c.md) | COMPARE_LICENSE_OBSERVED |
| llama-benchy>=0.3.8 | [B3d2](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d2.md) | COMPARE_LICENSE_OBSERVED |
| ddgs>=9.0 | [B3d2](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d2.md) | COMPARE_LICENSE_OBSERVED |
| scipy | [B3d1](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d1.md) | COMPARE_LICENSE_OBSERVED |
| lxml>=5.0 | [B3d1](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d1.md) | COMPARE_LICENSE_OBSERVED |

직전 세션 재조회: sse-starlette df4d1c87b3d34ffe0e0c69a39dc33e770b6e7812 LICENSE blob 3d129717ad00e9a800fe27cfc68b5e01aad29a6c, HTTPX e347fb5e93b91f7cf63a575f595f33db8d90fe20 LICENSE.md blob ab79d16a3f4c6c894c028d1f7431811e8711b42b. 기존 B3a blob과 동일; 소스/바이너리 재배포 고지, endorsement 제한 및 면책의 3조건 확인. BSD-3-Clause로 확정(역사 기록 유지).

분류 합계 MIT 7, BSD-3-Clause 6, Apache-2.0 3, BSD+복합 lxml 1, openpyxl MIT/Expat metadata 1. 총 18. openpyxl 원문은 B3c 접근 실패 기록을 유지하며 이번 재시도 미실행; 원문 확보로 승격하지 않음. 채택/배포 전 원문과 artifact 결합 필요.

## Studio B 범위 판정
[B1](EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md) 133 vendor 파일/10그룹 경로 인벤토리, [B2](EXTERNAL-SOURCE-AUDIT-P0.5-4-B2.md) 공식 비교 refs 및 고지, B3 18개 직접 선언 조사. 정적 근거 수집 범위 완료 WITH_LIMITATIONS. Font Awesome 8개 폰트 blob 불일치, xterm/Fontsource/QR 실제 버전, Monaco/Marked 등 추가 고지, openpyxl 원문, Native/wheel/transitive/extras/실제 resolved 버전 및 모델·서비스 권리는 미수용. 신규 복사·설치·배포 승인이 아니다. 기존 B1/B2 근거와 제한을 변경하지 않는다. P0.5-4 전체는 IN_PROGRESS; 다음 C Orchestration 고정 ref 파일 및 제3자 권리 감사. 3/8 유지.
