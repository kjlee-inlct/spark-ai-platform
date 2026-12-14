# 소스 분석 인덱스 이력 — P0.4 범위·누락 후보·이전 수용 게이트

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA 통합 인덱스](README.md), 분할 입력 commit 468244601d91515b39ad77a2490b5535c5def9f2, 원본 blob 62fee5e1be16c50a8a6c06e422fb435cb5940392, 원래 줄 85–122. 아래 원문은 당시 상태이며 현재 작업 지시 및 최신 판정은 대표 인덱스와 CURRENT를 따른다.

---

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
