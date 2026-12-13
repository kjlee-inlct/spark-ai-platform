# P0.5-4 C2b — 테스트·Launcher·Recipe 및 Orchestration 정적 범위 수용

2026-12-13 P0.5-4 C2b: 입력 2b9575a39e143544cd2f78deb468cba0062a23f4, platform-ci 49115799843 SUCCESS, PR #6 Draft. 테스트/launcher/recipe/benchmark 11개 본문 및 blob 11/11 대조, 누적 31/120 선별 본문. myllmbox 외부 recipe 명시 출처 및 spark-arena-cli v0.1.0 추가 D/E 연결. C 정적 선별 범위 DONE_WITH_LIMITATIONS, 미조회 89개와 권리 보류 명시. 다음 D 외부 Engine/패키지/컨테이너. 3/8 유지, 제품/시험/운영 변경 없음.

[C1](EXTERNAL-SOURCE-AUDIT-P0.5-4-C1.md), [C2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2a.md), [고정 인벤토리](orchestration-inventory-C1.json). 원본 eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. 이번 11개 본문 직접 조회 후 inventory blob 11/11 일치 확인. 출처/권리/외부 의존성 문자열 선별 조사, 테스트 실행이나 코드 유사성 검사 아님.

| 파일 | blob | 줄 수(split) | 조사 경계 |
|---|---|---:|---|
| [tests/test_gpu_admission.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/tests/test_gpu_admission.py) | 427a02ba4e6ad09a42d7c919e3f756ca3a00ec52 | 223 | 실제 disposable Redis 필요; redis Python API |
| [tests/test_gpu_priority_hook.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/tests/test_gpu_priority_hook.py) | 41cad49bc99f13c0f947003174d2df696de19dbb | 239 | lifecycle mock 및 LiteLLM proxy app import |
| [tests/test_priority_integration.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/tests/test_priority_integration.py) | ffabc185016a5f4544a675f1dfa7ee1718cbc00d | 147 | 실제 disposable Redis 및 simulated ASGI, GPU 시험 아님 |
| [tests/test_recipe_tool.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/tests/test_recipe_tool.py) | 9ec9e2fe57256311837cc42b827b74ea6d380ade | 130 | 독립 recipe import 시험, unittest/mock/tempfile |
| [tests/test_zonos_fmt.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/tests/test_zonos_fmt.py) | ee30e78f9e23c9d7c304c3e2388905ad732ae8ab | 483 | HTTPX/pytest unit tests |
| [llama-swap/scripts/launch-vllm-auto.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-vllm-auto.sh) | 59fc57b56de991d621ef7a046221bd71f2273620 | 318 | GB10 메모리 추정/launcher; 내부 helper |
| [llama-swap/scripts/launch-qwen4-35b-a3b-nvfp4-dflash2.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-qwen4-35b-a3b-nvfp4-dflash2.sh) | 7b2900ca7cef1c659c6ad52926b3383cae13c6c3 | 60 | 명시적 외부 recipe 파생, 별도 원문 확인 필요 |
| [llama-swap/scripts/lib-wait-mem-stable.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/lib-wait-mem-stable.sh) | b3e44071bfb213f6de0a57686b25654d89101c35 | 66 | 메모리 회수 안정화 helper |
| [recipes/DeepSeek-V4-Flash-IQ2XXS-DS4.yaml](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/recipes/DeepSeek-V4-Flash-IQ2XXS-DS4.yaml) | a77e087876e8da9385e200cdda914ae046bb4312 | 10 | 내부 config export, 환경 endpoint 채택 금지 |
| [recipes/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-Q4_K_M.yaml](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/recipes/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-Q4_K_M.yaml) | d813fbcda7c0f9969dd2a8d169a2a15db5bcf134 | 25 | 내부 config export, 모델 권리 E |
| [benchmark-models.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/benchmark-models.sh) | 4745ab0f8599d1c547e5ad3c325e81d83294b77c | 2558 | llama-benchy/gum/spark-arena-cli/tool-eval-bench 참조 |

## 중요 발견 및 D/E 연결
- launch-qwen4-35b-a3b-nvfp4-dflash2.sh L3은 github.com/myllmbox/qwen4-35B-A3B-recipe의 recipe.yaml 및 README image digest를 명시. L4–10 weights/drafter와 원 recipe 대비 변경을 설명. 개발자 MIT 허가만으로 외부 recipe/image 재사용을 승인할 수 없다. 별도 공식 ref/LICENSE 및 recipe 고지 확인 대상(D/E). 실제 적용된 image/weights 및 파생 범위 미검증. 원본 launcher 자체도 채택 보류.
- benchmark-models.sh L5 llama-benchy(B3d2), L345 charmbracelet/gum, L1417/1560 spark-arena/spark-arena-cli v0.1.0 release asset, L2187 SeraphimSerapis/tool-eval-bench git 설치 참조. 도구의 권리 D, scenario/benchmark DB 권리 E. 버전 태그 및 URL만으로 binary hash/권리 검증 완료 처리 금지.
- 실제 Redis 필요 테스트와 mock/unit tests를 구분한다. 기존 test source는 기술 후보이며 신규 fixture나 운영 Redis 시험이 아니다. 이번에는 테스트 실행 없음; 기존 원 개발자의 실행 결과를 본 프로젝트 PASS로 승격하지 않는다.
- 두 exported recipe는 내부 config.yaml 출처를 명시한다. 사용자 환경 endpoint, 모델 경로, runtime command를 그대로 신규 기본값으로 채택하지 않는다. 실제 모델/weights와 recipe 원본 권리 E.

