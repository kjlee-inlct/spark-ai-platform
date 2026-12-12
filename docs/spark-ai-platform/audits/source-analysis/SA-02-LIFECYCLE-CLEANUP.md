# SA-02 - 실행·정지·전환·정리

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4-1 분석 범위, 잔여 경계 명시). 관련 Task: P0.2, P0.4.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 아래 날짜별 근거 및 H 종합 참조(초기 미확인 기록 보존).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 (2026-12-13)
P0.4-1 DONE / REVIEWED (합의 범위, 사용자 승인). 기존 실제 근거와 F/G/H의 미확인 범위는 유지하며 전수 검토나 실제 안전성 인증으로 해석하지 않는다. [최종 수용 정정](README.md). 아래는 이전 검토 기록이다.

## 이전 검토 상태 — P0.4 단계 1 재점검 (2026-12-12)
SOURCE_REVIEWED (대표 범위), 전체 파트 IN_PROGRESS. 검토 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f. 후속 상세 감사: [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md). 단계 1 범위 수용은 전체 함수/분기 분석 또는 실제 안전 시험 PASS가 아니다. 운영 및 위험 재현 NOT_RUN. [재점검 근거](README.md).

아래 초기 템플릿의 미확인/NOT_RUN 문구는 작성 당시 역사적 기록이다. 최신 판정은 본 절과 날짜별 후속 근거를 따른다. 기존 기록은 보존한다.

## 목적 및 조사 범위
switch-model.sh, uninstall.sh, lanes/prepare-lane.sh, lanes/run.sh, dashboard/lifecycle.py

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-11 / P0.2 진입점 검토 (SOURCE_REVIEWED)
기준 commit b9daebe61bbb82f5fbf58de06970971be5082dd0. 부분 소스 검토, 운영 시험 NOT_RUN.

| 경로 및 blob SHA | 줄 | 관측된 동작 |
|---|---|---|
| switch-model.sh / 2bc44c0102b505e117d60dc056b3b7416575848f | 85, 226, 304-346, 383-384 | 대상 허용 목록, fetch 컨테이너, unit 변경 및 enable/disable, 수동 엔진 전환 안내, opencode 재시작 |
| lanes/prepare-lane.sh / a788acea32b383f0d2af3d0e6ec357466a3862dd | 66-73, 157, 271, 281-306 | 이미지 pull, switch-model --fetch, lane installer --prepare 분기 |
| lanes/run.sh / 78b89624a493a9bf4d19780db0be6f27c0b77b2f | 123-150 | SGLang 서비스/컨테이너 확인 후 foreground docker run |
| uninstall.sh / 87f22390a8bd451334c28477e94a1115a32b0cac | 61-68, 250-251, 277-309, 395, 414-459 | 목록 모드, 서비스 disable/stop, 이름 기반 컨테이너 제거, 설정 제거 및 추가 reclaim 명령 표시 |
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 5609, 5679, 5689, 5743, 8099, 8421, 8534, 8924, 9088-9124 | switch/fetch/clients/prepare argv, 삭제 작업 함수, action 진입점 및 차단 판단 호출 |
| dashboard/lifecycle.py / 39671d1ecb574593fca4513692d44f77fc282439 | 547, 654-690 | 상태 도출 및 action 차단 판단 함수 |

호출 경계: Cockpit action -> switch-model 또는 prepare-lane -> lane installer/fetch; CLI run은 별도의 foreground 경로; uninstall은 별도 삭제 진입점. 단일 Runtime Manager 목표와의 합치 여부는 P0.4/P3에서 조사한다. 이름 기반 삭제 및 foreground 실행은 소유권 검토 후보이며 확인된 결함으로 단정하지 않는다. 모든 분기 및 동시 실행 안전성은 미검증. REVIEW 유지.

## 2026-12-11 / P0.2 엔진별 공통 helper 진입점 추가
기준 134eecf46d002b3a9237d8e5dc1f67698d821288. 실제 소스에서 다음 진입점 확인.

| 경로 / blob | 줄 | 역할 |
|---|---|---|
| lanes/vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a | 51-57,146-150,215,339-347,362-387,444-448 | unit 제거, runtime 제거, unit 설치 helper, fetch, 증명 start/restart, 기존 lane 복구 |
| lanes/sglang-lane.sh / 2168737865e247b8d1fe946211b8799081131cc7 | 22,28,47,61-63 | vLLM 공통 helper source, service/start 파일, runtime 제거 |
| lanes/llamacpp-lane.sh / ba299950062bf26e24872190610983a634eb3315 | 21,51,64,77,88-92 | 공통 helper source, fetch, template, service 파일, runtime 제거 |
| lanes/tensorfold-lane.sh / 4d1eb15a7150aca97403fdeea413c456ddee2949 | 24,78,97-135,148,180,189,201-203 | 공통 helper source, fetch/view, unit render, runtime 제거 |

