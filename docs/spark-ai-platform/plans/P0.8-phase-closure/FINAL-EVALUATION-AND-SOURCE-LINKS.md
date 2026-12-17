# P0.8 최종 평가 및 개별 계획서 원본 연결 요구 (사용자 지시 2026-12-16)

상태 평가 산출물 DONE_WITH_LIMITATIONS / 실제 통합 대기 / SOURCE_ONLY. 사용자 추가 요구: “P0.8 마지막에 P0.8 평가 + (개별 개획서에 원본 코드 + 원본 분석 문서 연결)”. [상위 계획](implement_plan.md), [공통 규칙](PLANNING-RULES.md), [완료 기준](CHECKPOINT-ACCEPTANCE.md), [원본 보존·갱신](SOURCE-SYNC-BOUNDARIES.md), [연구 인덱스](../../research/README.md), [SA 인덱스](../../audits/source-analysis/README.md). 기존 16 checkpoint와 ID/순서는 유지한다. 새로운 구현 Task/PR/실행 승인이 아니라 -6/-7/-8의 필수 수용 범위 확대다. 현재 작성 시점 11/16, 최종 평가는 NOT_RUN.

## 1. 개별 계획서에 직접 근거 연결 (-6)
범위 9 parent + 41 child = 50개 implement_plan.md 전수(상위·하위 모두). 각 계획서 본문에 “원본 코드 및 원본 분석 근거” 절 또는 해당 계획서 전용 분할 근거 문서 링크를 둔다. 단순 전역 인덱스 링크나 repo 최상위 URL만으로 완료하지 않는다. 상세 목록이 커지면 해당 Task 폴더의 SOURCE-REFERENCES.md 등을 분리하고 개별 계획서에서 직접 연결한다. 기존 코드 표·시험·위험/권리·체크리스트를 삭제하지 않는다.
| 필수 필드 | 기준 |
|---|---|
| Task/요구/설계/시험 | 해당 child ID, 기능/계약/원 시험 ID 또는 책임 범위와 연결 |
| 원본 코드 | canonical repository(R-01 Alzeo, R-02 Studio, R-03 orchestration 등), exact commit SHA, file path, blob SHA, line range 또는 symbol, immutable clickable URL |
| 계승 코드 | project baseline 또는 실제 입력 SHA/path/blob 및 upstream 대응 관계; 동일 blob 확인 시만 SAME_BLOB, 변경 시 ADAPT/delta 범위 기록 |
| 원본 분석 문서 | SA-01~11의 해당 상세 문서·절/근거, R-01~03 비교·C-01~10·D-01~04/감사·ADR 관련 정확 링크, 왜 해당 Task에 필요한지 |
| 판정/권리 | REFERENCE/REUSE/ADAPT/INDEPENDENT/BLOCKED, 근거/권리 G1~8, 보존/복원 및 권한 상태, 확인 범위/미확인 항목 |
원본 코드와 프로젝트 신규 예정 파일을 구분. 원본 링크는 mutable main/branch만 쓰지 말고 실제 확인된 SHA로 고정, 존재/줄 범위·blob 일치 확인. 비공개 보존 위치/민감 정보 공개 금지; 공개 링크 불가 시 권리 허용된 논리 ID+immutable SHA/path/blob 및 접근 제한 기록. 원본 없는 독립 구현은 억지 출처를 만들지 않고 INDEPENDENT/N/A 사유와 기준 계약/연구·SA 근거를 연결. P9 시험 준비는 원 시험 계획 및 실제 관련 소스와 분석 연결. 원본 접근 불가/미확인/권리 차단은 UNKNOWN/BLOCKED와 담당/해소 시점; 링크 없음이 곧 검증 완료가 아니다.
단계 -6에서 Phase별 분할 추적 인덱스와 50개 계획별 상태를 관리, 실제 조회한 원본/분석만 연결한다. 필요한 원본·분석의 의미적 누락/충돌은 해당 계획 보강. 모든 기존 SA/연구를 재작성하거나 소스 복사하지 않는다.

## 2. 전수 확인 (-7)
- [x] 50/50 계획 인벤토리, 41/41 child 등록, 각 계획서 직접 근거 절/전용 링크 존재. [부분 A 구조 검증](PLAN-VERIFICATION-INDEX.md).
- [x] 원본 코드 URL의 repo/ref/commit/path/blob/줄 범위, 원본 분석 문서와 정확 Task/시험 책임의 의미적 일치. 원본과 계승본 구분 및 링크 접근/정적 유효성.
- [x] 독립 구현 N/A/권리 BLOCKED/접근 UNKNOWN 각각 사유·책임/해소 시점; 허위 100% 금지. 필수 근거 누락은 CHANGE_REQUIRED 또는 BLOCKED.
- [x] 기존 원 시험 조건·위험/권리/SA 기록과 Task 순서 보존, 문서 크기/분할·상대 링크·CI.
- [x] 이전 대화 없는 Agent가 계획→원본 코드→원본 분석→구현/시험/승인 및 복귀 경계를 찾을 수 있는지 대표 정상/실패/변경 시나리오로 평가.

