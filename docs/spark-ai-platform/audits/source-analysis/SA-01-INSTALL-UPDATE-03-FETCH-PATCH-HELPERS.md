# SA-01 — 공통 Shell·Fetch·Patch Helper

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-01](SA-01-INSTALL-UPDATE.md), 분할 입력 commit daebf153fee8672aeb5c42922d8f9c9b6feb4397, 원본 blob 766fca877749273f1a84583edaeccd4f0082080a, 원래 줄 219–332. 현재 수용 판정은 대표 문서를 따른다. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 문서의 범위이며 전체 순서는 대표 인덱스에서 확인한다.

---

## 2026-12-12 / P0.4-1 보완 D1: 공통 Shell Helper 내부 경계
입력 154616739c9f13f6aa0aa501674f5398d8198a52, CI 48932661517 SUCCESS. 직전 세션의 미커밋 실제 소스 조회 및 이번 재조회 결과를 누적한다. C2의 주요 함수 근거 보존. P0.4-1만 수행.

### lanes/lanes.sh (d75c47ba8ab76d76bab06bbda481a70a25d92814, 1425줄)
| 줄 / 함수 그룹 | 입력, 실제 처리 및 실패 경계 |
|---|---|
| 24-31 ckpt_fetch_user; 36-59 source 초기화 | Docker SecurityOptions rootless이면 0:0, 오류/그 외 host UID:GID. proxy 설정 존재 시 loopback NO_PROXY 추가. memory class override 64/128만 허용, boxmem.py 위임. context 및 실제 mapping 인증 아님. |
| 68-246 text_lane_note/last/migrate/back/home/ready/give_back | 4개 허용 text unit, 현재/이전/SGLang 기록을 개별 파일에 직접 씀. legacy image/video/kolibri link 최대 4단계 탐색 및 mtime migration. enabled/기록/파일 존재 및 prepared 기준으로 복귀 후보 선택, 준비된 후보 없으면 안내 후 성공 반환, 있으면 sudo enable(실제 start 별도). |
| 261-289 bolt_ready/text_lane_prepared | unit 형식/image inspect, Flash token map 존재 또는 draft cache, repo/rev의 checkpoint 존재. 서비스 health/identity, hash 검증 아님. |
| 298-359 unit_put_waits/unit_checkpoint_rev/unit_put | PENDING_FORCE 우선, old empty/unknown-only 및 new needs이면 pending. old unknown+known missing 혼합은 보류 조건에 해당하지 않음. 동일 내용 clear, 변경 시 clear가 sudo install보다 앞섬; dependency/comment-only 비교의 grep/cat 오류를 빈 결과로 합침, install 후 이전 mtime 복구 실패 반환. 보호 정책 REUSE 후보, multi-file 상태 및 실패 복구 REFACTOR 후보. |
| 364-532 docker_probe/unit_path_needs/unit_needs | Docker timeout, unreadable unit은 문자열 출력+rc0; HF cache 접근 오류 unknown, digest/tag inspect 실패 뒤 Docker info로 missing/unknown 분리; model/draft/path/checkpoint index, table bind copy 크기/대체 blob, inline preflight, --mount source 및 view broken symlink 탐색. 파싱 대상 없는 경우/grep 오류/일부 find 오류가 빈 출력 가능. 출력은 관측된 needs 목록이지 전체 admission 증명 아님. |
| 533-550 pending_put/says/clear | 고정 tmp copy/mv, needs/base 별도 갱신, base hash 오류 허용; Flash launcher pending이 있으면 unit clear 생략. 기존 SA05-F10 참조. |
| 564-596 patch_served_checkpoint | 27b 1M flag에 따라 YaRN 적용 또는 restore, arete/daisyrose KV patch, 마지막 chat template patch. 각 실패 die. 앞 단계 성공 후 뒤 단계 실패는 전체 rollback 없음. 실제 patch 구현은 D2 이후. |
| 600-654 lane_serving/stopped/serves_older/stale_since/beside_port_moved | 고정 18개 GPU lane 중 처음 active/activating/reloading 반환. stopped는 deactivating 최대90초 대기, inactive:success 또는 failed:signal/timeout+Restart always, timestamp>0 확인. mtime 비교와 active state로 old generation 추정, stat/조회 실패와 false 구분 제한. port 변경 active restart, 실패 안내. |
| 661-672,718-787 image prune/pin/unpin | C2의 실제 installed unit/ancestor/tag 보호 기록 유지. Docker 실패/참조 미확인을 별도 상태로 보완 필요. |
| 683-711 flash_token_map | 이름 token-map-<size>.pt가 nonempty면 repo/revision/hash 확인 없이 reuse. ref 해석 후 snapshot 부재면 skip 성공. Docker --rm --init, HF 및 CONFIG writable, repo RO, optional corpus. map 구축 실패 반환. build-token-map.py 내부 후속. |
| 789-808 flash_cannot_start/engine_image | ATS helper rc1+nonempty 사유만 차단 사유로 인식, 기타 반환은 false. engine image는 SGLang command 직전 줄 추출. 실제 ATS/helper 별도 검토. |
| 810-886 ckpt_cached/ckpt_served/ckpt_snap_cached/unit_hf_cache | refs/<rev> 또는 snapshot, index weight_map 존재, diffusion allow 및 shard 열거, 일부 model의 추가 파일, exists()만 검사. JSON 오류는 false; ref read는 try 앞에 위치. H3 allow는 installer 문자열 추출. HF cache 첫 mount regex 추출. |
| 891-982 context/variant/encoder/draft | llama.cpp context/slots 추출, Unsloth/Qwen4 variant 및 size를 소스/unit 문자열로 추정, 일부 정보 부재 시 default/0. H3 encoder는 후보 3개 중 index shard 존재 하나면 성공. draft는 config+하나 이상의 safetensors 존재 확인. |
| 963-1049 existing/free_gb_at/video_first_start_caches/runtime_room_gb/ckpt_room_gb/room_per_disk | 기존 부모 경로, df 값, du apparent size, wheel marker+git HEAD, cache 용량 estimate, device별 합산. 누락 free는 0으로 차단하는 room_per_disk, 용량 estimate 및 mount 상태와 실제 예약은 별개. |
| 1063-1217 docker session/relaunch/grant | 허용 signal ignore 복원, account/current group 차이, sg/env/setsid 및 /proc environment 확인, argv/특정 env 문자 제한, nested sg exec. Docker socket permission 오류와 group 확인 후 DOCKER_GRANT=no 거부 또는 sudo usermod -aG docker, 확인/재실행. 실패 후 group 변경은 남을 수 있음. |
| 1223-1249 snap/toolkit/engine diagnostics | DockerRootDir/runtimes 경로, dpkg query, context endpoint 출력. 일부 오류 empty/?; diagnostic은 운영 승인 증명 아님. |
| 1263-1299 host_packages | 세션 환경 marker 1회 시도, sudo ticket/tty 검사, apt-get install lock timeout, sudo 환경 거부 fallback, lock/권한 분류, apt update 후 install 재시도. 실패 전 설치/업데이트 변경은 유지될 수 있음. |
| 1310-1403 run_mark/forget_run_mark/runs_beside | PID+proc start time JSON tmp/replace, stale marker 삭제; 부모 chain 제외, 같은 UID/HOME의 switch/prepare 및 install --prepare 감지. /proc/JSON 오류 skip, 전체 Python 오류 true 처리. marker 생성 실패도 성공 반환. 상호 배제 lock 아님. |
| 1406-1424 unmounted_disk_of/lane_ip_deny | realpath -m, fstab mount prefix와 mountpoint 검사, fstab 읽기 오류는 빈 결과 가능. loopback bind에 any deny 반환, 기타 빈 값. 실제 systemd 정책 적용은 unit 분석과 결합. |

