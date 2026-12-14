# SA-01 — Root install/get/uninstall

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-01](SA-01-INSTALL-UPDATE.md), 분할 입력 commit daebf153fee8672aeb5c42922d8f9c9b6feb4397, 원본 blob 766fca877749273f1a84583edaeccd4f0082080a, 원래 줄 459–553. 현재 수용 판정은 대표 문서를 따른다. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 문서의 범위이며 전체 순서는 대표 인덱스에서 확인한다.

---

## 2026-12-12 / P0.4-1 E1-A: root install 초기화·수렴·준비 (부분 체크포인트)
입력 8cc000eb94dc333702aad47351869ffd785851fe, 직전 platform-ci 48972787885 SUCCESS. install.sh blob 392533e641cc49e04a7970b43ee2d03f89946a2a. 전체 파일 조회 및 주요 분기 인덱싱, 아래 구간 실제 본문 정적 검토. 제품 변경/신규 fixture/운영 실행 NOT_RUN. E1 전체 완료가 아니다.

| 줄 | 제어 흐름 및 실제 변경·실패 경계 |
|---|---|
| 12-82 | strict shell 및 ERR 안내는 rollback 아님; put_whole 고정 .new 후 mv, 실패 시 정리; digest image inspect; HOME/PATH 정규화; sudo 호출 거부, 직접 root ALLOW_ROOT 예외. 기존 SA01-F03/SA05-F02 연결. |
| 86-156 | explicit env snapshot, 일부 side context/effort unset; SECONDARY 27b/flash allowlist, UNITS_ONLY는 secondary 전용. |
| 157-565 | 이미지·모델 pin, model choice 9개, Flash checkpoint별 quantization/MoE/draft 및 tier 분리. 환경 override는 immutable pin과 구별; 구체적 pin/flag 검증 잔여. |
| 566-995 | lanes.sh source, memory class 실패 none; parser 22 lane with/no(27b/flash 포함), plan/recommended/no-start/no-service/client flags, legacy warmup 무시, unknown 거부. plan+no-service 거부, target allowlist; 991 docker_session은 plan exit 이전이며 group session 재실행 가능(새 group 부여는 이후 docker_grant). |
| 1019-1100 | conformity verdict 실패 허용, unreadable unit 경고 후 기본값 가능; enabled 조회 및 bind loopback/all-interface allowlist. 기본 proxy 0.0.0.0, engine 127.0.0.1. |
| 1123-1428 | side boot 각각 독립 flag, explicit MODEL_CHOICE/recommended 예외, 64G Nemotron 예외; 128G 신규 Qwen4 선택 및 1369 marker 생성(PLAN_ONLY 제외), 1397 text_lane_migrate 호출, 1402-1405 boot marker 보정. 실제 시작과 boot 추정 구분. |
| 1429-1471 | STARTS_NONE boot/beside/stopped, 두 text unit enabled면 27b 추종 안내; secondary 자신의 unit만 선택. 독립 상태 관측으로 global owner 증명 아님. |
| 1472-1623 | Flash launcher regex(legacy vLLM 포함) port/cache/model/revision/tier/PLE/token map/replay 관측; 모델 선택 없으면 Flash pin 재선택. 27b known target pin, custom KEEP_MODEL_VERBATIM 및 다운로드/템플릿 생략; draft repo/quant/rev/depth 보존 또는 conformity default 이동. 설치 revision 관측과 새 pin 적용 구분. |
| 1624-1821 | explicit env 우선, installed port/cache/bind 유지, recommended/default 이동; port 숫자 및 문자열 동일 비교, 범위/정규화는 여기서 확인 안 됨. OpenCode marker/major/checksum 검증. 64G Flash/1m/FP8/foreground 제한, none은 이후 preflight에서 거부. |
| 1821-2002 | with/no 상충 거부, side with 및 all-weights는 no-start/no-service와 상충. no-start는 전체 mutation 금지 아님. |
| 2035-2419 | lane_wanted memory fit 및 off marker 제거(PLAN_ONLY 제외), serving lane 예외, STARTS_NONE 분리; side_mode all/explicit/begun이면 no-smoke, 그 외 units-only. side_install 2280-2321 pending needs/runtime 기록, unknown 항목 필터, units-only 후 조건에 따라 본 installer 재호출. no-service 1m/Flash 거부. |
| 2467-2608 | conformity plan 실패해도 계속, claude-local launcher repair/직접 write 및 foreign marker 보호, cockpit mtime/audit 최근 4000행 job 추정 후 restart 가능. plan은 2607 exit; 이전 호출 helper의 mutation 여부를 별도 확인해야 함. |
| 2610-2698 | aarch64, 절대 경로 문자 제한, fstab mount 검사, nvidia-smi 및 tool 존재. non-GB10은 경고, memory none 거부(2650). Docker grant 및 run_mark/old marker 정리 후 runs_beside 검사; ATS 실패 시 신규 Flash 거부 또는 units-only. |
| 2698-2870 | side boot/starts-none 및 준비 여부로 units-only, pending unit_needs 임시 render 및 WAITS_LOAD, cache mkdir, disk estimate/기존 blob 차감, PLE glob 존재 및 device 합산; Docker root 조회 실패 기본 경로. 관측과 reservation 구분. |
| 2871-2948 | port 점유 시 지정 container args/legacy binding 또는 proxy unit active 확인; listener PID와 container owner 직접 대조 없음, ss 실패와 free 구분 미확인. sudo 인증/keeper, launcher repair 및 cockpit restart. |
| 2949-3144 | host packages 설치 실패 허용, units-only도 image pin/unpin 호출; pull digest 재사용, GPU probe는 출력 GPU 행 존재로 성공(3027-3039), fetch host-network/cache RW/HF_TOKEN 전달 및 refs-main fill; target/draft 순차 변경, serving override는 별도 inspect, token map, 이후 fingerprint/running 조회. |
| 3145-3266 | api-key 신규 생성 또는 기존 재사용, 공통 script 개별 교체 및 secrets, custom/template/units-only 분기; apply_context_configs target/draft 순차 YaRN patch/restore, Arete/DaisyRose KV patch. native no-service 기존 1m unit은 경고 후 restore 가능(3235-3252); unit 미변경으로 다음 start 불일치 위험. 실제 실행 위치는 E1-B에서 연결. |
| 3276-3340 | secondary 재귀 bash, 일부 env 제거 및 공통 bind/cache 전달, fresh target 또는 units-only, 실패 시 parent 계속; no-opencode marker/owned launcher/generated config 제거. |

