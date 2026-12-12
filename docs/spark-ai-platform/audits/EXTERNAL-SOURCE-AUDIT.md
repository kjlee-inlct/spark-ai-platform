# 외부 소스 감사 — P0.5

상태: IN_PROGRESS / SOURCE_ONLY. 기준 프로젝트 SHA: 4bb69b4cd672a5d2a56d2d019c2028a349727109. 선행 [P0.4-8 연구](../research/README.md), [D-03](../research/decisions/SOURCE-REUSE-CANDIDATES.md), [출처](../SOURCE-PROVENANCE.md), [라이선스](../THIRD-PARTY-LICENSES.md).

## 2026-12-13 P0.5-1 후보 대조 A
고정 revision에서 18개 파일 본문을 직접 조회하였다. 아래는 반환 본문에서 확인한 선언 시작 행과 직접 import/의존성 후보이며 전체 함수의 동작·호출 그래프·전이 의존성·파일별 권리 확인은 아니다. 기존 연구의 최초 SHA 미확인 한계는 유지한다. 소스 복사 및 실행 없음.

### Alzeo — 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4
원본: https://github.com/hasso5703/alzeo/tree/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 ; MIT 원문 확인, 개별 예외 미감사.

| 경로 | Blob SHA | 선언/줄 근거 | 직접 의존성 및 후속 확인 |
|---|---|---|---|
| dashboard/lifecycle.py | 39671d1ecb574593fca4513692d44f77fc282439 | 132–467 엔진별 parser 선언, 476 parse_boot_log, 547 derive_state, 654 blocked_reasons | math/re/statistics/datetime; 상태 계약 |
| servers/keepalive-proxy.py | bc2de50ed1c94f623475da4e550037740924ba8d | 641 EngineUnreachable, 672 _lane_active, 703 lane_state, 786 engine_answers, 805 unit_jobs | http.server/http.client/ssl/subprocess/threading; 인증·권한·동시성 |
| lanes/engine-preflight.sh | e0087ccea2029c0754867fb1420b5a9ae82f1f67 | 56 llamacpp_containers, 109 ours_llamacpp, 152 gpu_holders, 184 orphan_gib | 66 lane_registry import, 외부 명령 및 소유권 |
| lanes/flash-ats-check.sh | d9f5e43919383884d2c241ee1a70908f204ae828 | 본문 33개 split-line, 함수 선언 없음 | 외부 명령·ATS 조건 후속 확인 |
| lanes/ckpt-fetch.py | afb117c839171bc4c57dd5426521ee2191b73fbf | 76 complete, 122 download, 175 room, 207 pinned, 227 refs_main | huggingface_hub, hashlib; 모델 약관/고정 revision |
| lanes/gguf-fetch.py | ddf50023085d5a270d2e76b249ca6f20309dcf83 | 119 _TokenOnTheSameHost, 138 download, 176 digest, 200 blob_lock, 212 fetch_one | urllib/fcntl/hashlib; 모델 약관/잠금 |

### Spark Studio — 6062680394b43e487a175c55c877350929fad2b6
원본: https://github.com/TheAwaken1/Spark-Studio/tree/6062680394b43e487a175c55c877350929fad2b6 ; MIT 원문 확인, 개별 예외 미감사.

| 경로 | Blob SHA | 선언/줄 근거 | 직접 의존성 및 후속 확인 |
|---|---|---|---|
| forge.py | ef4442817c5f14d0ded166f18f68f28bec253fd9 | 37 _from_sparkrun_match, 143 _from_registry_recipe, 192 _synth_recipe, 383 forge | yaml/hostinfo/recipe_brain/registry/sparkrun_service |
| registry.py | d6e0dc1bca4713b75500d49dd56be5209b88527a | 45 Recipe, 84 Mod, 120 _git, 137 _clone_or_pull, 157 _commit_full, 172 _parse_recipe_yaml | yaml/subprocess/asyncio; 외부 git·YAML 출처 |
| recipe_guard.py | 9c456d049c6d5433087a1841afff50ec49357f18 | 40 _context_length, 58 lint, 121 snapshot_file, 193 file_snapshot_restore | yaml/pathlib; 파일 변경 경계 |
| oomguard.py | f2481cf3508b61e2f3d4a4fe0dc44043aecbfec5 | 34 protect_self, 57 deprioritize | OS 권한 및 실제 메모리 효과 미검증 |
| recovery.py | 1cef4272cabe854cbb494272448a587ec3d10f4c | 32 clear_finished_runs, 72 clean_containers, 125 reset_registry, 138 wipe_db | db/registry/sparkrun_service/runners/docker_recipe/shutil/subprocess; 삭제·소유권 |
| doctor.py | 153ffa341b0bfc8ab6ee76fb391c364ce7261ada | 35 app_version, 105 _probe_platform, 136 _probe_gpu, 151 _probe_driver | hostinfo/psutil/engine_images/subprocess/socket |