공통 vLLM helper에 세 엔진 helper가 의존하는 구조다. 각 installer의 실제 호출 분기, engine-secrets, sglang-start, speech launcher 내부와 전체 안전성은 REVIEW로 남긴다. [서비스 진입점](SA-05-SERVICES-OWNERSHIP.md) 참조. 운영 시험 NOT_RUN.

## 2026-12-11 / P0.2 분석 마감
주요 진입점 범위 완료. 기존 근거 보존, 상세 호출/정리/복구 분석은 P0.4에서 이어간다. IN_PROGRESS, 운영 시험 NOT_RUN. [마감 검토](../P0.2-CLOSURE.md).

## 2026-12-12 / P0.4 대표 lifecycle 경계 부분 검토 (SOURCE_REVIEWED)
기준 commit 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380. 기존 P0.2 기록에 추가한다.

| 경로 / blob SHA | 줄 | 관측 |
|---|---|---|
| switch-model.sh / 2bc44c0102b505e117d60dc056b3b7416575848f | 85-122, 199-226, 289-346, 383-391 | 대상 allowlist, fetch-only 종료 함수, pin eval, host-network fetch 컨테이너, staged unit 설치, disable/enable 및 daemon-reload, 실제 엔진 전환은 안내로 분리되는 Kolibri 분기, opencode restart. |
| lanes/run.sh / 78b89624a493a9bf4d19780db0be6f27c0b77b2f | 17-19, 120-150 | pin eval, image 존재 검사, qwen38-sglang active 및 이름 기반 running container 검사, foreground docker run --gpus all. |
| lanes/prepare-lane.sh / a788acea32b383f0d2af3d0e6ec357466a3862dd | 69-83, 144-157, 241-271, 293 | image pull, disk room 검사, pin eval, fetch 위임, host-network fetch, lane installer --prepare 위임. |

SA02-F01: unit의 boot 목표와 실제 serving 상태가 분리되므로 동일 상태로 취급하면 안 된다. SA02-F02: foreground 사전 검사와 실행 사이 경쟁 및 다른 lane과의 전역 GPU 소유권 미확인. SA02-F03: prepare/fetch는 읽기 전용이 아니라 이미지/모델 저장소 변경 경로다. 후보 판정 REVIEW; 재현 및 전체 분기/lock/복구 검증 미완료. SA01-F04~F06과 교차 검토한다. 운영 시험 NOT_RUN.

## 2026-12-12 / P0.4 공통 lane 제거 및 복구 경계 보완
기준 commit c9ac08724f60703a3c9d765bb5c038caf5b65c11. lanes/vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a: 51-64 vlane_uninstall_unit (disable --now 실패 무시, unit 제거, boot 복원); 146-166 vlane_uninstall_runtime (이름 기반 컨테이너 제거, image prune, 전용 cache 제거, 공유 auth 보존 여부를 고정 unit 목록으로 판정, checkpoint 보존); 362-410 vlane_prove (기존 active lane 관측, EXIT trap, start/restart, health/restart count/생성 확인); 434-455 journal 내 key 검사, vlane_restore_lane의 stop 실패 무시 및 이전 lane start 실패 경고. SA02-F04: 공유 middleware/cache 참조 및 소유권 계약 필요 (P3/P5). SA02-F05: 검증 성공과 복구 성공 분리 및 복구 후 상태 관측 필요 (P3/P8). 후보 REVIEW, 실제 실행/복구 NOT_RUN.

## 2026-12-12 / P0.4 단계 2 호출 경로 초안
기준 6d21afdf792bc1007697ddb6d61c43c5d21196d8. cockpit.py blob 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4의 7957-7991,8099-8141,8421-8463,8534-8577,8924-8958 실제 삭제/flush/abort 경로를 [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md)에 연결했다. 재계획 및 사용 확인 보호 유지; registry 내부와 외부 동시 실행 검증 미완료. 신규 실행 시험 NOT_RUN.

## P0.4 필수 마감 범위 (2026-12-12 사용자 지시)
상태: IN_PROGRESS / 마감 미충족. 전체 P0.4 실행·정지·전환·정리 분석 종료가 필요하다. start/stop/restart/switch/prepare/download/cleanup/delete/rollback의 UI/CLI/systemd/자동/독립 경로, 25개 unit/2개 launcher 및 공통 helper, cache/image/container/PLE 소유권, 경쟁/부분 실패/재시도/복구를 분석한다. 모든 관리 부작용 경로의 근거 또는 근거 있는 제외가 필요하다. P3/P8 구현 및 실기 시험은 별도. [범위 및 검증 기준](README.md). 기존 분석 근거 유지. 위험 등록부와 단계 7 확인 전 REVIEWED로 전환하지 않는다.