### 추가 공통 helper
- lanes/sglang-lane.sh (2168737865e247b8d1fe946211b8799081131cc7):22-39 vLLM helper source 및 preflight/secrets 복사, shared start file 후 YAML 생성; 47-55 start.sh/.py 각각 고정 .new→mv, 실패 시 해당 .new 삭제/거부. 두 파일 단일 transaction 아님. 61-72 이름 container rm 실패 무시, tag/cache 삭제(필요 시 sudo), checkpoint 보존.
- lanes/llamacpp-lane.sh (ba299950062bf26e24872190610983a634eb3315):25-45 blob/path 및 size 기반 missing; 51-56 host Python gguf-fetch/HF token; 64-72 template options/env 분리 후 patch; 77-83 공통 file checker 복사; 88-104 container 제거/tag 정리/installed unit grep 기반 공유 checker 보존 및 model 유지. C2의 vllm-lane.sh/tensorfold-lane.sh 근거와 연결.
- lanes/engine-secrets.sh (4e25f3b2afcd10fae1037b08633761e22f3303be):10-27 set -euo pipefail, api-key 읽기, empty/quote/backslash/control 거부, 동일 YAML chmod600, 그 외 umask077 고정 .engine-secrets.yaml.tmp 후 mv. 기존 tmp 파일/symlink/동시 writer 및 디렉터리 소유권 검증은 이 함수에서 확인되지 않음. SA05-F01 기존 후보 근거.

