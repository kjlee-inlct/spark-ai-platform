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

## 2026-12-12 / 단계 1 보완 C1: 7개 비텍스트 Lane Installer의 모드별 내부 흐름

기준 commit ae6169018272c3b738dedbe8d210bf114dc86d76, platform-ci 48931132991 SUCCESS. 사용자 지시: 이 세션은 P0.4-1 소스 분석 및 그 인수인계 문서만 수행한다. 단계 2~7의 수용, 위험 등록부 편집, 제품 수정, 신규 Task/외부 비교 연구, 운영 작업은 수행하지 않는다. 병행 작업의 기존 기록과 MERGE_HOLD는 보존한다.

범위: clipstral, embeddings, ocr, image, image-h3, video, speech의 실제 소스 및 선별 공통 helper. B의 parser/생성자 지도에서 mode 내부로 확장한다. 다음 표의 full은 기본 실행이며 no-smoke는 full 또는 해당 mode의 proof 생략 옵션이지 별도 read-only mode가 아니다. 아래는 정적 SOURCE_REVIEWED이며 실행 시험 NOT_RUN.

### 1. 모델·코드 설치형 3개: clipstral / embeddings / OCR

| 파일 / blob | 주요 줄 및 함수 | 실제 동작 및 실패 경계 |
|---|---|---|
| lanes/install-clipstral.sh / 561f3c13cc5486bb9e998b8f0cf2c20b6a84a5c5 | 130-164 put_code/drop_old_code/missing_gb/fetch_model; 166-182 uninstall; 190-226 render/install/stage; 233-259 fetch/units; 263-291 image/prepare/full; 296-327 proof | 코드 디렉터리명은 소스 연결 내용 SHA 앞 12자리. stage는 지정 파일 render 후 종료. fetch는 필요한 disk 검사와 gguf-fetch.py 호출. units는 code/unit 설치, 포트 변경 시 restart 가능, 오래된 code 삭제. prepare는 image inspect/pull/tag/unpin 후 model fetch, unit 미설치. full은 prepare 동작 후 service 설치; proof는 health 및 reference vectors 검사, 기존 active면 유지, 새로 시작한 경우 EXIT stop 시도. uninstall은 disable --now 실패 무시, unit 삭제/reload, pending clear, 이름 기반 Docker 삭제 실패 무시, untag 및 code 삭제. 모델 및 image 본체 보존 의도. |
| lanes/install-embeddings.sh / b90e91373066a6b18764596017aa3cafad864c2b | 130-164,166-182,190-226,233-262,266-294,299-330 | clipstral과 동일 구조로 별도 코드/model/port. 차이: units-only에도 256행 unpin_stale 호출(실패 무시), 즉 Docker tag 변경 가능. full/prepare는 279-280 tag/unpin. reference vectors proof는 329-330. |
| lanes/install-ocr.sh / a43d430eeb737d4f6c5621d5261f6c4d772ebe2f | 158-186 put_code/running_code_dir/drop_old_code; 187-222 model/PDF fetch; 224-243 uninstall; 251-289 service/stage; 294-320 fetch/units; 324-349 prepare/full; 353-384 proof | stage는 지정 파일 render만. fetch는 model과 PDF wheel을 함께 준비(단순 모델 fetch가 아님). wheel 기존 marker 존재 시 skip, 신규 curl/size/SHA256 확인/zip unpack/chmod 후 기존 PDF_LIB 삭제 및 mv. units는 code/preflight/cache와 unit 설치, 포트 restart/old code 정리 가능. prepare는 image/tag/unpin 및 model/PDF, full은 service 추가. proof health/known page 검사. 제거 시 code/cache 및 unit/pending/tag, 모델 유지; cache 권한 실패는 별도 안내. |

공통 데이터 흐름: pinned repo/revision/file list → disk estimate(파일 크기 기반) → isolated Python fetch → cache; 소스 파일 → 버전별 code dir → rendered unit → unit_put → daemon-reload → 필요 시 restart. stage는 세 스크립트에서 install_service보다 앞서 종료하므로 해당 함수의 code 복사/권한 적용은 하지 않는다. 단, 호출자가 지정한 출력 경로를 쓰는 작업이며 일반 read-only 아님. 세 스크립트의 stage/fetch branch는 명시적 ARM64 gate보다 앞에 있다(clipstral/embeddings 224-250, OCR 287-311); 다른 선행 검사와 helper 동작은 별도. 공통 lanes.sh d75c47ba8ab76d76bab06bbda481a70a25d92814:629-635 beside_port_moved는 기존 port가 있고 바뀌며 active일 때 sudo restart, 실패는 안내만 한다. 따라서 units-only에도 서비스 재시작이 발생할 수 있다.

### 2. Native GPU Runtime형 3개: image / image-h3 / video