추가 실제 소스: systemd/qwen38-flash-launch.sh.template / 38440b0eabdeab14eb31db0ea190176063650d1f:24,40-41,103-110. 종료 78 분기, PLE_DIR 생성 및 이름 패턴 기반 파일 제거, credential helper 및 Docker 실행 경로. SA02-F04 및 SA04-F05와 연결하여 제거 범위/소유권·실패 조건 후속 확인. 실제 실행 NOT_RUN. lanes/sglang-start.sh / c480bde799c7c0e4b94c54ca22cc4f0c2f649f1c:5-6의 entrypoint patch 연계 주석 확인; Python helper 실제 변경 및 실패 분기는 추가 검토 대상.

## 2026-12-12 / 단계 1 보완 A
[SA-05 서비스·launcher 전수 경로 대조](SA-05-SERVICES-OWNERSHIP.md) 참조. 입력 c4d5874c1f5240ca8d130ddd07ee4ec8fe894e9a. Docker 20 unit 이름 기반 사전 제거/정지, SGLang variant 공통 이름, stopping marker 6개, flash PLE 삭제 및 memory 부족 후 launch, speech ASR/TTS wait/kill. SA02-F01/F02/F04/F05 근거 확대. 실제 렌더·설치/삭제 호출자, 내부 helper 및 전체 실패/복구 분기 미완료. IN_PROGRESS, 운영 NOT_RUN.

## 2026-12-12 / 단계 1 보완 B: 전환 및 제거 호출자
입력 7693f5dfb2adb450e87d71d48d89f6493e10628f. [SA-01](SA-01-INSTALL-UPDATE.md)의 생성자 지도와 연결. switch-model.sh / 2bc44c0102b505e117d60dc056b3b7416575848f:2540-2604 invocation image 선택/inspect, disk room, host-network fetch/cache writable; --fetch도 다운로드 부작용. 2614 checkpoint patch 후 2622-2664 27b 고정 .switch-stage, model/KV/memory/revision 검증, sudo install 및 pending clear. 2668-2703 Flash launcher rewrite, quant/model/revision/bash -n 검사 후 사용자 영역 install 755/pending clear. 2725-2810 다른 boot lane disable, target enable, text_lane_note/reload(실제 serving start/stop 별도). 2818-2835 legacy proxy drop-in 생성/reload/restart. 단일 transaction/rollback이 아니다. SA02-F01/F03/F05, SA05-F08.
uninstall.sh / 87f22390a8bd451334c28477e94a1115a32b0cac:265-309 privileged 대상 확인, sudo 승인 시 고정 unit stop/disable/container rm 실패 무시, GPU clock 해제 시도, unit/drop-in/sudoers/wrapper 삭제/reload, PRIV_DONE=1; sudo 거부 시 해당 변경 보류; privileged 대상 없으면 foreground 이름 제거. 317-355 native runtime 및 일부 출력 정리, 사용자 영상 보존. SA01-F04/F05/F06. 정지 실패와 삭제 권한 구별. [SA-05 pending 적용](SA-05-SERVICES-OWNERSHIP.md)에 부분 실패 상태 전이 및 신규 SA05-F10 연결. 모든 target 및 제거/복구 분기, 실제 실행 미완료.

## 2026-12-12 / P0.4-1 보완 C1: 7개 installer의 lifecycle 경계
[SA-01 모드 내부 흐름](SA-01-INSTALL-UPDATE.md), 입력 ae6169018272c3b738dedbe8d210bf114dc86d76. clipstral/embeddings/OCR는 units-only도 beside_port_moved(629-635)를 통해 active port 변경 시 restart 가능. image는 no-smoke/older-state 및 QWEN38_KEEPS_SERVING 미설정 시 restart(244-249). speech는 full/no-smoke 공통으로 active/changed restart 및 SPEECH_BOOT enable --now(322-328). image/image-h3/video proof는 마지막 관측 active unit만 복원 시도하고 stop/start 실패를 무시 또는 안내한다. 기존 SA02-F05의 실패 및 복구 경계 보강. SA01-F11/F12 소스 후보 연결. 실제 실행 NOT_RUN, 전체 lifecycle 미완료. 이 세션은 단계 1만 진행.

## 2026-12-12 / P0.4-1 보완 C2
[SA-01](SA-01-INSTALL-UPDATE.md) 13개 installer 및 vllm-lane.sh 51-142,362-455, transcribe 247-319의 unit 제거/boot 복원/client 변경/agent restart 및 proof EXIT 복원. 단일 마지막 active unit 관측, stop 오류 무시 및 start 실패 안내는 이전 generation/전체 서비스 회복 보증 아님. SA02-F05 근거 확대. Flash-Local stage/room, TensorFold view 교체는 SA01-F13/F14와 연결. 운영 NOT_RUN, 단계 1 OPEN.

