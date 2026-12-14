# P0.5-4 C1 — Orchestration Stack 고정 인벤토리 및 LiteLLM 핵심 코드

2026-12-13 P0.5-4 C1: 입력 2a402adc193a40836dcfd7ca1fa44dcefcdc3f14, platform-ci 49100773305 SUCCESS, PR #6 Draft. Orchestration 0.19.0 고정 tree 138항목/120 blob 재확인, LiteLLM 핵심 Python 8개 이전 원문 조사 및 blob 대조 보존. 공개 LICENSE 없음, USER_REPORTED_AUTHOR_PERMISSION 유지, 제3자 권리 미확정. 다음 C2 나머지 코드/구성/테스트 및 외부 참조 선별. 3/8 유지, 제품/시험/운영 변경 없음.

[B 정적 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md). 원본 [mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama@eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/tree/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd), VERSION 0.19.0 blob 1cf0537c34385c81dd797cc51be2a589e17118e9. 이전 세션에서 VERSION/README 및 LiteLLM Python 8개 본문 직접 조회. 이번 고정 tree 재조회로 138항목, 120 blobs, truncated=false, 8/8 원문 관측 blob 일치. [파일 인벤토리](orchestration-inventory-C1.json). 파일 경로/크기/blob 관측이지 전 파일 본문 감사가 아니다. LICENSE/LICENCE/COPYING/NOTICE/COPYRIGHT 이름 후보 0; 인라인 고지 부재 증명은 아님.

## 직접 본문 조사 근거 (이전 세션 복원)

| 파일 | 고정 blob | 역할 및 외부 연결 |
|---|---|---|
| [LiteLLM/anthropic_header_strip.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/anthropic_header_strip.py) | 977be6d7f1e32da6c62630f0ba53981120850363 | 인증 헤더 분리 / LiteLLM |
| [LiteLLM/complexity_hook.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/complexity_hook.py) | ad003d9b8e8bb99fa244f9535eec71f95a4ecd7a | 복잡도 라우팅 / LiteLLM ComplexityRouter |
| [LiteLLM/gpu_admission.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/gpu_admission.py) | f48193f2d928137c92a0fc06654e5b20a6ca614f | GPU admission / Redis 연동 |
| [LiteLLM/gpu_priority_hook.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/gpu_priority_hook.py) | 2f814762b92b2ca8da68aad5a20e1a937222e6b8 | 요청 수명 admission / FastAPI·LiteLLM |
| [LiteLLM/headroom_hook.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/headroom_hook.py) | fda972e86f2284e6998bc7fc659c1bba101c848e | 외부 모델 context 압축 / Headroom |
| [LiteLLM/pin_guard.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/pin_guard.py) | 748c0115bf83bd8216f5543409f0533f6ce5fe43 | 모델 pin guard / LiteLLM |
| [LiteLLM/priority_hook.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/priority_hook.py) | 3b52405b7531d626eea2a07a1df5bbb7a21ea6e1 | 우선순위·token 제한 / LiteLLM |
| [LiteLLM/zonos_fmt.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/zonos_fmt.py) | d39c5c14db4bea7014165013a5b9df7fd1711857 | TTS 요청 변환 / HTTPX·LiteLLM |

이전 조회의 문자열 검사에서 8개 Python 파일에 copyright/license/SPDX/adapted/derived/borrowed/copied/based on/upstream/GitHub URL 패턴이 발견되지 않음. 완전한 코드 유사성 검사, 저작권 귀속, 독립 저작 증명 아님. USER_REPORTED_AUTHOR_PERMISSION: 사용자는 개발자가 MIT로 재사용 허가했다고 명시함. 원문 허가 및 권리자 범위의 직접 검증은 아직 없음. 개발자 소유 부분은 MIT 재사용 후보, 제3자 소유 부분은 별도 조건 적용. 최종 채택 분류는 P0.5-5. 복사·배포 승인 아님.

## README 출처 및 분리할 권리

README.md blob 905ca98dc8d07da70e19418f086060f293fb5b00, L551–558 benchmark 참조 및 L703–708 acknowledgements 확인. eugr/llama-benchy는 B3d2의 공식 근거, eugr/spark-vllm-docker, mostlygeek/llama-swap, BerriAI/litellm, vllm-project/vllm은 단계 3 D 근거 재사용. SeraphimSerapis/tool-eval-bench, christopherowen/spark-vllm-mxfp4-docker, FlashInfer, Headroom의 실제 의존성 및 추가 공식 고지 후보는 D 범위에서 정리. data/benchmarks.sqlite blob 283c78b06fe7c6263d51487a08bd7fe20eaae43c, 23670784 bytes: 경로/크기만 관측, DB 내용 미조회, benchmark 데이터 권리 E. 모델 다운로드/recipe 파일의 코드와 weights/tokenizer 권리 분리. 외부 binary/image 권리 D.

## 기존 참조 정정 및 재개

직전 사용자 보고에서 P0.5-3 C의 24개 파일을 Orchestration 근거로 활용한다고 설명했으나 해당 문서는 계승 Alzeo Engine pin 조사다. Orchestration의 근거는 고정 tree 및 실제 관련 문서에서 별도 식별한다. 기존 P0.5-3 C 자체는 변경하지 않는다.

다음 C2: orchestration README/HANDOFF 및 나머지 코드·구성·테스트를 기존 설계 후보에 맞춰 선별 본문 조회, 외부 출처/patch/고지 경계 기록. 모든 blob의 권리 확정으로 확대하지 않으며 미조회 파일은 명시한다. 이후 C 범위 수용, D/E 연결. 신규 제품/시험/운영 변경 없음.