| 파일 / blob | 주요 줄 및 함수 | mode·부작용·오류 |
|---|---|---|
| lanes/install-image.sh / d1031bd5b9389fd3beb809d38b54abe897eb2a72 | 148-193 uninstall; 198-250 install_service; 291-315 room/units; 320-456 venv/source/patch/runtime; 464-485 prepare/full; 493-563 proof | units-only는 preflight 복사, unit 렌더/설치, 모델 변경 marker 제거 가능(222-225), same일 때 chmod 644. no-smoke 및 older-state이면 QWEN38_KEEPS_SERVING 미설정 시 restart(244-249), 실패 안내. prepare는 venv 생성/clear, pip upgrade/wheel, git clone/fetch/checkout/patch/overlay 및 runtime 검사 후 checkpoint 이전 종료. full은 ckpt-fetch로 weights 준비 후 service 설치. proof는 다른 active unit 이름을 기록, start/restart/health/PNG 형식·크기 확인, EXIT 복원 시도. 제거는 runtime 및 unit 정리, weights 보존. |
| lanes/install-image-h3.sh / 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4 | 181-210 uninstall; 214-246 install_service; 272-279 units; 287-417 runtime/disk/dependency; 425-467 registry/prepare/full; 472-537 proof | units-only는 runtime/weights 이전 종료, older-state 안내. prepare는 venv/pip/source/overlay 및 별도 FA4/FlashInfer 설치, 신규 FlashInfer wheel SHA 확인 및 cleanup, registry mapping 검사 후 종료. full은 model 및 text encoder fetch, unit 설치. proof는 1024 PNG 및 idle 관측, 다른 lane 재시작 시도. 제거는 runtime 및 unit, weights 유지. |
| lanes/install-video.sh / d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a | 159-197 uninstall; 207-242 install_service; 275-282 units; 289-417 runtime/disk/source/patch; 437-482 checkpoint/prepare/full; 488-585 proof | units-only는 outputs/config/preflight 및 unit 설치, runtime 전 종료. prepare는 main checkpoint를 건너뛰지만 fl2va이면 467-475 별도 Turbo adapter fetch를 시도하며 실패는 안내 후 계속. full은 variant별 allow 목록 또는 whole repo fetch, unit 설치. 모델/variant에 따라 smoke 강제 skip. proof는 health, video job poll, MP4 다운로드 및 size 검사; 생성 MP4는 남김. EXIT 다른 lane 복원 시도, 제거는 venv/source 및 pattern frame 제거, 생성 outputs/weights 보존. |

세 스크립트의 Runtime 변경은 기존 venv/source에 in-place 수행된다. venv --clear, pip upgrade, editable install, git checkout/patch 등이 개별 단계이며 실패 전 변경은 남을 수 있다. 기존 wheel/source/runtime marker 및 sanity 검사, pinned source, patch check/reverse-check, 단위별 retry는 재사용 후보이나 격리 build/promotion 및 정확한 이전 runtime 복구의 증거가 아니다. image/video의 patch reverse 실패 무시 후 fetch/checkout 분기를 포함한다. video의 adapter 선택적 실패는 base 준비와 adapter 준비를 별도 상태로 해석해야 한다.

### 3. Speech: 독립 CPU build/full install

lanes/install-speech.sh / cc87122b36745055b31595a2e0c8a0994d334783:
- 43-48 parser는 no-smoke/uninstall/help만 지원. 129-151 uninstall은 unit disable --now 실패 무시 후 삭제/reload, launcher와 unproved marker, venv/llama.cpp/server 삭제; models 보존.
- 155-183 ARM64/필수 패키지 확인, host_packages 호출 실패 무시 후 도구 재검사, disk 및 두 port 확인. host_packages 내부 변경 경계는 공통 helper 후속 확인 대상.
- 190-222 build stamp/실행 파일 존재 시 reuse; 아니면 pinned commit fetch, force checkout, 기존 build UI 삭제, CPU-only cmake build, 성공 후 stamp. 실패 전 소스/build 변경 가능.
- 225-254 venv clear/requirements SHA 기반 pip 설치 및 stamp, server 파일 교체; requirements stamp는 실제 환경 전체 무결성 증명이 아님.
- 256-291 pinned ASR/mmproj/Kokoro model/voices 다운로드, 기존 파일 SHA 검사, .part 이어받기 및 hash 검증 후 mv; HF_TOKEN은 지정 HF URL에 stdin header 사용. 279-283에서 선택하지 않은 ASR/mmproj 패턴 파일 제거가 voices fetch/voice validation보다 앞선다. 이전 model을 함께 보존하는 update 계약과 다름.
- 294-328 unit/launcher 렌더 및 적용, active/changed이면 restart, SPEECH_BOOT=1 enable --now 후 no-smoke 종료. 330-378 health, TTS/ASR round trip, EXIT 임시 파일 정리 및 필요 시 stop, unproved marker 제거. proof 실패는 설치 이전 상태로 전체 복구하지 않는다.

### 4. 관측된 위험 및 재사용 판단 (P0.4-1 소스 근거만)

- SA01-F11 (신규 소스 후보, OBSERVED_SOURCE): clipstral/embeddings:137-142 및 OCR:171-185의 old-code 정리. 전자는 installed/pending unit 문자열만 보호하며 OCR은 MainPID cmdline 기반 running dir을 추가 보호하지만 조회 실패를 빈 결과로 처리한다. grep 불일치와 읽기 실패가 동일 삭제 경로로 합쳐진다. unit 파일 교체와 실행 프로세스가 실제 사용하는 코드/공유 참조 사이의 identity 확인 필요. 실제 오삭제 재현 NOT_RUN.
- SA01-F12 (신규 소스 후보, OBSERVED_SOURCE): speech:197-220,227-253,275-291 및 image/image-h3/video in-place runtime 변경. speech의 force checkout/venv clear/기존 ASR 삭제 후 후속 다운로드 및 검증 실패 가능. 모델 보존형 uninstall과 update 중 기존 자원 제거를 구분. 단계별 실패, 기존 runtime/model 소유권, rollback 경계 추가 검토. 실제 장애 재현 NOT_RUN.
- SA01-F03/F05, SA02-F05 기존 후보 보강: proof EXIT에서 다른 lane 복원은 단일 마지막 active 이름 기록(image 493-513, H3 472-489, video 495-515), start 실패 안내, stop 실패 무시. 동시에 여러 active 또는 관측 실패 시 기존 상태 복원 보증이 아니다. no-smoke/units-only도 port 또는 older-state restart 가능. 기존 보호, pinned download, placeholder 검사, 실패 로그, 모델 및 사용자 출력 보존은 조건부 REUSE.
- SA04-F05 기존 공유 파일/삭제 경계에 old code 및 Speech 모델 교체 근거를 연결한다. OCR PDF wheel은 신규 archive hash/size 검증과 기존 marker skip을 구분하며 기존 PDF_LIB 제거 후 mv는 하나의 원자적 교체가 아니다.

