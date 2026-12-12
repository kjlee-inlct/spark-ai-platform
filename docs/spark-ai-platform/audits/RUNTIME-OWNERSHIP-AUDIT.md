# P0.4 Runtime ownership audit

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4 감사 문서 범위; 미확인 경계 보존). 입력 commit 6d21afdf792bc1007697ddb6d61c43c5d21196d8. 단계 2 호출 경로 추적 초안. [파트별 근거](source-analysis/README.md). 관측된 소스 경로와 실제 운영 권한은 구분한다. 실제 실행 및 권한 실측 NOT_RUN.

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

## 2026-12-12 단계 2: 독립 CLI 및 외부 도구
입력 6e07ce83959ef7bd4e8fe2aa790041bcb20e8a46. 실제 소스 선별 조회.
| 파일 / blob | 줄 | 호출 및 권한 |
|---|---|---|
| clients/oc-fit-limits.py / 164c4260b2e419849735713fdc5c03bc144ab5d2 | 225,252-267,505-574 | 사용자 config 복수 파일 merge, rc 누적, 조건부 agent sudo restart 및 pi-gen. 개별 파일 성공과 전체 적용 별개. |
| clients/oc-merge-limits.py / d6324ee409e58b094dbb62680c2cd193edda6cfa | 374,411-414,1384 | config replace/unlink 관련 진입점 선별 확인; 전체 permission/backup 분기 미검토. |
| clients/pi-gen.py / d051f60c19e19e33c07391e422c5c43ca871d03f | 69-84 | config 파일 교체 및 임시 파일 정리 진입점. |
| clients/pair.py / 4a2bb0ea269c7685621f80dc24483e0c26bd2e6f | 123-144,466-479,646-683 | local config 교체/삭제, SSH remote 실행 (strict host key), local 제거 후 remote 실패 안내; 양쪽 동시 성공 보장 아님. |
| tools/mirror-pins.sh / 940fd1294cc26225566c2f4aca71f19a743f80f0 | 104-135,152-161 | HF snapshot download/create_repo/upload_folder/create_tag 및 파일 metadata 비교; registry imagetools create. 외부 쓰기 권한, 실제 실행 미승인. |
| tools/check-pins.sh / 1bef47f017adad9e1d08286224f83a481fbf368e | 143-161,258-288,335,382,407,431 | 외부 HTTP 조회/credential 전달 경계. 단계 3/5 추가 검토. |
| tools/ci-local.sh / 2b77ea76e0a8f430a7c534b090dde30b3fb41741 | 159-170,239-285 | workflow 명령 실행 및 detached worktree 생성/제거/prune 진입점. 실제 실행 없음. |

SA09-F07 후보: 복수 client config의 부분 적용, agent restart 및 remote pair 변경의 일관성(P7/P8). SA01-F09 후보: mirror 외부 쓰기/별도 승인 및 provenance(P0.5/P8). 기존 위험 후보와 후속 통합 검토. 모든 CLI 하위 분기 및 workflow 상세는 미완료. 단계 2 수용 판정 전에 추가 범위 점검 필요.

## 2026-12-12 단계 2 최종 호출 범위 보완 및 수용
입력 581983a35d8638d72dc6ded14ac1a218647821bc. 인벤토리와 비교하여 아래 독립 변경 진입점의 실제 관련 행을 선별 조회했다.

| 파일 / blob | 줄 | 호출 및 권한 |
|---|---|---|
| tools/extras/cake-ingress/setup.sh / 2d5ca328e96bad813a9d0b5c771ba898bdd02b17 | 17-19,36-43 | sudo 설치/삭제/enable --now/status, 별도 네트워크 제어 서비스 |
| tools/extras/cake-ingress/cake-ingress.service.template / 925a0fa6c20be2e181f64f70aab566f7dce61f9b | 12-13 | 별도 start/stop helper 호출 |
| tools/extras/chromium-sandbox/setup.sh / ec454099123c5fba5d3a416de3baf10ec3697fe3 | 21-46 | sudo sysctl config 설치/제거/적용 및 값 확인; uninstall의 고정 복원값 검토 |
| tools/extras/cve-2026-98432/setup.sh / 692a7ba981acaa29cc5a5076ac632ef6015017c7 | 29-78,82-97,100-128 | dry-run/check/uninstall, sudo nft 검사, 설정/서비스/drop-in 설치, sysctl 및 service 변경, 사전 상태 일부 저장; 부분 적용과 복구 검토 |
| images/flash-sglang/build-image.sh / 1569e2c8dbb3cd916c7ee1d93bee8252b7613db0 | 18,67 | staging cleanup, Docker build |
| tools/extras/opencode/auto-continue.js / 489db43ad0b975beacc9d7d8a530e6d62a78efa9 | 72,91,153-193 | Agent event에서 독립 session prompt 재개 |
| tools/extras/opencode/auto-continue-v2.js / f22c167e0e8bdd687c31aae92225c666d0da9989 | 94,131-135,150-202 | Agent v2 event에서 session prompt 재개 |
| bench/bench-matrix.sh / 3bb4a6c8bdc5152e65f907d1710bffb598305557 | 23-28 | API 확인 및 benchmark 실행 진입점 |
| bench/bench.sh / c897737fc805b531ee91f6d67181971154e35884 | 9-29 | health 관측, CPU 관측, key를 환경에 전달하는 benchmark |
| bench/needle.sh / 335256088c61daefabeeea49e327f52155217d81 | 43-51 | 모델 조회 및 API 부하 시작 |
| bench/bench-agent.py / f501c39918d4be221ac4d28acea0651727bfa161 | 126-176 | API 및 연속 요청 |
| bench/bench-systemone.py / e30cff5e5f176cd669f069b331e5b5f2f954857c | 204-206,366,414,491,925 | 외부 조회/cache, API 요청, 결과 파일 |
| bench/conc-check.py / e0183c726acb08c638b79134da225fba8bb60b3c | 72-79,105-115,141-152 | 동시 API 부하 및 모델 조회 |

