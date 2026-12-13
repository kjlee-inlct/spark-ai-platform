# P0.5-4 B3c — Studio Python 문서·시스템 의존성

2026-12-13 P0.5-4 B3c: 입력 ce6321793fc963b12b6ec0c9c434a8f25f374bbc, platform-ci 49077467175 SUCCESS, PR #6 Draft. Python 공식 비교 LICENSE 4개 추가, openpyxl 3.1.5 공식 문서/PyPI MIT 확인(원문 접근 실패). 누적 13/18 원문, 1/18 metadata, 4/18 미조회. 다음 B3d llama-benchy/ddgs/scipy/lxml. 3/8 유지, 제품/시험/운영 변경 없음.

[B3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3a.md), [B3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3b.md). Studio requirements.txt blob ce58058c8c2de11561368a74fac3e77e0fc758df. 비교 commit은 upstream branch 조회 결과이며 실제 설치 버전 또는 최소 버전의 증명이 아니다. 이번 4개 root LICENSE 직접 조회, tree/추가 고지 전수 검색 미실행.

| 패키지 | 선언 | 공식 저장소 | 비교 commit 및 LICENSE | blob | 관측 |
|---|---|---|---|---|---|
| psutil | >=6.1 | giampaolo/psutil | [d69704d46f84f6299ff41322fba62c5f5e3527d0](https://github.com/giampaolo/psutil/blob/d69704d46f84f6299ff41322fba62c5f5e3527d0/LICENSE) | cff5eb74e1badd1c5237ed2654b349530179ad1d | BSD-3-Clause |
| PyYAML | >=6.0 | yaml/pyyaml | [29d7735966c3dbb9043bb3975a372d12f3e2fe75](https://github.com/yaml/pyyaml/blob/29d7735966c3dbb9043bb3975a372d12f3e2fe75/LICENSE) | 2f1b8e15e5627d92f0521605c9870bc8e5505cb4 | MIT |
| pypdf | >=5.4 | py-pdf/pypdf | [0ccd760ca8c547a8ca745936a6da4f99fea0aaf9](https://github.com/py-pdf/pypdf/blob/0ccd760ca8c547a8ca745936a6da4f99fea0aaf9/LICENSE) | ab327d0312875458ba74983867f1b2622b6de39d | BSD-3-Clause |
| python-docx | >=1.1 | python-openxml/python-docx | [e45454602b53e8e572b179ccf1c91093ec9f4ed7](https://github.com/python-openxml/python-docx/blob/e45454602b53e8e572b179ccf1c91093ec9f4ed7/LICENSE) | 67ebe716ec4b2d64d6146b5e7cecd77ac7af9b79 | MIT |
| openpyxl | >=3.1 | [공식 Heptapod](https://foss.heptapod.net/openpyxl/openpyxl) | [공식 3.1.5 문서](https://openpyxl.pages.heptapod.net/openpyxl/) 및 [PyPI 3.1.5](https://pypi.org/project/openpyxl/3.1.5/) | UNKNOWN | MIT/Expat metadata only |

## 근거와 제한
- psutil: BSD 3조건 및 2009 Jay Loden/Dave Daeschler/Giampaolo Rodola 저작권 확인. 플랫폼별 C extension/wheel 및 별도 고지 미확정.
- PyYAML: Ingy döt Net 2017–2021, Kirill Simonov 2006–2016 MIT 원문. LibYAML/C extension 포함 여부 및 wheel 고지 별도.
- pypdf: Mathieu Fenniak 및 Ashish Kulkarni/Steve Witham 저작권, BSD 3조건 확인. 암호화·이미지 extras 등 실제 의존성과 문서 자체 권리는 별도.
- python-docx: Steve Canny 2013 MIT 원문. lxml 등 실제 전이 의존성 및 템플릿 권리 별도.
- openpyxl: 공식 문서(2025-06-20 생성, 3.1.5, License MIT/Expat)와 PyPI 3.1.5(2024-06-28 공개, MIT metadata) 직접 조회. 공식 소스는 Heptapod Mercurial, GitHub 미러를 canonical로 취급하지 않음. https://foss.heptapod.net/openpyxl/openpyxl/-/raw/branch/3.1/LICENSE.rst 조회 불가; 원문/revision/hash UNKNOWN. metadata 확인을 원문 확인으로 승격하지 않는다. 실제 배포 전 고정 원문 및 package 고지 필요. et_xmlfile 등 전이 의존성 별도.

## 다음
B3d llama-benchy>=0.3.8, ddgs>=9.0, scipy (버전 미지정), lxml>=5.0. 이후 B3 전체 18개 범위 대조, B3a BSD 조건 재확인 및 openpyxl 원문 접근 가능 여부 확인. 실제 설치·wheel·native/transitive 권리 미확정. B3c는 근거 기록 완료이며 openpyxl 원문 보류 유지. 
