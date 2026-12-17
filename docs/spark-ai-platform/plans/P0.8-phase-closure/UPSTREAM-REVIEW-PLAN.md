## 원본 및 참고 저장소 신규 커밋 대응 계획 (2026-12-15 사용자 요청)
[UPSTREAM-POLICY](../../UPSTREAM-POLICY.md)의 신규 커밋 절차를 R-01 Alzeo와 R-02 Spark Studio/R-03 Orchestration Stack 모두에 적용한다. Alzeo만 계승 기준선, 참고 저장소는 변경 연구/권리 확인된 선별 반영 대상이다. 저장소별 관측·검토·채택 SHA, 복합키 및 권리/보류 경계를 공통 인덱스에서 관리한다. -3/-4에서 최초 immutable baseline과 관측/검토/채택 SHA 분리, 활성 Task와 긴급 수정의 처리, 별도 sync 브랜치/PR 및 승인 경계를 구체화한다. -5.1~5.8 각 Phase의 변경 영향/기존 수용 및 source-analysis 재검토 기준, -5.8 P8 설치 업데이트와 source sync 분리, -6/-7에서 원본 commit별 판정·보류 backlog·포팅/검증/rollback 추적 인덱스 및 변경 없음/신규/이력 변경/조회 실패/충돌/CI 실패 시나리오를 문서로 검토한다. -8 수용에 반영한다. 최초 15개 단계 및 예약 child를 보존했고 P9 추가 후 현행 16개/41개이며, 실제 원본 포팅·자동화·장비 업데이트를 P0.8에서 실행하지 않는다.

## 단계별 읽기 전용 갱신 검토 (계획 검토 반영)

[UPSTREAM-POLICY](../../UPSTREAM-POLICY.md)가 규범이다. 아래는 최초 15개 체크포인트(현행 P9 포함 16개) 안의 세부 책임이며 별도 포팅/자동화 Task가 아니다. 세 저장소의 실제 HEAD 조회 및 delta 분석은 지정 단계에서 수행한다. 이 문서 작성 자체는 신규 관측 또는 검토 완료가 아니다.

| 단계 | 실제 수행 예정 / 완료 근거 |
|---|---|
| -1 | R-01~03 repo/ref/UTC/정확 관측 SHA, 기존 연구 관측·고정 근거 및 최초 계승 baseline을 구분. 조회 오류/권한/이력 차이는 UNKNOWN 또는 차단, 실제 최신 SHA를 추정하지 않음. 초기 관측 근거와 임시 인덱스 기록 |
| -2 | 기존 검토 근거와 관측 SHA 사이의 관련 변경 후보 선별, 과거 자료 및 미검토 구간 분리; 관련 R/C/D/F/SA/권리/계약/Task에 변경 영향만 연결. 이전 관측 SHA를 전체 검토 완료 SHA로 간주하지 않음 |
| -3 | 실제 후보별 ADOPT/ADAPT/ALREADY_PRESENT/DEFER/REJECT/BLOCKED와 권리·의존성/위험·보류 이유·책임·해소 기준 정리. 실제 코드 채택 승인 아님 |
| -4 | 고정 baseline/관측/검토/채택 구분, active Task 보호, source sync/별도 PR/권한/충돌/rollback 공통 정책 확정 |
| -5.1~5.9 | 관련 후보 변경의 상세 계획 및 P9 검증 영향만 반영, 후속 Phase의 선행 요구 피드백 및 P8 설치/릴리스와 source sync 분리 |
| -6 | 영구 workflow/UPSTREAM-SYNC-REGISTER.md 확정. -1부터 기록한 근거를 저장소 ID/ref/commit 복합키, 검토 구간, 보류 backlog, 권리·Task·증거 및 실제 포팅/PR/merge 상태로 연결. 전체 범위가 분류되었다는 근거 없으면 검토 경계 미확정/UNKNOWN |
| -7 | 변경 없음/신규/조회 실패/이력 rewrite/충돌/필수 CI 실패/rollback 등 계획상 예외 흐름의 실행 가능성 점검. 실제 포팅·운영 실행 아님 |
| -8 | 최종 수용에서 미확인·차단·보류 및 P1 착수 영향 판정, 기존 권리/실패 보존 |

관측 시점 이후 신규 commit이 생겨도 -1~5를 무한 반복하지 않는다. -6/-7에서 필요한 ref를 다시 확인하여 기준 snapshot 이후 delta를 backlog/관련 계획에 연결하고 실제 종료/P1 착수 차단만 정정한다. 각 저장소의 읽기 권한·조회 한계를 증거로 남긴다. reference repo에 baseline branch를 만들지 않으며 실제 복사/포팅/외부 artifact fetch 및 automation은 P0.8 범위에서 제외한다.

## 원본 보존 및 복원 가능성 보강 (2026-12-15 사용자 요청)
[원본 소스 보존·복원 정책](../../workflow/UPSTREAM-SOURCE-PRESERVATION.md)을 아래 기존 단계에 적용한다. 초기 정책 수립 당시 실제 구축/복원은 NOT_RUN이었다. 현재 [보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md)는 private mirror 3/3, 보호 tag/commit 4/4 원격 확인, R-01/R-02 사용자 로컬 복원 PASS 및 R-03 후속 Bundle/복원 UNKNOWN이다. 전체 객체·권리·독립 복원 검증은 별도이며 기존 단계별 수용 조건을 유지한다.

| 단계 | 추가 산출물 및 확인 |
|---|---|
| -1 | 계승 baseline 및 3개 비교 pin의 실제 접근/보존·backup 증거 확인, metadata-only/독립 보존 미확인 구분 |
| -2 | 기존 연구/pin/blob와 확보 가능한 원본의 연계 및 A→B/A↔D/B↔D 변경 영향·한계, 미확인 원본을 재현한 것으로 간주 금지 |
| -3 | 복제/보관/접근·외부 자산/제3자 권리, 원본 삭제/rewrite 및 도구·위치 차단의 책임/해소 시점 |
| -4 | mirror/bundle/immutable ref/독립 backup, 위치·소유자·권한·보관 기간, 검증/복원·실제 구축 담당 및 승인 시점 확정 또는 차단 |
| -5.1~5.9 | 관련 변경·채택 및 보존 근거를 해당 child 계획에 연결, 권리/원본 부족 시 해당 채택 차단 |
| -6 | UPSTREAM-SYNC-REGISTER와 보존 Manifest·diff/Port Mapping 연결, 관측/보존/복원/검토/채택 구분 |
| -7 | 원본 삭제/rewrite, 보호 ref 누락, 권리/접근 실패, 객체 불일치, bundle 손상·오프라인 복원/비교 실패의 계획 검증; 실제 승인된 별도 검증 없으면 NOT_RUN |
| -8 | 실제 보존/복원 상태와 계획 수용/착수 차단 분리, 필요한 장치 구축 시점과 책임 명시 |

P0.4-8과 P0.5의 기존 완료 및 한계 유지. 참조 저장소 전체를 제품 repo에 넣지 않는다. 별도 저장 영역의 실제 생성/복제 및 시험은 미승인 상태에서 실행하지 않는다. 필요한 실제 보존 및 복원은 승인 후 명시적 실행 근거로만 수용한다.
