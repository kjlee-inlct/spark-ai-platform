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

## P0.4 최종 재사용 판단 연결
입력 d806c0a18ffffb0145dfcfcc479a2def142dc43b. 아래는 기존 상세 분석의 후보 판단을 연결한 요약이며 ADR 또는 구현 승인 아님.

| 영역 | 조건부 재사용 | 재설계 및 후속 Task |
|---|---|---|
| 설치/업데이트 | 기존 pin, 검사, 보존/backup 보호 | 승인된 provenance, plan/stage 분리, transaction/rollback: P0.5/P3/P8 |
| Lifecycle/소유권 | 관측, allowlist, stop wait, 제한된 lock | 단일 authority, durable lease/journal 및 UNKNOWN 차단: P2/P3/P7 |
| PLE/저장소 | 개별 hash/fsync/rename 및 disk 검사 | manifest, generation, 공유 reader/owner, reservation: P1/P2/P5 |
| Gateway/Cockpit | proxy-first, 인증 및 입력 제한 보호 | role/route, readiness identity, 취소/CSRF 및 job 수명: P3/P4/P7 |
| CI/연구 | 기존 경량 검증 및 비교 근거 | 외부 license/revision 및 ADR 확인: P0.5/P0.6/P0.7; 격리 검증 P6/P8 |

[위험 등록부](RISK-REGISTER.md), [상세 분석](source-analysis/README.md), [외부 기능 채택 추적표](../research/decisions/FEATURE-ADOPTION-MATRIX.md)를 후속 계획의 근거로 사용한다. 미확인 범위는 KEEP 또는 PASS로 승격하지 않는다.

## P0.5-7 권리 경계 연결
[단계 5 후보 분류](EXTERNAL-SOURCE-AUDIT-P0.5-5.md) 및 [단계 7 게이트](EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 후속 재사용/리팩토링 검토에 적용한다. 기존 안전 감사 후보는 유지하며 권리 및 실제 채택 조건을 별도 충족한다.

## 2026-12-18 실제 구현과 연결
기존 PATH_ONLY 및 P0.4 후보 이력 보존. [자율 개발 3절](../workflow/AUTONOMOUS-DEVELOPMENT.md)의 기능별 actual source/호환/재사용 결정 및 [5R](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)에 연결. 안전·권리 미충족은 KEEP으로 승격하지 않는다.

## 2026-12-20 실제 누적 구현 재평가
[P1~P2.2 실제 코드/원본/호출·시험 대조 및 재사용 분류](P1-P2.2-SOURCE-REUSE-REASSESSMENT.md): 기존 합성 수용 보존, 중복 후보/TEST_ONLY/원본 연결 보완 SR-01~06을 기존 Task에서 추적. 본 초기 후보 표의 안전·권리 조건 유지.
