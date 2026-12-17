# 문서 크기 관리 이력 01

입력 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/f70a260b087595edde716385bbf24912602a897f/docs/spark-ai-platform/workflow/DOCUMENT-SIZE-REGISTER.md), blob 2a327b351a790b59006ae0e0534e3a86729dc8b2, L80–100. 동일 폴더 원문 그대로 보존, 링크 재기준화 없음. [현재 등록부](DOCUMENT-SIZE-REGISTER.md).

## 2026-12-16 P0.8-5.4 부분 E — 상위 계획 이력 분할
입력 13732f339749a4caa546c5d58c0ed4b5ae561597, CI 49722329578 SUCCESS, [대표](../plans/P0.8-phase-closure/implement_plan.md) 15895 → 14445 bytes, [이력 02](../plans/P0.8-phase-closure/PLAN-HISTORY-02.md) 2522 bytes. 원문 blob 413907141f64539d4defd8a15be873c1deacdabc, 49–51행 동일 디렉터리 이동, 변경 전 재결합 EXACT. 기존 이력 보존, 체크리스트 16/16 원 문구 유지(-5.4 체크만 변경). 원격 검증은 새 head 확인.


## 2026-12-16 P0.8-5.5 수용 — 상위 계획/라우팅 이력 분할
입력 cfaf676ad2dfe5acb41436617862b6a13a2e71e9 / CI 49730763046 SUCCESS. [P0.8 대표](../plans/P0.8-phase-closure/implement_plan.md) 14993→14338 bytes, [계획 이력 03](../plans/P0.8-phase-closure/PLAN-HISTORY-03.md) 1051 bytes(원문 L49, blob 13d1e05102e484beec8c939984d57aa0f9c288b7). [라우팅 대표](TASK-BRANCH-PR-MAP.md) 16040→13790 bytes, [라우팅 이력 01](TASK-BRANCH-PR-MAP-HISTORY-01.md) 2653 bytes(원문 L86, blob 7712dc7661b975772891d7ee1f79f4a06697ebdc). 동일 디렉터리 원문 그대로, 기존 상대 링크 유지, 기존 예약 행/Task IDs 불변; 최신 포인터 및 -5.5 체크만 변경. 새 head 원격 원문 비교/CI 확인. 실제 코드/시험 변경 없음.

## 2026-12-16 P0.8-5.6 부분 B — Task 이력 및 로그 분리
입력 368ab50bfe4196a0d686a72811c79eef76896c0b / CI 49746861671 SUCCESS. root [task.md](../../../task.md) 16237→15238 bytes, [TASK-HISTORY-03](TASK-HISTORY-03.md) 1227 bytes(원문 L93–95,139–141, blob 016d2816b62ff16f7d46275693880f0257c2f249; root→workflow 상대 링크 재기준화, 역변환 EXACT). 기존 canonical Task 행/의존성/수용 규칙 및 SA 체크포인트 유지, P6.2만 신규 행. [로그 02](SESSION-LOG-P0.8-02.md) 15523 bytes 원문 prefix 그대로 + 다음 링크, [로그 03](SESSION-LOG-P0.8-03.md) 1202 bytes. 기존 이력 보존, 활성 포인터 전환. 새 head 원격 검증. 실제 제품/시험 변경 없음.

## 2026-12-16 P0.8-5.6 부분 D
[P6.4 계획](../plans/P6-lab/P6.4-optimizer/implement_plan.md) 10284 bytes / [계약](../plans/P6-lab/P6.4-optimizer/OPTIMIZER-CONTRACT.md) 7934 bytes. 신규 문서는 처음부터 분리, 기존 기록 삭제 없음. task.md 15571 bytes, 상위 P0.8 15082 bytes, 16 KiB 기준 다음 단계 재검토.

## 2026-12-16 P0.8-5.6 계획 수용
[P6.5](../plans/P6-lab/P6.5-lab-acceptance/implement_plan.md) 8053 bytes, [P6 수용](../plans/P6-lab/P6-PLAN-ACCEPTANCE.md) 7482 bytes, [위험](../plans/P6-lab/P6-RISK-TRACE.md) 2650 bytes. root task.md 15782 bytes, P0.8 상위 15351 bytes; 기존 이력 유지, 다음 변경 때 16 KiB 재검토.

## 2026-12-16 P0.8-5.7 부분 A
[P7.1 계획](../plans/P7-cockpit/P7.1-control-api/implement_plan.md) 11521 bytes / [계약](../plans/P7-cockpit/P7.1-control-api/CONTROL-API-CONTRACT.md) 8589 bytes. 신규 처음부터 분리; root task.md 16236 bytes, P0.8 상위 15551 bytes. 다음 변경 전 16 KiB 기준 재검토, 기존 이력 보존.

## 2026-12-16 P0.8-5.7 부분 B
입력 479e39c20ed51cfcd9a527e69d4d0402764185e1 / CI 49787596541 SUCCESS. root task.md 16236→15434 bytes; [Task 이력 04](TASK-HISTORY-04.md) 1603 bytes, 6 원문 요약(L38,49,61,73,84,95) 링크 재기준화/역변환 EXACT, canonical Task 행/규칙 보존. [P7.2 계획](../plans/P7-cockpit/P7.2-cockpit/implement_plan.md) 11828 bytes / [계약](../plans/P7-cockpit/P7.2-cockpit/COCKPIT-VIEW-CONTRACT.md) 7682 bytes. P0.8 상위 15734 bytes; 다음 단계 상위/크기 등록부 분할 재검토.
