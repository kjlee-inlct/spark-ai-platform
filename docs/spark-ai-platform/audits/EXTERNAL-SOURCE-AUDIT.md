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


## 2026-12-13 P0.5-1 부분 대조 D — 계승 출처 및 기존 SA 근거 재사용
입력 프로젝트 SHA b9677a1ac523ffe594f70d2769519603d4dfb104, PR #6 Draft, platform-ci 49003978283 SUCCESS. Alzeo 원본 계승 d4d82c196e378133670f1c8825537845974c0ce5, 외부 비교 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 및 프로젝트 입력 SHA의 recursive tree 3개를 직접 조회(truncated=false 확인), blob path/SHA 대조. 이전 상세 SA 분석을 다시 수행하지 않고 실제 동일성 및 대표 줄 근거를 연결한다. 비교 revision의 변경 파일은 신규 채택/port 승인이 아니다.

| 기준선 경로 그룹 | 기준 파일 수 | 프로젝트 동일 blob | 외부 비교 동일 blob | 기준 blob 문자열 SA 발견 | 프로젝트 blob 문자열 SA 발견 |
|---|---:|---:|---:|---:|---:|
| root 4 shell | 4 | 4 | 0 | 4 | 4 |
| lanes/ shell·Python (recursive) | 48 | 47 | 25 | 48 | 48 |
| systemd/ | 27 | 27 | 27 | 27 | 27 |
| dashboard/ shell·Python·template (recursive) | 112 | 112 | 109 | 12 | 12 |
| tools/ | 22 | 22 | 18 | 10 | 10 |
| bench/ | 11 | 11 | 11 | 1 | 1 |
| tests/ | 310 | 308 | 303 | 27 | 28 |
| servers/ shell·Python | 12 | 12 | 12 | 3 | 3 |

집계는 기준선 blob 경로만 대상으로 한다. SHA 문자열 발견은 근거 탐색 지표이지 함수 전수 분석율이 아니다. 프로젝트 변경 3개는 lanes/patch-yarn.py, tests/test_layout.py, tests/test_patch_yarn.py; 기존 P0.3/P0.4의 검증/수정 이력을 보존. 외부 비교의 root 4개, lane 23개(20 installer 및 prepare-lane/run/vllm-lane), dashboard 3개, tools 4개, tests 7개는 기준선과 상이; tests/ 신규 1개는 별도. 이 외부 변경의 소스 도입은 이번 범위 아님.

### R-01 명시 경로와 기존 상세 근거
R-01 명시 소스/시험 경로 22개(디렉터리 및 참고 문서 제외)의 기준선과 프로젝트 blob 22/22 동일, 외부 비교는 15/22 동일(변경: root 4개 및 prepare-lane.sh/run.sh/vllm-lane.sh). 기준 blob 문자열 SA 21/22 발견. 누락 1개 tests/test_sudoers_no_free_args.py를 계승 ref에서 직접 조회: blob f7321680f9652440dfee46de1d0fc73497d89546, L8–10 pathlib/re/unittest, L17 EveryCommandIsExact, L18/24/35 고정 인자·unit·wrapper 검사 선언. 실제 시험 NOT_RUN. 37개 초기 명시 후보 중 Alzeo 6개는 계승/비교/프로젝트 모두 blob 동일. 나머지 기존 근거는 아래 링크 및 대표 줄에서 재사용한다.

