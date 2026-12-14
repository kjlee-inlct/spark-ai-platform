# SA-01 — 초기 근거 및 설치 호출자 지도

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-01](SA-01-INSTALL-UPDATE.md), 분할 입력 commit daebf153fee8672aeb5c42922d8f9c9b6feb4397, 원본 blob 766fca877749273f1a84583edaeccd4f0082080a, 원래 줄 1–124. 현재 수용 판정은 대표 문서를 따른다. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 문서의 범위이며 전체 순서는 대표 인덱스에서 확인한다.

---

# SA-01 - 설치·업데이트

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4-1 분석 범위, 잔여 경계 명시). 관련 Task: P0.2, P0.4.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 아래 날짜별 근거 및 H 종합 참조(초기 미확인 기록 보존).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 (2026-12-13)
P0.4-1 DONE / REVIEWED (합의 범위, 사용자 승인). 기존 실제 근거와 F/G/H의 미확인 범위는 유지하며 전수 검토나 실제 안전성 인증으로 해석하지 않는다. [최종 수용 정정](README.md). 아래는 이전 검토 기록이다.

## 이전 검토 상태 — P0.4 단계 1 재점검 (2026-12-12)
SOURCE_REVIEWED (대표 범위), 전체 파트 IN_PROGRESS. 검토 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f. 후속 상세 감사: [Installer audit](../INSTALLER-AUDIT.md) 및 [Security audit](../SECURITY-AUDIT.md). 단계 1 범위 수용은 전체 함수/분기 분석 또는 실제 안전 시험 PASS가 아니다. 운영 및 위험 재현 NOT_RUN. [재점검 근거](README.md).

아래 초기 템플릿의 미확인/NOT_RUN 문구는 작성 당시 역사적 기록이다. 최신 판정은 본 절과 날짜별 후속 근거를 따른다. 기존 기록은 보존한다.

## 목적 및 조사 범위
get.sh, install.sh, lanes/install-*.sh, dashboard/install-*.sh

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
기준 commit b9daebe61bbb82f5fbf58de06970971be5082dd0. 아래는 실제 조회한 코드의 해당 줄을 대상으로 한 부분 검토이며 전체 설치 감사가 아니다.

| 경로 및 blob SHA | 줄 | 관측된 동작 |
|---|---|---|
| get.sh / 024f799800a9d86d655a97a8b6ac6606447253a5 | 93, 184-185, 418 | 저장소 clone, 릴리스 조회, install.sh exec |
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 1099-1371, 5012-5084, 5140-5172 | 기존 unit enable 상태 관측 및 부팅 대상 변경 |
| install.sh | 4679-4755, 5498-5508, 5889-5953 | 엔진 정지/시작 및 증명 경로 존재 |
| install.sh | 5189-5190, 5633-5634 | dashboard 설치 스크립트 호출 |

호출 흐름: get.sh -> install.sh -> systemctl 및 dashboard/install-dashboard.sh. 설치는 읽기 전용이 아니며 부팅 상태와 실행 상태에 영향을 줄 수 있다. 재사용 후보 REVIEW. P0.4에서 옵션별 분기, 소유권, 실패 및 복구 계약을 확인한다. 실행 시험 NOT_RUN.

## 2026-12-11 / P0.2 설치 의존 진입점 추가
기준 134eecf46d002b3a9237d8e5dc1f67698d821288. dashboard/install-dashboard.sh (c87926af58eef482f89482a012604d51b41bd19e) 105,109: sudoers visudo 검사 및 unit enable --now; 156-157: 제거 명령 구성. 실제 권한 설치/제거 및 오류 복구는 P0.4 REVIEW. 운영 시험 NOT_RUN.

## 2026-12-11 / P0.2 분석 마감
주요 진입점 범위 완료. 기존 근거 보존, 상세 설치/권한 분석은 P0.4에서 이어간다. IN_PROGRESS, 운영 시험 NOT_RUN. [마감 검토](../P0.2-CLOSURE.md).

## 2026-12-12 / P0.4 설치 경계 부분 검토 (SOURCE_REVIEWED)
기준 commit 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380. 실제 조회 소스의 아래 범위만 판정한다. 기존 기록 보존.