## 3. P0.8 자체 종합 평가 (-8, merge 전에 완료)
실제 산출물 [P0.8-FINAL-EVALUATION.md](P0.8-FINAL-EVALUATION.md). 아래 기준은 기존 평가 계획이며 실제 결과는 산출물 참조.
| 평가 영역 | 필요한 근거/판정 |
|---|---|
| P0.8 목적 달성 | P0.8-1~4/-5.1~5.9/-6/-7/-8 각각 입력/산출물/제한, 16 checkpoint 정확 상태; Phase 0 이전 수용과 연결 |
| 상세 계획 품질 | 50개 계획, 41 child의 실행 가능성·목표/비목표·모듈·계약·의존성·시험·실패·복구·승인 경계 |
| 원본 추적성 | 계획별 코드와 분석 연결 전수 집계: verified/applicable, independent N/A, blocked/unknown/missing; 원본 SHA/보존/권리 상태 별도 |
| 기능·위험·권리·시험 | F01~12, 기존 위험/후보 및 G1~8 원문/판정 보존, 원 시험과 P9 이관 완전성, 교차 계약 |
| 재개·변경 대응 | Git/CI/문서·세션 재개, upstream 변경 및 부분 실패/권한 차단/복구, 외부 소스 보존과 R-03 미해결 |
| 실제 착수 준비 | P1 READY/CHANGE_REQUIRED/BLOCKED, 독립 범위와 실제 선행 차단·승인, 제품 및 운영 NOT_RUN/NOT_CERTIFIED 별도 |
| 종합 판정 | 영역별 PASS/CHANGE_REQUIRED/BLOCKED/NOT_APPLICABLE 근거, 발견별 영향/책임/시정/재검증, 계획 수용과 실제 구현 수용 분리 |
- [x] 평가 결과와 근거를 실제로 작성하고 P0.8 종료 차단이 해소된 경우만 최종 계획 수용. 미해결 후속 실행 차단은 숨기지 않는다.
- [ ] 머지 근거를 같은 PR에 먼저 기록, 최종 head 필수 CI/검토·정합성 확인 후 통합. 실제 merge SHA와 develop CI는 사후 확인. P1 착수 재평가.
현재 최종 평가 및 전수 연결 NOT_RUN; 작성 중인 P8.3에는 즉시 클릭 가능한 고정 프로젝트 코드 및 관련 분석 링크를 적용했다. 실제 upstream equivalence와 모든 계획의 원본 연결은 -6/-7에서 확인, -8에서 종합 평가. 사용자 지시를 다음 세션에서도 유지한다.

2026-12-17: [전수 진행 인덱스](SOURCE-TRACE-INDEX.md) — P1 5/50 직접 연결(LINKED_WITH_LIMITATIONS), 다음 P2; 최종 평가 및 -7 전수 검증 NOT_RUN.

2026-12-17: P2 추가 5개, 누적 10/50 직접 연결. [추적 인덱스](SOURCE-TRACE-INDEX.md), 다음 P3. R-03 접근/권리 제한 유지.

2026-12-17: P3 추가 6개, 누적 16/50 직접 연결. [추적 인덱스](SOURCE-TRACE-INDEX.md), 다음 P4. R-03 접근/권리 제한 유지.

2026-12-17: P4 추가 6개, 누적 22/50 직접 연결. [추적 인덱스](SOURCE-TRACE-INDEX.md), 다음 P5. 기존 접근/권리 및 공식 API/dependency pin 미확정 유지.

2026-12-17: P5 추가 5개, 누적 27/50 직접 연결. [추적 인덱스](SOURCE-TRACE-INDEX.md), 다음 P6. R-03 접근/권리 및 YAML dependency 조건 유지.

2026-12-17: P6 추가 6개, 누적 33/50 직접 연결. [추적 인덱스](SOURCE-TRACE-INDEX.md), 다음 P7. Dataset/runner/provider 권리 및 proposal-only 유지.

2026-12-17: P7 추가 5개, 누적 38/50 직접 연결. [추적 인덱스](SOURCE-TRACE-INDEX.md), 다음 P8. UI/vendor 및 typed intent 권리/승인 유지.

2026-12-17: P8 추가 5개, 누적 43/50 직접 연결. [추적 인덱스](SOURCE-TRACE-INDEX.md), 다음 P9. 설치·복구·권리·승인 유지.

2026-12-17: P9 추가 7개, 누적 50/50 직접 연결(LINKED_WITH_LIMITATIONS). [추적 인덱스](SOURCE-TRACE-INDEX.md), -6 전역 정합성 및 -7 전수 확인 미완료. 실제 시험/권리 해제 없음.

2026-12-17: -6 DONE(계획 추적), -7 부분 A 구조 PASS. [전수 검증 인덱스](PLAN-VERIFICATION-INDEX.md). 나머지 전수 원본·실행·시나리오 검증과 최종 평가 미완료.

2026-12-17: -7 DONE_WITH_LIMITATIONS. [최종 수용](PLAN-VERIFICATION-ACCEPTANCE.md). 50/50 계획 근거 검토, 41/41 child, 18/18 시나리오. 접근/권리/실제 시험 제한 유지; 체크는 확인·분류/보존 범위. -8 자체 최종 평가 및 통합 미완료.

2026-12-17 -8 평가 산출물 및 동일 PR 종료·merge 근거 작성 완료. 실제 통합·develop push CI 확인 및 P1 READY 판정 미발생이므로 마지막 통합 확인 체크는 유지. [최종 평가](P0.8-FINAL-EVALUATION.md).
