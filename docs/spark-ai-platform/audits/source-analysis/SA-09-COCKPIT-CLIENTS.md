# SA-09 - Cockpit·CLI·클라이언트

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4-1 분석 범위, 잔여 경계 명시). 관련 Task: P0.2, P0.4, P7.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 아래 날짜별 근거 및 H 종합 참조(초기 미확인 기록 보존).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 (2026-12-13)
P0.4-1 DONE / REVIEWED (합의 범위, 사용자 승인). 기존 실제 근거와 F/G/H의 미확인 범위는 유지하며 전수 검토나 실제 안전성 인증으로 해석하지 않는다. [최종 수용 정정](README.md). 아래는 이전 검토 기록이다.

## 이전 검토 상태 — P0.4 단계 1 재점검 (2026-12-12)
SOURCE_REVIEWED (대표 범위), 전체 파트 IN_PROGRESS. 검토 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f. 후속 상세 감사: [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md) 및 [Security audit](../SECURITY-AUDIT.md). 단계 1 범위 수용은 전체 함수/분기 분석 또는 실제 안전 시험 PASS가 아니다. 운영 및 위험 재현 NOT_RUN. [재점검 근거](README.md).

아래 초기 템플릿의 미확인/NOT_RUN 문구는 작성 당시 역사적 기록이다. 최신 판정은 본 절과 날짜별 후속 근거를 따른다. 기존 기록은 보존한다.

## 목적 및 조사 범위
dashboard/, clients/, tools/

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-12 / P0.4 Cockpit·클라이언트 대표 경계 부분 검토 (SOURCE_REVIEWED)
기준 commit 464dab719567e5b84909fc68a9eb7685ac66d0d9. 상태 IN_PROGRESS. 아래 실제 조회 범위만 판정한다.

| 경로 / blob SHA | 줄 | 함수 및 관측 |
|---|---|---|
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 3180-3204,9155-9232,9287-9344,9653-9666,9820-9846 | cookie_authed, session secret 생성/회전, 기억 세션 revocation, make_token/check_token, cookie: HMAC 기반 단기 12시간/기억 30일, 기억 세션 nonce, HttpOnly/SameSite=Strict, Secure 속성 없음. 단기 세션 개별 revoke 없음. |
| dashboard/cockpit.py | 10001-10042,10218-10374,10398-10410 | POST 길이/전송 형식/인증 검사 후 body 읽기, 로그인 origin 검사 및 IP별 5회/60초 제한, key/code 인증, CSRF token 발행/검증 후 action dispatch. make_token/check_token은 kind/time/공용 secret을 사용하며 CSRF에는 개별 session 식별자를 포함하지 않음. |
| dashboard/cockpit.py | 3055,4552,4577,5574-5598,6068-6125,9064,9088-9151 | UI 외 autofit/autoheal/zombie/boot도 start_action 호출. closed-enum params 검사, LIFE 상태 snapshot 기반 차단, JOB_LOCK nonblocking, audit, daemon thread, dry-run 또는 job.fn/subprocess argv 실행. subprocess는 별도 process group. |
| dashboard/lifecycle.py / 39671d1ecb574593fca4513692d44f77fc282439 | 654-690 | blocked_reasons: 다른 engine의 orphan/busy 및 transition 확인, 누락 상태 기본 stopped. warn_reasons는 별도 경고. |
| dashboard/qwen38-dashboard.service.template / 1fd6b33e8e30172f5a551b8a606c5875c3e00c6e | 14-26,30-51 | bind/agent 환경 및 cockpit 실행. sudo 사용 때문에 권한 및 mount namespace 제약의 예외가 필요하다는 설명. 실제 설치값 미관측. |
| dashboard/install-agent.sh / 4c08e61586cdaec9e1051df9c6b8ee5fe2ca013c | 114-135,183-215,302-305,355-384 | relay bind 결정, AGENT_AUTO 선택적 권한 구성, unit 설치/활성화, dashboard 재설정 및 비인증 401 probe. |
| clients/claude-local.py / 447fb36c0a3b55606c69eae1b6940af304bf3e76 | 64-66,109,205-235,261-262,294 | 로컬 키 읽기, 모델 조회, 기본 permission mode 및 사용자 override, 환경변수로 키 전달 후 execve. 외부 endpoint/환경 상속 전체 검토 필요. |

### 위험 후보 및 후속 검증
- SA09-F01: CSRF의 개별 세션 바인딩이 주석의 설명과 달리 token 자체에 없다. 독립 사용자/세션 간 분리 계약을 검토하고 합성 fixture로 검증한다. P7.
- SA09-F02: 단기 세션의 개별 revoke 부재, cookie Secure 속성 미지정, secret 초기 파일 권한/실패 경계 및 proxy TLS 정책을 검토한다. P7/P8.
- SA09-F03: JOB_LOCK은 cockpit 프로세스 내부이고 상태 snapshot은 lock 획득 전이다. CLI/외부 실행/다중 프로세스 및 누락 상태에 대한 fail-closed admission 검토. P3/P7.
- SA09-F04: autoheal/zombie/autofit/boot의 독립 호출 주체, 자동 변경 권한 및 감사/복구 증거를 사용자 요청과 구분한다. P3/P7/P8.
- SA09-F05: Agent 자동 승인 설정, relay/CLI 자격증명 및 endpoint 신뢰 경계, 최소 권한과 외부 요청 통제를 검토한다. P4/P7.

