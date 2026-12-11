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
