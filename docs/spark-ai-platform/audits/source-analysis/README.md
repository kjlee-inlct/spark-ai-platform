# 소스 분석 통합 인덱스

상태: ACTIVE / SOURCE_ONLY. 관련 Task: P0.2 및 후속 개발 Task. 분류 기준 입력 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3.

이 파일은 파트별 분석의 유일한 탐색 인덱스다. 파일 전체 목록은 [소스 인벤토리](../source-inventory.json), 재사용 후보는 [매트릭스](../REUSE-REFACTOR-MATRIX.md), 규칙은 [문서 규약](../../workflow/DOCUMENTATION-STANDARD.md)을 따른다. 인덱스는 상세 분석을 복제하지 않는다. 아래 경로는 조사 후보이며 완전한 파일 배정 또는 실제 호출 관계를 의미하지 않는다.

| ID | 파트 | 상세 문서 | 상태 | 연계 Task |
|---|---|---|---|---|
| SA-01 | 설치·업데이트 | [INSTALL-UPDATE 및 분할 상세 인덱스](SA-01-INSTALL-UPDATE.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4 |
| SA-02 | 실행·정지·전환·정리 | [LIFECYCLE-CLEANUP](SA-02-LIFECYCLE-CLEANUP.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4 |
| SA-03 | 엔진·Lane·모델 준비 | [ENGINE-ADAPTERS](SA-03-ENGINE-ADAPTERS.md) | NOT_RUN | P0.6, P1 |
| SA-04 | GB10 자원·메모리·PLE·저장소 | [RESOURCES-STORAGE](SA-04-RESOURCES-STORAGE.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4, P2 |
| SA-05 | Systemd·Docker·소유권·권한 | [SERVICES-OWNERSHIP](SA-05-SERVICES-OWNERSHIP.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4, P3 |
| SA-06 | Gateway·API·프로토콜 | [GATEWAY-PROTOCOLS](SA-06-GATEWAY-PROTOCOLS.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4, P4 |
| SA-07 | Registry·Recipe·모델 설정 | [REGISTRY-RECIPES](SA-07-REGISTRY-RECIPES.md) | NOT_RUN | P0.6, P5 |
| SA-08 | Benchmark·테스트·CI | [BENCH-TEST-CI](SA-08-BENCH-TEST-CI.md) | REVIEWED (P0.3 범위; P6 미검토) | P0.3, P6 |
| SA-09 | Cockpit·CLI·클라이언트 | [COCKPIT-CLIENTS](SA-09-COCKPIT-CLIENTS.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4, P7 |
| SA-10 | 외부 소스·이미지·라이선스 | [PROVENANCE-LICENSE](SA-10-PROVENANCE-LICENSE.md) | NOT_RUN | P0.5 |
| SA-11 | 기존 문서·설계·계약 | [DOCUMENTATION-CONTRACTS](SA-11-DOCUMENTATION-CONTRACTS.md) | NOT_RUN | P0.6, P0.7 |

## 운영 방법
- 분석 전 담당 파트와 기존 기록을 확인하고, 실제 확인한 파일 및 함수, 기준 SHA, 줄 범위, 호출 관계, 제약 및 미확인 사항을 상세 문서에 추가한다.
- 여러 파트에 걸친 파일은 주 분석 문서에 근거를 기록하고 다른 파트에서 링크한다. 인벤토리의 전 파일을 검토 완료로 간주하지 않는다.
- 상태는 NOT_RUN, IN_PROGRESS, REVIEWED, STALE로 관리한다. REVIEWED는 명시된 범위의 소스 검토를 뜻하며 시험 PASS 또는 운영 인증이 아니다.
- 소스 변경 시 영향받은 기록의 SHA를 비교하여 STALE 또는 재검토 상태를 기록하고 인덱스와 상세 문서를 같은 커밋에서 갱신한다.
- 새 결함/개선 사항은 안정적인 식별자와 후속 Task 연결을 부여한다. Task 완료 여부는 task.md에서 관리한다.

## Task 내부 배치와 누적 기록
[task.md](../../../../task.md)의 분석 배치 및 해당 계획을 따른다. 기존 상세 근거는 삭제하지 않고 날짜, Task, 기준 SHA별로 추가한다. 정정된 결론도 기존 근거와 연결한다. 인덱스는 최신 상태 요약이며 과거 기록을 대체하지 않는다.

## P0.2 마감
SA-01/02/05 주요 진입점 범위 완료, 전체 파트 IN_PROGRESS 유지. 나머지 NOT_RUN. [변경 및 보존 검토](../P0.2-CLOSURE.md). 후속 분석은 Task 배치에 따른다.

P0.3 시험 전 SA-08 소스 검토 누적 완료. 상세 인벤토리 및 실행 검증은 후속 체크리스트에서 진행한다.

## P0.3 마감
SA-08의 CI/선별 CPU 범위 REVIEWED. [기준선 근거](../CI-BASELINE.md), SA08-F05 기존 결함 OPEN, 전체 CPU NOT_RUN. P6 Benchmark 및 기타 미검토 범위는 후속 분석 대상으로 유지한다. 기존 기록 보존.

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

## P0.4 필수 분석 마감 범위 및 재개 기준 (2026-12-12 사용자 지시, 이전 게이트)
2026-12-13 최신 정정: P0.4-1은 합의된 분석 및 문서 범위에서 DONE. 아래 전체 범위 요구와 미확인 항목은 단계 7 감사 대조 기준으로 유지한다. 최신 판정은 문서 말미의 최종 수용 정정을 참조한다.
사용자 지시: SA-01/02는 P0.4에서 전체 소스 감사 범위를 마감하고, SA-04/05/06/09는 P0.4 관련 안전 경계 전체를 마감한다. 기존 대표 근거와 단계 2~4 수용 기록은 보존하되 단계 1을 보완 OPEN으로 되돌린다(현재 3/7, 이전 4/7은 역사적 범위 수용). 단계 5 부분 결과도 보존. 후속 P2~P8 구현/실기 및 별도 승인과 소스 감사 종료를 혼동하지 않는다.

| 파트 | P0.4 종료 시 상태 | P0.4 필수 분석 및 후속 분리 |
|---|---|---|
| [SA-01](SA-01-INSTALL-UPDATE.md) | REVIEWED (전체 파트) | 4개 root 진입점 중 설치/업데이트/제거 경계, 20개 lane installer의 모드별 분기, dashboard installer, 공통 fetch/build/patch/helper 및 독립 extras, 외부 bootstrap/update/mirror의 호출·파일 변경·권한·실패/복구. 공유 호출은 SA-02/04/05/08/09의 실제 근거를 연결한다. 이름/Blob 대조만으로 종료하지 않는다. P8 구현/실기 시험과 분석 완료는 분리한다. |
| [SA-02](SA-02-LIFECYCLE-CLEANUP.md) | REVIEWED (전체 파트) | start/stop/restart/switch/prepare/download/cleanup/delete/rollback의 UI/CLI/systemd/자동/독립 경로, 25개 unit/2개 launcher 및 공통 helper, cache/image/container/PLE 소유권, 경쟁/부분 실패/재시도/복구를 분석한다. 모든 관리 부작용 경로의 근거 또는 근거 있는 제외가 필요하다. P3/P8 구현 및 실기 시험은 별도. |
| [SA-04](SA-04-RESOURCES-STORAGE.md) | REVIEWED (P0.4 안전 범위); 후속 범위 별도 | GPU/ATS/PLE/host memory 및 disk/cache/image의 사전 검사, UNKNOWN/오류 분류, 공유 참조/삭제/lock/경쟁/소유권과 권한. P2의 resource scheduler 구현, telemetry 및 실기 성능은 후속. |
| [SA-05](SA-05-SERVICES-OWNERSHIP.md) | REVIEWED (P0.4 안전 범위); 후속 범위 별도 | 25개 unit/2개 launcher, dashboard/agent/extra unit 및 privileged wrapper, sudoers 144행의 허용 대상/내용 신뢰/실패 처리, Docker daemon/context, secret 및 독립 실행/자동 재시작/권한 부여·회수. P3의 단일 runtime authority 구현은 후속. |
| [SA-06](SA-06-GATEWAY-PROTOCOLS.md) | REVIEWED (P0.4 안전 범위); 후속 범위 별도 | 모든 server 진입점의 bind/listen/route/auth/TLS/credential 전달·공개 예외·relay/peer/sidecar와 direct bypass, 외부 요청 및 오류·취소·상한·관리 부작용. P4의 protocol 기능 및 신규 adapter 구현은 후속. |
| [SA-09](SA-09-COCKPIT-CLIENTS.md) | REVIEWED (P0.4 안전 범위); 후속 범위 별도 | Cockpit의 모든 mutation action 및 내부 자동 호출, 브라우저 orchestration, dashboard/agent installer 및 CLI/config 변경·원격 pair·agent 권한·로그인/CSRF/실패/복구. P7의 UI 기능/UX 구현은 후속. |
| [SA-08](SA-08-BENCH-TEST-CI.md) | P0.4 workflow/외부 부작용 범위 REVIEWED | CI/P0.3 이력 및 SA08-F05 수정 보존; 단계 5 workflow/upstream 및 SA08-F06 연결. P6 benchmark 상세 별도. |
| SA-03/07 | P0.4에 필요한 mutation/권한/저장소 경계는 위 담당 파트에서 확인 | 엔진/recipe/registry 전체 기능 분석은 P0.6/P1/P5. |
| SA-10/11 | 현재 감사에서 발견된 외부 출처/계약 위험 연결 | 전체 라이선스 P0.5, 계약/ADR P0.6/P0.7. |

### 객관적 누락 후보 조사
입력 dbc35cbbea416ed50db04de6ed3318f9716693a4, CI [48927622094](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48927622094) SUCCESS. P0.2 고정 인벤토리의 경로 그룹과 6개 상세 문서 + Installer/Runtime/Security audit의 텍스트에서 해당 기준 Blob SHA 문자열을 비교했다. 이것은 **근거 탐색 지표**이며 소스 검토율/미검토 확정 또는 실제 최신 Blob 동일성을 뜻하지 않는다(변경된 patch-yarn 등은 별도 최신 SHA 확인 필요).

| 후보 그룹 | 기준 파일 수 | SHA 문자열 발견 | 미발견 |
|---|---:|---:|---:|
| root shell | 4 | 4 | 0 |
| lanes shell/Python | 48 | 34 | 14 |
| systemd 전체 | 27 | 6 | 21 |
| dashboard 직접 shell/Python/template | 15 | 9 | 6 |
| clients 직접 shell/Python/JS | 19 | 5 | 14 |
| servers 직접 shell/Python | 12 | 4 | 8 |
| 합계 (선별 6개 그룹) | 125 | 62 | 63 |

예: lane launcher 및 file helper, 개별 unit의 실행/정리/권한, cockpit-code 및 agent unit, client config 및 권한 matcher, OCR/speech/vector 등 서버 경계. unit/launcher 27개 중 21개 기준 SHA 문자열 미발견은 우선 누락 확인 대상이다. 20/20 installer 진입점 Blob 대조는 각 모드/호출/실패 분기 전수 검토가 아니다. images, UI 하위 경로, extras, bench, workflow 등도 호출/부작용 기준으로 추가 분류한다.

### 단계 1 재수용 및 단계 7 종료 게이트
- 고정 최신 ref 및 인벤토리/변경 diff에서 위 후보와 추가 호출 경로를 확장한다. 각 경로는 주 담당 SA, 적용 범위, 실제 Blob/줄/함수, 호출자 및 부작용, 실패 경계, 재사용 판단, 위험 ID 또는 근거 있는 제외를 기록한다. 단순 PATH_ONLY/문자열 발견은 수용 증거가 아니다.
- SA-01/02는 관련 운영 mutation 경로와 분기 전체의 분석 근거 또는 근거 있는 비관련 제외를 남긴다. SA-04/05/06/09는 P0.4 안전 범위에서 동일 기준을 적용한다. 후속 기능 분석·구현·실기 시험만 해당 Task로 넘긴다. 미검토 안전 경계는 후속 Task로 떠넘기지 않는다.
- 단계 1은 위 범위의 소스 근거/누락 판정 완료 후 다시 체크한다. 단계 2~4의 기존 증거는 유지하고 신규 관측이 기존 판정을 변경하면 해당 체크를 재개한다. 단계 7에서 범위별 상태, 위험 등록부, 근거 및 후속 Task 연결을 재대조하고 필요한 변경 관련 시험/CI 확인 후 종료한다. 실제 위험이 남아도 분석을 종료할 수 있으나 미검토 범위 및 미등록 위험을 완료로 표시하지 않는다. 운영 시험은 별도 승인 및 실제 상태를 유지한다.

단계 5 제안 범위 수용(단계 1 OPEN, 4/7). 병행 단계 1 재점검과 단계 6 위험 등록부 초안 분리. 사용자 지시 MERGE_HOLD, 신규 근거 최종 대조 필수. 운영 NOT_RUN.

## 단계 1 보완 A
2026-12-12 P0.4 단계 1 보완 A: 입력 c4d5874c1f5240ca8d130ddd07ee4ec8fe894e9a, CI 48928397912 SUCCESS. systemd 25 unit/2 launcher 실제 조회 및 고정 인벤토리 blob 27/27 일치, 추가 unit 3개 조회. SA-05에 지시문·선별 launcher 내부 및 위험 근거 누적, SA04-F09 후보 추가. 단계 1 OPEN, 전체 4/7(병행 단계 5 수용 유지), 운영 NOT_RUN. 다음 단계 1: SA-01/02 installer 모드·helper 및 unit/launcher 렌더·설치 호출자, 제거·복구 분기. 병행 단계 6 위험 등록부에 신규 후보 최종 대조 필요. MERGE_HOLD 유지. [SA-05 상세](SA-05-SERVICES-OWNERSHIP.md). 이전 6/27 SHA 기록은 역사적 지표로 보존하고, 27/27 경로 대조를 전체 분석 완료율로 해석하지 않는다.

P0.4 단계 6 초안: 위험 등록부 53개(현재 P0.4 후보 48, 역사 CI 후보 4, 수정 결함 1). 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f CI 48929855169 SUCCESS. 상세 문서 명시 ID 48개 대조, 누락 0, 중복 0. 잠정 severity/수용 책임 Task/완화/수용 조건/잔여 위험. 단계 1 병행 신규 근거 최종 대조 전 단계 6 미완료, 4/7 유지. MERGE_HOLD.

## 단계 1 보완 B
2026-12-12 단계 1 보완 B: 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f CI 48929855169 SUCCESS. 20개 installer parser/render/install/remove, systemd 27 template 주요 생성 호출자, 추가 3 unit 호출자 및 공통 helper/pending 전환 근거 기록. SA05-F10 후보 추가, 단계 6 초안 53개에 신규 후보 1개 반영(54개, 최종 대조 미완료). 단계 1 OPEN, 전체 4/7, MERGE_HOLD 유지. 다음: 20개 installer 모드별 실제 부작용/실패/복구와 공통 helper 내부, root get/install/uninstall/switch 전체 분기. 운영 NOT_RUN. [SA-01 호출자 지도](SA-01-INSTALL-UPDATE.md), [SA-05](SA-05-SERVICES-OWNERSHIP.md), [위험 등록부](../RISK-REGISTER.md). 기존 기록 보존.

## 단계 1 보완 C1
2026-12-12 P0.4-1 보완 C1: 사용자 지시로 P0.4-1만 진행. 입력 ae6169018272c3b738dedbe8d210bf114dc86d76 CI 48931132991 SUCCESS. 7/20 installer(clipstral/embeddings/OCR/image/image-h3/video/speech) mode 내부 주요 변경·실패·복구 경계와 SA01-F11/F12 소스 후보 기록. 기존 20개 parser/27 template 생성자 근거 유지. 나머지 13개 text installer 및 공통 helper, root 스크립트, 다른 SA 안전 범위 미완료. P0.4-1 OPEN, 병행 단계 8 수용 후 기존 5/8 유지. 위험 등록부/단계 2~7 수용/제품/운영 변경 없음. MERGE_HOLD 유지. [SA-01 상세](SA-01-INSTALL-UPDATE.md), [SA-02](SA-02-LIFECYCLE-CLEANUP.md), [SA-04](SA-04-RESOURCES-STORAGE.md).

## 단계 1 보완 C2
2026-12-12 P0.4-1 보완 C2: 입력 23604a99e945d5fcfda119813b6de7e437961ed0, CI 48931809717 SUCCESS. 나머지 13개 엔진 installer의 주요 mode 내부 변경/실패/복구 및 공통 helper 선별 근거 분석, C1 포함 20/20 주요 mode 경계 기록. SA01-F13/F14 상세 소스 후보, 기존 SA02/04/05 근거 보강. 전체 helper/root 및 다른 SA 안전 범위 미완료. 다음: 공통 fetch/patch/PLE/file-checker/cleanup helper 전수 및 root 분기. 단계 1 OPEN, 다른 단계 판정 및 위험 등록부/제품/운영 변경 없음, MERGE_HOLD 유지. [SA-01 상세](SA-01-INSTALL-UPDATE.md), [SA-02](SA-02-LIFECYCLE-CLEANUP.md), [SA-04](SA-04-RESOURCES-STORAGE.md), [SA-05](SA-05-SERVICES-OWNERSHIP.md).

## 단계 1 보완 D1
2026-12-12 P0.4-1 보완 D1: 입력 154616739c9f13f6aa0aa501674f5398d8198a52, CI 48932661517 SUCCESS. 이전 미커밋 분석과 재조회 결과를 SA-01/02/04/05에 누적. lanes.sh 주요 함수 그룹, sglang/llamacpp helper, engine-preflight/secrets 분석, SA02-F06/SA04-F10 상세 소스 후보. C2의 vLLM/TensorFold 근거 유지. 호출자 전수 및 Python helper/PLE/file checker/root/다른 SA 안전 범위 미완료. 다음 D2: ckpt-fetch.py/gguf-fetch.py 및 patch/helper 내부. 단계 1 OPEN, 위험 등록부 및 다른 단계 판정/제품/운영 미변경, MERGE_HOLD. [SA-01](SA-01-INSTALL-UPDATE.md), [SA-02](SA-02-LIFECYCLE-CLEANUP.md), [SA-04](SA-04-RESOURCES-STORAGE.md), [SA-05](SA-05-SERVICES-OWNERSHIP.md).

2026-12-12 P0.4-1 보완 D2: 입력 ddaee8e7a4ab4745c149c9e0d59d0bc5a483a1b5, CI 48940154074 SUCCESS. ckpt-fetch/gguf-fetch/hf-progress 3개 전체 본문과 직접 호출자 선별, 기존 fixture 이름 조회. SA01-F15/SA04-F11 상세 소스 후보 및 기존 F10 보강. 실제 다운로드/fixture 실행 NOT_RUN, GGUF 관련 시험 위치 전수 미완료. 다음 D3 patch/helper, D4 PLE/file checker, D5 호출자 및 root/다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부 및 다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D3: 입력 cb03f9272a9b358e46d0599d5843ea2905986d03, 병행 head ce7c5f99340c5089f1a474f79e65766c573e71d7 CI 48951472261 SUCCESS. patch-yarn/patch-kv/patch-template/build-token-map 4개 본문, 선별 호출자 및 7개 fixture 파일 조회. SA01-F16/F17 상세 후보, SA04-F10 및 SA05-F10/SA09 근거 보강. SA08-F05 CLOSED/PASS 유지. 병행 research 변경 보존. 실제 patch/fixture 실행 NOT_RUN. 다음 D4 PLE/file-checker, D5 호출자/root 및 다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D4: 입력 7fe342b3477ffdc3fb44b224f6fb5a59a8a89aaf, CI 48951742335 SUCCESS. PLE/file checker/ATS 5개 본문 및 inventory blob 5/5, 선별 호출자/서비스/시험 3개. SA04-F12/F13/F14 상세 소스 후보, 기존 SA04-F03/F04/F05/F10 근거 보강. 실제 PLE copy/delete/ATS/fixture NOT_RUN. 다음 D5 공통 helper 호출자 전수, root 분기 및 다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 D5-A: 입력 0068e40b25cdea30c56a5890c24dbde2807ce19f CI 48956253732 SUCCESS; parent a226cc85e199630c9ef40d333f615c33617d07c3. 독립 run/prepare 및 추가 helper 8개 주요 내부/호출 경계, fixture 7개 조회. SA02-F07/SA04-F15/SA01-F18 후보. 병행 research 변경 5개 보존. D5 caller 전수/conformity CLI/default parser 미완료. 다음 D5-B lane_registry 및 20 installer caller mapping, root 및 다른 SA 안전 범위. 실제 실행/fixture NOT_RUN, 단계1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 D5-B: 입력 594bc279aaca0e879f1a11f6f2a97c36edd9f465 CI 48964633856 SUCCESS, parent c7ad94ef126f8e0a16e3c10648351a5d2c5a4a67. lane_registry/conformity 잔여 및 20 installer 직접 helper 참조 인덱스, 기존 시험 소스, 6개 SA 기준 inventory gap 93/125(문자열 지표) 기록. SA09-F09 후보. 다음 E1 root install 전체 분기, E2-E4 및 G에서 간접/외부 caller 연결. 사용자 2026-12-12 명시: P0.4-1은 정적 소스 분석 및 문서 정리만 수행한다. 실제 Engine 실행, 서비스 전환, 신규 Fixture 시험 작성/실행 및 제품 코드 수정은 범위 제외. 기존 시험 소스와 기존 결과는 근거로 조회할 수 있으며 문서 CI 상태 확인은 유지. 신규 시험이나 실기 검증은 이 단계 완료 조건이 아니며 후속 Task의 검증 후보로만 기록한다. 기존 SA08-F05 수정 및 PASS 기록 보존. 단계1 OPEN, 다른 단계/위험 등록부/제품 미변경, MERGE_HOLD. [근거](SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 E1-A: 입력 8cc000eb94dc333702aad47351869ffd785851fe / CI 48972787885 SUCCESS, 상세 기록 c3f656df9d4e5df11c583ea4ac79dcfc66c9c647. install.sh 초기화/CLI/수렴/preflight/준비/secondary 주요 분기 정적 분석, SA01-F19 후보. E1-B client/proof/systemd/start 및 앞 구간 잔여, E2-E4/F/G/H 미완료. 단계1 OPEN, 5/8, MERGE_HOLD. 신규 시험/제품/운영 변경 없음.

2026-12-12 P0.4-1 E3: 입력 37d586186c52421d55f40bc01b1f91838589985f, CI 48979921323 SUCCESS. 최신 SA-01에 이미 반영된 E1-B/E2 보존 및 확인; uninstall.sh 460행 전체 주요 분기, SA01-F23/F24 상세 후보 및 교차 근거. 다음 E4 switch-model 전체 주요 분기, F/G/H 및 E1 세부 잔여. 사용자 재확인: 정적 소스 분석 및 문서 정리만; 신규 Fixture 작성/시험, 실제 Engine 실행, 서비스 전환, 제품 수정 제외(완료 조건 아님). 단계1 OPEN, 5/8, 위험 등록부/다른 단계 미변경, MERGE_HOLD.

2026-12-12 P0.4-1 E4: 입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18, CI 48982407014 SUCCESS. switch-model.sh 2989행 조회, 19개 주요 분기 범위 및 fetch/clients/general 부작용 지도, SA01-F25 및 기존 후보 교차 보강. E4 주요 지도 기록 완료. 다음 F SA01/02 수용 기준별 누락 검토, G SA04/05/06/09, H 최종 정합성. 세부 미확인 근거는 완료로 승격하지 않음. 문서 전용; 신규 시험/실기/제품 변경 제외. 단계1 OPEN, 5/8, MERGE_HOLD.

2026-12-12 P0.4-1 F-A: 입력 b3efe51149e6a841962e4e905cd9d4e90090d227, CI 48983489120 SUCCESS. dashboard/agent installer, 독립 host extras 및 build-image 총 12개 파일 주요 변경/실패/복구 경계, SA01-F26~F28 후보 및 교차 연결 기록. 기준 125개 선별 inventory SHA 문자열 대조 95/125(root4/4,lanes48/48,systemd27/27,dashboard11/15,clients2/19,servers3/12); 문자열 지표이며 분석 완료율 아님. 미발견 dashboard 4/clients17/servers9, 변경된 최신 blob 별도 대조. 다음 F-B UI/자동 lifecycle caller 및 extras 잔여/E1 세부/누락 판정, G/H. 단계1 OPEN, 5/8, MERGE_HOLD. 문서 전용, 신규 시험/제품/운영 제외, 위험 등록부 및 다른 단계 미변경.

2026-12-12 P0.4-1 F-B1: 입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1, CI 48985116824 SUCCESS. cockpit.py/lifecycle.py 및 UI base/lanes/ops 실제 소스 선별 분기, 18 action 및 자동 origin/직접 mutation 지도, SA02-F08/F09 후보와 pending/recovery/lock/취소 경계 연결. F-B2 삭제 handler/registry/direct abort/sweep 및 잔여 caller, 독립 도구 및 E1 세부/누락 판정, F-C/G/H 잔여. 문서 전용, 신규 시험/제품/운영 제외. 단계1 OPEN, 5/8, MERGE_HOLD, 위험 등록부/다른 단계 변경 없음.

2026-12-12 P0.4-1 F-B2-A: 입력 0b21964fbcced11b00d6d0847c5b08461ef83add, CI 48985512923 FAILURE(layout 검사: F-B1 상태 문서 6개 이동 경로 축약 표현). 해당 표현만 정정, 테스트/제품 변경 없음. cockpit/registry 삭제 계획·실행, reader/mount, shared refs, abort/flush/smoke/startup sweep 주요 근거 및 SA02-F10~F12 후보 기록. 다음 F-B2-B registry_snapshot/runtime helpers/image_plan/video busy 및 독립 도구 호출자와 E1 잔여, F-C/G/H. 단계1 OPEN, 5/8, MERGE_HOLD. 신규 시험/실기/제품 변경 제외, 위험 등록부 및 다른 단계 미변경.

2026-12-12 P0.4-1 F-B2-B: 입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2, CI 48985940240 SUCCESS(이전 문서 경로 정정 확인). 직전 실제 registry/PLE/cache/image/pending/video busy 및 cleanup 분석을 영구 문서에 반영; 기존 SA02-F10~F12/SA04/05 후보 보강, 신규 SA02-F13. 다음 F-B2-C 독립 도구 호출자/plugin 및 E1 세부 잔여, F-C/G/H. 단계1 OPEN, 5/8, MERGE_HOLD. 문서 전용, 신규 시험/실기/제품 변경 제외, 위험 등록부/다른 단계 미변경.

## 2026-12-12 P0.4-1 F 마감 및 범위 동결
입력 800b98044a611621227a0d4a0a83369172f4a211, CI 48987847346 SUCCESS. 최신 P0.4-8 계획 표기 정정 보존. 사용자 요청에 따라 F-B2-C 별도 진행 취소, A~F-B2-B 분석 기록 보존. F 산출물(SA-01/02 주요 mutation 경계/재사용 판단/잔여 범위) 정리 완료. 이후 G(4개 안전 범위 정리), H(최종 근거/정합성/수용 판정)만 진행하며 새 하위 단계 생성 금지. 기존 전체 수용 조건은 역사 및 현재 판정 기준으로 보존하고 미확인 안전 범위를 REVIEWED 또는 PASS로 승격하지 않는다. F 산출물 완료와 전체 파트 수용 구분; SA01/02 상태 IN_PROGRESS 유지, H에서 실제 근거 및 명시적 미확인으로 최종 판정. 신규 시험/제품/운영 제외, 위험 등록부/타 단계 미변경. 단계1 OPEN, 5/8, MERGE_HOLD.

## 2026-12-12 P0.4-1 G 마감 — 안전 범위 종합
입력 49bc0aae72e79aea71cf2dfd82b8fb878ec695db, CI 48988082315 SUCCESS. SA-04/05/06/09의 기존 후보와 실제 근거를 안전 경계별 REUSE/REFACTOR 및 미확인 범위로 종합 완료. F/G 산출물 마감, 다음은 H 최종 정합성/수용 판정 한 단계만 남음. 신규 하위 단계 없음. 전체 파트 수용을 아직 선언하지 않으며 안전 경계 미확인 및 운영 NOT_RUN을 보존한다. 단계1 OPEN, 5/8, MERGE_HOLD. 제품/시험/위험 등록부 및 타 단계 변경 없음.

## 2026-12-13 P0.4-1 H 최종 문서 마감
검토 입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 사용자 요청에 따른 F/G/H 산출물 정리 종료; F-B2-C 취소 유지, 추가 하위 단계 생성 금지. 주요 기능/호출/부작용/실패 경계, 실제 소스 근거, 재사용·재설계 판단, 미확인 범위 정리 완료. 단 기존 전체 안전 경계 수용 조건은 부분 충족이며 미확인 caller/server/client 내부 안전 범위가 존재한다. 따라서 P0.4-1 **문서 작업 종료 / 전체 수용 보류(OPEN)**, SA-01/02/04/05/06/09 IN_PROGRESS (검토 범위 SOURCE_REVIEWED), 전체 P0.4 5/8 유지. 사용자 요청의 분석 범위 동결을 전체 감사 면제나 무조건 DONE 승인으로 확대 해석하지 않는다. 추가 분석 작업을 자동 재개하지 않는다. 기존 수용 조건을 변경하려면 별도 사용자 범위 결정 필요. 실제 운영 NOT_RUN/NOT_CERTIFIED, 신규 fixture 미작성/미실행, 제품 변경 없음.
위험 등록부 읽기 대조: 기존 54행/고유 ID 54개. 지정 6문서의 자기 파트 명시 ID(정규식 문자 그대로, 범위 축약 미확장) 77개 중 미등록 34개: SA01-F11–F28(18), SA02-F06–F13(8), SA04-F10–F15(6), SA06-F07(1), SA09-F09(1). 82는 F/G의 번호 범위 집계이며 명시 문자열 집계와 다르다. 신규 후보의 실제 분류/통합은 P0.4-6 권한 범위, 이 커밋에서 등록부/타 단계 수용을 변경하지 않는다. P0.4-7 전체 수용은 보류. 기존 SA08-F05 CLOSED/PASS 및 P0.4-8 DONE 보존. PR #5 Draft/MERGE_HOLD, P0.5 미착수.

## 2026-12-13 P0.4-1 최종 수용 정정 (사용자 승인)
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자는 H 수용 보류 이유를 확인한 뒤, 합의한 정적 분석 및 문서 범위에서 P0.4-1 DONE으로 정정하는 제안에 진행을 승인했다. 이 판정은 이전 H의 OPEN 판단을 대체한다. P0.4-1 DONE / SOURCE_ONLY, P0.4 6/8 (단계 1–5 및 8 완료, 6/7 미완료). 지정 6개 SA 문서는 REVIEWED (합의된 P0.4-1 분석 범위); 주요 기능/호출/권한/부작용/실패, 실제 경로·blob·줄 근거, 재사용·재설계 및 미확인 범위 문서화를 수용 기준으로 한다. 전수 함수·분기 및 모든 안전 경계 검토 완료나 운영 안전성 PASS를 뜻하지 않는다. H/F/G의 미확인 caller/server/client 및 기타 세부 경계, 이전 전체 감사 요구와 근거를 삭제하지 않는다. 전체 감사 수용은 P0.4-7에서 남은 경계/위험과 함께 판정하며 미검토를 PASS로 승격하지 않는다. H의 위험 등록부 미반영 후보 34개는 P0.4-6 대조 대상; 위험 등록부 및 해당 단계 판정은 본 변경에서 유지. 신규 시험, 실기, 제품 변경 없음; 운영 NOT_RUN/NOT_CERTIFIED, 기존 SA08-F05 CLOSED/PASS 보존. 추가 F-B 단계 없음. PR #5 Draft/MERGE_HOLD, P0.5 미착수. 이번 작업은 단계 1 상태 정정만이며 단계 6/7 실행은 별도 작업이다.


## 2026-12-13 P0.4-6 위험 등록부 마감
2026-12-13 P0.4-6 문서 마감: 입력 70e3747a3652b5d2a556f74691f6761fca98f429, platform-ci 48995957305 SUCCESS. 기존 54행 보존 및 신규 34개 상세 후보 등록, 총 88행/고유 ID 88개. 7개 SA 상세 문서의 자기 파트 명시 ID와 대조하여 누락 0, 중복 ID 0; 축약 범위는 기존 번호 범위와 함께 보존. 동일 원인 후보는 개별 경로의 차이를 유지하고 연계 ID로 통합 대응한다. 심각도와 책임 Task는 잠정 제안이며 실제 담당자 승인/위험 해결/운영 인증이 아니다. SA08-F05 기존 CLOSED/PASS_SOURCE_ONLY 및 원본 FAIL 보존, 나머지 REVIEW/NOT_RUN. 신규 Fixture/시험/제품/Engine/서비스 변경 없음. 단계 6 DONE (등록부 문서 범위), 전체 7/8, 단계 7 최종 감사 및 최신 CI 확인 남음. PR #5 Draft/MERGE_HOLD 유지; 사용자 조건부 Merge 승인 기록, 조건 충족 전 해제 금지. P0.5 미착수.


## 2026-12-13 P0.4-7 최종 감사 마감
2026-12-13 P0.4-7 최종 감사: 입력 223f521868ce4485494efaf98821ec96b73dd678, platform-ci 48998746061 SUCCESS. P0.4-1~6 및 8 기존 수용 근거와 Installer/Runtime/Security audit, 위험 등록부 및 재사용·외부 연구 인덱스를 대조했다. 위험 88행/고유 88, 열 형식 오류 0, 책임 Task 미등록 0; 명시 ID 누락 0은 단계 6 근거 유지. 연구 트리 18개 파일 존재(원본별 3, 비교 10, 결정 4, 인덱스 1), 이전 연구 복원 CI 및 링크/후속 계획 근거 유지. 전체 PR diff의 비문서 변경은 이전 승인 SA08-F05 3개 경로뿐이며 이번 문서 변경은 신규 시험/제품/Engine/서비스 변경 없음. 기존 FAIL 및 SA08-F05 CLOSED/PASS_SOURCE_ONLY 보존. 나머지 위험 REVIEW/NOT_RUN, 실제 운영 NOT_CERTIFIED. 미확인 caller/server/client/세부 분기, 외부 정확 revision/license 및 성능 검증 한계 보존; 전수 안전 검토나 위험 해결을 선언하지 않는다. 사용자 승인된 문서 범위에서 P0.4-7 DONE, P0.4 8/8 DONE(산출물 수용), 통합 미실행. 사용자 조건부 Merge 승인에 따라 최신 최종 head 필수 CI 성공, 문서 정합성 및 차단 검토 없음 확인 후에만 MERGE_HOLD 해제. P0.5 미착수 및 착수 금지 유지.


## 2026-12-13 P0.4 통합 전 종료 기록
2026-12-13 통합 전 종료 체크포인트: P0.4 8/8 DONE / SOURCE_ONLY 문서 범위. 수용 head d806c0a18ffffb0145dfcfcc479a2def142dc43b, platform-ci 48999301335 SUCCESS; 기준 develop 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380. 위험 88개(87 REVIEW/NOT_RUN, SA08-F05만 CLOSED/PASS_SOURCE_ONLY), 연구 18개 문서, 기존 미확인 경계/FAIL 보존. 사용자 조건부 Merge 승인에 따라 이 종료 기록을 PR #5에 포함하고 해당 최종 head의 필수 CI 및 차단 검토/충돌 여부를 확인한 뒤 merge commit 방식으로 통합한다. 실제 Merge SHA와 결과는 아직 미발생이며 GitHub PR 기록 및 통합 커밋을 권위 있는 근거로 사용한다. 이 기록은 완료 처리의 책임을 다음 Task로 넘기지 않는다. 통합 후 P0.4 재개 금지, 활성 Task/브랜치 없음; P0.5는 TODO / 착수 금지(사용자 별도 지시 대기). 이번 변경은 문서만, 신규 시험/제품/운영 변경 없음.
