# SA-02 — UI·자동 실행권한·삭제 및 정리

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-02](SA-02-LIFECYCLE-CLEANUP.md), 분할 입력 commit 7ca443b84b2c367e53882e583151c978a1cd6322, 원본 blob 052bc305f877504cec6d07d4aa4718e6420e633f, 원래 줄 121–165. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 범위이며 최신 수용 판정과 전체 순서는 대표 문서를 따른다.

---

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
