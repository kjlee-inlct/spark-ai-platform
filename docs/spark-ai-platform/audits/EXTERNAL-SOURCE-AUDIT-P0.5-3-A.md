# P0.5-3 부분 A — 외부 원본 고정 Revision 및 고지 Manifest

입력 d4cbc7af807f678565f3f09ce13089fe0f3d8c3e, PR #6 Draft, platform-ci 49051686982 SUCCESS. 이전 부분 C diff 10개 문서. SOURCE_ONLY. [고정 Manifest](external-repository-pins.json)에는 세 원본의 4개 비교/계승 ref, root LICENSE 원문(세 조회, 두 고유 blob), 파일별 고지 후보를 보존한다. JSON은 문서용 기록이며 설치 lock 파일이 아니다.

| 원본 | 고정 commit | root 고지 | tree 항목 |
|---|---|---|---:|
| ALZEO_INHERITED | d4d82c196e378133670f1c8825537845974c0ce5 | MIT / 2caa5f9146b42ea44412061fe38c27d82fac6119 | 808 |
| ALZEO_COMPARISON | 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 | MIT / 2caa5f9146b42ea44412061fe38c27d82fac6119 | 809 |
| STUDIO_COMPARISON | 6062680394b43e487a175c55c877350929fad2b6 | MIT / e596bcb9325a9c4a1c76f3b431002fa615e14872 | 329 |
| ORCHESTRATION_COMPARISON | eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd | 공개 고지 미발견 / 사용자 보고 MIT 허가 | 138 |

고정 ref의 recursive tree 4개 직접 확인, truncated=false. 이전 조회의 root MIT 원문 및 고지 유지 조건을 재확인. Alzeo 두 ref 각각 이름 기반 고지 후보 8개, Studio 3개(xterm 두 별도 고지 포함), Orchestration 0개. 이름 검색은 inline 또는 비표준 고지 부재의 증명이 아니다. 최초 역사적 분석 revision 미확인 유지. Orchestration의 공개 LICENSE 부재와 사용자 보고 개발자 MIT 허가는 양립하며 별도 근거로 유지한다. 원문 허가 직접 검증 및 파일별 제3자 권리, 고지는 실제 복사/배포 전 확인. 새로운 허가 요청이나 코드 복사 없음.

## 다음 정확한 재개 위치
부분 B: 고정 Orchestration ref의 docker-compose.yml, docker-compose.yml.sample, LiteLLM/litellm.Dockerfile, llama-swap/llama-swap.Dockerfile, llama-cpp/llama-cpp.Dockerfile, ollama/ollama.Dockerfile, vllm/vllm.Dockerfile, mamba_vllm.Dockerfile, scripts/recipe_tool.py와 Studio requirements.txt, sparkrun_service.py를 읽고 실제 version/tag/commit/digest와 공식 upstream을 대조한다. 별도 배치로 Alzeo installer engine pins 및 inherited docs/licenses.md를 연결한다. 변경 가능한 tag는 immutable로 승격하지 않으며 미선정 공식 upstream은 후보로 남긴다. 단계 3 미완료, 2/8 유지. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.