## 2026-12-12 / P0.4-1 보완 D1: 복구 및 작업 관측
lanes/lanes.sh d75c47ba8ab76d76bab06bbda481a70a25d92814:68-246 현재/이전 lane 파일별 기록, legacy migration, 준비된 후보 탐색 및 enable만 수행; 600-654 최초 active 후보/stop 상태/mtime 추정 및 port restart. SA02-F01/F05 보강. 1310-1403 run_mark/runs_beside는 PID+시작 시각으로 PID 재사용을 구별하고 자기/부모 프로세스를 제외하지만, marker 실패 성공 반환 및 /proc 관측 실패 skip, 전체 Python 오류 무시, 다른 모든 변경 진입점을 포괄하지 않음.
SA02-F06 (신규 상세 소스 후보 / OBSERVED_SOURCE): 탐색 결과 없음과 배타 실행 권한 획득을 구분한다. 동시 check-then-act, marker 생성 실패, PID 조회 오류, 다른 UID/HOME 및 독립 직접 명령의 fixture 필요. 기존 관측 기능은 조건부 REUSE, lease/lock 여부는 호출자 전수 이후 판단. 실제 race NOT_RUN. [SA-01](SA-01-INSTALL-UPDATE.md).

## P0.4-1 D3
[SA-01](SA-01-INSTALL-UPDATE.md)의 YaRN/KV/template 순차 변경 및 backup/restore, pending 적용 후 patch 실패를 SA02-F05/SA01-F17과 연결. 실제 rollback NOT_RUN.

## P0.4-1 D4
[SA-01](SA-01-INSTALL-UPDATE.md): ple-table.py 281-335 및 installer 162-199 stale/marker cleanup, file checker 실행 차단과 실제 lifecycle ownership 분리. SA04-F13/F14 및 SA02-F06 연결. 실제 cleanup/start NOT_RUN.

## P0.4-1 D5-A
[SA-01](SA-01-INSTALL-UPDATE.md): run.sh foreground, prepare-lane.sh pending/side dispatch, install.sh marker 이전 Docker grant와 runs_beside. SA02-F07 및 SA02-F06/F05. 실제 충돌/복구 NOT_RUN.

## P0.4-1 D5-B
[SA-01](SA-01-INSTALL-UPDATE.md)의 20 installer caller 인덱스와 SA02-F05/F06/F07, prepare/run 및 registry 상태 경계 연결. 사용자 2026-12-12 명시: P0.4-1은 정적 소스 분석 및 문서 정리만 수행한다. 실제 Engine 실행, 서비스 전환, 신규 Fixture 시험 작성/실행 및 제품 코드 수정은 범위 제외. 기존 시험 소스와 기존 결과는 근거로 조회할 수 있으며 문서 CI 상태 확인은 유지. 신규 시험이나 실기 검증은 이 단계 완료 조건이 아니며 후속 Task의 검증 후보로만 기록한다. 기존 SA08-F05 수정 및 PASS 기록 보존.

## P0.4-1 E1-B/E2/E3 교차 근거
[SA-01](SA-01-INSTALL-UPDATE.md)의 root install/get/uninstall 상세 기록 참조. 입력 37d586186c52421d55f40bc01b1f91838589985f. uninstall.sh 261-408: sudo 거부와 config/runtime 유지, launcher 제거 독립, disable/rm 실패 무시와 PRIV_DONE, GPU cap marker 제거. 410-459 데이터 삭제는 명령 출력만. SA02-F01/F05/F06, SA01-F23/F24 연결. E4 및 전체 마감 잔여. 문서 전용.

## P0.4-1 E4 교차 근거
입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18. [SA-01](SA-01-INSTALL-UPDATE.md) 상세 분기 참조. switch-model.sh 106-111,179,502-579,2614-2810,2933-2964: fetched 출력과 실제 적용/serving 분리, pending 및 boot 순차 변경, 마지막 active unit 관측과 전체 rollback/lease 구분. SA02-F05/F06/F07 보강. 정적 소스/문서만, 실행 제외.

## P0.4-1 F-A — 독립 설치 및 host lifecycle 교차 근거
입력 b3efe51149e6a841962e4e905cd9d4e90090d227. [SA-01](SA-01-INSTALL-UPDATE.md) F-A의 dashboard/agent install enable/restart/postcheck 및 독립 CAKE/Chromium/CVE extras 설치·제거, image build/tag 경계 참조. SA02-F04/F05/F06 및 SA01-F26~F28 연결. 특히 host 정책의 이전 상태 복원과 성공 문구를 구분한다. F-B UI/자동 mutation 및 실제 caller 마감 잔여. 실행 제외.