### Orchestration Stack — eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd
원본: https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/tree/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd ; USER_REPORTED_AUTHOR_PERMISSION(MIT), 공개 LICENSE 미발견. 실제 복사/배포 전 허가 및 고지 확인 유지.

| 경로 | Blob SHA | 선언/줄 근거 | 직접 의존성 및 후속 확인 |
|---|---|---|---|
| LiteLLM/gpu_admission.py | f48193f2d928137c92a0fc06654e5b20a6ca614f | 11 AdmissionError, 81 GPUAdmission, 116 acquire, 147 GPULease, 155 _keep_alive, 181 release | asyncio/logging/math/uuid; lease 계약 |
| LiteLLM/gpu_priority_hook.py | 2f814762b92b2ca8da68aad5a20e1a937222e6b8 | 59 _model_max_tokens_caps, 101 priority_tier_name, 156 admission, 183 GPUAdmissionMiddleware | fastapi/redis.asyncio/priority_hook/gpu_admission/litellm.proxy |
| LiteLLM/headroom_hook.py | fda972e86f2284e6998bc7fc659c1bba101c848e | 19 _external_models, 27 ExternalOnlyHeadroomCallback, 30 async_pre_call_hook | headroom.integrations.litellm_callback |
| LiteLLM/complexity_hook.py | ad003d9b8e8bb99fa244f9535eec71f95a4ecd7a | 66 _text_from_content, 84 _extract_prompt, 126 _clamp_temperature, 143 ComplexityResponsesRouter | litellm custom_logger/router_strategy/_logging |
| LiteLLM/priority_hook.py | 3b52405b7531d626eea2a07a1df5bbb7a21ea6e1 | 16 body_priority, 30 PriorityHook, 47 async_pre_call_deployment_hook | litellm CustomLogger/urllib.parse |
| LiteLLM/pin_guard.py | 748c0115bf83bd8216f5543409f0533f6ce5fe43 | 17 read_pin, 29 blocked_reason, 39 PinGuard | litellm CustomLogger; pin 경계 |

## 판정 및 잔여
18개 조회 성공, 선언/import 선별 확인. Alzeo 6개, Studio 6개, Orchestration 6개. 도구 호출 한도로 중단된 추가 batch는 성공으로 집계하지 않는다. D-03의 Studio benchmark/agent/engine 후보 13개, Orchestration launcher/guard/recipe 후보 6개 및 Alzeo installer/lane/unit/diagnostic/bench/tests 범주별 기존 SA 근거 대조가 남았다. 본문별 권리·전이 의존성·자산·모델 및 정확한 수용 범위는 후속 체크리스트에 남긴다. 0/8 유지, 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 


## 2026-12-13 P0.5-1 부분 대조 B — Studio 잔여 명시 후보
입력 프로젝트 SHA 2fe61dde642725688bc703e3a233a7d4a6d115ba, PR #6, platform-ci 49003260572 SUCCESS. 원본 Studio 고정 revision 6062680394b43e487a175c55c877350929fad2b6. 13개 파일 본문 직접 조회 성공. 아래 선언 시작 행 및 선별 직접 import는 소스 관측이며 전체 동작이나 전이 의존성 검증은 아니다. 13개 반환 본문에서 SPDX-License/copyright/licensed under 문자열 검색 결과 없음; 파일별 예외 부재의 증명은 아니다.