이번 범위: 7/20 installer mode 내부 주요 흐름 분석. helper 전체, 환경변수 및 경로 신뢰/권한/모든 분기, 실제 시험은 미완료. 남은 13개 text engine installer 및 공통 helper, root 스크립트와 다른 SA 안전 범위를 계속 조사해야 한다. 신규 후보 ID는 상세 문서에만 보존하며 단계 6 위험 등록부는 이 세션에서 갱신하지 않는다. P0.4-1 OPEN / IN_PROGRESS.

## 2026-12-12 / P0.4-1 보완 C2: 나머지 13개 엔진 Lane Installer의 mode 내부 흐름
검토 입력 23604a99e945d5fcfda119813b6de7e437961ed0, CI 48931809717 SUCCESS. C1의 7개와 합쳐 20/20 installer의 주요 mode 내부 변경·실패·복구 경계 정적 검토. 모든 helper 및 모든 환경/예외 분기의 종결은 아님. 기존 C1의 사용자 범위 제한 유지: P0.4-1 상세 분석 및 인수인계만, 위험 등록부/단계 2~8 판정/제품/운영 변경 금지.

### 1. vLLM 계열 6개
| 파일 / 실제 blob SHA | 주요 줄 및 호출 | mode별 실제 동작 |
|---|---|---|
| lanes/install-flash-local.sh / be99cb7a26c2a3953b51efa677df41952a338731 | 150-225 MTP/uninstall/PLE choice; 285-434 template/context/YaRN/table; 439-551 service/room/stage/full/proof | --room은 table room helper를 호출하지만 211-225의 explicit PLE choice 쓰기/삭제가 선행 가능. stage는 template, cache에 index가 있으면 MTP 누락 시 fetch, table copy, cache mkdir 및 helper/seccomp 설치 후 render. units는 table mounts 및 cached template, service 설치, prepare는 image pull/tag/unpin과 요청한 1m 확인/선택 기록 후 종료. full은 table room→model fetch→MTP→template→table copy→unit→선택 proof. uninstall은 unit/client/runtime 정리 및 pin untag, context/template/effort/PLE choice 제거, Ornith unit 존재 시 seccomp 유지, marker 기반 table 복사본 제거. |
| lanes/install-kolibri.sh / c9b88f9e8459c88b762b4b386a3d0954041c0cd9 | 109-120 variant/wheel name; 141-171 uninstall/service; 174-233 units/build/prepare/full/proof | units는 공통 service 파일과 unit 설치 후 lane_prune_images까지 호출(166). prepare는 local image inspect 또는 base pull, mktemp wheel download+SHA256, plugin entrypoint 검증을 포함한 Docker build 및 tmp cleanup; checkpoint 이전 종료. full은 model fetch/서비스/proof. uninstall은 unit/client/cache/local image 정리, base와 weights 보존 의도. |
| lanes/install-lfm3.sh / d8142443b9eb41e8369320ffd72cff5fd8932ab7 | 104-111 uninstall; 115-151 render/service/stage; 155-196 preflight/full | stage는 cache mkdir 및 지정 출력 render. units는 service 파일 및 engine-secrets.sh YAML 생성/실패 거부 후 unit 적용. prepare는 image/tag/unpin만, full은 pinned model fetch/service/proof. 제거는 공통 vLLM helper. |
| lanes/install-nemotron.sh / e9f40e5c7109a7ac0ac2e70a550dee18896f2667 | 103 wheel name; 128-135 uninstall; 140-159 service; 162-219 units/build/prepare/full/proof | units와 full의 service는 공유 qwen38-nemotron repository image prune 호출(154). prepare는 existing local tag inspect 또는 base pull, b12x wheel SHA 검증/Docker build와 version 검사, tmp cleanup. full은 model/draft fetch 및 service/proof. uninstall은 공유 image repo에 대해 helper 호출. |
| lanes/install-nemotron-super.sh / 72bda7a208e9f338c30ef0fd0d9add8700478fb5 | 93-114 eval/pin import; 119-126 uninstall; 131-145 service; 153-191 modes | sibling installer에서 grep한 assignment를 eval, 동일 local tag 산출. units도 공유 repo prune 호출. prepare에서 local tag 없으면 install-nemotron.sh --prepare 실행 후 기대 tag inspect 재확인. full은 별도 model/draft fetch, service/proof. uninstall은 같은 image repo를 정리하되 별도 cache와 모델. |
| lanes/install-ornith-122b.sh / b4b8d91786ab806ee402d184b3032453bd196185 | 95-119 sibling pin/uninstall; 123-182 render/template/stage; 186-228 units/full | Flash-Local에서 image assignment eval. stage는 template patch 및 cache/seccomp 생성 후 render. units는 cached template patch 후 service; prepare는 공유 digest pull/tag/unpin, full은 model fetch+template+service/proof. uninstall은 자체 unit/client/cache/tag 및 template 정리, Flash-Local unit이 존재하면 공유 seccomp 보존. |

