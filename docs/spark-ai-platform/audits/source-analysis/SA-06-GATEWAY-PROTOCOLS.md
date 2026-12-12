# SA-06 - Gateway·API·프로토콜

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4-1 분석 범위, 잔여 경계 명시). 관련 Task: P0.2, P0.4, P4.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 아래 날짜별 근거 및 H 종합 참조(초기 미확인 기록 보존).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 (2026-12-13)
P0.4-1 DONE / REVIEWED (합의 범위, 사용자 승인). 기존 실제 근거와 F/G/H의 미확인 범위는 유지하며 전수 검토나 실제 안전성 인증으로 해석하지 않는다. [최종 수용 정정](README.md). 아래는 이전 검토 기록이다.

## 이전 검토 상태 — P0.4 단계 1 재점검 (2026-12-12)
SOURCE_REVIEWED (대표 범위), 전체 파트 IN_PROGRESS. 검토 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f. 후속 상세 감사: [Security audit](../SECURITY-AUDIT.md). 단계 1 범위 수용은 전체 함수/분기 분석 또는 실제 안전 시험 PASS가 아니다. 운영 및 위험 재현 NOT_RUN. [재점검 근거](README.md).

아래 초기 템플릿의 미확인/NOT_RUN 문구는 작성 당시 역사적 기록이다. 최신 판정은 본 절과 날짜별 후속 근거를 따른다. 기존 기록은 보존한다.

## 목적 및 조사 범위
servers/, dashboard/agent_relay.py

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-12 / P0.4 Gateway 대표 경계 부분 검토 (SOURCE_REVIEWED)
기준 commit 5a0445d00aa2cd7e159e1070ad9338b12639377f. 상태 IN_PROGRESS. 실제 소스의 아래 범위만 판정한다.

| 경로 / blob SHA | 줄 | 함수 및 관측 |
|---|---|---|
| servers/keepalive-proxy.py / bc2de50ed1c94f623475da4e550037740924ba8d | 988-989,1135,1496-1680,6524-6525,6680-6690,10585-10673,10783-10822 | BIND 기본 0.0.0.0, upstream 기본 loopback:30000, port 기본 30001. 선택 client-key map의 잘못된 설정은 시작 거부, Bearer/x-api-key 정규화, upstream credential 교체, identity wall/engine door의 공개 경로 차이, GET 경로 정규화 및 검사 후 relay, 연결 상한, 선택 TLS. |
| servers/keepalive-proxy.py | 4480,4599-4637,6783-6800 | 별도 pair port 기본 30002, peer certificate 검증 모드 및 TLS socket. 전체 peer admission/route/forwarding은 추가 검토. |
| dashboard/agent_relay.py / ffd095efcde3bcf119f4d779bd14b43325c3cf3d | 53-62,127-136,179-219,520-556,632-665,787-814 | Host/Origin 비교 및 cookie callback, 제한된 공개 GET 예외, Basic credential 주입, body 64 MiB 상한/길이 검사, WebSocket 분기, secret 응답 scrub 조건, upstream 연결 후 read timeout 해제, streaming 중 session 재검사. |
| servers/vllm_engine_auth.py / 551098e29beb6a9fb8cf9fa9d31941cf84b5ddbe | 23-64 | RequireKey: 키 파일 SHA256 digest, constant-time 비교, HTTP/WebSocket 거부, OPTIONS/health/metrics 및 metrics 하위 경로 예외. |
| servers/vectors_server.py / 7127c71cd02fc7690e8c284e2756bf3a71fe5cca | 23-27,154-179,269-277,346-360 | 요청 크기/입력/token/image 상한, 기본 loopback bind이지만 --host 설정 가능. 자체 key 미구현이라는 소스 설명은 전체 handler 검토 필요. |
| systemd/qwen38-keepalive.service.template / ea00d466fe47f611cb97028077b47da82327108a | 15,22-23,61 | silence/hold 환경 설정, 렌더된 bind, ProtectHostname. 실제 설치값은 미관측. |

### 위험 후보 및 후속 검증
- SA06-F01: 코드 기본 bind와 설치 렌더 결과를 구별하고 direct engine/sidecar 접근 및 TLS 정책을 확인한다. P4/P8.
- SA06-F02: client identity wall와 shared key 및 upstream credential 교체 사이 권한 분리, route/method별 allowlist와 backend 변경 시 검증 필요. P4.
- SA06-F03: relay의 Origin/Host 및 session callback 신뢰 경계, 공개 예외, secret 응답 변형/오류 경로 검토. SA-09와 연결. P4/P7.
- SA06-F04: relay의 upstream 무기한 read 대기와 session 재검사 시점, stream/WebSocket 취소 및 리소스 상한 검증. P4/P7.
- SA06-F05: vLLM middleware와 proxy의 공개 경로/OPTIONS 예외 및 loopback sidecar의 실제 bind 정책 정합성 검토. P4.
- SA06-F06: pair port 별도 trust realm의 certificate lifecycle, peer authorization, 재전송 및 외부 요청 경계 검토. P4/P8.

재사용 판단 REVIEW. 기존 인증/크기 제한/경로 정규화/TLS/credential scrub 로직을 보존하되 완전한 정책 수용으로 간주하지 않는다. 전체 10823줄 proxy 및 1084줄 relay의 세부 분기, 다른 servers, 실제 인증·네트워크 시험 NOT_RUN. 실제 키/네트워크 요청/운영 변경 없음.