D1은 공통 Shell 함수의 주요 동작 범위 기록이다. 호출자 전수 및 각 외부 helper 내부, 동적 fixture 검증은 미완료. 실제 설치/권한 부여/서비스/삭제/다운로드 NOT_RUN.

## 2026-12-12 / P0.4-1 보완 D2: Checkpoint Fetch 및 진행률 Helper
입력 ddaee8e7a4ab4745c149c9e0d59d0bc5a483a1b5, CI 48940154074 SUCCESS. 3개 파일 전체 본문 정적 조회, 직접 호출자 선별 및 기존 fixture 목록 확인. 기존 분석과 연결하며 위험 등록부/다른 단계/제품 변경은 하지 않는다.

### ckpt-fetch.py (afb117c839171bc4c57dd5426521ee2191b73fbf, 292줄)
| 함수/줄 | 처리 및 실패 경계 |
|---|---|
| 53-67 progress/reporting | 인접 hf-progress.py 동적 import, 초기 예외는 nullcontext. 진행률은 fetch 권한/성공 판단 아님. |
| 70-119 allowed/complete | allow pattern, index shard 존재, index 없는 split의 전체 part 존재, diffusion model_index/config 및 특수 unindexed 파일 검사. index JSON 오류 false. index 없으면 최소 weight 하나 존재. 존재 검사이지 전체 manifest/hash/경로 containment 증명 아님. |
| 122-150 download/whole_here | snapshot_download, CDN 크기 오류 문자열과 Xet disable 조건에 한해 Xet 임시 활성 및 finally 복원. offline-first local_files_only + complete, 예외는 None. |
| 153-204 left_to_fetch/disk_left/room | Hub metadata timeout20 및 revision blob byte 추정, 5%/최대1GB 여유, statvfs 또는 caller GiB. metadata 불가 시 caller free와 repo 전체 blob 크기 기반 fallback. free=0/empty 동일 취급, free 미제공 및 metadata 불가면 검사 생략; disk unknown도 허용 가능. 실제 예약 아님. |
| 207-224 pinned | 선택적 PATH=SHA256 검증, lowercase64, 존재 및 streaming SHA256, 불일치 거부. rel containment/부모 symlink는 여기서 확인하지 않음. 전체 파일에 자동 적용되지 않음. |
| 227-246 refs_main | pin은 요청 rev와 반환 snapshot SHA 일치 시에만 갱신, fill은 기존 40hex ref 보존, mode 없음은 변경 없음. direct open(w), lock/atomic replace/기존 ref target 검증 없음. |
| 249-287 main | repo/rev/allow/옵션 parsing → offline-first → room → 최대5회 download(10초 간격) → 선택적 hash → refs/main → path 출력. online download 성공 뒤 complete 재호출 없음. snapshot_download 내부 검증 계약과 별개. 이미 내려받은 파일은 후속 hash/ref 실패 시 남음. |