Flash-Local 세부 오류 분류(동일 blob): 313-342 config.json 없음(stage rc1, 그 외 rc2), RoPE 불일치 rc3, 다른 실패 rc1; 성공 시 override .new 후 replace. 406-434 explicit 1m 요청과 과거 선택의 거부/기본 window fallback을 구분, render 후 keep_choice. 344-398 table copy 실패 die, mounts rc2는 비어 있음, 기타 오류는 named+installed unit 비교를 거쳐 기존 mount 유지 또는 cache disk 사용. 162-199 uninstall은 installed bind 목록/저장 choice/default dir에서 marker가 있는 디렉터리를 선택, 64 hex 파일명과 .part 삭제 후 marker/rmdir. 정적 path/marker 근거이지 실제 소유권 증명은 아님. ple-table.py/flash-local-files.sh 전체는 후속 단계 1 분석 대상.

### 2. SGLang 계열 3개
| 파일 / 실제 blob SHA | 주요 줄 | mode별 실제 동작 |
|---|---|---|
| lanes/install-inkling.sh / 440d5ace725a568670c6a8195d0d388bed6e93b1 | 102-107,111-152,156-197 | uninstall unit/client/slane runtime; stage cache mkdir+render; units slane service 파일+unit; prepare image/tag/unpin; full pinned model fetch(144), service, reply/tool proof. |
| lanes/install-lfm25.sh / 68062cf847b6d71e3c7598b944a5dc25a43aa6ca | 106-111,115-154,158-199 | 동일 mode 구조, full은 model/draft 각각 pin fetch(145-146). partial download는 남을 수 있음. |
| lanes/install-qwen4-35b.sh / 6c3be59143b9e2eb4c67b731ba46ec23bde557be | 134,149-154,158-204,208-249 | target 선택 검증, stage cache 생성 및 slane_start_file(202)로 공통 start script도 변경 후 render. units/full service helper와 start.sh/.py 의존성 추적. prepare image/tag/unpin; full model/draft pin fetch. uninstall 3 repo 보존 안내 및 slane cleanup. |

### 3. llama.cpp 계열 2개
| 파일 / 실제 blob SHA | 주요 줄 | mode별 실제 동작 |
|---|---|---|
| lanes/install-flash-unsloth.sh / 679fd52e4d775f73f0c9afb18c3fc5a1b885e236 | 243-305 target/context/uninstall; 310-357 render/service; 366-442 fetch/stage/units/prepare/full | render에서 slot/context/load/YaRN/KV 및 shared-window 거부, keep_choice. fetch는 model parts와 draft disk 검사 및 llane_fetch. stage는 chat template patch 및 공통 file checker 없으면 설치 후 render. units cached template, service; prepare image/tag/unpin 및 선택 기록. full fetch/model template/service/proof. uninstall unit/client/runtime/template/context choice, weights 보존. |
| lanes/install-transcribe.sh / 36f8b7e9c6952558993b0598a4966aae906fb7da | 113-140 bind/cache/uninstall; 145-200 service/fetch/stage; 204-319 units/prepare/full/proof | fetch GGUF/mmproj, stage checker 설치 가능 및 render, units 공통 파일+직접 unit_put/reload. prepare image/tag/unpin. full 두 파일 fetch/service; 자체 proof health/restart count, auth audio transcription, 응답 단어 검사 및 journal API key 검색. EXIT 다른 active lane 복원 시도/임시 파일 정리. 제거 공통 unit/runtime helper 및 모델 보존. |

### 4. TensorFold 계열 2개
| 파일 / 실제 blob SHA | 주요 줄 | mode별 실제 동작 |
|---|---|---|
| lanes/install-cyber-frost-35b.sh / 1ea5bf531b991a6b544932bcbf0fd8f256664dd4 | 171-194 uninstall/service; 197-215 fetch/stage; 219-264 units/prepare/full | fetch disk 검사+tlane_fetch_all(model/draft/tokenizer); stage는 view 교체+file checker 설치+render. units service files/unit 적용만; prepare published digest gate→pull/tag/unpin; full fetch/view/service/proof. uninstall unit/client/runtime view/공유 checker/tag 정리, weights 유지. |
| lanes/install-qwen4-35b-fp8.sh / 83768b343d0d7f99e26b1356e551259fdd23baf0 | 171-194,197-215,219-264 | 동일 flow, 별도 model/draft pins와 tokenizer 선택. full/view와 stage 모두 기존 view 변경. 제거는 지정 model/draft, tokenizer는 helper의 공통 참조 범위 추가 검토. |