## C 정적 범위 수용
C1 10개(README/VERSION 포함), C2a 10개, C2b 11개 고유 본문 관측 경로를 C1 inventory와 대조했다. 전체 120개 blob 경로 인벤토리, 31개 선별 본문, 89개 미조회. 전체 파일 저작권 또는 모든 출처를 검증했다는 의미가 아니다. 정적 우선 후보 조사 범위 DONE_WITH_LIMITATIONS. 사용자 보고 MIT 허가(USER_REPORTED_AUTHOR_PERMISSION)는 개발자 소유 부분에 한해 후보 근거이며 실제 권리자/승인 원문 미검증. 외부 recipe, runtime patch, binary, dataset 및 모델 권리는 별도. 미조회 파일은 실제 채택 전 조사. C1 JSON은 당시 상태 그대로 유지.

### 미조회 경로 (고정 인벤토리 기준)
- `.env.sample`
- `.github/workflows/auto-build-spark.yml`
- `.github/workflows/docker-publish.yml`
- `.github/workflows/sonarqube.yml`
- `.gitignore`
- `CHANGELOG.md`
- `LiteLLM/HEADROOM.md`
- `LiteLLM/logging.yaml`
- `LiteLLM/pin/pinned_model.txt`
- `LiteLLM/router.json`
- `MODEL-CLEANUP-PLAN.md`
- `QWEN38-UNCENSORED-SETUP.md`
- `SSD-DEEPSEEK-SETUP.md`
- `TUTORIAL.md`
- `build_and_push.sh`
- `combine.py`
- `data/benchmarks.sqlite`
- `dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama.code-workspace`
- `docker-compose.yml.sample`
- `docs/CLAUDE-reference.md`
- `docs/GLM-5.3-FLASH-RAM-REQUIREMENTS.md`
- `docs/GLM-5.3-FLASH-RECIPE.md`
- `docs/GLM-5.3-flash-benchmark-results-v2.md`
- `docs/GLM-5.3-flash-benchmark-results.md`
- `docs/LOCAL-MEDIA-ROUTING.md`
- `docs/PRIORITY.md`
- `docs/QWEN38-FLASHNEXT-HIBANA.md`
- `docs/QWEN38-FP8-GB10.md`
- `docs/TUTORIAL-PRIORITY-GB10.md`
- `download_models.sh`
- `ds4-0731-container/Dockerfile`
- `ds4-0731-container/base-image.txt`
- `ds4-0731-container/build.json`
- `llama-swap/config.yaml.sample`
- `llama-swap/scripts/guard-flashnext-memory.sh`
- `llama-swap/scripts/guard-large-model.sh`
- `llama-swap/scripts/launch-deepseek-0731.sh`
- `llama-swap/scripts/launch-glm53-flash.sh`
- `llama-swap/scripts/launch-qwen35-122b-hybrid.sh`
- `llama-swap/scripts/launch-qwen35-122b.sh`
- `llama-swap/scripts/launch-qwen38-dflash2.sh`
- `llama-swap/scripts/launch-qwen38-hibana.sh`
- `llama-swap/scripts/launch-qwen38-huihui-fp8.sh`
- `llama-swap/scripts/launch-qwen38-ssd.sh`
- `llama-swap/scripts/launch-qwen38-uncensored-dflash2.sh`
- `llama-swap/scripts/launch-qwen4-35b-a3b-fp8.sh`
- `llama-swap/scripts/run-bench-all.sh`
- `mamba_vllm.Dockerfile`
- `ollama/ollama.Dockerfile`
- `overnight-qwen38-benchmark.sh`
- `overnight.sh`
- `parse_metrics.py`
- `parse_results.py`
- `ram_watcher.sh`
- `scripts/backup-litellm-db.sh`
- `scripts/create-priority-keys.sh`
- `scripts/ds4-mem-watchdog.sh`
- `scripts/pin-model.sh`
- `scripts/recipe.sh`
- `scripts/refresh-openrouter-aliases.py`
- `scripts/revert-default-alias.sh`
- `scripts/start-ds4-deepseek.sh`
- `scripts/test-priority.sh`
- `scripts/test_priority.py`
- `scripts/update-vllm-upstream.sh`
- `scripts/validate-priority.sh`
- `setup-dflash-pq.sh`
- `setup/README.md`
- `setup/check-model-sync.py`
- `setup/download-deepseek-0731.py`
- `setup/download-models.sh`
- `setup/download-qwen38-uncensored.py`
- `setup/rewrite-registry.sh`
- `setup/setup-deepseek-0731.sh`
- `setup/setup-flashnext.sh`
- `setup/setup.sh`
- `test-all-models.sh`
- `test-model.sh`
- `tests/smoke_model_api.py`
- `tests/smoke_qwen38_uncensored.py`
- `tests/test_anthropic_header_strip.py`
- `tests/test_gpu_lease_renewal.py`
- `tests/test_large_model_guard.py`
- `tests/test_priority_hook.py`
- `tests/test_priority_probe.py`
- `tests/test_qwen38_huihui_fp8.py`
- `tests/test_qwen4_nvfp4_launcher.py`
- `vllm/hibana-flashnext/compose.yaml`
- `vllm/kolibri/Dockerfile`

## 다음
D: 단계 3의 기존 공식 source pin/notice를 재사용하고 C에서 확인된 추가 외부 참조, 실제 image/패키지/asset 권리 경계를 정리한다. E: recipe/model/tokenizer/benchmark 데이터와 비코드 자산. P0.5-4 전체 IN_PROGRESS, 3/8 유지. 신규 복사·설치·시험·운영 변경 없음.