## 2026-12-12 P0.4-1 F-B1 — UI 및 자동 lifecycle 실행권한 지도
입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1, CI 48985116824 SUCCESS. SOURCE_ONLY. 다음은 실제 코드 조회 및 선별 분기 근거이며 실행 시험이 아니다.
| 경로 / blob SHA | 줄 | 관리 경계 |
|---|---|---|
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 5574-5748,8580,8969-8993,9078-9151,10398-10404 | action table: unit/speech_boot/boot_off/switch/flush_cache/abort_all/fit_opencode/diag_bundle/delete_strays/smoke/gpu_clock/fetch/clients/prepare/delete_image/apply_pending/delete_runtime/delete_repo. HTTP action→closed enum validation→선별 lifecycle gate→nonblocking JOB_LOCK→job thread. stop endpoint 별도. |
| 같은 파일 | 5919-6192 | in-memory job ID/상태, switch 출력 suffix로 committed 판정, fetch/prepare/switch만 취소 허용, process group TERM/KILL, root process 생존 가능, /proc activity 미관측 시 idle 확정 안 함, deadline 및 status, lock release 후 state refresh. Python job 분기에는 subprocess watcher와 같은 공통 timeout 적용 없음. |
| 같은 파일 | 4984-5104 | pending stale 시 제거 및 실패, Flash launcher missing 시 제거/거부, unit_needs rc/lacks 검사, previous 파일 best effort, Flash atomic replace 및 patch, 일반 unit fixed stage/sudo install/reload/patch, patch 실패 시 base 갱신·pending 유지, reload 실패 시 patch 성공이면 pending 제거 후 실패 응답. restart 별도. |
| 같은 파일 | 3002-3060,3162 | 자동 client fit: ready text unit 및 activation, lower-only 정책, start_action 202 이후 activation 기록(실제 job 성공 이전). |
| 같은 파일 | 3977-4047,6095-6109,6153-6159 | recovery mark InvocationID 및 시각, write failure 무시, restart 실패 시 systemd job/InvocationID 확인 후 제거, 조회 오류는 mark 보존. |
| 같은 파일 | 4456-4578 | pool guard idle/quiet/usage/cooldown 기준 direct POST flush_cache(DRY_RUN 보호), wedge 최초 진단 wrapper 및 파일 기록, autoheal/zombie restart는 start_action 경유, cooldown timestamp는 수용 전 기록. |
| 같은 파일 | 2201-2215,9055-9075,10563-10594 | memory floor direct abort 경로, boot GPU clock 설정 job이 samplers보다 먼저 시작, startup frame sweep 및 listener/relay 시작. 세부 abort/sweep 분기 다음 검토. |
| dashboard/lifecycle.py / 39671d1ecb574593fca4513692d44f77fc282439 | 654-721 | 상태 누락을 stopped로 취급, start/restart에서 다른 ENGINE_UNITS orphan/busy 거부, switch/update_stack/prepare transitional 차단, stop/restart 경고. 독립 CLI/systemd 권한 획득은 아님. |
| dashboard/static/js/base.js / 9cbcfa809d7451f02ce48501f583d14989449cb4 | 1184-1269,1325-1420,1601-1622,1634-1698,2426 | POST action, browser Load의 prepare/apply_pending/switch/stop/start 또는 restart 계획; beside/OCR memory 예외, stale 및 다른 pending target 제외, boot와 client-only 선택; 개별 job 완료 대기 및 stop 관측 대기, 실패 시 현재 단계에서 중단/재시도, 전체 자동 rollback 없음. success는 lane booting 안내. |
| dashboard/static/js/lanes.js / 84ff2e4a4e09159ad5e864cc53f382addbe33249 | 47-89 | Load→askJourney, stop/start 직접 action, beside enable/disable 또는 boot_off/switch, 경고 및 journal. |
| dashboard/static/js/ops.js / 1113cbd96a9bc39c8f20c206a6292009560d8f29 | 553-629 | Library repo/image/runtime delete plan 조회, readers/users/mount/obtainable 확인 및 경고, delete action 요청. 실행 시 서버 재계획 보호와 UI 시점 차이. |

### 기존 보호와 잔여 위험
- SA02-F08 (OBSERVED_SOURCE): cockpit.py 9121-9136/5962/6168, base.js 1634-1698. LIFE snapshot gate가 JOB_LOCK 획득 전에 수행되며 lock은 개별 job/process 내부이다. 브라우저 journey 전 단계 또는 독립 CLI/auto direct flush/abort를 포괄하는 lease 아님. browser 중단/로그아웃 및 step failure 후 이전 변경이 유지될 수 있다. 기존 allowlist/lock/stop wait 보호는 조건부 REUSE, transaction/owner authority는 후속 계약 후보. SA02-F06/F07 연계.
- SA02-F09 (OBSERVED_SOURCE): cockpit.py 5943-5945/5998-6025/6078-6088/6116-6172. 출력 기반 취소 경계, root descendant/container/systemd job의 생존 가능성, Python job timeout 차이. 종료 표시와 실제 작업 정지 증명 분리. 신규 시험 요구하지 않음.
- SA05-F10 보강: pending backup 실패 무시, fixed stage, reload 실패 후 pending 제거 및 patch 실패 retry 경계. SA09 자동 caller 및 SA06 recovery mark 연계.
- 자동 동작 구분: autoheal/zombie/autofit/boot clock은 동일 action lock 경유, pool guard 및 memory floor는 직접 호출. direct 경로의 전체 guard/abort/sweep 분석은 F-B2에 남긴다.
F-B1 기록 완료. F-B2 삭제 handler/registry, direct abort/sweep 및 잔여 lifecycle caller, extras 잔여, E1 세부/근거 대조 후 F-C 판정. SA01/02 IN_PROGRESS. 신규 Fixture/실기/제품 변경 제외.

