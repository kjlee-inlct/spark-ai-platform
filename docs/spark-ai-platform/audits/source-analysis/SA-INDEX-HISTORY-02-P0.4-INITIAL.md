# 소스 분석 인덱스 이력 — P0.4 초기 감사 및 재점검

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA 통합 인덱스](README.md), 분할 입력 commit 468244601d91515b39ad77a2490b5535c5def9f2, 원본 blob 62fee5e1be16c50a8a6c06e422fb435cb5940392, 원래 줄 39–84. 아래 원문은 당시 상태이며 현재 작업 지시 및 최신 판정은 대표 인덱스와 CURRENT를 따른다.

---

## P0.4 첫 부분 체크포인트
SA-01/02 대표 설치 및 lifecycle 경계의 실제 소스 근거 추가. 두 파트 IN_PROGRESS 유지; SA-04/05/06/09 및 나머지 설치 분기는 미완료. 위험 후보는 후속 위험 등록부에서 분류한다.

P0.4 추가 부분 체크포인트: SA-04 대표 4개 파일 및 SA-05 engine-secrets 실제 소스 근거 추가. SA-04 IN_PROGRESS, SA-05 IN_PROGRESS 유지. SA-06/09 및 남은 설치/권한 분기 미완료.

P0.4 SA-05 추가: sudoers 144개 명령 행 분류, 대표 unit 3개 및 installer/진단 wrapper 부분 검토. SA-05 IN_PROGRESS 유지. SA-06/09 및 남은 설치 분기 미완료.

P0.4 SA-06 추가: proxy/agent relay/vLLM auth/vectors 및 keepalive unit 대표 경계 부분 검토. SA-06 IN_PROGRESS, SA-09 및 남은 설치/권한 분기 미완료.

P0.4 SA-09 추가: cockpit 인증/CSRF/action/job, lifecycle 및 대표 agent/CLI 경계 부분 소스 검토. SA-09 IN_PROGRESS. 6개 대상 파트 모두 대표 근거 누적; 남은 설치/권한 분기 및 단계 1 수용 검토 필요.

## P0.4 단계 1 수용 (범위 한정)
6개 지정 파트의 기존 근거 및 필요한 대표 소스와 공통 설치/권한 helper 보완을 누적했다. 단계 1 체크포인트 완료: 소유권, 실패 처리, 외부 부작용의 조사 근거 확보. 각 파트는 전체 내부 분기 및 후속 감사가 남아 IN_PROGRESS 유지. 단계 2~7의 수용 조건은 변경하지 않는다. 실제 위험 재현 및 운영 검증 NOT_RUN.

P0.4 단계 2 초기 산출물: [Runtime ownership audit](../RUNTIME-OWNERSHIP-AUDIT.md), [Installer audit](../INSTALLER-AUDIT.md). 기존 상세 근거 유지, 호출 경로 추가 검토 필요.

P0.4 단계 2 보완: UI Load와 Registry 삭제 내부 실제 소스 근거 누적. SA09-F06 및 SA04-F07 후보 추가. 단계 2 미완료.

P0.4 단계 2 추가: 20개 installer 진입점 및 대표 CLI/외부 도구 호출 근거 누적. SA01-F09/SA09-F07 후보. 단계 2 수용 검토 미완료.

P0.4 단계 2 호출 범위 수용: 20개 installer SHA 대조 및 추가 부가 도구 및 benchmark 진입점 근거 확보. 각 SA 및 통합 감사 문서 IN_PROGRESS 유지, 단계 3~7 미완료.

P0.4 단계 3 초기 [Security audit](../SECURITY-AUDIT.md) 생성: 시스템 경로/포트/권한/인증 초기 인벤토리. 외부 요청 및 누락 범위 보완 필요.

P0.4 단계 3 보완: Security audit에 외부 요청/credential 범주 및 pair bind 근거, sudoers 144개 독립 재집계 기록. 단계 3 수용 미완료.

P0.4 단계 3 소스 인벤토리 범위 수용: 내부 ASR/scheduler, 시스템 부가 도구 경로 및 endpoint credential 보완. SA01-F10 후보. 실제 운영 미관측, 단계 4~7 미완료.

SA08-F05 사용자 승인 보완: 명시 revision fallback 제거 및 회귀시험 추가, FIX_IMPLEMENTED / VERIFICATION_PENDING. 기존 P0.3 FAIL 근거 보존. P0.4 3/7 유지.

SA08-F05 후속 상태: CLOSED / SOURCE_ONLY PASS, 수정 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d CI 48921488203 SUCCESS. P0.3 원본 FAIL 보존. P0.4 단계 4 재개.

P0.4 단계 4 초기 소유권 매핑: Runtime/GPU/port/storage의 관측과 가설 분리, SA04-F08 후보 추가. SA08-F05 수정 종료 문서 CI 성공. 단계 4 미완료.

P0.4 단계 4 범위 수용: 자원 소유권 식별자/독립 실행 경로 및 권한·인증 경계의 실제 관측과 가설 구분. 목표 계약은 미구현, 운영 NOT_RUN. SA04-F08 기존 후보 유지. 단계 5~7 미완료.

P0.4 단계 5 부분 체크포인트: workflow 4개 및 upstream update/mirror 근거와 안전 이전 제안. SA08-F06 후보 추가. 최종 수용 검토 남음.

## 2026-12-12 P0.4 단계 1 재점검
사용자 요청. 실제 검토 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f, platform-ci 48925708592 SUCCESS. 점검 중 별도 진행 커밋 000418f76e2061e24113c5243b63482b5796f26c (단계 5 부분 체크포인트, CI 48927291392 SUCCESS)가 추가되어 원격 차이 9개 문서 경로를 확인했다. 새 작업은 그 최신 head를 부모로 삼아 기존 단계 5 기록을 보존한다. 지정 6개 상세 문서 및 후속 보완 기록을 검토했다.

- 고정 ref에서 상세 문서의 P0.4 명시 경로/blob SHA 31개(중복 경로 제거)를 원격 재조회: 31/31 동일. 선별 실제 줄 범위 8개 재조회: SA-01 get.sh 45-53 (고정 upstream), SA-04 flash-ats-check.sh 19-32 (미보고 허용), ple-table.py 61-112 (경로/manifest), SA-05 lanes.sh 1183-1217 (Docker 권한), SA-06 agent_relay.py 632-665 (read timeout 해제), SA-09 cockpit.py 9653-9666 및 9837-9846 (token 구성/cookie), lifecycle.py 654-683 (누락 상태 stopped). 전체 인용 행의 전수 의미 검증이나 위험 재현은 아니다.
- 발견된 문서 결함: 상세 문서 상단 초기 템플릿의 미확인/NOT_RUN 문구가 후속 SOURCE_REVIEWED와 혼재, task.md 결함 종료 시점 3/7과 현재 4/7 혼재, PR 본문 0/7 및 SA08-F05 OPEN으로 정체. 초기 템플릿/기존 FAIL 이력 보존, 최신 요약 및 역사적 범위 구분, PR 본문 갱신 대상으로 기록.
- 판정: 단계 1의 소유권·실패·외부 부작용 대표 조사 수용 유지. 전체 파트 IN_PROGRESS, 실제 운영/위험 재현 NOT_RUN. 단계 6에서 위험 후보의 안정 ID/심각도/근거/완화/수용 책임자/잔여 위험/후속 Task 연결, 단계 7 분석 마감 필요. 신규 기능 변경 없음.
- 전체 4/7 유지. 다음은 단계 5 안전 이전 제안 수용 검토. 단계 6/7 미완료. 새 문서 커밋 CI는 원격 확인 대상.