| 경로 / blob SHA | 줄 | 관측 및 위험 후보 |
|---|---|---|
| get.sh / 024f799800a9d86d655a97a8b6ac6606447253a5 | 48, 93, 156-202, 250-278, 292-326, 345-409 | Alzeo origin 고정, fetch/tag 선택, tracked 변경 거부 또는 stash, 충돌 파일 복사, branch backup 및 hard reset. SA01-F01/F02: 플랫폼 origin 분리 및 충돌/복사 실패 검증 필요. |
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 13, 24-25, 65-71, 1099-1371, 2342-2344 | ERR 안내, 임시 파일 교체, root 직접 실행 제한, boot 상태 읽기 및 shell eval. SA01-F03/F07/F08: 재실행 안내는 트랜잭션 보증이 아니며 입력 신뢰 및 권한 경계 검토 필요. |
| uninstall.sh / 87f22390a8bd451334c28477e94a1115a32b0cac | 277-309, 318-355, 376-399 | sudo 확인 후 unit 정지/disable, 고정 이름 docker rm -f, unit/sudoers 제거; 일부 실패 무시; 설정 삭제 별도 질의. SA01-F04/F05/F06: 이름만의 소유권, 정지 실패 후 진행 및 부분 제거 위험 후보. |

재사용 판단 REVIEW: 다운로드/설치/정리 권한을 분리하고 소유권 및 실패 후 상태 검증을 우선한다. 위험 후보는 P0.4 단계 4/6에서 확정/분류하고 P3/P8 계약에 연결한다. 실행 시험 NOT_RUN; lane installer와 dashboard installer의 상세 분기는 미완료. 실제 시스템 변경 없음.

## 2026-12-12 / P0.4 설치 모드 및 실패 경계 보완
기준 commit c9ac08724f60703a3c9d765bb5c038caf5b65c11. install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a: 2406-2422 side_mode의 --no-smoke/--units-only 선택 및 --no-service 제한; 2616-2645 절대 경로/문자 제한, fstab 미마운트 검사, GPU/도구 검사; 4679-4709 prepare/switch/stop/prove 및 실패 시 이전 lane 복원 시도(일부 오류 무시); 5012-5038 boot lane disable. 설치 모드의 부작용과 복구 성공 여부를 구분한다. SA01-F03/F08 보완 근거, SA-02/04/05 교차 참조. 실행 시험 NOT_RUN.

## 2026-12-12 / P0.4 단계 2 fetch 경로 초안
기준 6d21afdf792bc1007697ddb6d61c43c5d21196d8. prepare/switch/공통 vLLM/llama.cpp/TensorFold helper 및 ckpt-fetch/gguf-fetch의 실제 호출 근거를 [Installer audit](../INSTALLER-AUDIT.md)에 기록했다. blob/줄 및 권한, 변경 경계, 미검토 내부 분기 명시. 실제 다운로드 NOT_RUN.

P0.4 단계 2 추가: 20개 lane installer의 모드/변경 호출 행과 blob SHA를 [Installer audit](../INSTALLER-AUDIT.md)에 기록. tools/mirror-pins.sh 외부 쓰기 경계 SA01-F09 후보는 [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md) 참조. 실행 NOT_RUN.

P0.4 단계 3 보완: gguf-fetch.py 114-151의 최초 HF_ENDPOINT 및 credential 전달, redirect scheme/hostname/port 동일 조건을 [Security audit](../SECURITY-AUDIT.md)에 연결. SA01-F10 후보(P4/P5/P8). 외부 요청 및 재현 NOT_RUN.

## P0.4 필수 마감 범위 (2026-12-12 사용자 지시)
상태: IN_PROGRESS / 마감 미충족. 전체 P0.4 설치·업데이트 분석 종료가 필요하다. 4개 root 진입점 중 설치/업데이트/제거 경계, 20개 lane installer의 모드별 분기, dashboard installer, 공통 fetch/build/patch/helper 및 독립 extras, 외부 bootstrap/update/mirror의 호출·파일 변경·권한·실패/복구. 공유 호출은 SA-02/04/05/08/09의 실제 근거를 연결한다. 이름/Blob 대조만으로 종료하지 않는다. P8 구현/실기 시험과 분석 완료는 분리한다. [범위 및 검증 기준](README.md). 기존 분석 근거 유지. 위험 등록부와 단계 7 확인 전 REVIEWED로 전환하지 않는다.

## 2026-12-12 / 단계 1 보완 B: Unit/Launcher 생성·설치 호출자
검토 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f, CI 48929855169 SUCCESS. 병행 위험 등록부 초안 commit e0f06475fd02bc6899cef773f9d34bcd077a4e63 (CI 48930578679 SUCCESS)이 추가되어 변경된 7개 Markdown 경로를 확인, 기존 기록을 보존하고 최신 부모로 반영한다. 20개 installer의 실제 parser/render/install/remove 호출 행을 조회했다. 표는 주요 진입점 근거이며 모든 모드 내부 분기의 수용은 아니다.

### Lane별 호출자 지도
경로 lanes/install-<이름>.sh. 모두 --no-smoke/--uninstall parser 존재, speech 제외 19개 --units-only/--prepare 지원. F=--fetch, S=--stage FILE의 명시 parser 지원. 해당 옵션 미지원이어도 switch-model 등 독립 경로 존재 가능. --no-smoke는 proof 생략이지 read-only가 아니다.