SA05-F09 후보: 독립 privileged extras의 시스템 정책 변경 및 복구 범위(P3/P8). SA09-F08 후보: 독립 Agent 재개/benchmark의 실행 주체·부하·승인 계약(P6/P7). 기존 위험과 후속 중복 검토. 실제 부가 도구/benchmark/네트워크 변경 NOT_RUN.

### 단계 2 수용 근거
- 원래 요구 start/stop/restart/cleanup/download/update 및 authority를 기존 표와 추가 근거에 연결했다. 20개 lane installer 인벤토리와 문서의 blob SHA 문자열 일치 20/20 (원격 JSON 및 감사 문서 JS 비교, 누락 0).
- 기준 merge 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380 대비 입력 head compare: ahead, 16개 변경, 모두 프로젝트 문서 또는 task.md, too_large 아님. 입력 head platform-ci 48914617128 SUCCESS.
- 단계 2 호출 경로 추적 범위 수용. 전체 함수/분기 전수 증명, extras 내부 및 외부 workflow 상세, 실측 권한, 실제 경쟁/삭제/복구 시험은 미완료. 단계 3~7 원래 조건 유지. 감사 문서 자체 IN_PROGRESS. 기존 SA08-F05 OPEN/FAIL 및 운영 NOT_CERTIFIED 유지.

## 2026-12-12 단계 4: 소유권 및 독립 실행 경계 초기 매핑
입력 fd3faf30ba7ea241a98c654d993ba1657762b80a, platform-ci 48921627644 SUCCESS. SA08-F05 수정 수용 문서 CI 성공 확인. 관측(OBSERVED_SOURCE)과 위험 가설(HYPOTHESIS)을 구분하며 실제 실행은 NOT_RUN.

| 자원/경계 | OBSERVED_SOURCE (blob 및 줄) | HYPOTHESIS / 기존 위험 연결 |
|---|---|---|
| Cockpit admission | dashboard/cockpit.py 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4:310,5962,9088-9151. LIFE snapshot은 JOB_LOCK 획득 전, process-local lock 및 daemon thread. dashboard/lifecycle.py 39671d1ecb574593fca4513692d44f77fc282439:654-683, 없는 state는 stopped, orphan/busy/transition 검사 | snapshot stale/독립 CLI 및 systemd 재시작과 경쟁 가능. SA09-F03/F04/F06, SA05-F04. |
| GPU | lanes/engine-preflight.sh e0087ccea2029c0754867fb1420b5a9ae82f1f67:41-48,83-97,109-147,152-220. PID/comm/cmdline, Docker ID/cgroup, remnant/other 구분, nonnumeric memory 제외, threshold 및 driver 실패 대기 | 관측은 lease 아님; 미확인 holder 및 다른 프로그램의 메모리와 실제 admission 구분 필요. SA04-F02, SA05-F04. |
| Foreground/port | lanes/run.sh 78b89624a493a9bf4d19780db0be6f27c0b77b2f:120-150. unit/name/ss/GPU 검사 후 별도 docker run, GPU query 오류를 빈 출력으로 처리하는 분기 | query 실패와 GPU idle 구분 및 check-to-start 경쟁 검증 필요. SA02-F02, SA04-F02. |
| Repo/storage | cockpit.py 8263-8303,8883-8958. unit, Docker inspect, process/mount 조회; runtime delete 전 재관측. docker_unanswered는 rc=None에 한정 | 외부 경쟁 및 비정상 종료 코드의 불완전 관측 분류. SA04-F07. |
| Image | cockpit.py 487-518,8474-8526,8534-8577. run은 rc/ok 기록; image_plan의 ps -a 출력은 상태 확인 없이 사용, 삭제 후 inspect에서 rc=None만 별도 거부하고 gone=not answered | SA04-F08 신규 후보: 일반 nonzero 오류와 실제 부재를 혼동할 가능성. 부정 fixture 및 실제 삭제 없는 검증 필요. |

