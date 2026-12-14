# SA-01 — PLE·독립 실행·Registry·호출 지도

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-01](SA-01-INSTALL-UPDATE.md), 분할 입력 commit daebf153fee8672aeb5c42922d8f9c9b6feb4397, 원본 blob 766fca877749273f1a84583edaeccd4f0082080a, 원래 줄 333–458. 현재 수용 판정은 대표 문서를 따른다. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 문서의 범위이며 전체 순서는 대표 인덱스에서 확인한다.

---

## 2026-12-12 / P0.4-1 보완 D4: PLE 및 실행 전 File Checker
입력 7fe342b3477ffdc3fb44b224f6fb5a59a8a89aaf, CI 48951742335 SUCCESS. 고정 P0.2 inventory와 5개 helper의 실제 blob 5/5 일치, 전체 본문 조회. 직접 호출자/서비스/기존 시험 선별 조회. Flash SGLang의 PLE backing file과 Flash FP4-Local의 n-gram shard copy는 별개 자원으로 취급한다.

### lanes/ple-table.py (0dc953032a773a4019c4c8d39a5d5862a29016b8, 340줄)
| 함수/줄 | 관측된 변경 및 실패 경계 |
|---|---|
| 61-76 table_files | index weight_map의 .ngram_embedding. tensor 참조 파일을 추출, resolve 후 file+64hex basename 확인, 부재/형식 오류 rc2. 원본 repository blobs directory 아래인지 확인하지 않음(165-191 replacement와 차이). |
| 79-98 where | none은 in-place, 명시 dir은 제한 문자/절대 경로 및 resolved HF cache와 동일/하위 거부. default는 blobs/home st_dev 비교 후 home/flash-local-ple, 이 default에는 동일 containment 검사를 적용하지 않음. 조상 디렉터리/다른 소유자/마운트 변경 및 check-use 차이는 별개. |
| 101-120 kept/keep_list/sha256 | marker .qwen38-ple-copies의 64hex 이름만 채택, OSError는 empty, 고정 .part→rename; digest streaming. marker의 owner/generation/참조 인증 아님. |
| 123-162 existing/whole_copy/writable_folder | 기존 부모, size 일치 여부, mkdir/access W_OK+X_OK, read-only/uid 진단. writable이면 uid 일치 강제 없음. whole_copy는 hash 검사 아님. |
| 165-191 replacement | target blob명 검사, replacement repo/rev/file에서 resolve, 해당 repo blobs 하위와 basename 검사; missing+replace-sha256+mounts/named는 예상 경로 반환. 이미 존재하면 replace_sha256 인자와 resolved basename 직접 일치 검사 없음. target blob이 실제 table에 존재하는지 별도 거부 없음. |
| 194-215 room | 선택 folder 및 기존 checkpoint 기준 missing size 또는 need-gb estimate, free>=need+1GiB. replacement 반영 전 계산, 실제 copy에서 다시 검사. 예약 아님. |
| 218-263 CLI/check/room/plan | 6 action 및 replace digest 형태 검증. check는 명시 dir에서만 where 검사. plan은 조회; snapshot index 부재 rc2. main serving 목록에서 replacement 적용. |
| 264-280 mounts/named/in-place | copy folder에서는 mounts가 missing size 거부, named는 부재 허용; in-place replacement mount는 즉시 출력, 예상 파일 부재 시에도 mounts가 출력할 수 있음. 모두 RO bind 문자열. size/경로 출력과 integrity/실행 승인 구분. |
| 281-328 copy | mkdir/access, marker read, 예상 destination의 empty directory 제거(내용 있으면 거부); 실제 copy 전 marker에 이름 추가. existing size+SHA 일치 시 reuse. 매 파일 free 확인, fixed .part copyfile, file fsync, SHA256 mismatch part unlink/refusal, rename 및 directory fsync. 좋은 단일 파일 내구성 보호. fixed part/marker, symlink와 동시 writer, 전체 generation transaction 및 보호 참조는 별개. |
| 329-335 stale cleanup | marker의 ours-keep 이름 및 .part 중 is_file unlink, 최종 marker 교체. 기존 실행/다른 unit/외부 소유자/동시 작업 참조 확인 없음. |

