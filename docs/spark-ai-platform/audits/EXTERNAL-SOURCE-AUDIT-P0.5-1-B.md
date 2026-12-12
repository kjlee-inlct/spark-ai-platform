# P0.5-1 부분 대조 B

상태: HISTORICAL_RECORD / 원문 보존. 원본 문서 [EXTERNAL-SOURCE-AUDIT.md](EXTERNAL-SOURCE-AUDIT.md), 분할 입력 commit 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob 59fe27c5d18490e9216ee551a53d04e33a13cbf6, 원래 줄 48–73. 아래 본문은 해당 범위 원문이며 현재 지시/최신 판정은 상위 문서를 따른다.

---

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