### gguf-fetch.py (ddf50023085d5a270d2e76b249ca6f20309dcf83, 315줄)
| 함수/줄 | 처리 및 실패 경계 |
|---|---|
| 47-69,278-289 spec/main validation | owner/name, full40 commit, relative path components(absolute/empty/dot/dotdot 거부), SHA256 또는 git blob OID, positive size. 중복 dest와 상충 digest/size, resolved parent containment는 별도 확인 없음. |
| 72-96 repo_dir/whole/link | Hub cache 구조, existing blob은 isfile+size만 확인, relative symlink를 PID tmp 생성 및 os.replace. 개별 link atomic, snapshot 전체 atomic 아님. |
| 99-135 free_bytes/partial/url/redirect | statvfs, partial 오류 0, HF_ENDPOINT 또는 기본 HTTPS; 최초 request에 token 전달. redirect는 scheme/hostname/port 동일한 경우만 token 복사. 기존 SA01-F10 credential boundary 유지. |
| 138-173 download | Range resume, 200이면 overwrite, 206이면 append, 416은 반환 후 size 검사, oversize part 삭제/재시작, 401/403/404 즉시 거부. 응답 Content-Range 자체 검증은 없음; 최종 size/hash 보호가 신규 다운로드에 적용. |
| 176-248 digest/git_oid/blob_lock/fetch_one | repo+digest 단위 flock(명시적 timeout 없음), lock 안에서 existing size 재확인, incomplete 다운로드 최대5회, exact size, SHA256 또는 git blob SHA1 검사, mismatch part 제거, chmod644 및 replace. 기존 blob은 hash 재검사 없음. 기존 cache의 소유권/symlink/다른 mutation 주체가 같은 lock을 준수하는지 별도 검증 필요. |
| 251-310 reporting/main | optional progress thread, todo size 검사, HF_HUB_OFFLINE이면 missing 거부, digest별 missing byte 합계와 free 검사 후 순차 fetch. 마지막에 각 file size 확인 및 link. 같은 snapshot의 다중 파일 link 중단/경쟁 시 일부 link만 적용될 수 있음. |

### hf-progress.py (daae721fc4f880bb3fea953aa27ebe81686a4369, 148줄)
25-43 Hub metadata LFS sha256/git blob ID 중복 제거 및 unsized count. 45-73 blob bytes 및 최신 mtime incomplete 하나를 선택해 size로 cap, 조회 실패는 0/skip. 76-110 decimal GB/MB/s, byte percent/ETA, daemon watcher 예외 안내. 117-147 HfApi model_info/allow filter/metadata; thread 종료 stop 및 join5초. reporting metadata 호출에는 명시 timeout 인자가 없음(라이브러리 기본값 의존). 100% byte count는 hash, snapshot link, 모든 unsized 파일, 다운로드 완료/승인 증거가 아니다. progress 실패가 다운로드 자체를 막지 않는 설계는 조건부 REUSE.

### 직접 호출자 및 mutation 경계 (선별 조회)
| 호출자 / blob | 줄 | 전달 및 변경 범위 |
|---|---|---|
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 3082-3096 | dl_fetch, script 존재 확인, optional progress RO, writable HF, container token env, refs-main fill. |
| switch-model.sh / 2bc44c0102b505e117d60dc056b3b7416575848f | 231,458,711,858,1180-1182,1420,1539-1544,1715,1850,1984,2156,2602 | Kolibri/Nemotron/Flash-Local/Ornith/27b 및 Flash/기타 text container fetch, Image/Video/H3 venv fetch, offline-first. 일부 need/free, pin/fill/allow. 978/1615/2298은 Unsloth/Transcribe/TensorFold installer --fetch 위임. 106-110 fetched exit 이전까지 실제 cache/ref 변경 가능. |
| lanes/prepare-lane.sh / a788acea32b383f0d2af3d0e6ec357466a3862dd | 251-255 | draft fetch, --rm --init --network host, ckpt_fetch_user, token env, writable cache, fill, 실패 die. |
| lanes/vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a | 339-352 | common fetch: --rm --network host, user mapping, RO scripts, writable HF, optional refs/sha256/allow, offline-first. 이 호출에는 --init 없음. |
| lanes/llamacpp-lane.sh / ba299950062bf26e24872190610983a634eb3315; tensorfold-lane.sh / 4d1eb15a7150aca97403fdeea413c456ddee2949 | 51-56;78-83 | host python3 -I, HF_TOKEN export, gguf-fetch. |
| lanes/install-image.sh / d1031bd5b9389fd3beb809d38b54abe897eb2a72; install-image-h3.sh / 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4; install-video.sh / d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a | 479-481;458-463;460-463 | venv, HF_HOME, timeout30, Xet disabled, pin, H3/Video allow, H3 encoder offline-first; video prepare skips main checkpoint. |
| lanes/install-clipstral.sh / 561f3c13cc5486bb9e998b8f0cf2c20b6a84a5c5; install-embeddings.sh / b90e91373066a6b18764596017aa3cafad864c2b; install-ocr.sh / a43d430eeb737d4f6c5621d5261f6c4d772ebe2f | 159-163;159-163;199-202 | host python3 -I, pinned file list, gguf-fetch; failure die. |