### 실행 전 checker (모든 본문)
| 파일 / blob | 줄 및 처리 |
|---|---|
| lanes/flash-local-files.sh / 69879f6115560ea06db894af4daa17c81799f827 | 24-69 index file nonempty, index weight_map의 각 shard nonempty; table copy의 original blob 또는 다른 repo의 동일 basename 검색 후 size 비교. Python 파싱 오류는 index 출력으로 차단하지만 interpreter 실패/기타 오류가 빈 stdout으로 귀결될 수 있음. 71-80 first_missing pipeline stdout만 판정, 기본30회 추가 retry*3초, missing이면78, 빈 결과0. 인자 없음/빈 index weight_map도 별도 거부 없음. |
| lanes/llamacpp-files.sh / d04ffcf9427b8fe73d60c87c578f680161ba4be2 | 19-44 unit/target 필수, file 인자 없음78, 각 file -f/-s 검사, 동일 retry/78. SHA/size pin은 실행 전 검증하지 않음. |
| lanes/tensorfold-files.sh / 74511f665897ace40c723e7d0fda0688b3e3f505 | 17-45 model/drafter directory 및 nonempty config, find의 기존 symlink 각각 -f/-s. find stderr 폐기 및 status 미사용; symlink 0개/필수 link 자체 누락은 별도 검증 없음. 동일 retry/78. |
| lanes/flash-ats-check.sh / d9f5e43919383884d2c241ee1a70908f204ae828 | 19-32 SMI timeout 기본10초, 첫 addressing_mode만 trim. ATS 성공, HMM/None rc1 및 이유, unknown/timeout/기타는 engine decides rc0. 실제 ATS/PLE 배타적 소유권 인증 아님. |

### 호출 경계 (실제 blob 및 줄)
- install-flash-local.sh / be99cb7a26c2a3953b51efa677df41952a338731:162-199 uninstall은 installed mount/선택/기본 folder의 marker에서 64hex 이름 및 .part 삭제 후 marker/rmdir; 211-225 choice direct write/delete;344-398 lane_table copy/mount/named fallback 및 MTP replacement;439-458 checker 설치;469-473 room;477-492 stage에서 template/MTP/copy 및 checker 생성. C2의 SA01-F13 유지. marker 삭제는 runtime 참조 및 folder identity 검증과 분리.
- llamacpp-lane.sh / ba299950062bf26e24872190610983a634eb3315:77-97 checker install/shared unit grep 제거; install-flash-unsloth.sh / 679fd52e4d775f73f0c9afb18c3fc5a1b885e236:390-397; install-transcribe.sh / 36f8b7e9c6952558993b0598a4966aae906fb7da:198-204 stage checker 및 preflight.
- tensorfold-lane.sh / 4d1eb15a7150aca97403fdeea413c456ddee2949:193-210 shared checker; install-cyber-frost-35b.sh / 1ea5bf531b991a6b544932bcbf0fd8f256664dd4 및 install-qwen4-35b-fp8.sh / 83768b343d0d7f99e26b1356e551259fdd23baf0:213-219 stage/preflight.
- systemd/qwen38-flash-local.service.template b99527a37efde5ff4ab83863289b876ca0ed0b90:77, flash-unsloth b9303893feb06e2b84dc6e76bb8b1c58f04a0115:72, transcribe 2fdc634cb6a58e0d4e580a6394ca1705c338f987:52, cyber-frost b3b54dd1c24aed57ddec231b805f1d2ec1cb425e:59, qwen4-35b-fp8 7360c4fafec086abb89311ed579783d6f186620f:56: ExecStart의 checker missing→78 보호. 정확한 template 위치 systemd/이며 lanes/flash-local.service.template 조회 404는 경로 정정 완료.
- lanes.sh d75c47ba8ab76d76bab06bbda481a70a25d92814:789-798 flash_cannot_start는 rc1+nonempty만 cannot; install.sh 392533e641cc49e04a7970b43ee2d03f89946a2a:2675/3293 ATS gate,3177-3178 checker copy,2812-2867 PLE backing disk estimate,4935/4951 render/mkdir; systemd/qwen38-flash-launch.sh.template 38440b0eabdeab14eb31db0ea190176063650d1f:21-25 ATS,39-41 mkdir/pattern rm,114 writable /ple. 기존 SA04-F03/F04 근거.
- dashboard/cockpit.py 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4:5197-5225 llama/TensorFold startability, TensorFold에는 symlink nonempty 목록 조건(쉘 checker와 차이),5257-5275 Flash-Local checker 및 mount size/replacement 관측. 8635-8684 PLE 목록: realpath dedup, backing pattern 및 default, copy marker 이름과 non-symlink file 필터; 실제 Delete action 재검토는 후속 SA09. 목록과 삭제 승인 구분.

