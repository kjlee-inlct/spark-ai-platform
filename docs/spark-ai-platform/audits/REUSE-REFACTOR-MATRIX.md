# P0.2 재사용 및 리팩토링 매트릭스

초기 PATH_ONLY 분류. 확정 설계 결정 아님. [인벤토리](source-inventory.json) 참조.

| 영역 | 후보 | 후속 검토 |
|---|---|---|
| lanes, systemd | REVIEW | P0.4 실행 및 소유권 경계 |
| servers, dashboard | REVIEW | P0.4 API 및 권한 경계 |
| root installer scripts | REVIEW | P0.4 설치, 전환, 제거 |
| images, clients, tools | REVIEW | P0.4 안전 및 P0.5 출처 |
| tests, bench | KEEP | P0.3 CPU 검증 |
| docs, platform-docs | KEEP | 계약 및 근거 보존 |
| .github | REVIEW | P0.3 CI 기준선 |

실제 소스의 launch/stop/cleanup 호출 연결은 다음 단계에서 검토한다. 미검토 파일을 확정 KEEP 또는 구현 완료로 해석하지 않는다.

실제 소스 검토 근거는 [파트별 분석 인덱스](source-analysis/README.md)에서 연결하며 이 매트릭스는 후보 판단 요약만 유지한다.

## 2026-12-11 / P0.2 실제 진입점 근거 추가
기준 134eecf46d002b3a9237d8e5dc1f67698d821288. 기존 PATH_ONLY 표를 보존한다. 아래는 부분 SOURCE_REVIEWED 근거에 따른 후보이며 ADR 확정은 P0.6 이후.

| 영역 | 후보 | 근거/후속 |
|---|---|---|
| 설치 및 bootstrap | REVIEW | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md), 실제 서비스 부작용 P0.4 |
| Lifecycle 및 Cleanup | REVIEW | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md), 여러 제어 진입점과 공통 helper |
| Systemd 및 소유권 | REVIEW | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md), 이름 기반 정리 및 종료 방식 차이 |
| 인벤토리 검증기 | KEEP | 신규 Python 검증기 CI 성공; 고정 스냅샷 기준 |