### 상세 후보 및 기존 위험 연결
- SA01-F19 (OBSERVED_SOURCE, 후속 P3/P8): install.sh:3235-3252 explicit native no-service에서 기존 1m unit 유지와 checkpoint restore가 분리됨. 기존 warning은 보호 안내이나 실행 차단/transaction은 아니다. apply_context_configs 실제 호출 분기 추가 추적 필요. SA01-F03/F18 및 SA05-F10 연결. 실제 장애 NOT_RUN.
- SA02-F06/SA05-F07 기존 후보 보강: 1369/1404 marker, 2056/2065 off marker 제거, 2656 docker_grant, 2660-2666 run marker 및 충돌 확인 순서. 991 docker_session은 group 재실행이며 신규 권한 부여와 구분. 전체 lock/승인 계약 별도.
- SA04-F11/F15 및 SA02-F01 보강: 2801-2867 disk/cache/device 추정, 2871-2918 이름/args 기반 port 허용, 3027-3039 GPU probe stdout과 rc 분리. 실제 owner/health/reservation 증명 아님.
- SA06-F01 및 SA09-F04 보강: 1071-1088/1638-1669 bind 수렴, 2541-2585 mtime/audit tail 기반 cockpit restart. job 관측 실패와 부재 구분 필요.
- SA01-F15/F17 및 SA05-F01/F08 보강: 3085-3102 fetch 순차 변경, 3145-3194 credential/template/script 개별 변경, 3312-3321 secondary 실패 후 parent 진행. 기존 pin/allowlist/보존 보호는 유지.

잔여: E1-B client 구성 3341-4639, proof/systemd/start/side branch 4640-6172 및 앞 구간 미검토 pin/세부 함수, text_lane_migrate plan 보호 재확인. E2-E4/F/G/H 미완료. 단계1 OPEN, 전체 5/8, MERGE_HOLD. 위험 등록부 및 병행 단계 판정 변경 없음.