### 상세 소스 후보
- SA04-F12 (OBSERVED_SOURCE): ple-table.py:61-98/165-191/264-276. 원본 table blob containment와 replacement containment 비대칭, default folder 및 explicit dir 검사 차이, resolved identity/expected replacement digest 및 target mapping 검증. marker와 pathname만 소유권으로 해석 금지. 실제 변조/삭제 NOT_RUN.
- SA04-F13 (OBSERVED_SOURCE): ple-table.py:281-335 marker 선행 기록 및 고정 part, stale unlink; installer:162-199 marker 기반 제거. 개별 fsync/hash/rename 보호를 보존하되 generation별 참조/lease/공유 source protection, symlink/외부 소유자 및 부분 실패 검토. 기존 SA04-F04/F05 및 SA01-F14 연계. 실제 경합 NOT_RUN.
- SA04-F14 (OBSERVED_SOURCE): flash-local-files.sh:38-51/71-80 stdout-based checker, tensorfold-files.sh:23-39 existing link 검사/find 오류 및 필수 link 부재; llama nonempty만 검사. UNKNOWN/INCOMPLETE/READY 분리, manifest 기반 파일 목록 및 digest 정책 검토. malformed/empty index, Python failure, find failure, missing required link, zero symlinks, same-size corrupted file fixture. SA04-F10 및 SA02-F06 연결. 실제 시작/장애 NOT_RUN.
- ATS unknown 허용은 기존 의도 및 fixture를 유지하고 SA04-F03의 승인 경계에 연결. 정책 변경은 하지 않음.

### 기존 시험 근거
tests/test_ple_table.py 1dbbae2bf107247537b6fbe05c1847a867c4cb8b:79-342 table selection, disk, copy/hash/corruption, empty/nonempty directory, stale marker, unrelated file, cache containment, room, mounts/named, permission, fsync, missing snapshot. tests/test_flash_ats_check.py ce879ad31fd23aff9508e9d4806ba2839e0fca71:66-344 ATS/HMM/None/UNKNOWN/timeout/launcher/install policy. tests/test_vlane_lane_files.py c90830934e1a30cfe31581f6c1c345b9dcce43dd:63-76 helper existence and secrets preflight. 시험 이름/소스 조회이며 직접 실행 NOT_RUN. D4 주요 내부 분석 기록 완료, checker 및 dashboard 실제 caller 전수/fixture 수용 미완료. 다음 D5 호출자 전수 및 root 분기. P0.4-1 OPEN.

## 2026-12-12 / P0.4-1 D5-A: 독립 실행 및 추가 공통 helper
입력 0068e40b25cdea30c56a5890c24dbde2807ce19f / CI 48956253732 SUCCESS. 최신 parent a226cc85e199630c9ef40d333f615c33617d07c3. 병행 research 변경 5개 모두 보존. D1-D4 19개 helper 근거 유지. 추가 8개 주요 내부와 선별 호출자 분석. conformity 전체 CLI/default parser 및 D5 caller 전수는 미완료.