| 경로 | Blob SHA | 선언 시작 행 | 직접 의존성 후보 및 확인 경계 |
|---|---|---|---|
| bench.py | 83355cdf6e69645d25543cddce19173bd4247f83 | 22 _stream_once, 85 concurrency_sweep, 127 benchmark | httpx/asyncio; workload 및 측정 조건 |
| benchy.py | 9a7d49982b240055ed6f6c068aad959d7a6bd5aa | 21 _resolve_binary, 28 available, 45 run | asyncio/shutil/tempfile; 외부 binary 출처 |
| tooleval.py | a3659ca27b7816bdcf6f256bb6c4460e00b92644 | 111 _norm_args, 139 _expect_tool, 154 _expect_no_tool, 163 _expect_json, 340 _write_report | httpx/db; 평가 데이터 권리 |
| taskbench.py | f002ec17970aa94f7ecb464e624450507e043233 | 46 create_app, 50 start_server, 71 User, 87 first_ten_sha256 | psutil/agentlab/db/subprocess; fixture·실행 경계 |
| agents.py | d73223a4f09c68549261da63eb4dbb8be3a8e75f | 261 _build_prompt, 307 claude_available, 316 codex_available, 336 _spawn, 390 ask_claude, 409 ask_codex | registry/asyncio/subprocess; CLI 약관 및 격리 |
| recipe_brain.py | 67b24c4ad87d55996b5886a3431d6d456ef7d800 | 51 detect_quant, 82 detect_family, 371 synthesize_recipe, 569 capabilities_for, 590 apply_perf_defaults | registry/re; 모델·recipe 출처 |
| agentlab.py | 3bdcfc91e7b936cd2dd3f234abab5b7d79833e1c | 80 PendingWriteConflict, 97 summarize, 111 SummarizeTests, 150 TodoStore | httpx/yaml/db/vitals/subprocess; 문자열 내 예제 선언과 실제 모듈 선언 구분 필요, 격리·파일 변경 |
| server.py | 0c79b978202f13e216a42eb00d53d4166e4c2152 | 93 _origin_matches_request, 115 _reject_cross_site_writes, 150 Recipe, 162 StartReq, 221 _normalize_raw_cmd | fastapi/CORS/StreamingResponse; 인증·권한·전체 import 후속 |
| runners.py | 23585a37785ffaaf291061fd02d0def14c40d9b0 | 63 _resolve, 110 engine_available, 119 EngineMissing, 128 MemoryTooTight, 133 _free_port | subprocess/signal/socket/selectors/threading; 소유권·전체 import 후속 |
| docker_recipe.py | 4dd7e5a602ca44b32bba41fc9f481e631a9e5d48 | 31 is_registry_shaped, 42 _normalize_for_runner, 88 _yaml_path_for, 128 prepare_run | yaml/socket/hashlib; recipe·container 경계 |
| engine_images.py | ba97823ac30f5503637dfc1b011c2c209e6f47d9 | 47 validate_build_flags, 74 _docker, 85 list_images, 115 probe_image | subprocess/shlex; 이미지 및 package 약관 |
| recommend.py | fbc83c7cb3d13a387151535fa3a5b7673390cd5e | 47 _parse_size, 70 _est_weight_gb, 82 _bench_tps_by_model, 184 _speed_score, 201 _quality_score | db/hostinfo/models/recipe_brain/registry/forge; 수치·모델 권리 |
| hermes_terminal.py | 927860caff536f6d8f8c8ee21240e9c014933957 | 33 PtyUnavailableError, 37 PtyBridge, 51 spawn, 76 read, 94 write, 120 close | agentlab/pty/termios/sqlite3/signal; terminal 권한 |

### 부분 체크포인트 재개 규칙 (사용자 지시)
단계 내부 파일 묶음이 많으면 각 부분 조회/분석 종료 시 실제 조회 파일·revision/blob·관측 범위·미확인 항목·다음 정확한 파일 목록을 이 감사 문서에 누적하고 task.md/계획/CURRENT/상태/세션 로그를 동일 커밋으로 갱신한다. 부분 완료를 상위 체크박스 완료로 승격하지 않는다. 기존 근거를 삭제하지 않고 새 세션은 최신 원격 head/CI와 이 목록에서 재개한다. 별도 신규 Task를 생성하지 않는다.

