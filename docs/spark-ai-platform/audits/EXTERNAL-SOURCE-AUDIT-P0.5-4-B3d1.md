# P0.5-4 B3d1 — SciPy 및 lxml 부분 근거 보존

2026-12-13 P0.5-4 B3d1: 입력 b32163b02d9640088bbd4eb844808c29f7289cc8, platform-ci 49078174878 SUCCESS, PR #6 Draft. 이전 세션 SciPy/lxml 고정 LICENSE 원문 2개 복원 기록. 누적 15/18 원문, openpyxl 1 metadata, ddgs/llama-benchy 2 미확인. 다음 B3d2 정확한 upstream/고지 확인 및 B3 정합성. 3/8 유지, 제품/시험/운영 변경 없음.

[B3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3c.md). Studio requirements.txt blob ce58058c8c2de11561368a74fac3e77e0fc758df. 이전 세션의 직접 조회 결과를 복원 보존한다. 비교 commit은 branch 관측이며 실제 설치/최소 선언 버전 증명이 아니다.

| 패키지 | 선언 | 비교 commit 및 고지 | blob | 관측 |
|---|---|---|---|---|
| scipy | 미지정 | [592a8379b58dd1994045fd0bf4c0617f84832139/LICENSE.txt](https://github.com/scipy/scipy/blob/592a8379b58dd1994045fd0bf4c0617f84832139/LICENSE.txt) | 1032aece8a8109d67f238de6865d8b08e750a8c0 | BSD-3-Clause, Enthought 2001–2002, SciPy Developers 2003 |
| lxml | >=5.0 | [3db817e1a124c9bcd017d56034bd4c755452a438/LICENSES.txt](https://github.com/lxml/lxml/blob/3db817e1a124c9bcd017d56034bd4c755452a438/LICENSES.txt) | e8946e1df703e7a7d5173df6d97b34242e3954f3 | BSD 기본 + 별도 권리 |

SciPy native wheel의 BLAS/LAPACK 및 컴파일러 runtime 등 실제 포함 구성과 고지는 미확인. lxml LICENSES.txt에서 ElementTree 별도 고지, CPython xml.etree/difflib PSF v2, Ian Bicking BSD, test.py GPL(원문의 aggregation 해석은 독립 검증 아님), ISO Schematron/Rick Jelliffe/Academia Sinica 리소스 개별 권리, RNG2Schtrn.xsl/XSD2Schtrn.xsl 라이선스 미명시를 확인. 공식 binary wheel 설명에 zlib, iconv(LGPL 2.1), libxml2(MIT), libxslt/libexslt 포함 고지. 실제 선택 wheel 포함 여부/링크 방식/고지·소스 제공 조건 미확정. 하위 원문 전수 조회 및 바이너리 검증 없음. 단일 BSD로 일괄 판정 금지.

## 실패 및 재개
- ddgs>=9.0: deedy5/ddgs main commit 조회 후 LICENSE 경로 404. 실제 원문 경로/공식 출처 재확인 필요. commit SHA는 이전 출력에 보존되지 않아 UNKNOWN.
- llama-benchy>=0.3.8: ggml-org/llama-benchy main commit 조회 404. 해당 저장소를 공식 upstream으로 단정하지 않는다. PyPI 공식 project URL에서 확인 필요.
- openpyxl: B3c metadata only 상태 유지. 이전 원문 접근 실패.
- 다음 B3d2: ddgs/llama-benchy 공식 출처 및 고지, B3a BSD 조건 재확인, 18개 정합성 및 미확인 범위 수용 기록. 이후 C Orchestration. 신규 설치/복사/시험/운영 변경 없음.