| installer | blob SHA | parser 줄 | 추가 mode | render/설치/제거 줄 | 호출 구조 |
|---|---|---|---|---|---|
| clipstral | 561f3c13cc5486bb9e998b8f0cf2c20b6a84a5c5 | 57-68 | F,S | 171-172;190-225 | 직접 render/unit_put/제거 |
| cyber-frost-35b | 1ea5bf531b991a6b544932bcbf0fd8f256664dd4 | 53-65 | F,S | 173-189;196-214 | TensorFold render, vlane_put_unit/제거 |
| embeddings | b90e91373066a6b18764596017aa3cafad864c2b | 56-67 | F,S | 171-172;190-225 | embed 이름, 직접 render/unit_put/제거 |
| flash-local | be99cb7a26c2a3953b51efa677df41952a338731 | 67-80 | S | 173-178;406-458;475-490 | 직접 render, vlane_put_unit/제거 |
| flash-unsloth | 679fd52e4d775f73f0c9afb18c3fc5a1b885e236 | 68-81 | F,S | 280-283;310-357;372-391 | llama.cpp, vlane_put_unit/제거 |
| image-h3 | 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4 | 55-62 | 없음 | 185-186;214-239 | native, 직접 unit_put/제거 |
| image | d1031bd5b9389fd3beb809d38b54abe897eb2a72 | 47-54 | 없음 | 154-155;197-233 | native, 직접 unit_put/제거 |
| inkling | 440d5ace725a568670c6a8195d0d388bed6e93b1 | 53-64 | S | 104-106;111-132;147-151 | SGLang, vlane_put_unit/제거 |
| kolibri | c9b88f9e8459c88b762b4b386a3d0954041c0cd9 | 59-66 | 없음 | 143-147;152-163 | vLLM, vlane_put_unit/제거 |
| lfm25 | 68062cf847b6d71e3c7598b944a5dc25a43aa6ca | 51-62 | S | 108-110;115-134;149-153 | SGLang, vlane_put_unit/제거 |
| lfm3 | d8142443b9eb41e8369320ffd72cff5fd8932ab7 | 49-57 | S | 106-109;115-138;150 | vLLM, vlane_put_unit/제거 |
| nemotron-super | 72bda7a208e9f338c30ef0fd0d9add8700478fb5 | 52-59 | 없음 | 121-125;141-142 | vLLM, 공유 qwen38-nemotron runtime tag, vlane_put_unit/제거 |
| nemotron | e9f40e5c7109a7ac0ac2e70a550dee18896f2667 | 50-57 | 없음 | 130-134;150-151 | vLLM, 공유 qwen38-nemotron runtime tag, vlane_put_unit/제거 |
| ocr | a43d430eeb737d4f6c5621d5261f6c4d772ebe2f | 50-55 | F,S | 229-230;251-288 | 직접 render/unit_put/제거 |
| ornith-122b | b4b8d91786ab806ee402d184b3032453bd196185 | 49-57 | S | 106-110;123-164;180 | vLLM, seccomp/template 의존, vlane_put_unit/제거 |
| qwen4-35b-fp8 | 83768b343d0d7f99e26b1356e551259fdd23baf0 | 52-60 | F,S | 173-189;214 | TensorFold, vlane_put_unit/제거 |
| qwen4-35b | 6c3be59143b9e2eb4c67b731ba46ec23bde557be | 60-67 | S | 151-153;158-183;203 | SGLang, start patch, vlane_put_unit/제거 |
| speech | cc87122b36745055b31595a2e0c8a0994d334783 | 45-46 | 없음 | 132-151;308-328 | native, 직접 unit/launcher 설치/제거 |
| transcribe | 36f8b7e9c6952558993b0598a4966aae906fb7da | 57-64 | F,S | 137-139;145-175;199 | llama.cpp, 직접 unit_put, vlane 제거 |
| video | d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a | 53-60 | 없음 | 165-166;220-232 | native, 직접 unit_put/제거 |