### 5. 공통 helper 실제 경계 및 실패·복구
- vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a:39-46 port/cache/bind 상속 및 숫자 검사; 51-64 unit 제거/boot 복원; 70-142 provider 제거/default 변경/compaction/Pi·OMP 생성 및 config 변화 시 agent restart, 일부 실패는 안내; 146-168 container 이름 제거 실패 무시, image prune/cache rm(필요 시 sudo), 다른 installed vLLM unit 존재 시 auth 공유 파일 보존, model 보존; 175-208 preflight/secrets/auth 복사 및 template patch; 278-329 ARM64/docker/key/file 검사 및 disk estimate, units disk 검사 우회, prepare weights need=0, Docker inspect 기반 image need; 339-352 host-network fetch, HF token env, user mapping, cache writable; 362-455 proof 및 복원. 기존 B의 215-275 unit 적용 근거와 연결.
- lanes.sh / d75c47ba8ab76d76bab06bbda481a70a25d92814:661-672 lane_prune_images는 installed unit 문자열 일치로 image 보호, 그 외 docker rmi; Docker 목록/grep 오류와 참조 부재 구별 없음. 718-787 pin_tag/ unpin_stale/ pin_untag: digest tag, active/existing container ancestor 체크 및 다른 installed unit digest 기반 재태깅 보호. 관측 실패는 일부 empty와 동일 처리. tag 제거와 대체 tag 생성은 별개 단계. 실제 참조/소유권 경쟁 확인 필요.
- tensorfold-lane.sh / 4d1eb15a7150aca97403fdeea413c456ddee2949:39-46 digest 형식 gate; 51-83 blob/path, size 기반 missing, gguf-fetch; 97-131 view symlink는 readlink -f/size 확인 후 new 디렉터리에 생성, 기존 view→.old, .new→view, .old 삭제; 135-144 blob dirs는 view 또는 repo blob 경로; 180-195 model/draft/tokenizer fetch/service 파일; 201-217 제거/공유 checker 검색. B의 render/mount 근거와 연결.
- 공통 proof는 installed LANE_FILES 존재를 요구하고 이전 active lane 마지막 하나를 기록, sudo start/restart, health/NRestarts, reply/tool parse, journal key 검사. EXIT는 이전 lane start 시도, 실패 안내, stop 실패 무시. 건강성/소유권/이전 generation 복원 수용은 별도. Transcribe 자체 proof도 같은 복원 구조.

### 6. 신규 소스 후보 및 기존 근거 보강 (P0.4-1 한정)
- SA01-F13 (OBSERVED_SOURCE / 후보): Flash-Local 211-225,473-492에서 --room에도 choice 변경 가능, --stage가 MTP fetch/PLE copy/helper 생성 및 context 기록까지 수행한다. Qwen4 start script 및 TensorFold view 변경과 함께 staging을 read-only 또는 독립 transaction으로 분류할 수 없다. 실제 변경 재현 NOT_RUN.
- SA01-F14 (OBSERVED_SOURCE / 후보): TensorFold helper 107-131의 view swap에서 기존 view가 .old로 이동한 후 .new 승격 실패/중단 시 기존 canonical path가 없을 수 있다. .old는 다음 호출에서 먼저 제거된다. 고정 staging 이름, symlink target size만 확인하는 view_add 및 다중 파일 교체의 identity/회수/복구 경계를 분리. 기존 digest 기반 fetch 및 완전한 .new 구성 후 교체 시도는 조건부 REUSE. 실제 장애/경합 NOT_RUN.
- SA04-F05/SA05-F03 기존 근거 보강: 공유 seccomp/auth/checker 및 image/tag 삭제 보호는 installed unit 문자열/존재와 일부 container 조회에 의존, pending/실제 실행/외부 소유자 및 조회 UNKNOWN의 전수 확인은 미완료. Kolibri/Nemotron/Super units-only도 prune 호출. Flash-Local marker 기반 table 삭제의 실제 root/owner/참조 확인 필요. 기존 shared protection 보존.
- SA02-F05/SA01-F03 기존 근거 보강: proof 및 uninstall에서 이전 boot/active 복원과 실패 처리가 실제 serving recovery를 보장하지 않으며 agent config 재생성/restart와 서비스 변경도 별개 결과. no-smoke는 proof만 생략. 
- SA05-F02/F08 기존 권한/변경 경계 보강: sibling assignment eval(Nemotron-Super:93, Ornith:95), stage file render와 shared script 변경, YAML credential 생성 및 sudo install/reload/agent restart가 연결된다. 신뢰된 checkout 전제와 실제 입력 검증을 분리한다.

C1+C2 합계 20/20 주요 installer mode 내부 경계 기록 완료(정적 분석 하위 체크포인트만). 전체 SA-01/02 REVIEWED 아님. 다음은 공통 helper/patch/fetch/PLE/file-checker 내부 전수 및 root install/get/uninstall/switch 전체 분기, SA-04/05/06/09 누락 안전 범위. 신규 후보는 상세 문서만 기록하고 위험 등록부 미변경. 실제 build/fetch/install/delete/서비스/부하 NOT_RUN. P0.4-1 OPEN.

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

