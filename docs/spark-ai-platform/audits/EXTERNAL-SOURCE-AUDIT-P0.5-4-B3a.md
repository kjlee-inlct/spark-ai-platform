# P0.5-4 B3a — Studio Python 직접 의존성 부분 감사

2026-12-13 P0.5-4 B3a: 입력 419c129dde85ff9113299a668b7b6bcbe4ad8b2b, platform-ci 49074184290 SUCCESS, PR #6 Draft. Studio Python 18개 선언 중 4개 공식 비교 LICENSE 본문 조회 근거 보존. Uvicorn 조회 오류, 나머지 13개 미조회. 설치 버전/전이 lock 미확정. 다음 B3b Uvicorn 및 huggingface_hub/MCP/python-multipart/hf_transfer. 3/8 유지, 제품/시험/운영 변경 없음.

[B2](EXTERNAL-SOURCE-AUDIT-P0.5-4-B2.md). Studio [requirements.txt](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/requirements.txt), blob ce58058c8c2de11561368a74fac3e77e0fc758df, 18개 선언. 이전 세션에서 직접 조회한 원문 근거를 복원 기록한다. 비교 commit은 조회 시점 upstream default branch이며 실제 설치 버전이나 최소 버전의 증명이 아니다.

| 패키지 | 선언 | 공식 비교 commit / LICENSE | 판정 |
|---|---|---|---|
| fastapi | >=0.115 | [a11076c7e22a1d756f3641e7e4a8d8b4b886b229](https://github.com/fastapi/fastapi/blob/a11076c7e22a1d756f3641e7e4a8d8b4b886b229/LICENSE), blob 3e92463e6bd522a2a21e5f0a80d8089d6c4be20d | MIT, Sebastián Ramírez 2018; tree 3741 |
| uvicorn[standard] | >=0.32 | encode/uvicorn tree 응답에서 tree 필드 미확인, TypeError | UNKNOWN, canonical repo 재조회 |
| sse-starlette | >=2.1 | [df4d1c87b3d34ffe0e0c69a39dc33e770b6e7812](https://github.com/sysid/sse-starlette/blob/df4d1c87b3d34ffe0e0c69a39dc33e770b6e7812/LICENSE), blob 3d129717ad00e9a800fe27cfc68b5e01aad29a6c | BSD-3-Clause 계열 관측, 전체 조건 재확인 필요; tree 60 |
| pydantic | >=2.12.5,<3 | [fbe42e12864312cf95ffb1592f943d1778306e4d](https://github.com/pydantic/pydantic/blob/fbe42e12864312cf95ffb1592f943d1778306e4d/LICENSE), blob 488c6260c10f2e88fa1fae58a63fccec8d600cd1 | MIT; tree 3797 |
| httpx | >=0.28 | [e347fb5e93b91f7cf63a575f595f33db8d90fe20](https://github.com/encode/httpx/blob/e347fb5e93b91f7cf63a575f595f33db8d90fe20/LICENSE.md), blob ab79d16a3f4c6c894c028d1f7431811e8711b42b | BSD-3-Clause 계열 관측, 전체 조건 재확인 필요; tree 141 |

4개 tree 모두 truncated=false. Pydantic 추가 후보 pydantic-core/LICENSE 0716871caabdbbb3e77a0371d49936cef1923ea1 및 tests/benchmarks/corpus 하위 anthropic/google-genai/mcp/openai 고지 존재. HTTPX docs/third_party_packages.md 253c312f584c1c2ef9283fae70ed988d03375630 후보. 추가 본문 미검토; 실제 wheel 포함 여부 별도. 이전 세션 tool-call 제한으로 중간 커밋 미실행된 근거를 이번에 보존. 

## 잔여 선언과 재개 순서
B3b: uvicorn[standard]>=0.32 재조회, huggingface_hub>=1.25.1, mcp>=1.28.1,<2, python-multipart>=0.0.20, hf_transfer>=0.1.9.
B3c: psutil>=6.1, pyyaml>=6.0, pypdf>=5.4, openpyxl>=3.1, python-docx>=1.1.
B3d: llama-benchy>=0.3.8, ddgs>=9.0, scipy (버전 미지정), lxml>=5.0.
B3 수용 시 전체 18개 범위 및 별도 고지/미확인 결합 정합성 대조. 패키지 설치/다운로드/실행 없이 원문 및 정적 근거만 수집. 실제 resolved version, wheel hash, transitive lock 및 extras 권리 미확정. 이후 C Orchestration. 