## 2026-12-12 P0.4-1 E1-B — root install 후반부
입력 ec9d1cf3203d1e24501f06c5b8b837fc2a959788, CI 48979487514 SUCCESS, install.sh blob 392533e641cc49e04a7970b43ee2d03f89946a2a. 이전 세션 실제 본문 조회 근거 누적.
| 범위 | 제어·변경·실패 경계 |
|---|---|
| 3360-3638 | OpenCode pinned archive SHA256 검증 후 .new/mv, 실패 시 기존 major 유지; 외부 upgrader 경로 별도, marker/plugin/bashrc 변경, 사용자 plugin 보존 시도. |
| 3640-4247 | oc-limits/point-default 및 lane별 Python provider 동적 import, installed limit 보존, proxy 또는 foreground direct port, file key reference. |
| 4248-4495 | generated config .new/replace, 사용자 config 최초 install 또는 merge, 여러 merge 실패 허용, deny/permissions 및 compaction/limit/default 별도 갱신. |
| 4501-4630 | pi/omp regenerate 실패 허용, opencode-web config hash 변경 시 sudo restart, foreign launcher 보호, v1 --yolo/v2 --auto. |
| 4640-4758 | installed.json path 확인, unit_answers/text_lane_answers 공통 port health, Bolt/Qwen4 prepare→switch→stop→proof, 실패 시 stop/switch/start 복귀 시도 실패 허용; proof는 비어 있지 않은 생성 및 ! 반복 거부, 정확한 READY/identity 확인 아님. |
| 4761-4842 | bind/port로 cockpit URL 표시 및 로그인 코드 발급, record_install marker 삭제 후 conformity record 실패 허용; no-service에서도 apply_context_configs 실행(SA01-F19 호출 확인), 기록 후 종료. |
| 4843-5016 | 기존 unit backup 및 chown, template 선택/esc render, Flash launcher bash -n, pending launcher/needs/base 개별 변경, apply_context_configs 후 unit_put; secondary 제외 타 unit disable. |
| 5017-5173 | 다른 boot unit disable, proxy script/unit 변경 및 enable, deprecated drop-in 삭제, daemon-reload; secondary 종료, 일반 boot enable/note. |
| 5174-5448 | ATS/side boot/starts-none 경로, proxy restart 및 dashboard/agent/side installer 호출(실패 허용), 신규 Qwen4 proof 실패는 die; side-boot 기록 후 exit. |
| 5449-5568 | no-start 종료는 이전 enable/disable 및 파일 변경 이후; fingerprint/running/health/최근 loading으로 keep 판단, other stop 및 own stop/start, install-starts marker, smoke 생성 및 proxy restart/health. |
| 5569-5965 | old image 제거 안내(명령 출력), client fit, dashboard/agent, 19 side installer 준비 상태, speech, 신규/explicit proof 선택, beside proof와 text engine 정지 후 순차 proof 분리; original engine proof 및 proxy 복귀 실패 die. |
| 5966-6172 | 요약 상태는 proved/installed/units/unproved/failed/off 구분; 64G Bolt 및 128G recommended Qwen4 전환, fallback 시도, full 기록 exit0; startup failed/restart 증가/timeout die, 전역 rollback 아님. |

### 정적 결함 후보
- SA01-F20 (OBSERVED_SOURCE, P3/P8): install.sh:1397→lanes/lanes.sh:140-165→68-83, plan exit 2590-2608 이전 text_lane_migrate 호출, helper 내부 PLAN_ONLY 차단 없음. 조건에 따라 text-lane/text-lane-before/text-lane-sglang 기록 변경. plan의 무변경 안내와 불일치 가능. 기존 marker migration 기능은 보존, 실행 NOT_RUN.
- SA01-F19 보강: 4825-4826 no-service에서 apply_context_configs 호출 확정. 4992-4995 service 경로도 config 변경 후 unit_put 별도, pending/failure 시 일관성 검토.
- SA02-F05/SA05-F08/F10: 4668-4710, 5886-5965 전환 및 proof 실패 복귀 시도와 전역 transaction 구분. 4949 EXIT trap은 임시 파일/marker/keeper 정리이지 engine rollback 아님.
- SA06-F07 (OBSERVED_SOURCE, P4/P8): 5560-5565,5955-5960 proxy health curl -s 종료코드만 확인(HTTP 오류 배제 없음). 4644-4664/4718-4758/5522-5549 common port 및 nonempty generation과 실제 target identity/정확 응답 구분. 실제 HTTP 오류/잘못된 owner 재현 NOT_RUN.
- SA09-F05 보강: 4019-4020 deny 생성, 4264-4267 적용, 4338-4347 실패 무시, 4587/4615 auto/yolo launcher. 실제 권한 검증은 별도.

