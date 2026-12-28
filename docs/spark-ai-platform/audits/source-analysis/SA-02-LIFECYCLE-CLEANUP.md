# SA-02 - 실행·정지·전환·정리

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4-1 분석 범위, 잔여 경계 명시). 관련 Task: P0.2, P0.4.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 아래 날짜별 근거 및 H 종합 참조(초기 미확인 기록 보존).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 (2026-12-13)
P0.4-1 DONE / REVIEWED (합의 범위, 사용자 승인). 기존 실제 근거와 F/G/H의 미확인 범위는 유지하며 전수 검토나 실제 안전성 인증으로 해석하지 않는다. [최종 수용 정정](README.md). 아래는 이전 검토 기록이다.

## 상세 분석 인덱스
기존 205줄 원문을 주제별 연속 구간으로 분할했다. 대표 문서는 최신 수용 상태 및 탐색만 담당한다. 입력 commit 7ca443b84b2c367e53882e583151c978a1cd6322, 원본 blob 052bc305f877504cec6d07d4aa4718e6420e633f. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/7ca443b84b2c367e53882e583151c978a1cd6322/docs/spark-ai-platform/audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md). 분할 전 원문 재결합 EXACT 확인. 같은 디렉터리의 상대 링크는 유지된다.

| 상세 문서 | 원본 줄 | bytes |
|---|---|---:|
| [초기 진입점 및 공통 Helper](SA-02-LIFECYCLE-CLEANUP-01-ENTRYPOINTS.md) | 1–60 | 5734 |
| [Runtime·전환·제거·복구 호출 경계](SA-02-LIFECYCLE-CLEANUP-02-RUNTIME-CALLERS.md) | 61–120 | 11302 |
| [UI·자동 실행권한·삭제 및 정리](SA-02-LIFECYCLE-CLEANUP-03-UI-DELETE-CLEANUP.md) | 121–165 | 9990 |
| [Registry·자원 관측 및 최종 수용](SA-02-LIFECYCLE-CLEANUP-04-REGISTRY-CLOSURE.md) | 166–205 | 7835 |

## 최신 수용 근거 및 잔여 범위
## P0.4-1 F 마감 — Lifecycle 분석 산출물
입력 800b98044a611621227a0d4a0a83369172f4a211, CI 48987847346 SUCCESS.
| 범위 | 누적 실제 근거 | 후속 설계 판단 |
|---|---|---|
| CLI 및 root | A~E4: switch/prepare/run/uninstall, mode별 변화/복구 | 명시 옵션과 사전 검사 REUSE; 전역 owner 및 rollback REFACTOR |
| systemd/launcher | A~D: 25 unit/2 launcher 및 공통 helper | 단위 실행 계약 조건부 REUSE; 독립 실행·재시작 통합 authority 필요 |
| UI/자동 | F-B1: action table, browser journey, job lock, autoheal/zombie/autofit/boot 및 direct guard | allowlist/lock/InvocationID 조건부 REUSE; 전역 lease·실패/취소 상태 REFACTOR |
| Cache/image/runtime/PLE | F-B2-A/B: plan/apply, refs, reader/mount, pending 및 staged cleanup | 재검사/keep/대상 제한 REUSE; 관측 UNKNOWN/공유 소유권/부분 변경 계약 보강 |
판정: **F 산출물 마감, SOURCE_REVIEWED (주요 운영 변경 경계)**. SA02-F01~F13 및 교차 근거 보존. 실제 시험 NOT_RUN.
명시적 미확인: 일부 간접/독립 caller, 세부 분기 및 모든 자동 경로의 전수 증명, 외부 프로세스와의 실제 경쟁 및 복구 검증. 미확인 안전 경계는 H 잔여 판정에 포함하고, 실제 구현/운영 시험은 후속 승인 범위로 구분한다. 전체 파트 수용 충족 선언 아님. F의 새 하위 단계 없이 G/H만 진행.

## P0.4-1 H 최종 판정
입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 해당 파트 F/G 종합 산출물은 문서 범위에서 마감. 검토된 경계 SOURCE_REVIEWED, 미확인 범위는 위 F/G 절 참조. 전체 파트 수용은 IN_PROGRESS 유지(기존 수용 조건 부분 충족). 추가 하위 분석 단계 없음. [통합 인덱스](README.md)의 H 최종 판정과 동일. 실제 운영 NOT_RUN, 신규 시험 제외. 기존 모든 근거 보존.

## 2026-12-13 P0.4-1 최종 수용 정정
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자 승인에 따라 해당 파트의 합의된 P0.4-1 분석 및 문서 범위 REVIEWED, 단계 1 DONE. 위 H의 IN_PROGRESS 수용 보류 판정은 이력으로 보존하고 본 판정으로 대체한다. F/G/H의 미확인 범위는 그대로 유지; 전체 안전 감사 수용 및 실제 시험과 구분한다. [통합 인덱스](README.md). 신규 분석/시험/제품 변경 없음.

위 절은 원문 마지막 부분의 탐색용 발췌이며 원문은 마지막 상세 파일에 보존된다. 기존 SA02-F01~F13 및 교차 근거는 상세 파일 전체에서 검색한다. 새로운 소스 분석이나 수용 조건 변경은 없다.

2026-12-27 [P2.3 체크 5-B](../../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md): 상위 P2 위험→PS/RL mapping 원장에 연결(7 ID). 실제 mutation/recovery P3/P5/P8 책임 및 BLOCKED 증명 미해소. 위험·권리 상태 변경 없음.

2026-12-27 [P2.3 최종 소스 평가](../../plans/P2-resources/P2.3-ple-storage/FINAL-EVALUATION.md) 및 [수용 범위/후속 책임](../../plans/P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): SA 해당 기존 source patch·관련 시험 검토 마감, 실제 mutation/권리/미구현 위험 BLOCKED/REVIEW 유지(P3/P5/P8). 기존 시험·위험 이력 보존.

2026-12-27 [P3.1 체크 1 D-P31-01](../../plans/P3-orchestration/P3.1-runtime-journal/CHECK-1-INPUT-REVIEW.md): CD08 local gate snapshot/JOB_LOCK 경쟁 재현 및 기존 gate 수정; 독립 writer/RJ03 및 외부·UNKNOWN 경계 미해결, 기존 SA02 위험 미종결.

2026-12-28 [P3.1 체크 2-E D-P31-05](../../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-E-ACTION-IDENTITY.md): 2-D exact CI 52114796433 SUCCESS 36/36; 기존 부팅 target 귀속/activation timestamp 재현 2 FAIL, 국소 수정 및 중간 InvocationID 회귀 정정 후 191+28+8 local PASS. 실제 P1/P2 caller 결합 부재, D1~D5 HOLD, durable authority BLOCKED, RJ05/11 진단 부분만. 다음 2-F marker/PID-start/preflight actual input. 제출 CI 대기, P3.1 1/5, PR #18 Draft.

2026-12-28 [P3.1 체크 2-F D-P31-06](../../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-F-MARKER-IDENTITY.md): 2-E exact CI 52182556826 SUCCESS 36/36; 기존 marker filename/body PID 불일치 및 손상 started/type 오류 재현(6 FAIL+2 ERROR), Cockpit reader 국소 수정, 9+4+10 local PASS. 기존 shell 충돌 검사 유지, 실제 authority/ownership/P2 HOLD 및 G7 불변. 제출 CI 대기, 1/5, 다음 2-G preflight actual query/UNKNOWN.