### 신규 상세 소스 후보
- SA01-F15 (OBSERVED_SOURCE): ckpt-fetch.py:227-246 refs/main 직접 쓰기 및 gguf-fetch.py:84-96,305-309 개별 snapshot link 변경. Blob lock과 revision 전체 promotion/rollback을 구별한다. 동시 pin/fill, interruption, 기존 valid ref/target missing, 여러 link 중간 실패, 동일 dest 상충 spec fixture 필요. 기존 full commit pin 및 per-blob lock/atomic replace 보호 보존. 실제 경합 NOT_RUN.
- SA04-F11 (OBSERVED_SOURCE): ckpt-fetch.py:175-204 및 gguf-fetch.py:292-301, hf-progress.py:45-73. metadata/df unknown과 실제 zero free, partial byte estimate, 다른 revision blob 합계, 동시 용량 소비 구분. 기존 disk precheck/재개는 조건부 REUSE, reservation/UNKNOWN policy는 후속 계약. 실제 disk full NOT_RUN.
- SA04-F10 보강: gguf-fetch.py:76-81,215-217,305-308 existing size-only, 신규 fetch hash 검증과 구분. ckpt-fetch.py:269-287 offline complete 및 선택적 hash와 online 성공 경로의 검증 수준 분리. hf-progress percent와 integrity 구분.
- SA01-F10/SA05-F02 보강: HF_ENDPOINT 초기 token 전달 및 same-origin redirect, host/container cache 쓰기와 rootless mapping. ckpt-fetch pinned rel/gguf path lexical 검증과 resolved path ownership의 차이. 실제 외부 요청 및 경로 변조 NOT_RUN.

### 기존 검증 근거 인덱스
실제 fixture 소스의 test method 이름 조회: tests/test_ckpt_fetch.py (969f14cdd73c1c7ffff201fab08d7c6fee0fb591) 139-416 offline/shard/allow/hash/retry/Xet/room/refs, tests/test_ckpt_whole.py (eec79ae27af0379caaf749abc5f9bfdcec6ce29b) 8개 layout/partial 일치, tests/test_hf_progress.py (7a4395257cafc8374fd6aa5f256923e01439558c) 29개 byte/metadata/watch/caller, tests/test_one_fetch.py (feea65abc95e2f003a221547c3c9819a97220be1) 7개 caller 구조, tests/test_switch_fetch_only.py (408dab6e96091f13b79756c50793cd93f038ea75) 15개 mode, tests/test_rootless_ckpt_fetch_user.py (a92ec910bcfeeca29152d6ebb8146bb22d2a2017) 6개 mapping/caller, dashboard/tests/test_cockpit_fetch.py (c695503d0b15e786be6f298ce5b9a66f2f18f0d3) 14개 fetch/catalog 관측. 정확한 test_gguf_fetch.py 경로는 404 및 고정 inventory에 없음; 다른 파일에 있는 GGUF 시험 전수 확인은 보류. 테스트 이름 조회는 테스트 실행이나 수용 증거가 아니다. D2 실제 시험 NOT_RUN. 다음 D3 patch-yarn.py/patch-kv.py/patch-template.py/build-token-map.py, D4 PLE/file checker, D5 호출자 전수/root/다른 SA 안전 범위. P0.4-1 OPEN.

## 2026-12-12 / P0.4-1 보완 D3: Patch 및 Token Map Helper
입력 cb03f9272a9b358e46d0599d5843ea2905986d03, CI 48950335186 SUCCESS. 병행 head ce7c5f99340c5089f1a474f79e65766c573e71d7, CI 48951472261 SUCCESS. D2 이후 병행 research/README.md 및 decisions/BASE-PROJECT-SELECTION.md, INTEGRATION-STRATEGY.md 추가 내용 보존. 4개 helper 본문과 직접 호출자 선별 조회. 제품 및 위험 등록부 미변경.