## 2026-12-12 P0.4-1 E4 — root switch-model 주요 분기 지도
입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18, CI 48982407014 SUCCESS. switch-model.sh blob 2bc44c0102b505e117d60dc056b3b7416575848f, 2989행 전체 조회 및 주요 분기별 변경/실패 명령 추적. 세부 표현식의 전수 의미 검증은 별도이며 이 기록은 정적 분석이다.
| 줄 | 대상 | 제어 및 변경 경계 |
|---|---|---|
| 63-192 | 공통 | target allowlist, 두 번째 인자 fetch/clients(5 target 제한), fetched 종료/commit 출력, install.sh assignment grep/eval 및 필수 pin 검사, box memory guard, docker_session, 일반 switch만 text_lane_migrate. |
| 193-394 | Kolibri 2종 | installed unit/image 확인, target fetch, pending base hash/needs/target 검사, checkpoint+memory rewrite, fixed stage sudo install, boot disable/enable, client provider/compaction/pi 및 Agent restart. |
| 407-665 | Nemotron/Super | target+draft 순차 fetch, 64GB memory variant, pending pose 설치 후 checkpoint/draft/memory/seqs 재검사 및 rewrite, boot 변경, client. pending 적용과 후속 rewrite는 별개. |
| 678-817 | Flash-Local | room helper, pinned image fetch, fetched 이후 --stage(별도 installer), pending clear, boot. clients-only는 이 구간 생략하고 unit window 기반 client 갱신 및 Agent restart 가능. |
| 828-948 | Ornith | Flash-Local 공용 image, target fetch, stage, pending clear, boot 및 client. |
| 962-1092 | Unsloth 2종 | installer --fetch 후 image 확인 및 --stage, GGUF variant, boot, clients-only는 현 unit target/window 기반 name/limits 변경. |
| 1102-1309 | Image/Turbo | native runtime, Turbo sampling 호환 guard, refs-main fetch, pending pose 및 model rewrite, boot 변경. |
| 1317-1479 | Video | native runtime, cached refs/main 또는 pin, device별 용량 합산 및 allow filter fetch, pending base/needs, unit install 및 boot. |
| 1487-1599 | H3 Image | native runtime, target+encoder 순차 fetch, pending/boot. |
| 1605-1673 | Transcribe | GGUF fetch helper, image 검사, stage, pending clear, boot. |
| 1682-1812 | LFM2.5 | target+draft refs-main pin, shared image, stage, pending/boot/client. |
| 1820-1945 | LFM3 | nightly image, single target fetch, stage/pending/boot/client. |
| 1954-2078 | Inkling | pinned image, target fetch, stage/pending/boot/client. |
| 2087-2264 | Qwen4 2종 | clients-only에서 installed checkpoint와 요청 target 일치 검사, name-only 및 Agent restart. 일반 경로 target+draft fetch, stage, pending, boot/client. |
| 2274-2409 | TensorFold 2종 | installer fetch/stage 및 pinned shared image, per-unit sudo install, pending clear, boot/client. |
| 2410-2604 | 27B 6종/Flash 3종 | fetch-only MODEL_REV override, nonempty pin/ATS/installed unit, cache override 또는 installed mount, invocation image 파싱 fallback, disk room, host network writable HF mount 및 optional token, refs-main fill. |
| 2614-2721 | patch/rewrite | checkpoint patch 선행, fixed 27B stage/model/KV/memory/revision 검사(기존 revision 존재 시), Flash quant/model/revision/bash -n 검사 및 launch install, pending clear, stale image warning. EXIT trap은 temp/stage 정리. |
| 2725-2836 | boot/proxy | 다른 boot unit 순차 disable 후 target enable/text_lane_note/reload, legacy proxy ceiling validation 및 drop-in install/restart. 새 proxy unit은 자동 lane ceiling이므로 유지. |
| 2841-2989 | clients/end | off marker, limits/compaction/default 변경 실패 안내, active Agent config hash 변화 시 restart, pi/omp regen(외부 분기), 마지막 active unit 안내, conformity choose 실패 무시, switch queued와 실제 serving 구분. |

### E4 후보 및 계약 연결
- SA01-F25 (OBSERVED_SOURCE): 85-123, 179, 199, 423, 2426. CLI는 첫 두 위치만 검사하는 구조, assignment eval은 신뢰한 checkout 전제, fetch-only revision override와 일반 pinned target 구분. 기존 SA01-F21 provenance 연계. 추가 인자 거부/typed pin 계약은 후속 설계 후보.
- SA01-F17/SA02-F05/SA05-F10 보강: 502-579 pending pose 및 rewrite, 2614-2703 patch 선행/고정 stage/pending clear, 2725-2810 boot 순차 변경. 단계별 성공은 전체 원자성/rollback을 의미하지 않음. fetched 출력은 호출자 취소 경계의 신호이지 transaction commit/실제 readiness 증명 아님.
- SA02-F06/F07: 2933-2950 마지막 active unit 문자열 관측은 복수 active owner 판정/배타 lease 아님. 고정 stage의 동시 변경 경계와 연결.
- SA06-F07/SA09-F05/F09 연결: 2818-2835 proxy restart와 2859-2929 client/Agent/PI 변경은 Engine 재시작과 독립. clients-only에서도 Agent restart 가능(806,1081,2120); off marker 및 name-only 보호 보존. 2955-2956 conformity choose 실패를 무시하므로 installed record와 실제 선택 일치 보증 아님.
- 모드별 부작용: fetch는 cache/ref 다운로드 허용 및 fetched에서 후속 unit/boot/client 분기 종료; clients-only는 5 target의 구성 변경/Agent restart 허용, Engine/boot 변경 분기 생략; 일반 switch는 unit/boot/client 및 일부 proxy 변경을 수행하나 target Engine 직접 stop/start는 안내/별도 caller 책임. 실제 운영, 다운로드, fixture 작성/실행 모두 제외.
E4 주요 분기 지도 기록 완료. 다음 F SA01/02 수용 기준별 누락·호출자 연결·기존 기록 정합성 검토, G SA04/05/06/09, H 최종 검토. P0.4-1 OPEN, 5/8, MERGE_HOLD.