| 소스 / 실제 blob | 줄 | 변경 및 실패 경계 |
|---|---|---|
| lanes/run.sh / 78b89624a493a9bf4d19780db0be6f27c0b77b2f | 7-54 | set -euo pipefail, install.sh 선택 assignment grep+eval, 필수 pin 확인, class64 거부, 27b native target allowlist. none/unknown 별도 거부 없음. |
| 동일 | 60-120 | ENGINE_BIND 숫자/점 문자 제한, loopback default; api-key/template nonempty, installed scripts 존재 및 clone 차이 안내. pinned snapshot directory, repo 전체 incomplete 및 최소 safetensors, YaRN/KV --check, image inspect. 전체 shard/digest/identity 아님. |
| 동일 | 123-183 | 특정 sglang service/container 이름, port/SMI 충돌 관측. SMI 실패 empty 허용, ss 실패와 port free 구분 안 됨. secrets 생성/cache mkdir 후 exec docker --rm --gpus all, host network/IPC, memory100g, writable HF/cache, RO config/scripts, offline, 직접 bind/port. global lease/프록시 승인 확인 안 됨. |
| lanes/prepare-lane.sh / a788acea32b383f0d2af3d0e6ec357466a3862dd | 30-85 | lane/target allowlist, regex unit arg/mount/image, disk check, docker inspect/pull/pin_tag, pins grep+eval. |
| 동일 | 87-177 | installed/pending Flash launcher 선택(target 일치), ATS gate, model/image/cache/PLE 및 pin/pending rev, device별 room, image pull/tag, switch --fetch, PLE room 재확인, token map 생성. 실제 start 없이 자원 변경. |
| 동일 | 179-278 | installed/pending 27b unit, target/rev/cache/draft, class64 제한, image pull/tag, draft fetch+YaRN/restore, target switch --fetch. target patch/template/KV는 pending apply까지 보류하나 draft patch 선행. 실패 시 선행 변경 잔존 가능. |
| 동일 | 281-308 | 18 side lane installed unit/class64 확인 후 installer --prepare exec; flash/27b common source/docker_session/pin parse. none/unknown class 별도 제한 없음. |
| lanes/engine-inputs.py / c3a6c4b6889e4ca5281122efe0bb713f2a6f9ad1 | 30-109 | unit/drop-in, regex script/config/ckpt/ref/image/container 목록, 존재 파일 위주, guards 5개 및 dependency/comment 제외. 누락/읽기 오류/미지원 표현이 inventory에 안 드러날 수 있음. |
| 동일 | 112-175 | image inspect nonzero=absent, content hash/unreadable marker. running은 active/start time/mtime(정수초)/image ID, expected IDs empty면 equality 생략. inspect .Image는 Running/PID/health 증명 아님. timeout optional, CLI default none. |
| lanes/conformity.py / 73ce683f29a63c0192a5552027a83faf59663ed7 | 197-303 | observe: installed unit/launcher regex model/context/tier/bind/port/cache/PLE/side variant, read 오류 None, 일부 값 default/누락. 실제 process 관측 아님. |
| 동일 | 304-464 | load_record schema/choice value, invalid record None, box_since record 또는 api-key mtime, classify/plan site/recorded/never-default/old-default 및 unknown keep. --recommended site 외 choice 이동, explicit chose 우선. 추정과 승인 구분. |
| 동일 | 496-637 | next_choices observed 일치 시 보존, recommended 삭제, repo_state git timeout20/untracked 제외, PID temp JSON/fsync/chmod644/replace. record/choose installed.json.lock flock(timeout 없음), record 없으면 choose no-op. 전체 mutation lock 아님. |
| lanes/boxmem.py / 510af274be3da0048c212d9b0c6d81d958f26 | 20-26,45-112,129-166 | MemTotal 110/48GiB 경계, override128/64 및 meminfo path env, unknown None, compatibility allowlist, 64 heavy FP8 제외. DMI 표시 전용. 동적 admission 아님. |
| lanes/cpu-hogs.py / b0fc1f570705ceaf8ffb311079cda86cc88ba9ba | 26-117 | proc ticks 두 시점 PID 차이, Docker name prefix IDs/cgroup engine 제외, 오류 empty/skip, PID start-time 미비교. cmdline 제어문자 제거/160자 제한은 secret redaction 아님; bench 보고서 argv 제외. |
| lanes/sglang-start.sh / c480bde799c7c0e4b94c54ca22cc4f2f649f1c; sglang-start.py / 4bdff3128a936a454a48f0dbc7322cb763248b4c | sh11-12;py44-90 | entrypoint import spec Qwen-VL processor, exact anchor count/idempotence, fixed .alzeo-new replace/finally cleanup. 실패/mismatch 로그 및 rc0, container runtime 파일 변경. patch 수용과 boot 성공 별개. |