| 파일 / 실제 blob | 함수/줄 | 관측된 변경 및 실패 경계 |
|---|---|---|
| lanes/patch-yarn.py / 5cf69ab73be203f749b240ba771693628beb6dd4 | 38-54 resolve_snapshot | explicit revision 빈 값 거부, ref 해석 후 exact config 부재 거부. omission만 newest mtime 선택. SA08-F05 보호 유지. |
| 동일 | 57-86 is_patched/check | max_position_embeddings==1010000만 patched 판정. check는 변경 없이 native/backup 존재/backup 없음 구분(0/2/3). rope 전체 및 backup digest 검증 아님. |
| 동일 | 87-120 restore/patch | backup 존재 시 shutil.move로 소비; backup 없으면 copy, root/nested config YaRN key merge, fixed .tmp-yarn 후 replace. backup provenance/동시 writer 및 target/draft 전체 transaction은 별개. snapshot symlink 교체로 원본 blob 보존 의도. |
| lanes/patch-kv.py / d8ad6ff2bbe1d0db3f5e5be9b742a19ac4535cf6 | 42-64 snapshot/read/write | 명시 rev/ref 및 config 존재 검사, fallback 없음, fixed .tmp-kv 후 replace. |
| 동일 | 67-116 state/main | ModelOpt 및 기존 scheme/algo 사전 compatibility 검사. 타 scheme/algo 거부(3), check absent(2), declared no-op. hf_quant_config 먼저, config.json 다음에 변경. 중간 실패 시 부분 변경 가능. hf_quant_config 부재 시 config만 처리. YaRN restore가 KV 선언을 되돌릴 수 있어 YaRN 뒤 적용. |
| lanes/patch-template.py / f370b679ba4ffedd64099d9d946689cb5c3cdb13 | 173-214 gguf_template | magic/version2,3, metadata key/type 및 header template 추출. tensor 미조회. 구조체 short read 거부, 문자열 길이/array count/중첩 명시 상한 없음. |
| 동일 | 217-251 main source | --gguf 또는 cached snapshot, rev/ref 해석. explicit revision template 부재 시 newest fallback(233-249), 빈 explicit revision도 newest 선택. YaRN exact-only 계약과 다름. |
| 동일 | 258-319 patch selection | 5개 이름 allowlist, LEAN_DEFAULT 또는 기존 marker로 선택 보존, anchor 한 번 치환/marker 기반 already present/tool-reference 불필요 분기. unknown anchor 출력 전 거부. marker는 전체 Jinja 동작 검증 아님. system/developer 중간 메시지를 user 역할 reminder로 변환(111-132), tool reference text marker(141-155); 실제 권한과 역할 의미 검증 별개. |
| 동일 | 324-333 output | 동일 내용 mtime 유지, 변경이면 직접 open(w), atomic replace/backup 없음. source/output 경로 및 동시 reader/writer 경계. |
| lanes/build-token-map.py / 0cd791b50d74147e0c3ddb87fcdf298c518f066e | 62-107 tokenizer/ranking | AutoTokenizer.from_pretrained(snapshot,use_fast=True), merges order 또는 token id fallback, 명시 local_files_only 없음. tokenizer/source digest binding 별개. |
| 동일 | 110-181 corpus/inputs | corpus 반복 weight, JSONL invalid JSON skip/plain text chunk, size>=1024 및 vocab 미만, specials/added tokens, corpus counts. JSONL line/repeat 상한 없음. |
| 동일 | 183-240 build/write | unique/range/count/specials 확인, sorted ids, fixed .tmp torch.save, weights_only=True readback count/range, replace. readback 전체 동등성 및 manifest identity 검증 없음. |
| 동일 | 242-260 report | corpus coverage 및 누락 token decode 출력 가능. corpus 유래 로그 경계, 성능/품질 주장은 실기 수용과 구분. |

