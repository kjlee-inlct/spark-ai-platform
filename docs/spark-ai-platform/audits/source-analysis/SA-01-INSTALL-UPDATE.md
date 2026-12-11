# SA-01 - 설치·업데이트

상태: IN_PROGRESS / SOURCE_ONLY. 관련 Task: P0.2, P0.4.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 미확인.
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 목적 및 조사 범위
get.sh, install.sh, lanes/install-*.sh, dashboard/install-*.sh

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-11 / P0.2 진입점 검토 (SOURCE_REVIEWED)
기준 commit b9daebe61bbb82f5fbf58de06970971be5082dd0. 아래는 실제 조회한 코드의 해당 줄을 대상으로 한 부분 검토이며 전체 설치 감사가 아니다.

| 경로 및 blob SHA | 줄 | 관측된 동작 |
|---|---|---|
| get.sh / 024f799800a9d86d655a97a8b6ac6606447253a5 | 93, 184-185, 418 | 저장소 clone, 릴리스 조회, install.sh exec |
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 1099-1371, 5012-5084, 5140-5172 | 기존 unit enable 상태 관측 및 부팅 대상 변경 |
| install.sh | 4679-4755, 5498-5508, 5889-5953 | 엔진 정지/시작 및 증명 경로 존재 |
| install.sh | 5189-5190, 5633-5634 | dashboard 설치 스크립트 호출 |

호출 흐름: get.sh -> install.sh -> systemctl 및 dashboard/install-dashboard.sh. 설치는 읽기 전용이 아니며 부팅 상태와 실행 상태에 영향을 줄 수 있다. 재사용 후보 REVIEW. P0.4에서 옵션별 분기, 소유권, 실패 및 복구 계약을 확인한다. 실행 시험 NOT_RUN.

## 2026-12-11 / P0.2 설치 의존 진입점 추가
기준 134eecf46d002b3a9237d8e5dc1f67698d821288. dashboard/install-dashboard.sh (c87926af58eef482f89482a012604d51b41bd19e) 105,109: sudoers visudo 검사 및 unit enable --now; 156-157: 제거 명령 구성. 실제 권한 설치/제거 및 오류 복구는 P0.4 REVIEW. 운영 시험 NOT_RUN.

## 2026-12-11 / P0.2 분석 마감
주요 진입점 범위 완료. 기존 근거 보존, 상세 설치/권한 분석은 P0.4에서 이어간다. IN_PROGRESS, 운영 시험 NOT_RUN. [마감 검토](../P0.2-CLOSURE.md).
