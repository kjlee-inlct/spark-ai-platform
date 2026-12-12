# P0.4 Runtime ownership audit

상태: IN_PROGRESS / SOURCE_ONLY. 입력 commit 6d21afdf792bc1007697ddb6d61c43c5d21196d8. 단계 2 호출 경로 추적 초안. [파트별 근거](source-analysis/README.md). 관측된 소스 경로와 실제 운영 권한은 구분한다. 실제 실행 및 권한 실측 NOT_RUN.

| 작업 | 진입점 → 호출 경로 | 변경 권한 / 실패 경계 | 근거 |
|---|---|---|---|
| Start / stop / restart | Cockpit /api/action → start_action → run_job → sudo -n systemctl → unit → Docker/launcher | 지정 사용자 + sudoers; JOB_LOCK 프로세스 내부; unit의 사전 제거/stop 일부 실패 무시 | cockpit.py 5574-5599,6068-6125,9088-9151,10398-10404; SA-05/09 |
| 자동 재시작 | autoheal/zombie → start_action; systemd Restart 별도 | UI와 동일 job lock을 공유하는 내부 호출과 unit 자체 재시작은 별도 | cockpit.py 4552,4577; SA-05/09 |
| 전환 / boot | Cockpit switch → switch-model.sh → fetch/렌더/enable/disable; 실제 engine start는 별도 명령 안내 분기 | 사용자, Docker, 제한 sudo; boot 목표와 serving 구분, opencode restart 가능 | cockpit.py 5602-5614; switch-model.sh 289-346,383-391,596-655,738-806; SA-02 |
| Foreground | lanes/run.sh → docker run | Docker 사용자 권한, 사전 관측은 lease 아님 | SA-02 |
| Prepare / fetch | Cockpit prepare/fetch → prepare-lane.sh 또는 switch-model.sh --fetch → lane installer / fetch helper | 사용자 및 Docker 접근; 이미지와 cache 변경, 실패 시 중단/재시도 | cockpit.py 5676-5681,5739-5748; SA-01/02; [Installer audit](INSTALLER-AUDIT.md) |
| Pending | Cockpit apply_pending → job handler → staged unit 적용 | 고정 sudoers 설치 경로, 내용 및 부분 적용 검토 | cockpit.py 5067-5076,8969-8974; SA-05 |
| Cache flush / abort | job_flush_cache → engine POST; job_abort_all → engine_abort_all | 엔진 key, 지원하지 않는 엔진 거부; 요청 종료와 서비스 종료 별개 | cockpit.py 7957-7991 |
| Stray revision | job_delete_strays → registry_snapshot → deletion_plan → unlink/rmtree | 사용자 FS; 재계획, partial scan 처리/공유 참조는 registry 상세 검토 필요 | cockpit.py 8099-8141 |
| Repo delete | job_delete_repo → repo_delete_plan → readers 재확인 → apply_repo_deletion | 사용자 FS, 원본 동일성/lose 확인 및 사용 중 거부; 외부 경쟁 미검증 | cockpit.py 8421-8463 |
| Image delete | job_delete_image → image_plan → docker rmi (no -f) → inspect | Docker; 사용 중 거부, 원본 확보 가능성/lose 확인, inspect 실패 분류 추가 검토 | cockpit.py 8534-8577 |
| Runtime delete | job_delete_runtime → runtime_plan → runtime_users 재확인 → rmtree/unlink | 사용자 FS, 사용/mount 차단, 외부 경쟁/부분 삭제 미검증 | cockpit.py 8924-8958 |
| Uninstall | uninstall.sh / lane installer → unit removal → container/image/cache cleanup | sudo + Docker + 사용자 FS, 일부 stop 실패 무시 및 공유 참조 한계 | SA-01/02; Installer audit |

## 미완료
단계 2는 아직 완료 아님. UI Load의 실제 orchestration 순서, registry deletion 내부 및 전체 lane installer 분기, 외부 CLI/tool, scheduled workflow 연계 경로를 확인한다. 단계 3/4에서 권한/경로 인벤토리와 우회 경로를 독립 검토한다. 단계 6에서 기존 후보와 중복 없이 위험 등록부 연결. 운영 인증 NOT_CERTIFIED.

## 2026-12-12 단계 2 보완: 브라우저 Load 및 registry 삭제 내부
입력 b913c75126a4282c751a8b20653171fb6e847cce. 실제 조회 blob/줄 기준.

| 경로 / blob | 줄 | 호출 및 부작용 |
|---|---|---|
| dashboard/static/js/base.js / 9cbcfa809d7451f02ce48501f583d14989449cb4 | 1184-1187,1325-1365,1367-1449,1548-1557,1634-1698 | runAction POST /api/action, beside/main journey 조건부 prepare/apply_pending/switch/enable/stop/start/restart. 브라우저가 독립 Job마다 202 수신 및 waitJob, 첫 실패 중단, 실패 index 재시도. stop 후 상태 대기. 페이지 종료 시 현재 step 이후 중단, 이전 변경 자동 rollback 근거 없음. 완료 메시지는 booting이며 API ready 판정 아님. |
| dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | 368-406,428-461,464-558,561-584,587-623 | revision ref 검사, symlink 대상 집합 차집합 및 own blobs 제한; repo plan의 최근 incomplete 검사, kept path/공유 refs/inode 집계/권한 확인. apply는 realpath repo rmtree, lock 폴더 제거, 개별 unlink, 공유 blob/.refs/.lock 제거 및 refs tmp/replace 순서. 전체 계획과 적용 사이 단일 transaction/lease 미확인. |

SA09-F06 후보: 브라우저 orchestration의 부분 적용, job 사이 독립 요청/세션 종료, retry와 ready 판정 경계 (P3/P7/P8). SA04-F07 후보: registry 삭제의 관측-적용 간 경쟁, 최근 incomplete/refs/경로 신뢰와 lock 제거, 부분 실패 복구 계약 (P2/P3/P5). 실제 경쟁/삭제 재현 NOT_RUN. 기존 보호 기능을 보존하며 후속 위험 등록부에서 중복 검토한다. 추가 엔진 installer 및 CLI 경로 추적은 남아 있다.