### 호출자
- install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a:1021 conformity verdict(실패 허용),2471 plan,2649 boxmem,2654-2668 docker_grant→run_mark→old marker cleanup→runs_beside. 충돌 검사 이전 group/파일 변경 가능. 3141-3142 fingerprint/running 실패 fallback,3171 scripts,4819 record,5477 fingerprint 재비교. 2416-2421 --no-service native/Flash 보호.
- switch-model.sh / 2bc44c0102b505e117d60dc056b3b7416575848f:335/1018/1291/2180/2955 conformity choose. prepare-lane.sh:157/271 switch --fetch 및 side installer --prepare exec. uninstall.sh / 87f22390a8bd451334c28477e94a1115a32b0cac:309 foreground name rm 실패 무시.
- dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4:146-149 conformity import,614-620 boxmem,3448-3471 engine_inputs,3530 conformity UI,3698 image refs,5743 prepare argv. dashboard/install-dashboard.sh / c87926af58eef482f89482a012604d51b41bd19e:123 helper mtime restart. Dashboard action 전수 SA09 후속.
- lanes.sh / d75c47ba8ab76d76bab06bbda481a70a25d92814:55-59 memory wrappers,1310-1403 marker/scan. bench/bench.sh / c897737fc805b531ee91f6d67181971154e35884:23 CPU hogs,154-165 report omits argv. root bench.sh 404 경로 정정.
- 기존 explicit YaRN/KV check, installed script 검사, pending rev/cache, record lock/atomic write, anchor count/log 조건부 REUSE. 실제 global lease/권한/health 별개.

### 상세 후보
- SA02-F07 (OBSERVED_SOURCE): run.sh:123-183 독립 foreground의 일부 이름/port/SMI 및 unknown 허용. exclusive GPU/port/owner lease 및 CLI/service/auto 공통 승인 검토. 실제 충돌 NOT_RUN. SA02-F06/SA04-F02/F08/SA06-F01 연결.
- SA04-F15 (OBSERVED_SOURCE): engine-inputs.py:63-109/135-175 입력/timestamp/image 관측은 전체 running identity 증거 아님. expected image unknown/absent, stopped container inspect, required file missing, same-second rewrite/omitted input fixture. 실제 오판 NOT_RUN.
- SA01-F18 (OBSERVED_SOURCE): conformity.py:304-377/431-464/585-637 추정 old-default/choice와 실제 승인 분리. record flock 보존. malformed record/omitted observation/concurrent change/recommended override 승인 및 복구. 실제 변경 NOT_RUN.
- SA01-F17/SA05-F10 보강: prepare_27b draft 선행 변경, sglang-start patch 실패 허용과 기능 수용 구분.