위 관측은 코드 분기 확인이며 실제 충돌/삭제/권한 우회 재현이 아니다. Docker 조회 실패의 의미를 PRESENT/ABSENT/UNKNOWN으로 분리하는 계약을 후속 P2/P3/P5에서 검토한다. UNKNOWN에서는 변경 금지; 기존 보호 기능 보존. 다음 단계 4: 권한/인증 우회 경계와 소유권 식별자/증거 매트릭스 확대. 단계 4 미완료.

## 2026-12-12 단계 4: 소유권 식별자 및 독립 권한 경계
입력 f2debf6925235253462bf4bf1dfacf193d0a9101, CI 48923459230 SUCCESS. 아래 목표 계약은 설계 제안이며 기존 구현으로 주장하지 않는다.

| 자원 | 현재 관측 근거 | 목표 식별자/변경 전 확인 | 독립 경로 및 기존 위험 |
|---|---|---|---|
| Unit / process | unit 상태, lifecycle snapshot | machine/boot ID, unit, invocation ID, PID 시작 시각, cgroup, generation | systemctl, installer, systemd Restart; SA05-F03/F04, SA09-F03/F04 |
| Container / image | 이름, inspect ID, tag/digest | daemon/context identity, full container ID, image digest, 관리 label, generation | 직접 Docker, foreground, name 기반 cleanup; SA02-F02, SA05-F03/F07, SA04-F08 |
| GPU / port | nvidia-smi PID/comm, cgroup, ss | device identity, PID/starttime, namespace, socket inode/address, admission lease | 외부 process, Docker, 독립 CLI; SA04-F02, SA02-F02 |
| Repository / blob | repo/revision, ref, reader/mount 관측 | canonical root, device/inode, revision/digest, 공유 참조 및 reader lease | 직접 fetch/patch/delete, 공유 cache; SA04-F07, SA02-F03 |
| PLE / runtime | path, mount, table/manifest, process | mount identity, canonical path, content hash, generation, runtime lease | 독립 prepare 및 사용자 FS; SA04-F04/F05/F07 |
| Job / authorization | JOB_LOCK, origin, session, enum | actor/role, request ID, operation ID, resource binding, expiry, durable journal | 브라우저 다중 job, agent, CLI; SA09-F03/F04/F06/F07/F08 |

권한은 관측의 성공 또는 이름 일치만으로 부여하지 않는다. 목표 계약은 UNKNOWN/STALE/CONFLICT에서 변경 거부, 변경 전 증거 재검증 및 동일 lease 내 실행, 완료 후 독립 관측, 실패 시 journal 기반 정리. 실제 운영 인증 및 lease 구현은 후속 Task 대상이다.

### 단계 4 범위 수용
기존 소스의 실행 주체/자원 관측 및 독립 경로를 위 표와 앞선 근거에 연결하고, 인증/권한 경계는 [Security audit](SECURITY-AUDIT.md)의 단계 4 절에 연결한다. 모든 가설은 재현 전 후보이며 SA08-F05만 별도 원본 재현/수정 검증 이력이 있다. 입력 compare: develop 기준 22개 변경, 제품 소스/시험/CI 변경은 사용자 승인 SA08-F05 관련 3개 경로뿐, 나머지 영구 문서. 단계 4 소스 매핑 범위 수용; 실제 우회, 경쟁, 삭제, 권한 검증 NOT_RUN. 단계 5~7 유지.

## 단계 1 보완 A 연계
[SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md)의 25 unit/2 launcher 및 추가 3 unit 근거 연결. 이름 기반 제거/variant 공통 이름, stopping marker, flash PLE 및 memory, speech child 종료, extras root oneshot. 기존 단계 2/4 범위 한정 수용은 유지하며 렌더/호출자/cleanup 안전성 및 신규 SA04-F09는 미완료. 운영 NOT_RUN.

## 단계 1 보완 B 연계
[SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md)의 switch/boot 전환 및 제거, [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md)의 pending 검증/설치/patch/reload 실패와 SA05-F10. 기존 단계 2/4 범위 수용 보존. 실제 경쟁/복구 NOT_RUN.

## P0.4 최종 문서 수용
기존 부분 분석 기록은 역사적 근거로 보존한다. [위험 등록부](RISK-REGISTER.md) 및 [상세 분석 인덱스](source-analysis/README.md)의 최신 범위와 잔여 경계를 적용한다. 실제 실행/위험 재현 NOT_RUN, 운영 NOT_CERTIFIED. 후속 완화 및 검증은 등록부의 책임 Task에 연결한다.
