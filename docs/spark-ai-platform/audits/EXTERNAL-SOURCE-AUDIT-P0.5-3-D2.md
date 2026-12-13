# P0.5-3 부분 D2 — LiteLLM/vLLM release tag 및 고지

입력 48ad1710b67bcffbdf9f606905147e257b1a9f5d, PR #6 Draft, platform-ci 49053028105 SUCCESS. 이전 D1 diff 10개 문서/manifest 확인. SOURCE_ONLY. [D1](EXTERNAL-SOURCE-AUDIT-P0.5-3-D1.md), [D2 고지 인덱스](external-dependency-pins-D2.json). 공식 git/ref/tags API에서 세 tag의 object.type=commit 확인 후 해당 commit 및 비절단 recursive tree 직접 조회. 아래는 확인 시점 tag의 고정 비교 ref이며 설치 artifact와의 결합 증거가 아니다.

| upstream | tag | commit | root LICENSE blob | tree 항목 |
|---|---|---|---|---:|
| BerriAI/litellm | v1.108.0 | b48077ff9ef6b14dd3f188d020ee7f40e2c5ebca | 3bfef5bae9b48c334acf426d5b7f21bc1913aab9 | 17141 |
| vllm-project/vllm | v0.20.0 | 88d34c6409e9fb3c7b8ca0c04756f061d2099eb1 | 261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64 | 5282 |
| vllm-project/vllm | v0.29.0 | 98dff2a81d747d1dba01a47f939f48c3526d4206 | 261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64 | 7706 |

## LiteLLM: MIT 단일 라이선스로 처리 금지
- LICENSE L1–5는 enterprise/를 별도 라이선스로 제외하며 나머지 범위의 MIT 및 Berri AI 2023 고지를 제공한다. 실제 enterprise/LICENSE.md (c8607439adfe19df15cf78a04e5964237a89b9bc) 원문을 확인했다. Production에는 유효 Enterprise 라이선스/계약 및 적절한 seat 조건이 요구되고 개발/시험 예외와 수정·배포 제한이 별도로 존재한다. 이 프로젝트의 기본 채택 후보는 MIT 범위로 한정하고 Enterprise 코드/기능 및 재배포는 별도 권한 확인 전 승인하지 않는다. 원본 허용 범위를 확대 해석하지 않는다.
- litellm-proxy-extras/LICENSE는 root 동일 blob 및 같은 예외 문구; vscode-extension/LICENSE dd11dc523500992ecbce9bffb20f532b884c094c MIT; terraform/provider/LICENSE 967d4ac9b42751c871b1295b3bcb12e54be82784 Apache-2.0 형식의 본문 관측(전체 원문 정합성/파일 범위는 단계 4). license_cache.json은 패키지 라이선스 데이터이며 법적 승인 증거가 아니다. 이름 후보 10개 중 일부는 테스트/캐시/유틸리티다.
- Orchestration Dockerfile의 v1.108.0 image digest와 위 commit의 연결은 UNVERIFIED. Enterprise 파일이 실제 image에 있는지, Headroom 및 전이 패키지의 권리, signature/SBOM/배포 조건은 단계 4; 원본 작성자 MIT 허가가 이 제3자 권리까지 확대되지 않는다.

## vLLM
- 두 ref의 root Apache-2.0 LICENSE blob 동일. v0.20.0 이름 후보 1개; v0.29.0 후보 2개 중 vllm/third_party/flash_linear_attention/LICENSE 559c4d95cdff5c448233984c1a43417b77cd97d6 직접 조회: MIT, Copyright 2023–2025 Songlin Yang, Yu Zhang. 별도 고지 보존.
- v0.20.0은 Orchestration mamba_vllm.Dockerfile 버전 선언, v0.29.0은 Alzeo docs/licenses.md의 Kolibri image 버전 기록. 각각 wheel/image가 해당 commit의 산출물이라는 attestation은 없다. nightly 및 b12x build는 이 두 release ref로 대체하지 않는다.

## 검증 및 다음
3/3 tag resolve, root LICENSE 3/3, 직접 본문 조회 9개 ref/path, 이름 기반 후보 13개(비고지 후보 포함), tree 항목 합계 30129. 원본 고지 링크와 blob 고정. 단계 3 미완료 2/8 유지. 다음 D3: mostlygeek/llama-swap, ollama/ollama, spark-arena/sparkrun, spark-arena/recipe-registry, eugr/spark-vllm-docker 공식 repo 확인 및 조회 시점 비교 commit/LICENSE 고정; floating 참조와 실제 채택 pin 분리. 이후 단계 3 수용 조건 검토. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.