재사용 판단 REVIEW. 기존 인증, 입력 제한, 감사, 작업 직렬화 및 dry-run 보호를 보존하고 단일 runtime authority로 통합하는 계약 검토. SA-06 relay, SA-05 sudoers와 교차 참조. 전체 action/delete/stop/실패 처리 및 다른 clients/tools 상세는 미완료. 신규 실행 시험 NOT_RUN. 실제 키/서비스/네트워크 변경 없음.

## 2026-12-12 / P0.4 단계 2 UI Load 보완
기준 b913c75126a4282c751a8b20653171fb6e847cce. dashboard/static/js/base.js / 9cbcfa809d7451f02ce48501f583d14989449cb4: 1184-1187,1325-1449,1548-1557,1634-1698. 실제 browser-side 순차 job orchestration, 실패 시 index 유지, 현재 step 이후 페이지 종료 중단 안내, booting 완료 메시지 확인. SA09-F06: 부분 적용 및 재시도/ready 계약 검토(P3/P7/P8), [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md). 실제 UI 시험 NOT_RUN.

P0.4 단계 2 추가: 독립 CLI config merge/restart/SSH pair 변경을 [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md)에 연결. SA09-F07 부분 적용 및 원격 일관성 후보. 실행 NOT_RUN.

P0.4 단계 2 추가: 독립 Agent 자동 재개 및 benchmark API 호출 진입점을 [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md)에 기록. SA09-F08 후보(P6/P7). 실제 부하 NOT_RUN.

## P0.4 필수 마감 범위 (2026-12-12 사용자 지시)
상태: IN_PROGRESS / 마감 미충족. P0.4 관리 UI·CLI 안전 범위 종료가 필요하다. Cockpit의 모든 mutation action 및 내부 자동 호출, 브라우저 orchestration, dashboard/agent installer 및 CLI/config 변경·원격 pair·agent 권한·로그인/CSRF/실패/복구. P7의 UI 기능/UX 구현은 후속. [범위 및 검증 기준](README.md). 기존 분석 근거 유지. 위험 등록부와 단계 7 확인 전 REVIEWED로 전환하지 않는다.

추가 실제 소스: dashboard/cockpit-code.py / e54c069a3784b4691a1cbed326b971336c1a2137:71-92,95-131. 실행 사용자/설정 경로 확인, lock 파일 O_NOFOLLOW 및 0600, 읽기 오류의 빈 목록 처리, mkstemp/replace, 실패 시 임시 파일 정리. SA09-F01/F02 관련 발급·소비 연계와 파일 오류 계약 검토 필요. clients/oc-permissions.py / cb9f794aa848e736847aa393ca2821db36892b6c:20-24 문자열 정규화 및 wildcard 매칭 경계; 호출자 및 실제 권한 적용은 미검토. SA09-F05 연결. 코드 발급/실제 권한 변경 NOT_RUN.

## 2026-12-12 / 단계 1 보완 B
[SA-05 pending 적용](SA-05-SERVICES-OWNERSHIP.md)의 pending_stale/job_apply_pending 실제 흐름과 SA05-F10, SA09-F03/F04 교차 연결. [SA-01](SA-01-INSTALL-UPDATE.md)의 dashboard/install-agent render/sudo install/reload/enable 경계. 전체 관리 action 및 agent 권한 미완료. 운영 NOT_RUN.

## P0.4-1 D3
[SA-01](SA-01-INSTALL-UPDATE.md): patch-template.py 111-155 role/reminder/tool-reference 변환,233-249 revision fallback 및331-332 output write. cockpit.py 4956-4978 공통 patch 호출과 SA05-F10 pending 실패 경계. template 역할 표현과 실제 client 권한 구분. SA01-F16/F17, SA09-F03/F04 연결. 운영 NOT_RUN.

## P0.4-1 D5-B
[SA-01](SA-01-INSTALL-UPDATE.md): SA09-F09 후보, cockpit.py 4053-4076 registry import/cache 실패 빈 dict 및4314-4320 lifecycle guard. backend action 전수 검토 미완료. 사용자 2026-12-12 명시: P0.4-1은 정적 소스 분석 및 문서 정리만 수행한다. 실제 Engine 실행, 서비스 전환, 신규 Fixture 시험 작성/실행 및 제품 코드 수정은 범위 제외. 기존 시험 소스와 기존 결과는 근거로 조회할 수 있으며 문서 CI 상태 확인은 유지. 신규 시험이나 실기 검증은 이 단계 완료 조건이 아니며 후속 Task의 검증 후보로만 기록한다. 기존 SA08-F05 수정 및 PASS 기록 보존.