### 누적 상태 및 다음 정확한 재개 위치
31개 고유 파일 직접 조회 (Alzeo 6, Studio 19, Orchestration 6). Studio D-03 명시 후보 19/19 선언/선별 import 조회 완료; 파일별 권리 및 전이 의존성은 미완료. 다음 Orchestration 6개: llama-swap/scripts/launch-vllm-auto.sh, llama-swap/scripts/guard-large-model.sh, llama-swap/scripts/guard-flashnext-memory.sh, scripts/recipe_tool.py, scripts/recipe.sh, scripts/pin-model.sh. 이후 Alzeo installer/lane/systemd/diagnostic/bench/tests 기존 SA 근거 대조. 0/8 유지. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


## 2026-12-13 P0.5-1 부분 대조 C — Orchestration 잔여 명시 후보
입력 프로젝트 SHA e00de22205d5b904e0147253ef7e774ecccddd0f, PR #6 Draft, platform-ci 49003725910 SUCCESS. 원본 고정 revision eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. 6개 파일 본문 직접 조회 성공. 선언 시작 행과 선별 명령/직접 import를 기록한다. 6개 반환 본문에서 SPDX-License/copyright/licensed under 문자열 검색 결과 없음; 개별 권리 예외 부재의 증명은 아니다. 사용자 보고 MIT 개별 허가 정책 및 실제 복사/배포 전 원문·고지 확인 유지.

| 경로 | Blob SHA | 선언/줄 근거 | 직접 의존성 및 확인 경계 |
|---|---|---|---|
| llama-swap/scripts/launch-vllm-auto.sh | 59fc57b56de991d621ef7a046221bd71f2273620 | 84 메모리 안정화 helper source, 123 extract, 173 compute_gmem, 174–180 meminfo | lib-wait-mem-stable.sh, awk/sed/find, Docker; 메모리 추정 및 실행 인자 안전성 |
| llama-swap/scripts/guard-large-model.sh | 531d51f4b07d970850c44b638f91d9332a16d0e0 | 11–13 flock/meminfo, 30 stop_owned, 39 cleanup, 49 docker run, 58 watcher loop | flock/awk/Docker/kill; CID 및 실제 소유권·정리 안전성 |
| llama-swap/scripts/guard-flashnext-memory.sh | 5d5faddb908e014a94f3a12edf96c48b42eeaea2 | 9 check_memory, 15 main, 17–18 flock, 24 MemAvailable | flock/awk; 전역 잠금 경계와 실행 수명 |
| scripts/recipe_tool.py | 814b1bf46c471aed36862f85a9b45036e7b7587c | 96 preview_or_apply, 159 build_block_from_sparkrun, 268 Docker argv 구성, 284 apply_stack, 315 cmd_import_sparkrun, 352 디스크 저장/별도 활성화 안내 | ruamel.yaml/argparse/tempfile/shlex/shutil; 입력 검증·저장·활성화 및 SparkRun 출처 |
| scripts/recipe.sh | cdde30e5bca8af82317b2975f7da35f869fae57f | 8 exec python3 recipe_tool.py | Python 및 동일 경로 helper; 명령 전달 |
| scripts/pin-model.sh | e725327822f410db0f4862137686ba363f1b5b17 | 본문 조회 13 split-lines, 선택 선언/명령 패턴 미검출 | 실제 pin 저장/읽기 흐름 후속 확인; 안전 동작 추정 금지 |

### 누적 상태 및 다음 정확한 재개 위치
37개 고유 명시 후보 본문 조회 (Alzeo 6, Studio 19, Orchestration 12); 명시 목록 37/37, 선별 선언/직접 의존성 관측 범위. 전체 함수·전이 의존성·파일별 권리·자산·모델 감사 미완료. P0.5-1 다음은 Alzeo 범주별 기존 근거 대조: audits/source-analysis/README.md에서 SA-01/02/04/05/08/09 실제 파일명과 기준 SHA 확인, installer/Lane/systemd/diagnostic/bench/tests 관련 근거 및 R-01의 비교 revision을 구분하여 연결. 이후 R-01~03/D-03의 누락 및 단계 1 수용 조건 재대조. 신규 하위 Task 없음. 0/8 유지, 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.
