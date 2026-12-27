# SA-01 - 설치·업데이트

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4-1 분석 범위, 잔여 경계 명시). 관련 Task: P0.2, P0.4.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 아래 날짜별 근거 및 H 종합 참조(초기 미확인 기록 보존).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 (2026-12-13)
P0.4-1 DONE / REVIEWED (합의 범위, 사용자 승인). 기존 실제 근거와 F/G/H의 미확인 범위는 유지하며 전수 검토나 실제 안전성 인증으로 해석하지 않는다. [최종 수용 정정](README.md). 아래는 이전 검토 기록이다.

## 상세 분석 인덱스
기존 635줄 원문을 주제별 연속 구간으로 분할했다. 대표 문서는 최신 수용 상태 및 탐색만 담당한다. 입력 commit daebf153fee8672aeb5c42922d8f9c9b6feb4397, 원본 blob 766fca877749273f1a84583edaeccd4f0082080a. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/daebf153fee8672aeb5c42922d8f9c9b6feb4397/docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md). 분할 전 원문 재결합 EXACT 확인. 같은 디렉터리의 상대 링크는 유지된다.

| 상세 문서 | 원본 줄 | bytes |
|---|---|---:|
| [초기 근거 및 설치 호출자 지도](SA-01-INSTALL-UPDATE-01-ENTRY-CALLERS.md) | 1–124 | 16213 |
| [20개 Lane Installer 모드 및 실패 경계](SA-01-INSTALL-UPDATE-02-LANE-INSTALLERS.md) | 125–218 | 23270 |
| [공통 Shell·Fetch·Patch Helper](SA-01-INSTALL-UPDATE-03-FETCH-PATCH-HELPERS.md) | 219–332 | 24447 |
| [PLE·독립 실행·Registry·호출 지도](SA-01-INSTALL-UPDATE-04-PLE-RUN-REGISTRY.md) | 333–458 | 26456 |
| [Root install/get/uninstall](SA-01-INSTALL-UPDATE-05-ROOT-INSTALL-REMOVE.md) | 459–553 | 17983 |
| [Switch·Dashboard·Extras·최종 수용](SA-01-INSTALL-UPDATE-06-SWITCH-EXTRAS-CLOSURE.md) | 554–635 | 15487 |

## 최신 수용 근거 및 잔여 범위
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


이 위의 F/G/H 및 최종 판정은 원문 마지막 부분에서 그대로 발췌한 탐색용 요약이며 원문 자체는 마지막 상세 파일에 보존된다. 기존 SA01-F01~F28 및 교차 근거는 상세 파일 전체를 대상으로 검색한다. 새로운 소스 분석이나 수용 조건 변경은 없다.

2026-12-27 [P2.3 체크 5-B](../../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md): 상위 P2 위험→PS/RL mapping 원장에 연결(7 ID). 실제 mutation/recovery P3/P5/P8 책임 및 BLOCKED 증명 미해소. 위험·권리 상태 변경 없음.

2026-12-27 [P2.3 최종 소스 평가](../../plans/P2-resources/P2.3-ple-storage/FINAL-EVALUATION.md) 및 [수용 범위/후속 책임](../../plans/P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): SA 해당 기존 source patch·관련 시험 검토 마감, 실제 mutation/권리/미구현 위험 BLOCKED/REVIEW 유지(P3/P5/P8). 기존 시험·위험 이력 보존.