### 기존 시험 조회
tests/test_engine_inputs.py 3b503bb78eecf50b4951e08512fe9c5c6ebb6dfc:98-576 입력/guard/mtime/image/timeout/restart; test_prepare_load_wait.py 1f4715bb8fcd584745af92303c4a31963be23c07:172-282 pending revision/target patch 보류; test_run_engine_bind.py 7e23901c80c6988e0660624a84facd5b37e8e983:72-105 bind/scripts; test_sglang_start.py 8bca3c2392adfb653f5c881fb3d29bab4af8d395:58-273 anchor/atomic failure/rc0/caller; test_install_run_mark.py a80dbade5789f0f046ffea5c3820422691a4cc92:57-210 marker/PID reuse; test_conformity_classify.py 1c05b3db101d3e80aa93af463745879831e23482:159-372 classify/record; test_boxmem.py 30e983112362a83ecba16fbd06410c4d9ffa145c:54-147 class/override/compatibility. 시험 항목 조회, 직접 실행 NOT_RUN.
D5-A 기록 완료, D5 caller 전수 미완료. 다음 D5-B lane_registry.py 및 20 installer caller mapping/누락 source 대조, root E1-E4 및 다른 SA 안전 범위. P0.4-1 OPEN.

## 2026-12-12 / P0.4-1 D5-B: Registry, 설정 parser 및 Installer 호출 인덱스
입력 594bc279aaca0e879f1a11f6f2a97c36edd9f465 / CI 48964633856 SUCCESS. parent c7ad94ef126f8e0a16e3c10648351a5d2c5a4a67. D5-A 이후 병행 research/comparisons 10개 변경 보존. 사용자 2026-12-12 명시: P0.4-1은 정적 소스 분석 및 문서 정리만 수행한다. 실제 Engine 실행, 서비스 전환, 신규 Fixture 시험 작성/실행 및 제품 코드 수정은 범위 제외. 기존 시험 소스와 기존 결과는 근거로 조회할 수 있으며 문서 CI 상태 확인은 유지. 신규 시험이나 실기 검증은 이 단계 완료 조건이 아니며 후속 Task의 검증 후보로만 기록한다. 기존 SA08-F05 수정 및 PASS 기록 보존.

### Registry / conformity 잔여 범위
- lanes/lane_registry.py 2359d5456e19f589bab3fd5ccf46c2060ee0772a:1-214 전체. 22개 lane, unit/installer/flags/kind/engine/b12x/targets/heavy_64/served/provider/ports/fits_64/title 데이터, TEXT_PORT=30000. 206-214 lanes(**fields)는 exact 필드 필터(unknown key는 예외), targets()는 dict comprehension(중복 target은 뒤 항목 우선). 자체 mutation/실행/권한 승인 없음. 기본값/호환성 및 routing metadata와 실제 자원 소유권 분리. speech flags=False는 on-demand installer machinery 미사용 의미이며 일반 CLI flag 부재 의미 아님.
- docstring의 runtime 미사용 설명과 현재 caller가 다름: dashboard/cockpit.py 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4:4053-4076 on_demand_lanes() dynamic import, installer != install.sh로 20개 side unit 매핑, 프로세스 내 최초 1회 cache, exception이면 빈 dict; 4314-4320 collect_lifecycle의 미설치 unit 제외 guard. 이는 화면/상태 관측 경계이며 backend action 승인 전체 증거 아님.
- SA09-F09 (OBSERVED_SOURCE 후보): registry unavailable와 on-demand lane 없음이 같은 빈 dict로 귀결, guard 약화 가능. 실제 Start action 및 backend 독립 unit 검증은 SA09 후속에서 확인. registry version/schema/unique targets/unit 및 UNKNOWN 표현 검토. 실제 실행/신규 시험은 범위 제외.
- lanes/conformity.py 73ce683f29a63c0192a5552027a83faf59663ed7:1-196,640-717 잔여 조회로 D5-A 주요 함수와 연결. 83-120 old-default 조회, installer_defaults는 첫 regex default, targets는 assignment/case regex, _side는 미일치 KeyError. 147-193 dynamic boxmem import 및 recommended: 64만 native, 그 외 1m; repo_dir 인자와 _box_class의 module REPO 경계 차이. parser는 shell 평가기 아님. 640-717 CLI record/choose/plan/verdict allowlist, --chose KNOB=VALUE 검증 및 중복 마지막 우선. verdict 예외 keep error rc0(보존), choose 예외 note rc0(설치 이력 미기록 가능), plan/record 예외는 전파. 기존 SA01-F18 보강, 실제 운영 변경 없음.