E1 주요 root 제어 흐름 지도 기록 완료; 모든 세부 pin/문자열/helper 내부 검증을 완료로 승격하지 않는다. E2-E4 및 F/G/H에서 교차 호출 및 누락 검토. 단계1 OPEN, 5/8, MERGE_HOLD. 신규 fixture/제품/운영 NOT_RUN.

## 2026-12-12 P0.4-1 E2 — get.sh 전체 bootstrap 분기
입력 ffafaa6db051462e49682a4c49b1cb34f64565a6, blob 024f799800a9d86d655a97a8b6ac6606447253a5, 422행 전체 조회. SOURCE_ONLY.
| 줄 | 실제 제어·변경·실패 경계 |
|---|---|
| 1-50 | strict shell, main wrapper 및 HOME 정규화, sudo 거부/ALLOW_ROOT 예외. |
| 51-119 | upstream origin 및 기본 clone 경로, this_repo 문자열 패턴(legacy substring, 현재 이름 suffix, host 제한 없음), highest_tag 가중 합산, cwd/DIR/default clone, origin 오류 출력 credential redaction. |
| 120-150 | stable/edge 마지막 옵션 우선, channel marker 기본 stable, 나머지 ARGS 전달, write_channel 실패 허용. |
| 151-240 | origin main fetch 및 tags fetch(후자 실패 허용), release API→remote numeric tag→local tag fallback, tag 존재 검사 및 fetch, stable rollback 안내 또는 edge origin/main. 기존 local tag 존재와 remote object 동일성 검증 별도. |
| 241-285 | main/stable 외 branch/detached 거부 또는 FORCE_UPDATE, tracked dirty 거부 또는 stash. fetch는 이 검사 이전. |
| 286-338 | keep_aside/against: 대상에 새로 추가된 경로 및 상위 file/symlink, directory 충돌, untracked/ignored 파일 복사 cp -pP, mktemp 백업 디렉터리, 복사 실패 시 reset 전 exit. 목록 생성 process substitution 실패 전파 및 동시 writer 보호 별도. |
| 339-388 | detached/local stable commit backup branch -f, target branch checkout -qf/-qB, 이후 ahead 검사 및 force backup. 원래 branch/commit 보존 의도와 ref 강제 갱신 및 부분 변경 구분. |
| 389-422 | untracked 안내, reset --hard TARGET_REF, channel 기록, cd 및 exec bash install.sh. install 실패해도 checkout/channel rollback 없음. |

- SA01-F21 (OBSERVED_SOURCE, P0.5/P3/P8): get.sh:61-66,182-200,409-418 origin 문자열 허용 및 stable local tag fallback/동일명 tag 유지와 실행 대상 provenance. 기존 origin 검사/backup 보호 유지. 원본 upstream 정책은 현재 spark-ai-platform 통합 브랜치/Alzeo baseline/force 금지 정책으로 그대로 실행하지 않는다.
- SA01-F22 (OBSERVED_SOURCE, P3/P8): get.sh:93,156-169,268,346-388,409-418. --plan은 ARGS로 전달될 뿐 clone/fetch/stash/checkout/reset/channel 변경을 막지 않는다. SA01-F20과 구분. 거부/실패 안내가 전체 Git ref/worktree 무변경을 의미하지 않음.
- SA01-F03/F07 보강: backup 및 NUL path 처리와 별개로 짧은 SHA backup branch -f, 목록 오류, 동시 변경, install 실패 후 복구 계약 검토. 실제 clone/reset/fixture NOT_RUN.
E2 root 전체 주요 분기 기록 완료, E3/E4/F/G/H 및 E1 세부 잔여 유지. 단계1 OPEN, MERGE_HOLD.