## 2026-12-12 P0.4-1 F-A — dashboard/agent installer 및 독립 host extras
입력 b3efe51149e6a841962e4e905cd9d4e90090d227, CI 48983489120 SUCCESS. 기존 A~E 근거 보존. 다음 파일의 실제 본문에서 설치/삭제/오류/복구 경계를 추적했다. 실행하지 않았다.
| 경로 / blob SHA | 줄 | 확인한 경계 |
|---|---|---|
| dashboard/install-dashboard.sh / c87926af58eef482f89482a012604d51b41bd19e | 20-70,74-109,123-158 (159행) | root guard, 환경/기존 unit 설정 상속, 숫자 port와 IPv4/agent bind 검증, AST 검사 두 Python 파일, mtime stale 판단, sed template render 및 placeholder 검사, unit 설치→privileged wrapper 설치→visudo 검증/sudoers 설치→enable --now→try-restart→health. 단일 transaction 아님. remove 명령 출력만. |
| dashboard/install-agent.sh / 4c08e61586cdaec9e1051df9c6b8ee5fe2ca013c | 36-135,138-166,176-240,255-305,307-364,367-404 (405행) | installed port/bind/profile 상속, OpenCode executable 및 serve 지원 검사, 0600 credential 생성/기존 비밀번호 보존, v2 username 직접 truncate rewrite, max-output/auto permission 및 PATH 구성, unit render/install/reload/enable, auth health 및 version/mtime/hash 기반 restart, dashboard 재설치 호출 및 relay 401 검사. 일부 주소 성공이면 종료 가능. |
| tools/extras/cake-ingress/setup.sh / 2d5ca328e96bad813a9d0b5c771ba898bdd02b17 | 16-43 (49행) | default interface/대역폭 검증, helper+unit 설치/enable 및 상태 확인, uninstall stop 실패 무시 후 제거. |
| tools/extras/cake-ingress/cake-ingress / 1746c12f3dcd06c907a5708eb96cf65432b51c64 | 28-105 | 기본 IFB, 모듈/링크/qdisc 설정, 기존 qdisc teardown, 실패 시 teardown, stop 및 상태 검사. interface/qdisc 전용 소유권 및 이전 설정 복원 없음. |
| tools/extras/cake-ingress/cake-ingress.service.template / 925a0fa6c20be2e181f64f70aab566f7dce61f9b | 1-16 | network-online 이후 oneshot, RemainAfterExit, start/stop. |
| tools/extras/chromium-sandbox/setup.sh / ec454099123c5fba5d3a416de3baf10ec3697fe3 | 25-46 (49행) | sysctl 존재/현재값 확인, config 설치 및 적용 후 검증, uninstall 고정값 복원 시도 실패 무시. 이전 값/파일 provenance 보존 없음. |
| tools/extras/chromium-sandbox/99-chromium-userns.conf / 940dc9b400effeb44b00572e4acaaf02df4f9496 | 3 | host-wide unprivileged userns restriction 변경. 별도 보안 승인 필요. |
| tools/extras/cve-2026-98432/setup.sh / 692a7ba981acaa29cc5a5076ac632ef6015017c7 | 26-64,66-98,100-129 (130행) | check/dry-run/uninstall/full 분기; check에서 일부 sysctl 조회 실패를 기본값으로 대체, dry-run은 check 실패 무시; sudo/nft syntax 사전 확인, MPTCP 이전값 조건부 저장, 별도 table/unit/drop-in/sysctl 설치, Docker rule line count 비교 및 postcheck. 실패 시 자동 전체 복구 없음. uninstall은 MPTCP만 이전값 또는 default 복원. ROOT override는 파일 경로용이며 live 명령 격리 보증 아님. |
| tools/extras/cve-2026-98432/cve-2026-98432-nft.service / 79a635a513b56ed47435d54072ec1d3099c5854e | 1-20 | boot ordering, oneshot, nft table 적용/reload 및 stop 삭제 실패 허용. |
| tools/extras/cve-2026-98432/99-cve-2026-98432.conf / 16154b13ec210f46d70702e37b27e30ed777006d | 2-3 | 두 sysctl 변경. |
| tools/extras/cve-2026-98432/nftables-cve-2026-98432.conf / 4b9c87b7973fd21b989570054d7271fc66804222 | 4-7 | nftables start/reload/stop 후 별도 table 재적용, 실패 허용. |
| images/flash-sglang/build-image.sh / 1569e2c8dbb3cd916c7ee1d93bee8252b7613db0 | 9-25,26-65,67-68 (69행) | BASE_IMAGE/TAG 필수, local inspect, manifest checksum, temp copy/cleanup, generated Dockerfile overlay, AST/string/import gates, BuildKit build/local tag 변경. digest 형식 자체 강제 및 기존 tag 소유권 확인은 이 파일에서 없음. 실제 build gate 통과를 이번에 관측한 것은 아님. |

### 신규 상세 후보 및 재사용 경계
- SA01-F26 (OBSERVED_SOURCE): dashboard installer 89-109/126-131, agent installer 138-166/299-305/358-393. unit/wrapper/sudoers/credential/relay 순차 변경과 postcheck 실패 후 부분 설치 구분. dashboard health curl -s는 HTTP 상태를 검증하지 않으며 agent health는 일부 응답 문자열 및 relay 401에 의존. 기존 visudo/AST/loopback/credential 보호는 조건부 REUSE, 전체 readiness/rollback 계약은 REFACTOR 후보. SA05/06/09 교차.
- SA01-F27 (OBSERVED_SOURCE): 독립 host extras의 고정 경로/서비스명, qdisc/sysctl/firewall 변경, uninstall 이전 상태 복원 한계. CAKE 기존 qdisc 삭제 및 IFB 공유, Chromium 기존 정책값 미저장, CVE extra MPTCP만 복원/line count 비교 한계. 보안·네트워크 정책 변경은 명시 승인 및 소유권 계약 필요; 기본 installer 자동 실행 여부는 caller 전수에서 별도 확인. 코드의 CVE 명칭은 파일 식별자이며 외부 취약점 사실/패치 유효성 인증 아님.
- SA01-F28 (OBSERVED_SOURCE): build-image.sh 11-25/67 local base 존재 및 checksum 보호와 실제 digest/manifest 신뢰/기존 tag 귀속을 구분. build gate 재사용 후보, provenance/lock은 후속 계약.
F-A 상세 기록 완료. F-B는 dashboard lifecycle/action 및 자동 호출자, extras 나머지 파일/호출자, E1 세부 잔여, 최신 Blob 대조와 제외 근거. SA01/02 IN_PROGRESS 유지. 신규 fixture/실기/제품 변경 제외.