### Root installer 및 추가 unit
| 파일 / blob | 실제 줄 | 관측 |
|---|---|---|
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 4851-4867,4917-4998 | sudo timestamp, unit .bak-preupdate 복사/chown; LANE=flash 또는 sglang 기본→1m→MEM_CLASS=64 override. SGLang 3 variant는 같은 UNIT_PATH의 대체 template. render_tpl sed escape, mktemp/EXIT cleanup, Flash PLE mkdir 및 launcher bash -n, pending 또는 교체, config 적용 뒤 unit_put. |
| install.sh (동일 blob) | 2280-2320,5118-5190 | side_install 자동 update는 units-only/PENDING_FORCE/.needs로 runtime 교체 보류; 그 외 installer 위임. Keepalive 별도 sed/직접 sudo install/enable, stale ceiling/warmup 제거, reload, SECONDARY 조기 종료, 조건부 primary enable 및 proxy restart, dashboard 호출. |
| dashboard/install-dashboard.sh / c87926af58eef482f89482a012604d51b41bd19e | 85-109,123-124,156-157 | 임시 unit, sudo 설치, sudoers visudo/설치, reload/enable --now/try-restart, 제거 안내. |
| dashboard/install-agent.sh / 4c08e61586cdaec9e1051df9c6b8ee5fe2ca013c | 263,279-305,355,404 | PATH 제한, mktemp/trap, Python replace로 capability/auto/serve flags 렌더, placeholder 검사, sudo install/reload/enable --now/try-restart. 실제 env/권한은 후속 SA-09. |
| tools/extras/cake-ingress/setup.sh / 2d5ca328e96bad813a9d0b5c771ba898bdd02b17 | 17-19,39-42 | disable --now 실패 무시 후 unit/wrapper 제거/reload; 설치 render/sudo install/reload/enable --now. |
| lanes/install-speech.sh (위 blob) | 132-151,308-328 | 두 mktemp 및 placeholder 검사, launcher 755 후 root unit 644/reload, active/changed이면 restart, SPEECH_BOOT=1 enable --now, 그 후 no-smoke 종료. 제거는 unit/launcher/runtime, 모델 보존. 공통 pending helper 우회. |

25 service template = root 직접 5개(Flash, SGLang 기본/1m/64, keepalive) + lane installer 20개. 2 launcher = root Flash와 speech installer. 27/27 주요 생성 호출자 연결. 실제 등록되는 unit 수와 template 수는 다르다. Dashboard/Agent/CAKE 별도.

### 공통 helper
- lanes/lanes.sh / d75c47ba8ab76d76bab06bbda481a70a25d92814:316-324 unit_put_waits: PENDING_FORCE 또는 old_needs empty/unknown-only이고 new_needs nonempty이면 보류, old known missing이면 교체 가능. 331-358 unit_put: 동일→same 및 pending clear; 조건부 pending; 그 외 clear 후 dependency/comment-only 수정은 sudo install + 이전 mtime 복구(deps), 실제 변경 sudo install(new). 533-550 unit_pending_put/clear: basename 기반 .tmp 후 mv, .needs 및 .base 별도 기록, base SHA 실패 허용, Flash launcher pending 존재 시 unit clear 생략.
- lanes/vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a:215-275 vlane_put_unit: placeholder 거부, boot-enabled unit의 bind source 누락 시 기존 유지 또는 pending, unit_put 결과별 reload, LANE_FILES 및 older-state 기록. 51-64 vlane_uninstall_unit: boot 관측→disable --now 실패 무시→unit 삭제/reload→이전 boot 대상 복원. SA02-F01/F05, SA05-F03/F08.
- lanes/sglang-lane.sh / 2168737865e247b8d1fe946211b8799081131cc7:22,28-55 공통 helper source, preflight/secrets 설치, start patch 파일 .new/mv, YAML 생성 실패 거부; 61-73 이름 기반 container 제거 실패 무시, pin_untag, 전용 cache 제거/필요 시 sudo, checkpoint 보존.
- lanes/llamacpp-lane.sh / ba299950062bf26e24872190610983a634eb3315:21,51-57,64-70,77-105 공통 helper, GGUF fetch/template patch, preflight/file checker 설치, 이름 제거/pin_untag, 다른 unit의 checker 참조 검색, 공유 파일 유지/제거, checkpoint 보존.
- lanes/tensorfold-lane.sh / 4d1eb15a7150aca97403fdeea413c456ddee2949:148-170 tlane_render_unit blob dir readonly mount, 쉼표/공백 거부, ckpt_fetch_user, model/draft/view/bind/port 및 placeholder 검사; 180-194 fetch/service file 설치, 201-203 제거 진입점. view 내부/공유 참조 추가 검토.
- stage는 start scripts/cache/view 생성과 결합 가능. template render, root 설치, daemon reload, enable, runtime start, health, rollback은 별도 증거로 구분한다. 기존 동일 내용/placeholder/보류 보호 REUSE 후보, 다중 파일 commit 및 권한 계약 REFACTOR 후보.

SA01-F03/F04/F05/F06/F08, SA02-F01/F04/F05, SA05-F02/F05/F08 연결. 신규 SA05-F10은 [SA-05](SA-05-SERVICES-OWNERSHIP.md) 참조. 20개 모드별 실제 mutation·실패·복구, 전체 helper, root get/install/uninstall/switch 분기와 실제 실행 미완료. SOURCE_ONLY / NOT_RUN.