### 20개 Installer의 직접 Helper 참조 인덱스
고정 입력에서 20개 전체 파일을 읽고 공통 함수명/라인을 추출했다. 아래는 소문자 함수 참조 중심으로 C1/C2 내부 분석과 연결한다. 문자열/정의/간접 호출은 별도 해석 필요하며 이 목록만으로 모든 runtime 분기나 외부 호출자를 검증했다고 하지 않는다. blob 및 mode 근거는 C1/C2와 일치.
| Installer (lanes/install-*.sh) | admission/session | 설치/준비/fetch | 제거/공유 및 proof |
|---|---|---|---|
| clipstral | box_mem_class/lane_fits75, docker_session77 | unit_put210, beside_port_moved219, pin_tag276 | pin_untag177, unpin_stale277 |
| embeddings | class/fits74, session76 | unit_put210, port219, pin_tag279 | pin_untag177, unpin_stale256/280 |
| ocr | class/fits66, session68 | unit_put273, port282, pin_tag334 | pin_untag235, unpin_stale335 |
| image | class/fits72, session74 | unit_put226, host_packages269 | text_lane_migrate151/give_back168 |
| image-h3 | class/fits77, session79 | unit_put232, host_packages265 | give_back195 |
| video | class/fits78, session80 | unit_put225, host_packages263 | migrate162/give_back179 |
| speech | host_packages165 | 직접 설치/서비스, C1 294-328 | 직접 제거 C1 129-151 |
| flash-local | class/fits88, session90 | vlane_engine_env143, fetch150/539, template290, service_files443, put_unit458, preflight496, room498, pin522 | uninstall_unit173/clients174/runtime178, untag179, stale523, prove551 |
| kolibri | class/fits77, session79 | env139, service156, put163, preflight174, room175, fetch220 | uninstall143/144/147, prune166, prove233 |
| lfm3 | class/fits69, session71 | env102, service131, put138, preflight155, room156, pin176, fetch187 | uninstall106/107/109, untag110, stale177, prove196 |
| nemotron | session67, class117 | env126, service143, put151, preflight162, room163, fetch209/210 | uninstall130/131/134, prune154, prove219 |
| nemotron-super | class/fits70, session72 | env117, service134, put142, preflight153, room154, fetch181/182 | uninstall121/122/125, prune145, prove191 |
| ornith-122b | class/fits69, session71 | env102, template143, service154, put164, preflight186, room188, template_if_cached191, pin209, fetch218 | uninstall106/107/110, untag111, stale210, prove228 |
| inkling | class/fits72, session74 | env100, slane_service129, put132, fetch144, preflight156, room157, pin177 | uninstall104/105/slane106, stale178, prove197 |
| lfm25 | class/fits70, session72 | env104, slane_service131, put134, fetch145/146, preflight158, room159, pin179 | uninstall108/109/slane110, stale180, prove199 |
| qwen4-35b | class/fits79, session81 | env147, slane_service178, put183, fetch194/195, slane_start202, preflight208, room209, pin229 | uninstall151/152/slane153, stale230, prove249 |
| flash-unsloth | class/fits89, session91 | env265, llane_path274/335/336, template275, service352, put357, missing366, fetch368/369, preflight397, room400, pin421 | uninstall280/281/llane283, stale422, prove442 |
| transcribe | class/fits75, session77 | vlane_text_cache126, llane_path128, service166, unit_put169, missing181, fetch182, preflight204, room206, pin225 | uninstall137/llane139, stale226, 직접 proof C2 |
| cyber-frost-35b | class/fits73, session75 | env169, tlane_service184/render186/214, put189, missing198/221, fetch204/253, view212/254, preflight219, room222, image235, pin244 | uninstall173/174/tlane176, stale245, prove264 |
| qwen4-35b-fp8 | class/fits72, session74 | env169, tlane_service184/render186/214, put189, missing198/221, fetch204/253, view212/254, preflight219, room222, image235, pin244 | uninstall173/174/tlane176, stale245, prove264 |