| 기존 SA 문서 | 입력 문서 blob | 대표 실제 소스 근거 및 범위 |
|---|---|---|
| [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md) | 766fca877749273f1a84583edaeccd4f0082080a | install.sh 1099–1371/5012–5084/5140–5172; prepare-lane.sh 30–85/251–255; ckpt-fetch.py 227–246 |
| [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md) | 052bc305f877504cec6d07d4aa4718e6420e633f | switch-model.sh 85–122/199–226/289–346; run.sh 120–150; lifecycle.py 654–721 |
| [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md) | 87d48b41b82a58d80fd9f82194a686c715fb9dfb | engine-preflight.sh 41–48/56–97/109–147/152–220; flash-ats-check.sh 19–32 |
| [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md) | eef155e6bdd7d94be363218774ea71ecf4b1b829 | systemd 27개 기존 근거, sudoers-cockpit.template 16–164 (144 명령 행) |
| [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md) | 4932725b4c3b31e10989ef3d4bfbc2aeba13b1b3 | keepalive-proxy.py 988–989/1496–1680/6524–6525/6680–6690 및 10585–10673 |
| [SA-08](source-analysis/SA-08-BENCH-TEST-CI.md) | 7d4460e9237f6139ede414fa21e687b2b879ac78 | tools/ci-local.sh 64–96/122–186/233–285; tests/run_suite.py 49–156; P6 benchmark 상세 미검토 |
| [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md) | 45b56cdb59208c73da45c57ccfccc5b3963f1f9d | dashboard/cockpit.py 3180–3204/9155–9232/9653–9666; lifecycle.py 654–690 |

### R-02 지도 추가 명시 후보 4개
고정 Studio revision 6062680394b43e487a175c55c877350929fad2b6에서 R-02의 D-03 명시 목록 밖 4개 직접 조회. 선언/선별 import 근거.

| 경로 | Blob SHA | 선언 시작 행 | 직접 의존성 후보 |
|---|---|---|---|
| hostinfo.py | 25597ffc87aa8ea5b8a352f4e248d8efd6577c2a | 42 _nvidia_smi_query, 89 _read_cluster_nodes, 108 probe_host, 163 fit_for_recipe | subprocess/psutil/pathlib |
| vitals.py | c45328b8bfada16e54db0249f006029f3b9485ff | 21 _read_smi, 50 _read_system, 61 snapshot, 67 stream_vitals | asyncio/subprocess/psutil |
| db.py | ef8d5936ef28922f2c0fb187d80afc5d59ef6a7b | 12 _connect, 29 init, 226 recipe_snapshot_take, 272 recipe_snapshot_restore, 289 recipes_upsert | sqlite3/json/pathlib |
| sparkrun_service.py | 9fb19dc4dd6baefa325e48bcc5cede2dd9bfd951 | 46 sparkrun_bin, 93 start_update, 185 resolve_recipe_target, 201 canonical_recipe_ref, 222 list_recipes, 463 export_running_recipe | yaml/subprocess/threading/shutil |

### 단계 1 범위 수용 및 잔여
R-01~03 및 D-03 초기 후보 대조 문서 범위: A–C 37개 직접 조회에 D 추가 5개(Studio 4 및 Alzeo 시험 1), 누적 고유 직접 조회 42개. R-01의 22개 경로는 기존 SA/기준 blob과 연결하였고 systemd 및 범주별 tree 대조도 기록하였다. R-02 지도 및 R-03 선별 기존 근거 재조회 기록을 유지한다. 세 원본의 고정 revision, MIT 원문 3건 및 사용자 보고 MIT 허가와 공개 LICENSE 부재 구분, 후보 선언/줄/직접 의존성·권리 조건 및 미확인 사항을 누적하였으므로 단계 1의 비교 근거 수용 DONE. 최초 조사 SHA 미확인, 비교 revision에서 변경된 파일의 도입 감사, 전체 함수/전이 의존성 및 개별 권리/자산/모델, Studio tests/ 범주, Orchestration lib-wait-mem-stable.sh 등 추가 의존성, 실제 허가 원문/권리자 고지는 해결된 것으로 보지 않는다. 단계 2–5의 별도 수용 조건 유지. 제품 소스 복사·수정 및 신규 시험 없음, 운영 NOT_CERTIFIED.
다음 정확한 재개 위치: P0.5-2 SA-10. audits/source-analysis/SA-10-PROVENANCE-LICENSE.md, README.md, SOURCE-PROVENANCE.md, THIRD-PARTY-LICENSES.md, source-inventory.json 및 기준 ref LICENSE/docs/credits.md/docs/licenses.md/images/·pin·의존성 경로를 확인하여 SA-10의 실제 근거, 출처 경계 및 미확인 항목을 누적한다. 추가 부분마다 커밋; 단계 3 이후 별도 체크. 