## 2026-12-12 P0.4-1 F-B2-A — 삭제 계획·실행 및 자동 abort/cleanup
입력 0b21964fbcced11b00d6d0847c5b08461ef83add. CI 48985512923 FAILURE: policy job 150667940296, 기존 layout test의 이동 경로 검사에서 F-B1 상태 문서 6개에 적힌 독립 도구 축약 경로를 검출. 본 커밋에서 해당 표현만 정정하며 제품/시험 코드 변경 없음. 기존 실패 이력 유지.
| 파일 / blob SHA | 줄 | 관측된 경계 |
|---|---|---|
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 1286-1355,2170-2232,7957-8020 | abort는 proxy 우선, SGLang direct fallback, 다른 engine의 direct abort 미지원 명시, 일부 성공과 실패 구분. memory floor는 cooldown 시도/성공 별도 및 DRY_RUN 보호, JOB_LOCK 외부 직접 호출. manual flush는 engine별 미지원/HTTP 400 busy 거부. smoke는 local routing header 및 응답 substring 검증. |
| 같은 파일 | 8099-8141 | stray scan 새로 수행, per-revision plan 재검사 후 blob unlink→snapshot rmtree, cache invalidation. 도중 오류 시 앞서 삭제된 항목 자동 복구 없음. partial scan의 실제 보호는 registry_snapshot 내부 판정에 의존. |
| 같은 파일 | 8217-8334 | process cmd/fd/maps 관측 및 권한 오류 skip; unit 상태 미응답 보호, Docker timeout과 nonzero 구분, repo reader는 unit/argv/env/process 기반, runtime mount 관측은 realpath 상하위 비교 및 JSON 오류 skip. |
| 같은 파일 | 8360-8463 | Hub revision file list 조회, partial/keep/reader guard, 최대 4 parallel upstream verdict, lose enum, reader 재검사 후 적용, disk free before/after. |
| 같은 파일 | 8474-8505,8534-8585 | image inspect ID/tags/digests, stack name/keep guard, ancestor containers 및 unit 참조, 이름별 non-force rmi, inspect 재조회. timeout은 미확정, nonzero inspect는 gone으로 분류. |
| 같은 파일 | 8719-8765,8883-8958 | runtime allowlist/known child paths/working-directory override, permission precheck, user/mount 재검사, speech refusal, rmtree 또는 symlink unlink, disk delta. |
| 같은 파일 | 10515-10530 | startup frame sweep: video busy guard, 두 지정 디렉터리 이름 패턴 unlink, OSError 무시. busy 판정 함수 세부 확인 잔여. |
| dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | 368-406 | revision hash/ref guard, unreadable ref 보존, 같은 repo의 다른 snapshot 참조 제외, own blob parent 제한. |
| 같은 파일 | 428-558 | directory access precheck, 최근 incomplete guard, keep pattern 및 shared store .refs, inode/blocks 계산, 외부 blob 보존, unreadable/empty shared refs는 shared 파일 보존. |
| 같은 파일 | 587-623 | 계획 적용: whole repo realpath rmtree 및 symlink/lock folder 제거 또는 개별 unlink, shared blob/refs/lock 삭제 및 fixed .tmp refs rewrite. plan 자체의 동시성 lease/재검사 없음. |
| 같은 파일 | 637-693 | upstream git/LFS hash 대조: symlink blob 이름+크기 shortcut, 최대 64MiB 내용 hash, 지정 installer rewrite 허용. identical은 cached 파일 verdict이며 upstream 전체 completeness 또는 재다운로드 보증 아님. |

