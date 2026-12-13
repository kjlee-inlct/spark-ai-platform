# P0.5-4 B3d2 — llama-benchy 및 ddgs 공식 출처 확인

2026-12-13 P0.5-4 B3d2: 입력 8b79f177a79c13a8613fdc23985ff583faa2f82e, platform-ci 49093838962 SUCCESS, PR #6 Draft. llama-benchy/ddgs 공식 pyproject 및 LICENSE 2개 확인, 누적 17/18 원문, openpyxl metadata only. ddgs 선택 mcp extra와 Studio mcp<2 충돌 가능성(기본 설치 충돌 단정 금지). 다음 B3 수용 대조 및 openpyxl/BSD 재확인. 3/8 유지, 제품/시험/운영 변경 없음.

[B3d1](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d1.md). Studio requirements.txt blob ce58058c8c2de11561368a74fac3e77e0fc758df. 이전 404를 GitHub repository 검색, 공식 main commit, 비절단 recursive tree 및 project metadata 직접 조회로 해소. 비교 commit은 실제 채택 버전 증명 아님.

| 패키지 | 선언 | 공식 비교 commit | LICENSE blob | 권리 | tree |
|---|---|---|---|---|---|
| llama-benchy | >=0.3.8 | [eugr/llama-benchy@e9be344578cec17745066b220798b80a0d2686d3](https://github.com/eugr/llama-benchy/blob/e9be344578cec17745066b220798b80a0d2686d3/LICENSE) | 025ec78b7b83679234e075ea047bc955b2eb7f4a | MIT, Eugene Rakhmatulin 2026 | 39, truncated=false |
| ddgs | >=9.0 | [deedy5/ddgs@8e74959141106702645020dcb853c6453b5e5195](https://github.com/deedy5/ddgs/blob/8e74959141106702645020dcb853c6453b5e5195/LICENSE.md) | 9a1b2ea3f22f24b200abf2ba1da1c9ae82d58695 | MIT, deedy5 2022 | 63, truncated=false |

## 패키지 식별 및 의존성
- llama-benchy [pyproject.toml](https://github.com/eugr/llama-benchy/blob/e9be344578cec17745066b220798b80a0d2686d3/pyproject.toml) blob 75a9cfce2a66a4816ba2b235474d8a9f58e17a21: project.name llama-benchy, Homepage eugr/llama-benchy, LICENSE 파일 지정, MIT classifier, Python >=3.10, VCS dynamic version. 기존 ggml-org 추정 폐기. 기본 선언 openai/tokenizers/transformers>=5.2.0/tabulate/numpy/requests/asyncio/aiohttp/pydantic>=2.12.5. 실제 해결 버전 및 model/tokenizer 권리 별도.
- ddgs [pyproject.toml](https://github.com/deedy5/ddgs/blob/8e74959141106702645020dcb853c6453b5e5195/pyproject.toml) blob 19f93dc8d90cb055ee7ed1f8878a5c5ec9f229cb: project.name ddgs, Homepage/Source deedy5/ddgs, MIT, Python >=3.10, dynamic version. LICENSE.md 경로 확인. 기본 click>=8.1.8/primp>=1.3.1/lxml>=4.9.4. 선택 mcp extra mcp>=2.0, api extra fastapi>=0.135.1 및 uvicorn[standard]>=0.41.0. Studio는 ddgs>=9.0 (extra 없음), mcp>=1.28.1,<2 선언. 비교 ref의 mcp extra 선택 시 버전 제약 충돌 가능; 기본 설치 충돌이나 실제 Studio 장애로 판정하지 않는다. 외부 검색 서비스 이용 조건 및 데이터 권리 별도.
- 두 tree의 license/notice 이름 검색에서 각각 root LICENSE만 확인; 파일별 고지 부재 증명 아님. 실제 배포 artifact와 원본 결합 및 권리 미확정.

## 다음
B3a~d2 전체 18개 선언 대조, sse-starlette/HTTPX BSD 조건 재확인, openpyxl 원문 접근 재시도(실패 시 명시 보류). B3 전체 수용 기록 후 C Orchestration. 설치/실행/복사/운영 변경 없음.