### 직접 호출자 (blob 및 줄)
- install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a:3127 token map;3192 template;3213-3217 target YaRN(kept custom model은 rev 생략)/draft explicit;3247-3251 restore;3257/3262 KV. target/draft/template 독립 변경 및 omission과 exact generation 선택 구별.
- switch-model.sh / 2bc44c0102b505e117d60dc056b3b7416575848f:2614 patch_served_checkpoint. lanes.sh / d75c47ba8ab76d76bab06bbda481a70a25d92814:564-596 YaRN/restore→선택 KV→template, 각 실패 die;683-711 size filename nonempty reuse, ref 해석, missing snapshot skip 성공, container writable cache/config.
- lanes/prepare-lane.sh / a788acea32b383f0d2af3d0e6ec357466a3862dd:173 token map,259-261 draft YaRN/restore. vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a:191-208 cached template/options/env; llamacpp-lane.sh / ba299950062bf26e24872190610983a634eb3315:64-72 GGUF template.
- dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4:4956-4978 patch_waiting_checkpoint→공통 helper; 5024-5104 이미 적용된 unit/launcher 이후 patch 실패는 SA05-F10 연결.

### 상세 소스 후보
- SA01-F16 (OBSERVED_SOURCE): patch-template.py:233-249 explicit missing/empty revision fallback으로 다른 snapshot template 선택 가능. 기존 SA08-F05 YaRN CLOSED/PASS와 별개. valid ref/commit, missing/empty/dangling, newer decoy, no-write refusal 및 omission policy fixture 제안. 실제 잘못된 template 적용 NOT_RUN.
- SA01-F17 (OBSERVED_SOURCE): template:331-332 직접 truncate/write, KV:110-115 순차 두 config 교체, YaRN:105-119 backup/replace 및 restore 소비. 부분 실패/동시 reader/writer 및 이전 generation 복원 경계. 기존 anchor refusal/no-op/개별 replace는 REUSE 후보, transaction/provenance REFACTOR 후보. 실제 장애 NOT_RUN.
- SA04-F10 보강: build-token-map.py:155-240 생성 검증과 lanes.sh:683-711 size filename nonempty reuse 구분. 모델/tokenizer/revision/corpus/algorithm/version/digest manifest, corpus 로그 최소화 및 bounds/offline contract 검토.
- SA09-F03/F04, SA05-F10 연결: pending apply와 patch 순서/실패, template role 표현과 실제 API/tool 권한 구별.

### 기존 fixture 조회
tests/test_patch_yarn.py 현재 blob 746a507bf7d39e11fb73110a0ce5144a23a845b1 (P0.2 inventory와 다른 SA08-F05 수정 버전):41-80 명시 missing/ref/omission 15 refusal 및 cache tree 불변,89-165 patch/restore/check/backup. tests/test_patch_kv.py e380b58e29ec22dfcdc5303c6e2dbff569836d14:101-234 15개 선언/거부/idempotence/ref/YaRN 순서. tests/test_patch_template.py f8323a2e261abfac46a355b32942aa98b231a64f:68-194 anchor/marker/render/idempotence/exact present/newer decoy/unknown options/ambient env; explicit missing refusal 입증 없음. tests/test_patch_template_default_kept.py 9208d30d4d6fdedae8b8f5a04513dff66d66b9c6 7개 default. tests/test_build_token_map_doc.py 77de52c9ed28f5fb2ef4a89bdbb3337134d3506c:16 shape 계산. tests/test_install_token_map_rev.py b7256eed07fadf7522ffd8d97adf0853cdde82fa:46-71 5개 ref/reuse/missing/failure. tests/test_vlane_template.py 092a5f87686905cacd2ebcfb3639d06f6c7bdd94:44-55 3개 caller. 조회이며 직접 실행 NOT_RUN. SA08-F05 검증 기록 유지. D3 주요 내부 분석 기록 완료, caller 전수/외부 입력/실기 수용 미완료. 다음 D4 PLE/file-checker, D5 호출자, root 분기 및 SA-04/05/06/09. P0.4-1 OPEN.

2026-12-28 [P3.1 체크 2-F D-P31-06](../../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-F-MARKER-IDENTITY.md): 2-E exact CI 52182556826 SUCCESS 36/36; 기존 marker filename/body PID 불일치 및 손상 started/type 오류 재현(6 FAIL+2 ERROR), Cockpit reader 국소 수정, 9+4+10 local PASS. 기존 shell 충돌 검사 유지, 실제 authority/ownership/P2 HOLD 및 G7 불변. 제출 CI 대기, 1/5, 다음 2-G preflight actual query/UNKNOWN.
