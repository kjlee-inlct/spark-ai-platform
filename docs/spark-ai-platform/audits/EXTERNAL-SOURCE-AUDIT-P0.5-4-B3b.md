# P0.5-4 B3b — Studio Python 직접 의존성 추가 5개

2026-12-13 P0.5-4 B3b: 입력 79512a95dd78dae661e5fd6aebdfaa8500e5ad00, platform-ci 49075961294 SUCCESS, PR #6 Draft. Studio Python 공식 비교 LICENSE 5개 추가 조회, 누적 9/18. Uvicorn canonical repo 재조회 성공, python-multipart master 422 후 main 조회 성공. 설치 버전/전이 lock 미확정. 다음 B3c psutil/PyYAML/pypdf/openpyxl/python-docx. 3/8 유지, 제품/시험/운영 변경 없음.

[B3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3a.md). 기준 Studio requirements.txt blob ce58058c8c2de11561368a74fac3e77e0fc758df. 공식 main commit API 조회 및 해당 고정 ref LICENSE 본문 직접 조회 5/5. 실제 설치 또는 선언 최소 버전의 고지 증명이 아닌 비교 근거다. 이번에는 호출 예산을 보존하기 위해 recursive tree/추가 고지 전수 검색을 생략했다.

| 패키지 | 선언 | 공식 저장소 | 비교 commit 및 원문 | LICENSE blob | 관측 |
|---|---|---|---|---|---|
| uvicorn[standard] | >=0.32 | Kludex/uvicorn | [e6a0beeff64f1ebb94f68d98069b1e8d37045827 / LICENSE.md](https://github.com/Kludex/uvicorn/blob/e6a0beeff64f1ebb94f68d98069b1e8d37045827/LICENSE.md) | a6bba14552c7673a7db57a5750ddb06508264273 | BSD-3-Clause |
| huggingface_hub | >=1.25.1 | huggingface/huggingface_hub | [05091b94e5b750494703d5cbc28b4fe87b6b4462 / LICENSE](https://github.com/huggingface/huggingface_hub/blob/05091b94e5b750494703d5cbc28b4fe87b6b4462/LICENSE) | 261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64 | Apache-2.0 |
| mcp | >=1.28.1,&lt;2 | modelcontextprotocol/python-sdk | [51a5962b1e246802a2cca54e8fdf81799c2a30fb / LICENSE](https://github.com/modelcontextprotocol/python-sdk/blob/51a5962b1e246802a2cca54e8fdf81799c2a30fb/LICENSE) | 3d48435454b105021b4f777c11b6b07d8d2ffea3 | MIT |
| python-multipart | >=0.0.20 | Kludex/python-multipart | [55054bfaf7395a144e6afe84348a1794eb3d11f2 / LICENSE.txt](https://github.com/Kludex/python-multipart/blob/55054bfaf7395a144e6afe84348a1794eb3d11f2/LICENSE.txt) | d645695673349e3947e8e5ae42332d0ac3164cd7 | Apache-2.0 |
| hf_transfer | >=0.1.9 | huggingface/hf_transfer | [dd35eb2e0ee11c8d0ee266634eb450038e6f97b4 / LICENSE](https://github.com/huggingface/hf_transfer/blob/dd35eb2e0ee11c8d0ee266634eb450038e6f97b4/LICENSE) | 98f5731a66fcac01ff798880d5c396621400b3f7 | Apache-2.0 |

## 권리 및 경계
- Uvicorn: B3a의 encode/uvicorn tree 조회 오류를 Kludex/uvicorn main 고정 원문 직접 조회로 해소. Encode OSS Ltd 2017–present 저작권 및 BSD 3조건 확인. standard extras의 실제 해결 패키지와 platform wheel은 별도.
- huggingface_hub 및 hf_transfer: 각각 Apache-2.0 원문 확인. SDK/전송 도구 라이선스는 Hub에서 접근하는 모델·데이터셋·토크나이저 권리 또는 서비스 약관을 승인하지 않는다. hf_transfer의 Rust/native 전이 의존성 및 실제 wheel 고지 미확정.
- MCP Python SDK: Anthropic PBC 2024 MIT 원문. MCP 서버/외부 도구·서비스 및 전이 패키지 권리는 별도.
- python-multipart: master 조회 422, main resolve 성공. Apache-2.0 원문 확인. 이름이 유사한 다른 multipart 패키지와 혼동 금지.
- MIT/BSD 고지 및 면책, Apache-2.0 라이선스와 해당 NOTICE/변경 표시 조건 보존 필요. 이번 조회는 root LICENSE 범위이며 하위/전이 권리, 설치 artifact hash 및 실제 버전 미확정. 신규 복사·설치·배포 승인 아님.

## 재개 위치
B3c: psutil>=6.1, pyyaml>=6.0, pypdf>=5.4, openpyxl>=3.1, python-docx>=1.1. B3d: llama-benchy, ddgs, scipy, lxml. 이후 B3 18개 정합성 대조 및 B3a BSD 조건 재확인. 비교 원문 누적 9/18, P0.5 3/8 유지.
