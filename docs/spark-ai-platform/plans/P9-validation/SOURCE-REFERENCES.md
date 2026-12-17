# P9 — 원본 코드 및 원본 분석 근거

P0.8-6 부분 I / 입력 797922ff0e2eeea2bf631dd402a5fb39b51d89cb, CI 49931130947 SUCCESS. [상위 계획](implement_plan.md), [전수 기준](../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). 47개 계획별 참조, 44개 고유 경로. A=D SAME_BLOB 35, B 31 동일/4 변경, project ADAPT 4/PROJECT_ONLY 5. 원 지정 줄 근거 재사용.

- [P9.1 원본·분석](P9.1-unit-contract/SOURCE-REFERENCES.md) — VL16: 원 시험 복합 키 및 variant 검증
- [P9.2 원본·분석](P9.2-cpu-integration/SOURCE-REFERENCES.md) — IV22: CPU/Fake 격리 및 회귀
- [P9.3 원본·분석](P9.3-gb10-engine/SOURCE-REFERENCES.md) — GV22: 실기 identity/승인/종료 복원
- [P9.4 원본·분석](P9.4-performance-stability/SOURCE-REFERENCES.md) — PV24: 측정·품질·안정성
- [P9.5 원본·분석](P9.5-install-recovery/SOURCE-REFERENCES.md) — RV26: 설치 receipt·독립 backup/restore
- [P9.6 원본·분석](P9.6-release-acceptance/SOURCE-REFERENCES.md) — FV24: 최종 정확 SHA·권리·영향 재검증

## 원 기능·시험·분석
- [P1 원본·분석](../P1-core/SOURCE-REFERENCES.md), [수용](../P1-core/P1-PLAN-ACCEPTANCE.md)
- [P2 원본·분석](../P2-resources/SOURCE-REFERENCES.md), [수용](../P2-resources/P2-PLAN-ACCEPTANCE.md)
- [P3 원본·분석](../P3-orchestration/SOURCE-REFERENCES.md), [수용](../P3-orchestration/P3-PLAN-ACCEPTANCE.md)
- [P4 원본·분석](../P4-gateway/SOURCE-REFERENCES.md), [수용](../P4-gateway/P4-PLAN-ACCEPTANCE.md)
- [P5 원본·분석](../P5-registry/SOURCE-REFERENCES.md), [수용](../P5-registry/P5-PLAN-ACCEPTANCE.md)
- [P6 원본·분석](../P6-lab/SOURCE-REFERENCES.md), [수용](../P6-lab/P6-PLAN-ACCEPTANCE.md)
- [P7 원본·분석](../P7-cockpit/SOURCE-REFERENCES.md), [수용](../P7-cockpit/P7-PLAN-ACCEPTANCE.md)
- [P8 원본·분석](../P8-release/SOURCE-REFERENCES.md), [수용](../P8-release/P8-PLAN-ACCEPTANCE.md)
[원 그룹 인덱스](TRANSFER-GROUP-INDEX.md), [P1~4](TRANSFER-GROUPS-P1-P4.md), [P5~8](TRANSFER-GROUPS-P5-P8.md), [P9 수용](P9-PLAN-ACCEPTANCE.md). 572 원 그룹/35 child, 134 자체 그룹 별도. 실제 variant/test count 미확정. P9.1 인벤토리와 P9.2~6 실행 책임 구분.

R-02/R-03 원 Phase 근거 재사용, P9 신규 검증 harness 독립. [SA 인덱스](../../audits/source-analysis/README.md), [F01~12](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [위험 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [보존](../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [갱신 경계](../P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md). 88 위험/24 후보/G1~8, R-03 G7/복원 UNKNOWN 유지. LINKED_WITH_LIMITATIONS, -6 전역 정합성 및 -7 검증 미완료. 실제 TODO/NOT_RUN, NOT_CERTIFIED.