### 상세 후보
- SA02-F10 (OBSERVED_SOURCE): cockpit.py 8217-8334,8439-8446,8548-8560,8934-8948; reader/mount 상태 재검사와 삭제 권한 lease 분리. process 접근 불가 및 Docker nonzero/JSON 오류, 이름 기반 image alias 변경과 inspect error의 의미 분리 필요. 기존 fail-closed timeout/keep/non-force 보호는 유지. SA04-F07/F08 및 SA02-F06/F08 연결.
- SA02-F11 (OBSERVED_SOURCE): registry.py 482-488,514-525,587-623. 최근 incomplete/refs 기반 계획 및 own/shared 구분은 보호 기능. whole repo realpath 삭제, lock 파일 제거, refs fixed tmp 및 계획 후 새 참조 경쟁은 별도 소유권/경로/원자성 계약 후보. 기존 SA04-F05/F07/F15와 연결. 신규 시험/실제 삭제 없음.
- SA02-F12 (OBSERVED_SOURCE): cockpit.py 1295-1355,2201-2232,7957-8020 및 F-B1 direct pool guard. proxy와 direct abort capability/partial success 구분, 관측 시점/activation binding, direct guard와 관리 job의 독립성. 자동 abort와 서비스 stop을 혼동하지 않음. SA06/04 연결.
F-B2-A 주요 삭제 및 abort 경계 기록. 잔여: registry_snapshot partial/keep 생성, runtime table/cache path helpers, image_plan 후반, video busy/sweep, 기타 독립 도구 caller/E1 잔여 및 F-C. 실제 실행 및 신규 fixture 제외. SA01/02 IN_PROGRESS.

## 2026-12-12 P0.4-1 F-B2-B — Registry 관측 완전성·삭제 대상 식별·자동 정리
입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2, CI 48985940240 SUCCESS. F-B2-A의 문서 경로 정정에 대한 기존 CI 성공 확인. 직전 세션의 실제 소스 조회 결과를 기존 후보와 대조해 기록한다.
| 파일 / blob SHA | 줄 | 관측된 경계 |
|---|---|---|
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 5550-5564,9478-9497,9500-9544 | 고정 unit 목록에서 읽기 오류를 빈 문자열로 대체, cache realpath dedup 및 hub 존재 확인. pin 재조회 결과의 missed를 partial로 사용; partial이면 모든 stray 삭제 거부. 개별 cache scan OSError는 skip하고 partial에 추가하지 않음. installed unit revision 문자열 보호. |
| 같은 파일 | 9550-9627 | Docker tag/digest listing, target checkpoint/draft/allow/parts 및 H3 encoder 관측, video refs/main, pin/parts 누락 unknown. 여러 cache에서 complete 후보 발견 가능; 현재 installed unit이 실제 읽는 cache의 identity 증명과 구분. |
| 같은 파일 | 8152-8208,8337-8348 | library-keep 이름/digest/ID 보호 및 scan 기반 enum, keep 파일 OSError는 빈 dict; scan enum exception은 거부. 별도 lane의 부분 모델 keep은 target complete 판정 및 allowlist 의존. |
| 같은 파일 | 8504-8526 | image unit 참조, unique size 조회, local built tag prefix 또는 registry inspect 성공으로 obtainable 판단, DockerRootDir 미조회 시 '/' mount fallback. 재생성 recipe/digest 동일성 보증 아님. |
| 같은 파일 | 8638-8716 | realpath dedup; Flash PLE unit mount/default의 패턴 파일과 완료 marker(본체 존재 시), Flash-Local mount/chosen/default 및 TABLE_COPIES 64hex 목록, regular/non-symlink file 및 .part, 목록 마지막. compile cache는 mount directory/ancestor 보존하되 unit read 실패 시 mount 목록 없음; speech WorkingDirectory 기반 child 목록. |
| 같은 파일 | 4887-4898,4955-4981 | pending .base 없으면 stale=False; 기존 base read/hash 오류는 stale=True. patch 대상은 PENDING_UNITS, source read 실패/--model-path 부재는 성공 no-op. target 기본값 및 revision main fallback, shell helper 호출 timeout 300. |
| 같은 파일 | 7494-7523,7526-7571,10515-10530 | video list 조회 예외 시 busy=False, individual poll unknown; handoff watcher generation/run change/terminal/missing 또는 deadline 후 staged unlink, turbo 해제, lock release; startup sweep는 busy guard 이후 두 폴더의 패턴 삭제. |
| 같은 파일 | 1350-1363 | proxy 실패 뒤 vLLM/llama.cpp/TensorFold direct abort 미지원 거부, 나머지 SGLang direct 호출; F-B2-A abort 마지막 분기 보강. |
| dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | 113-160,185-255 | cache/pin regex 추출, image rows parsing/engine name filtering; safetensors index 및 split/component/extra/GGUF 존재 검사. 파일 크기/hash의 실제 무결성 인증 아님. |
| 같은 파일 | 307-362,696-716 | incomplete 최근 mtime, stat 오류 skip, repo bytes st_ino dedup(논리 st_size), revision bytes dev+inode dedup, classify 최초 revision→pin var 및 repo membership, pinned/pin-elsewhere/stray/unmanaged. 물리 blocks/공유 store 및 실제 reader 증명과 구분. |