## P0.4-1 F-B1 교차 근거
입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 UI/자동 lifecycle 실행권한 지도 및 SA02-F08/F09 참조. cockpit.py action→prepare/switch/apply_pending/fit 호출과 fixed stage/patch/reload/backup 실패 경계, browser journey의 단계별 실행 및 retry. 기존 root E1~E4 및 D5 caller 기록 보존. F-B2/F-C 잔여. 문서만.

## P0.4-1 F-B2-A 교차 근거
입력 0b21964fbcced11b00d6d0847c5b08461ef83add. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 registry deletion plan/apply, upstream verdict 및 runtime/image 삭제/자동 abort 경계 참조. SA02-F10~F12 및 SA01-F23/F24, D5 registry 기존 근거 연결. 기존 다운로드/설치 보호와 삭제 재계획/lease 계약 분리. 문서만.

## P0.4-1 F-B2-B 교차 근거
입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 registry/keep/cache/PLE/pending/image/자동 cleanup 내부 근거. SA02-F10~F13, SA04-F05/F10/F12/F13, SA05-F10 및 SA01-F28 연결. install.sh 3573-3585의 auto-continue major migration 직접 호출 확인(기존 E1-B 보존); plugin 내부/독립 도구 전체 caller 및 E1 세부는 F-B2-C. 문서만.

## P0.4-1 F 마감 — 설치·업데이트 분석 산출물
입력 800b98044a611621227a0d4a0a83369172f4a211, CI 48987847346 SUCCESS. 사용자 진행 범위 조정: F-B2-C를 별도 분석 단계로 추가하지 않는다. A~F-B2-B 근거는 보존한다.
| 범위 | 누적 실제 근거 | 후속 설계 판단 |
|---|---|---|
| Root 4개 | E1~E4: bootstrap/update/install/uninstall/switch 주요 분기, 파일 및 권한 변경, 실패/복구 | 기존 옵션/검사 조건부 REUSE; plan/no-service 의미 및 transaction/rollback REFACTOR |
| Lane installer 20개 | C/D5: mode/caller/helper 및 설치·준비·복구 | pin/검사/준비 분리 조건부 REUSE; 통합 authority REFACTOR |
| Fetch/build/patch/helper | D1~D5, E1~E4, F-A: cache/PLE/refs/image 및 patch | hash/manifest/필수 파일 검사 REUSE; identity/경합/원자성 보강 |
| Dashboard/agent 및 host 독립 도구 | F-A, F-B1/B2: 설정/권한/서비스/health/삭제 | allowlist/visudo/credential 보호 REUSE; 부분 실패/복구 계약 보강 |
| 외부 bootstrap/update/mirror | E2 및 기존 SA08 단계5 근거 | 고정 provenance 및 변경 승인 계약 필요 |
판정: **F 산출물 마감, SOURCE_REVIEWED (주요 운영 변경 경계)**. 기존 SA01-F01~F28 근거와 SA02/04/05/08/09 교차 링크 유지. 실제 시험 NOT_RUN.
명시적 미확인: E1 세부 행/일부 간접 helper 분기, 독립 도구의 전체 caller 역추적, OpenCode plugin 내부, 나머지 외부 bootstrap 세부 경로. 이 범위는 검토 완료로 표시하지 않는다. plugin의 일반 기능은 P7, 출처/라이선스는 P0.5, 설치/권한 관련 미확인 안전 경계는 H에서 잔여 상태로 명시한다. 기존 전체 파트 수용 게이트를 충족했다고 단정하지 않는다. F 이후 새로운 하위 분석 단계 생성 금지; G/H만 진행.

## P0.4-1 H 최종 판정
입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 해당 파트 F/G 종합 산출물은 문서 범위에서 마감. 검토된 경계 SOURCE_REVIEWED, 미확인 범위는 위 F/G 절 참조. 전체 파트 수용은 IN_PROGRESS 유지(기존 수용 조건 부분 충족). 추가 하위 분석 단계 없음. [통합 인덱스](README.md)의 H 최종 판정과 동일. 실제 운영 NOT_RUN, 신규 시험 제외. 기존 모든 근거 보존.

## 2026-12-13 P0.4-1 최종 수용 정정
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자 승인에 따라 해당 파트의 합의된 P0.4-1 분석 및 문서 범위 REVIEWED, 단계 1 DONE. 위 H의 IN_PROGRESS 수용 보류 판정은 이력으로 보존하고 본 판정으로 대체한다. F/G/H의 미확인 범위는 그대로 유지; 전체 안전 감사 수용 및 실제 시험과 구분한다. [통합 인덱스](README.md). 신규 분석/시험/제품 변경 없음.
