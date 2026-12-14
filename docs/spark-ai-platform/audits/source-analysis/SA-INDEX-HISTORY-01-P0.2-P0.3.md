# 소스 분석 인덱스 이력 — 초기 인덱스·규칙 및 P0.2/P0.3 기록

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA 통합 인덱스](README.md), 분할 입력 commit 468244601d91515b39ad77a2490b5535c5def9f2, 원본 blob 62fee5e1be16c50a8a6c06e422fb435cb5940392, 원래 줄 1–38. 아래 원문은 당시 상태이며 현재 작업 지시 및 최신 판정은 대표 인덱스와 CURRENT를 따른다.

---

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