## 2026-12-12 P0.4-1 E3 — root uninstall 전체 주요 분기
입력 37d586186c52421d55f40bc01b1f91838589985f, CI 48979921323 SUCCESS. uninstall.sh blob 87f22390a8bd451334c28477e94a1115a32b0cac, 460행 전체 본문 조회. E1-B/E2 기존 상세 기록 확인 및 보존.
| 줄 | 소스에서 확인한 변경/보존/실패 경계 |
|---|---|
| 15-78 | HOME 정규화, HF_CACHE/PLE_DIR/Flash-Local marker 및 unit mount에서 경로 추출, 기본값 합산, list/yes/help/unknown 처리, lanes.sh 및 docker_session. list는 신규 Docker group 부여를 호출하지 않음. |
| 84-136 | local image repo 및 알려진 base image/HF repo 목록, TensorFold pin 추출, Docker ID 축약 기준 중복 제거 및 모든 alias 조회, Docker info 실패 시 inventory 생략. PLE glob 및 marker SHA64 이름 필터, rm_cmd는 writable directory 관측. |
| 138-249 | 25 unit, 3 drop-in, sudoers/wrapper, runtime 경로(env→WorkingDirectory→기본), config/backup/pair/marker/launcher/client, Docker refs/HF weights/PLE/spill/cache 조회. 실제 소유권이나 참조 배타성 검증은 아님. |
| 250-260 | list-only는 inventory 출력 후 exit0, 이후 실제 삭제 분기 미진입. --yes와 같이 전달되어도 list가 우선. |
| 261-310 | 고정 privileged 대상 존재 확인 후 sudo 승인 시 25 unit disable --now 및 20 container 이름 rm -f 실패 무시; GPU cap reset 실패해도 marker 삭제; unit/drop-in/sudoers/wrapper 제거 및 daemon-reload 후 PRIV_DONE=1. sudo 거부는 privileged 변경 보류; PRIV=0은 foreground 이름만 제거 시도. |
| 317-359 | PRIV=0 또는 PRIV_DONE=1에 한해 image/video/H3 runtime 지정 하위 경로 삭제, 영상 outputs 비어 있을 때만 rmdir, 생성 frame 패턴 제거, embed/clipstral/OCR config runtime, speech venv/llama.cpp/server 삭제 및 models 유지. 환경·unit 경로를 신뢰, 이 분기에서 canonical containment/owner 검증 없음. |
| 361-408 | repo marker 문자열이 있는 oc/claude-local launcher 제거(권한 거부와 독립); sudo 거부 시 config 유지, 그 외 --yes/TTY y/Y로 purge. client provider 제거 실패 허용, config suffix 검사 후 일반 rm -rf 또는 sudo --one-file-system fallback. |
| 410-460 | 이미지 전체 alias, 알려진 HF repo, speech models, PLE glob/marker copy+part, spill/cache 삭제 명령은 출력만 함. PLE 경로 single quote escape 적용, 다른 path/ref 출력은 동일 수준의 escaping 확인 안 됨. 실제 명령 실행은 operator 별도 결정. |
### 후보 및 교차 연결
- SA01-F04/F05/F06 기존 후보 보강: 고정 이름/파일 존재, disable/rm 실패 무시, PRIV_DONE과 실제 정지 완료 구분; GPU reset 실패에도 marker 삭제, provider 제거 실패 후 key 삭제, sudo 거부에도 launcher 제거. 삭제 승인과 runtime ownership/정지 확인은 별도 계약.
- SA01-F23 (OBSERVED_SOURCE, P2/P3/P8): 152-167,317-359,394-395. 환경·unit에서 얻은 runtime 경로, config suffix, symlink/mount 및 canonical owner 검증 차이. 삭제 범위가 알려진 하위 디렉터리로 제한된 기존 보호와 user outputs 보존 의도는 유지. 실제 삭제 실행 제외.
- SA01-F24 (OBSERVED_SOURCE, P2/P3/P8): 95-119,410-459. Docker inventory unavailable와 empty 구분, image ID alias 및 공유 모델 참조, 출력 명령의 시점/quoting/owner 검증. PLE marker 기반 후보와 실제 파일 identity 구분. 출력은 실행/승인이 아님. SA04-F05/F07/F13 및 SA05-F03 연계.
E3 주요 분기 기록 완료. E4 및 F/G/H 교차 누락 확인 잔여. 사용자 재확인: 문서 정리만, 신규 Fixture 작성·시험/실제 Engine/서비스 전환/제품 변경 제외이며 마감 전제 아님. SOURCE_ONLY, 단계1 OPEN, 5/8, MERGE_HOLD.