### 기존 후보 대조 및 추가 관측
- SA02-F10/F11 및 SA04-F07/F08/F15 보강: partial의 명시 보호는 유지하되 unreadable cache/unit/keep와 실제 부재를 구별해야 한다. library-keep OSError와 missing의 동일 반환, registry cache scan skip이 partial에 미반영, installed unit revision 검색의 불완전성은 동일 관측 계약 문제로 연결한다. 신규 중복 ID 생성하지 않음.
- SA04-F05/F10/F12/F13 보강: PLE 이름/manifest 및 non-symlink 보호, compile-cache mount 폴더 보존, snapshot existence 검사와 canonical owner/hash/physical usage의 구분. image obtainable prefix/registry inspect는 재현성 또는 provenance 인증 아님(SA01-F28).
- SA05-F10/SA02-F05 보강: pending base가 없는 legacy/불완전 상태와 정상 일치 구별, patch no-op 성공과 실제 patch 검증 분리. 기존 stale hash 및 retry 보호 유지.
- SA02-F13 (OBSERVED_SOURCE): cockpit.py 7494-7507/7514-7523/7537-7561/10515-10530. admission/startup sweep의 조회 실패=not busy와 poll unknown 처리 차이, handoff deadline 이후 lane job 잔존 가능성과 staged 파일 정리. 상태 UNKNOWN이면 보존하는 정책 및 run identity/파일 귀속, lock release와 실제 종료 구분 필요. SA02-F09/SA09 안전 경계 연결. 실제 위험 재현 없음.
- SA02-F12 보강: abort 마지막 unsupported/fallback 분기 확인. 기존 proxy-first 보호 유지.
F-B2-B 문서 반영 완료. SA01/02 IN_PROGRESS. 다음 F-B2-C 독립 도구 실제 호출자/잔여 plugin 및 E1 세부, F-C 수용 조건 대조. 신규 시험/실기/제품 변경 제외.

## P0.4-1 F 마감 — Lifecycle 분석 산출물
입력 800b98044a611621227a0d4a0a83369172f4a211, CI 48987847346 SUCCESS.
| 범위 | 누적 실제 근거 | 후속 설계 판단 |
|---|---|---|
| CLI 및 root | A~E4: switch/prepare/run/uninstall, mode별 변화/복구 | 명시 옵션과 사전 검사 REUSE; 전역 owner 및 rollback REFACTOR |
| systemd/launcher | A~D: 25 unit/2 launcher 및 공통 helper | 단위 실행 계약 조건부 REUSE; 독립 실행·재시작 통합 authority 필요 |
| UI/자동 | F-B1: action table, browser journey, job lock, autoheal/zombie/autofit/boot 및 direct guard | allowlist/lock/InvocationID 조건부 REUSE; 전역 lease·실패/취소 상태 REFACTOR |
| Cache/image/runtime/PLE | F-B2-A/B: plan/apply, refs, reader/mount, pending 및 staged cleanup | 재검사/keep/대상 제한 REUSE; 관측 UNKNOWN/공유 소유권/부분 변경 계약 보강 |
판정: **F 산출물 마감, SOURCE_REVIEWED (주요 운영 변경 경계)**. SA02-F01~F13 및 교차 근거 보존. 실제 시험 NOT_RUN.
명시적 미확인: 일부 간접/독립 caller, 세부 분기 및 모든 자동 경로의 전수 증명, 외부 프로세스와의 실제 경쟁 및 복구 검증. 미확인 안전 경계는 H 잔여 판정에 포함하고, 실제 구현/운영 시험은 후속 승인 범위로 구분한다. 전체 파트 수용 충족 선언 아님. F의 새 하위 단계 없이 G/H만 진행.

## P0.4-1 H 최종 판정
입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 해당 파트 F/G 종합 산출물은 문서 범위에서 마감. 검토된 경계 SOURCE_REVIEWED, 미확인 범위는 위 F/G 절 참조. 전체 파트 수용은 IN_PROGRESS 유지(기존 수용 조건 부분 충족). 추가 하위 분석 단계 없음. [통합 인덱스](README.md)의 H 최종 판정과 동일. 실제 운영 NOT_RUN, 신규 시험 제외. 기존 모든 근거 보존.

## 2026-12-13 P0.4-1 최종 수용 정정
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자 승인에 따라 해당 파트의 합의된 P0.4-1 분석 및 문서 범위 REVIEWED, 단계 1 DONE. 위 H의 IN_PROGRESS 수용 보류 판정은 이력으로 보존하고 본 판정으로 대체한다. F/G/H의 미확인 범위는 그대로 유지; 전체 안전 감사 수용 및 실제 시험과 구분한다. [통합 인덱스](README.md). 신규 분석/시험/제품 변경 없음.