### 변경 및 실패 관계 연결
- vlane/llane/slane/tlane 공통 service/render/fetch/room/uninstall/prove의 D1/C2/D2-D4 근거 참조. 13개 엔진 중 Transcribe는 직접 proof와 unit_put 사용. 비텍스트 7개는 별도 직접 파일/서비스/runtime 경로를 갖는다(C1).
- unit_put/pending의 개별 변경 및 실패 전파 SA05-F10, tag/prune/공유 참조 SA04-F05/SA05-F03, proof/restore SA02-F05, stage/prepare 실제 mutation SA01-F13, TensorFold view swap SA01-F14. D5-B는 caller 위치를 보완하며 기존 후보를 중복 생성하지 않는다.
- 기존 시험 소스: tests/test_lane_registry.py 875251e11333786589b94d1f236deafc9a4a88c6:886-1763 field/boxmem/units/installers/flags/targets/providers/prepare/uninstall/ports/guards/sudoers/CI/cockpit consistency;1788-1889 parser failure 및 exception expiry. tests/test_conformity_recommended.py b34334841edc4f7e44c8533e07cde3b09ae0d3f8:81-143 default/knob/old-default/CHANGELOG. 정적 근거만 사용.

### Source Inventory 대조 (D5-B 추가 전 6개 SA 문서 기준)
P0.2 고정 inventory에서 root 4/4, lanes 46/48, systemd 27/27, dashboard 11/15, clients 2/19, servers 3/12의 **원본 blob SHA 문자열** 발견(총 93/125). 이는 범위/내용 검증 완료율이 아니다. 이전 62/125는 6개 SA와 3개 audit 문서를 대상으로 한 다른 corpus이므로 직접 증감 비교 금지. lanes missing 두 개는 이번 lane_registry 추가 및 patch-yarn의 현재 수정 blob 5cf69ab73be203f749b240ba771693628beb6dd4로 기존 baseline 8107d7d0df69b726a8fcf615afb04b30f498bba2와 구분(SA08-F05). 원본 inventory 수정 금지.
- Dashboard 미언급: engine_metrics.py, engines.py, ocr_view.py, recipes.py.
- Clients 미언급: oc-fit-limits.py, oc-flash-local.py, oc-flash-unsloth.py, oc-inkling.py, oc-kolibri.py, oc-lfm25.py, oc-lfm3.py, oc-limits.sh, oc-merge-limits.py, oc-nemotron.py, oc-ornith.py, oc-point-default.py, oc-qwen4-35b.py, oc-tensorfold.py, pair-probe.py, pair.py, pi-gen.py.
- Servers 미언급: clipstral-server.py, clipstral_model.py, cpu_layers.py, ocr-server.py, ocr_models.py, ocr_pages.py, pplx-server.py, pplx_model.py, speech-server.py.
- 경로/sha 언급 여부는 gap indicator; root E1-E4 전체 branch 및 Dashboard/clients/servers 안전 경계 G에서 실제 함수/호출/실패 검토. D5-B 직접 caller index 완료, D5 전체 외부/동적 간접 caller 검토는 root 및 G에서 연결. P0.4-1 OPEN. 신규 시험/운영 검증은 이 단계의 blocker가 아니다.