## P0.4-1 E3 교차 근거
[SA-01](SA-01-INSTALL-UPDATE.md) uninstall.sh 183-187,199-219,361-408: pair 해제 안내만, launcher marker, user config provider 제거 실패 후 key 제거 가능. SA09-F05 및 SA01-F04/F05/F06 연결. 문서 전용.

## P0.4-1 E4 교차 근거
입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18. [SA-01](SA-01-INSTALL-UPDATE.md) 상세 분기 참조. switch-model.sh 98-111,763-812,1035-1087,2104-2125,2841-2929,2955-2956: clients-only target/window/name 갱신 및 Agent restart, fetched 취소 경계, off marker, nominal limit와 실제 pool/record 분리. SA09-F05/F09 연결. 정적 소스/문서만, 실행 제외.

## P0.4-1 F-A 교차 근거
입력 b3efe51149e6a841962e4e905cd9d4e90090d227. [SA-01](SA-01-INSTALL-UPDATE.md) F-A 실제 파일 및 줄 근거 참조. agent credential truncate migration, auto permission 상속/override, PATH 및 profile, dashboard 재설치/relay check. SA01-F26. 정적 문서만.

## P0.4-1 F-B1 교차 근거
입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1. [SA-02](SA-02-LIFECYCLE-CLEANUP.md) F-B1 파일/줄 지도 참조. UI base.js/lanes.js/ops.js 실제 blob 및 action/job/자동 origin, browser Load chain과 retry/cancel. SA02-F08/F09. 실행 제외.

## P0.4-1 F-B2-A 교차 근거
입력 0b21964fbcced11b00d6d0847c5b08461ef83add. [SA-02](SA-02-LIFECYCLE-CLEANUP.md) 실제 파일/줄 근거 참조. Library plan과 실행 시 reader recheck, lose enum/upstream verdict, 부분 삭제 및 자동 abort/cleanup 표시. SA02-F10~F12. 실행 제외.

## P0.4-1 F-B2-B 교차 근거
입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 실제 파일/줄 근거 참조. video admission/startup sweep/handoff timeout 및 staged file/lock 정리, registry unknown/partial 표시. SA02-F13 및 F10/F11. 실행 제외.

## P0.4-1 G 마감 — 안전 범위 분석 산출물
입력 49bc0aae72e79aea71cf2dfd82b8fb878ec695db, CI 48988082315 SUCCESS. F 마감 및 범위 동결을 적용한다. 아래는 기존 실제 소스 근거의 종합 및 후속 설계 판단이며 신규 소스 전수 조사/시험 결과가 아니다.

| 안전 경계 | 기존 근거 | 재사용 및 보강 판단 |
|---|---|---|
| Login/session/CSRF/credential | SA09-F01/F02/F05; cockpit/code, agent installer 및 relay | 코드 발급 lock, session/Origin 검증, credential 보호 조건부 REUSE; 사용자별 binding/revoke/TLS/권한 정책 보강 |
| UI mutation 및 job orchestration | SA09-F03/F06/F09, SA02-F08/F09; action table, base/lanes/ops 및 lifecycle | allowlist/lock/개별 job 결과/재시도 UI REUSE; 전체 journey/외부 실행/UNKNOWN/rollback 계약 REFACTOR |
| 자동 관리 및 독립 CLI/agent | SA09-F04/F05/F07/F08; autoheal/zombie/autofit/boot, install/switch 및 Runtime audit | origin/audit/InvocationID/사용자 설정 보호 REUSE; 자동 권한, 설정 merge, pair/agent 원격 일관성 및 외부 호출 보강 |
| Registry 및 video 관리 | SA02-F10/F11/F13 및 F-B2; Library plan/delete, staged cleanup | 재계획/reader 확인, loss 안내 및 lock REUSE; 관측 오류/파일 귀속/실제 종료 계약 보강 |
미확인: 개별 client helper 전체 내부 및 간접 호출, plugin 내부, pair remote 상세 실행/권한 matcher 전체 적용, 모든 UI/API 안전 분기 전수 증명. P7 UI 기능 구현 및 P6 부하 시험과 분리한다. G 산출물 완료, 전체 안전 범위 수용은 H에서 판정. 운영 NOT_RUN.

## P0.4-1 H 최종 판정
입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 해당 파트 F/G 종합 산출물은 문서 범위에서 마감. 검토된 경계 SOURCE_REVIEWED, 미확인 범위는 위 F/G 절 참조. 전체 파트 수용은 IN_PROGRESS 유지(기존 수용 조건 부분 충족). 추가 하위 분석 단계 없음. [통합 인덱스](README.md)의 H 최종 판정과 동일. 실제 운영 NOT_RUN, 신규 시험 제외. 기존 모든 근거 보존.

## 2026-12-13 P0.4-1 최종 수용 정정
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자 승인에 따라 해당 파트의 합의된 P0.4-1 분석 및 문서 범위 REVIEWED, 단계 1 DONE. 위 H의 IN_PROGRESS 수용 보류 판정은 이력으로 보존하고 본 판정으로 대체한다. F/G/H의 미확인 범위는 그대로 유지; 전체 안전 감사 수용 및 실제 시험과 구분한다. [통합 인덱스](README.md). 신규 분석/시험/제품 변경 없음.