## P0.4 필수 마감 범위 (2026-12-12 사용자 지시)
상태: IN_PROGRESS / 마감 미충족. P0.4 외부 통신·인증 범위 종료가 필요하다. 모든 server 진입점의 bind/listen/route/auth/TLS/credential 전달·공개 예외·relay/peer/sidecar와 direct bypass, 외부 요청 및 오류·취소·상한·관리 부작용. P4의 protocol 기능 및 신규 adapter 구현은 후속. [범위 및 검증 기준](README.md). 기존 분석 근거 유지. 위험 등록부와 단계 7 확인 전 REVIEWED로 전환하지 않는다.

## 2026-12-12 / 단계 1 보완 A
[SA-05 실제 근거](SA-05-SERVICES-OWNERSHIP.md). Flash launcher 110-141 host network/IPC 및 bind/port, speech 13-24 ASR loopback/front bind, native image-h3 IP loopback, image/video 렌더 정책, keepalive Docker socket 차단, dashboard/agent bind/loopback/capability/env 확인. SA06-F01/F02/F03 근거 확대. 실제 렌더 및 모든 server/route/auth 검증 미완료. IN_PROGRESS.

## P0.4-1 E4 교차 근거
입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18. [SA-01](SA-01-INSTALL-UPDATE.md) 상세 분기 참조. switch-model.sh 2818-2835,2859-2929: 새 proxy ceiling 유지/legacy override+restart, client nominal limits 선행 및 이후 fit 안내. Agent 재시작과 Engine readiness 독립. SA06-F07 및 SA09 연계. 정적 소스/문서만, 실행 제외.

## P0.4-1 F-A 교차 근거
입력 b3efe51149e6a841962e4e905cd9d4e90090d227. [SA-01](SA-01-INSTALL-UPDATE.md) F-A 실제 파일 및 줄 근거 참조. dashboard health curl -s, agent loopback health 문자열 및 relay 401 일부 주소 성공. SA01-F26; host network extras 별도 승인. 정적 문서만.

## P0.4-1 F-B1 교차 근거
입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1. [SA-02](SA-02-LIFECYCLE-CLEANUP.md) F-B1 파일/줄 지도 참조. InvocationID recovery mark 및 direct flush, autoheal/zombie restart의 proxy 연결. SA02-F08/F09. 실행 제외.

## P0.4-1 F-B2-A 교차 근거
입력 0b21964fbcced11b00d6d0847c5b08461ef83add. [SA-02](SA-02-LIFECYCLE-CLEANUP.md) 실제 파일/줄 근거 참조. cockpit.py 1286-1355/2170-2232/7957-8020 proxy-first abort/fallback 및 unsupported direct engine, partial response, smoke local header. SA02-F12. 실행 제외.

## P0.4-1 F-B2-B 교차 근거
입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 실제 파일/줄 근거 참조. video list 오류의 busy=False vs poll unknown, abort direct fallback 마지막 분기. SA02-F12/F13. 실행 제외.

## P0.4-1 G 마감 — 안전 범위 분석 산출물
입력 49bc0aae72e79aea71cf2dfd82b8fb878ec695db, CI 48988082315 SUCCESS. F 마감 및 범위 동결을 적용한다. 아래는 기존 실제 소스 근거의 종합 및 후속 설계 판단이며 신규 소스 전수 조사/시험 결과가 아니다.

| 안전 경계 | 기존 근거 | 재사용 및 보강 판단 |
|---|---|---|
| Engine/proxy/sidecar bind 및 direct bypass | SA06-F01/F05; unit/launcher 및 auth middleware, vectors | loopback 및 공개 예외/route 구분 REUSE; 렌더된 endpoint와 실제 접근 정책 검증 |
| Client identity/credential, pair 및 upstream | SA06-F02/F06; proxy/peer 및 Security audit | key 검증/peer 분리 조건부 REUSE; route별 권한 및 credential 교체, certificate/peer lifecycle 보강 |
| Relay/stream/cancel | SA06-F03/F04; agent relay | Origin/Host/session 검사 REUSE; 장기 stream/timeout/resource 및 revoke 전파 보강 |
| Readiness/management request | SA06-F07, SA02-F12/F13; install/switch, abort, smoke, video poll | proxy-first 및 미지원 처리 REUSE; HTTP 응답/실제 serving identity/부분 abort/UNKNOWN 분리 |
미확인: 개별 server 파일과 모든 route/method별 auth/TLS/공개 예외의 전수 대조, 실제 bind/peer 및 외부 요청 상태. 특히 OCR/speech/embedding 관련 server 내부와 client별 경로의 상세 근거가 제한적이다. P4 기능 구현과는 분리하고 안전 경계 미확인은 H에 남긴다. G 산출물 완료, 전체 안전 범위 수용은 H에서 판정. 운영 NOT_RUN.

## P0.4-1 H 최종 판정
입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 해당 파트 F/G 종합 산출물은 문서 범위에서 마감. 검토된 경계 SOURCE_REVIEWED, 미확인 범위는 위 F/G 절 참조. 전체 파트 수용은 IN_PROGRESS 유지(기존 수용 조건 부분 충족). 추가 하위 분석 단계 없음. [통합 인덱스](README.md)의 H 최종 판정과 동일. 실제 운영 NOT_RUN, 신규 시험 제외. 기존 모든 근거 보존.

## 2026-12-13 P0.4-1 최종 수용 정정
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자 승인에 따라 해당 파트의 합의된 P0.4-1 분석 및 문서 범위 REVIEWED, 단계 1 DONE. 위 H의 IN_PROGRESS 수용 보류 판정은 이력으로 보존하고 본 판정으로 대체한다. F/G/H의 미확인 범위는 그대로 유지; 전체 안전 감사 수용 및 실제 시험과 구분한다. [통합 인덱스](README.md). 신규 분석/시험/제품 변경 없음.
