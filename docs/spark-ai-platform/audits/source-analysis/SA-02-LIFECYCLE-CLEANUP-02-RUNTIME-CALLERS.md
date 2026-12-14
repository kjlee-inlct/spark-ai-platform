# SA-02 — Runtime·전환·제거·복구 호출 경계

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-02](SA-02-LIFECYCLE-CLEANUP.md), 분할 입력 commit 7ca443b84b2c367e53882e583151c978a1cd6322, 원본 blob 052bc305f877504cec6d07d4aa4718e6420e633f, 원래 줄 61–120. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 범위이며 최신 수용 판정과 전체 순서는 대표 문서를 따른다.

---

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
