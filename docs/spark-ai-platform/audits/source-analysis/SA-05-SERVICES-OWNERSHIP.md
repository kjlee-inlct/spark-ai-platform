# SA-05 - Systemd·Docker·소유권·권한

상태: IN_PROGRESS / SOURCE_ONLY. 관련 Task: P0.2, P0.4, P3.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 미확인.
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 목적 및 조사 범위
systemd/, dashboard/sudoers-cockpit.template, lanes/engine-secrets.sh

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
기준 commit b9daebe61bbb82f5fbf58de06970971be5082dd0. 대표 unit 2개 및 sudoers의 부분 검토.

| 경로 및 blob SHA | 줄 | 관측된 동작 |
|---|---|---|
| systemd/qwen38-sglang.service.template / 8def25df64d5b5d9a3f0b2c32ed69de98c0a6305 | 17-23, 48, 81 | 이름 기반 사전 제거, preflight, secrets, docker run, docker stop |
| systemd/qwen38-flash.service.template / b4fc6c695ac07c0d2141a51fa8ab772beff2d928 | 17-22 | 사전 제거, preflight, launch-flash.sh, docker stop |
| dashboard/sudoers-cockpit.template / 2aa858a7c2c33ed445b9aa6fdf3ae05f7907756e | 16-86 | 명시된 서비스별 start/stop/restart NOPASSWD 권한 |

실행 흐름: systemd -> ExecStartPre -> ExecStart -> 엔진 컨테이너 또는 launcher -> ExecStop. 이름 기반 제거가 소유권 증거와 결합되는지, 나머지 unit 및 sudoers 전체 권한은 P0.4에서 검토한다. 실제 systemd/Docker/sudo 시험 NOT_RUN. REVIEW 유지. [Lifecycle 분석](SA-02-LIFECYCLE-CLEANUP.md) 참조.
