# P0.8-6 — 전체 계획 원본·추적 인덱스

입력 1ad0392948e5b0516bf3be62e5cc53f64f5460d6 / platform-ci 49902362241 SUCCESS. [상위 계획](implement_plan.md), [전수 요구](FINAL-EVALUATION-AND-SOURCE-LINKS.md). SOURCE_ONLY. -6 IN_PROGRESS, P0.8 13/16. 9 parent + 41 child = 50개 implement_plan.md tree 인벤토리 확인. Phase 순서대로 원본과 분석을 직접 연결하고 기존 F/위험/권리/시험 조건 및 source sync delta를 대조한다. LINKED_WITH_LIMITATIONS는 연결 작성 범위이며 -7 전수 검증 또는 실제 채택 완료 아님.

| Phase | 대상 | 직접 연결 | 상태/근거 |
|---|---:|---:|---|
| P1 | 5 | 5 | LINKED_WITH_LIMITATIONS / [상위](../P1-core/SOURCE-REFERENCES.md) |
| P2 | 5 | 5 | LINKED_WITH_LIMITATIONS / [상위](../P2-resources/SOURCE-REFERENCES.md) |
| P3 | 6 | 6 | LINKED_WITH_LIMITATIONS / [상위](../P3-orchestration/SOURCE-REFERENCES.md) |
| P4 | 6 | 6 | LINKED_WITH_LIMITATIONS / [상위](../P4-gateway/SOURCE-REFERENCES.md) |
| P5 | 5 | 5 | LINKED_WITH_LIMITATIONS / [상위](../P5-registry/SOURCE-REFERENCES.md) |
| P6 | 6 | 6 | LINKED_WITH_LIMITATIONS / [상위](../P6-lab/SOURCE-REFERENCES.md) |
| P7 | 5 | 5 | LINKED_WITH_LIMITATIONS / [상위](../P7-cockpit/SOURCE-REFERENCES.md) |
| P8 | 5 | 5 | LINKED_WITH_LIMITATIONS / [상위](../P8-release/SOURCE-REFERENCES.md) |
| P9 | 7 | 7 | LINKED_WITH_LIMITATIONS / [상위](../P9-validation/SOURCE-REFERENCES.md) |
| 합계 | 50 | 50 | -6 미체크, -7 전수 검증 미실행 |

## 부분 A — P1
- P1: [계획](../P1-core/implement_plan.md), [원본·분석](../P1-core/SOURCE-REFERENCES.md)
- P1.1: [계획](../P1-core/P1.1-recipe-schema/implement_plan.md), [원본·분석](../P1-core/P1.1-recipe-schema/SOURCE-REFERENCES.md)
- P1.2: [계획](../P1-core/P1.2-engine-contract/implement_plan.md), [원본·분석](../P1-core/P1.2-engine-contract/SOURCE-REFERENCES.md)
- P1.3: [계획](../P1-core/P1.3-lane-adapters/implement_plan.md), [원본·분석](../P1-core/P1.3-lane-adapters/SOURCE-REFERENCES.md)
- P1.4: [계획](../P1-core/P1.4-core-acceptance/implement_plan.md), [원본·분석](../P1-core/P1.4-core-acceptance/SOURCE-REFERENCES.md)
13개 R-01 계승 경로 A=D SAME_BLOB(12개 tree + switch 직접 조회/비교); B 비교 4개 변경(install.sh, 두 flash installer, switch-model.sh), 나머지 9개 동일. P1.4 layout 별도 ADAPT, project-only policy 도구 2개. R-02 고정 3개 파일 직접 지정 줄 조회, REFERENCE/INDEPENDENT, R05 조건부. R-03 공개 tree 404, 역사적 source pins 및 [보존 상태](../../workflow/UPSTREAM-ARCHIVE-STATUS.md) 재사용; 접근 UNKNOWN/권리 G7 BLOCKED 유지. 새 소스 포팅/권리 해제 없음. P1 F01/F03/F07 및 기존 RC11/EA12/LG6/4 직접 위험/9 직접 후보, P9.1/2 원 조건 연결. 전체 의미·모든 줄/variant 대조 및 P1 실제 READY는 -7/-8, 실제 구현 시 재확인.

## 부분 B — P2
- P2: [계획](../P2-resources/implement_plan.md), [원본·분석](../P2-resources/SOURCE-REFERENCES.md)
- P2.1: [계획](../P2-resources/P2.1-resource-observation/implement_plan.md), [원본·분석](../P2-resources/P2.1-resource-observation/SOURCE-REFERENCES.md)
- P2.2: [계획](../P2-resources/P2.2-memory-policy/implement_plan.md), [원본·분석](../P2-resources/P2.2-memory-policy/SOURCE-REFERENCES.md)
- P2.3: [계획](../P2-resources/P2.3-ple-storage/implement_plan.md), [원본·분석](../P2-resources/P2.3-ple-storage/SOURCE-REFERENCES.md)
- P2.4: [계획](../P2-resources/P2.4-resource-acceptance/implement_plan.md), [원본·분석](../P2-resources/P2.4-resource-acceptance/SOURCE-REFERENCES.md)
R-01 15 고유 경로(12 code/test + 3 보고 문서) A=B=D SAME_BLOB; R-02 hostinfo/vitals/oomguard 3개 지정 줄 직접 조회. R-03 고정 launcher contents 404(부분 A tree 404 유지), 기존 분석만 재사용. F01/F02/F11, RO8/MP10/PS8/RL5/RA8=39 그룹 및 [23 위험/권리/P9 이관](../P2-resources/P2-PLAN-ACCEPTANCE.md) 연결. 독립 구현 방향, 기존 권리/승인/위험 유지. 정적 tree/기존 줄 근거 범위, -7 전수 의미/줄 확인 별도.

## 부분 C — P3
- P3: [계획](../P3-orchestration/implement_plan.md), [원본·분석](../P3-orchestration/SOURCE-REFERENCES.md)
- P3.1: [계획](../P3-orchestration/P3.1-runtime-journal/implement_plan.md), [원본·분석](../P3-orchestration/P3.1-runtime-journal/SOURCE-REFERENCES.md)
- P3.2: [계획](../P3-orchestration/P3.2-lifecycle-manager/implement_plan.md), [원본·분석](../P3-orchestration/P3.2-lifecycle-manager/SOURCE-REFERENCES.md)
- P3.3: [계획](../P3-orchestration/P3.3-admission-queue/implement_plan.md), [원본·분석](../P3-orchestration/P3.3-admission-queue/SOURCE-REFERENCES.md)
- P3.4: [계획](../P3-orchestration/P3.4-pin-ttl/implement_plan.md), [원본·분석](../P3-orchestration/P3.4-pin-ttl/SOURCE-REFERENCES.md)
- P3.5: [계획](../P3-orchestration/P3.5-runtime-acceptance/implement_plan.md), [원본·분석](../P3-orchestration/P3.5-runtime-acceptance/SOURCE-REFERENCES.md)
R-01 16 고유 source/test A=D SAME_BLOB, B 12 동일/4 비동일(run.sh/switch-model.sh/vllm-lane.sh/prepare-lane.sh), 기존 delta 경계 유지. R-02 runners/recovery 2 지정 줄 조회. R-03 gpu_admission contents 404, 8 역사적 후보 링크와 blob/선별 선언 기록 재사용(이번 본문 검증 아님), 권리 G7/복원 UNKNOWN/B02 유지. F02/F03/F04/F06, RJ12+LM14+AQ14+PT12+OA10=62 및 [50 위험](../P3-orchestration/P3-RISK-TRACE.md), [P9 이관](../P3-orchestration/P3-PLAN-ACCEPTANCE.md) 연결. 단일 authority/독립 구현, -7 전수 의미/줄 확인 별도.

## 부분 D — P4
- P4: [계획](../P4-gateway/implement_plan.md), [원본·분석](../P4-gateway/SOURCE-REFERENCES.md)
- P4.1: [계획](../P4-gateway/P4.1-native-gateway/implement_plan.md), [원본·분석](../P4-gateway/P4.1-native-gateway/SOURCE-REFERENCES.md)
- P4.2: [계획](../P4-gateway/P4.2-openai-anthropic/implement_plan.md), [원본·분석](../P4-gateway/P4.2-openai-anthropic/SOURCE-REFERENCES.md)
- P4.3: [계획](../P4-gateway/P4.3-ollama-adapter/implement_plan.md), [원본·분석](../P4-gateway/P4.3-ollama-adapter/SOURCE-REFERENCES.md)
- P4.4: [계획](../P4-gateway/P4.4-litellm-integration/implement_plan.md), [원본·분석](../P4-gateway/P4.4-litellm-integration/SOURCE-REFERENCES.md)
- P4.5: [계획](../P4-gateway/P4.5-gateway-acceptance/implement_plan.md), [원본·분석](../P4-gateway/P4.5-gateway-acceptance/SOURCE-REFERENCES.md)
R-01 14 고유 source/test A=B=D SAME_BLOB, R-02 server.py L2240~2355 직접 조회. R-03 complexity_hook contents 404, 기존 5 후보 기록/원본 분석 재사용, G7/복원 UNKNOWN. NG16+PA18+OL18+LGW16+GA12=80, [10 위험](../P4-gateway/P4-RISK-TRACE.md), [P9 이관](../P4-gateway/P4-PLAN-ACCEPTANCE.md), F05/F06. Native default, optional OFF, 공식 API/client 및 외부 dependency pin/rights 미확정(실제 착수/채택 전 담당 검증). -7 전수 의미/줄 확인 별도.

## 부분 E — P5
- P5: [계획](../P5-registry/implement_plan.md), [원본·분석](../P5-registry/SOURCE-REFERENCES.md)
- P5.1: [계획](../P5-registry/P5.1-registry/implement_plan.md), [원본·분석](../P5-registry/P5.1-registry/SOURCE-REFERENCES.md)
- P5.2: [계획](../P5-registry/P5.2-sparkrun-import/implement_plan.md), [원본·분석](../P5-registry/P5.2-sparkrun-import/SOURCE-REFERENCES.md)
- P5.3: [계획](../P5-registry/P5.3-recipe-forge/implement_plan.md), [원본·분석](../P5-registry/P5.3-recipe-forge/SOURCE-REFERENCES.md)
- P5.4: [계획](../P5-registry/P5.4-registry-acceptance/implement_plan.md), [원본·분석](../P5-registry/P5.4-registry-acceptance/SOURCE-REFERENCES.md)
R-01 6 고유 source/test A=B=D SAME_BLOB, R-02 6 및 official SparkRun 6 fixed blob tree 일치(기존 -5.5 직접 본문 근거 재사용). R-03 recipe_tool contents 404, 기존 converter/test 감사 근거 연결. G7/복원 UNKNOWN, YAML parser/권리 조건 유지. IR18+SI20+FA22+RA14=74, [18 위험](../P5-registry/P5-RISK-TRACE.md), [P9 이관](../P5-registry/P5-PLAN-ACCEPTANCE.md), F01/F07. 신규 포팅/실제 dependency 채택 없음. -7 전수 의미/줄 확인 별도.

## 부분 F — P6
- P6: [계획](../P6-lab/implement_plan.md), [원본·분석](../P6-lab/SOURCE-REFERENCES.md)
- P6.1: [계획](../P6-lab/P6.1-benchmark/implement_plan.md), [원본·분석](../P6-lab/P6.1-benchmark/SOURCE-REFERENCES.md)
- P6.2: [계획](../P6-lab/P6.2-tool-agent-eval/implement_plan.md), [원본·분석](../P6-lab/P6.2-tool-agent-eval/SOURCE-REFERENCES.md)
- P6.3: [계획](../P6-lab/P6.3-auto-fix/implement_plan.md), [원본·분석](../P6-lab/P6.3-auto-fix/SOURCE-REFERENCES.md)
- P6.4: [계획](../P6-lab/P6.4-optimizer/implement_plan.md), [원본·분석](../P6-lab/P6.4-optimizer/SOURCE-REFERENCES.md)
- P6.5: [계획](../P6-lab/P6.5-lab-acceptance/implement_plan.md), [원본·분석](../P6-lab/P6.5-lab-acceptance/SOURCE-REFERENCES.md)
R-01 19 고유 source/test/doc A=B=D SAME_BLOB, R-02 11 고정 tree blob 일치(기존 -5.6 본문 근거 재사용). R-03 직접 대응 Lab 미확인, INDEPENDENT/N/A 및 C-08/09 역사적 비교, 기존 접근·G7·복원 UNKNOWN. BM22+EV24+AF22+OP22+LA14=104, [2 위험](../P6-lab/P6-RISK-TRACE.md), [P9 이관](../P6-lab/P6-PLAN-ACCEPTANCE.md), F08/F09. Dataset/runner/provider 권리 및 proposal-only/실제 별도 승인 유지. -7 전수 의미/줄 확인 별도.

## 부분 G — P7
- P7: [계획](../P7-cockpit/implement_plan.md), [원본·분석](../P7-cockpit/SOURCE-REFERENCES.md)
- P7.1: [계획](../P7-cockpit/P7.1-control-api/implement_plan.md), [원본·분석](../P7-cockpit/P7.1-control-api/SOURCE-REFERENCES.md)
- P7.2: [계획](../P7-cockpit/P7.2-cockpit/implement_plan.md), [원본·분석](../P7-cockpit/P7.2-cockpit/SOURCE-REFERENCES.md)
- P7.3: [계획](../P7-cockpit/P7.3-cli-profiles/implement_plan.md), [원본·분석](../P7-cockpit/P7.3-cli-profiles/SOURCE-REFERENCES.md)
- P7.4: [계획](../P7-cockpit/P7.4-ui-acceptance/implement_plan.md), [원본·분석](../P7-cockpit/P7.4-ui-acceptance/SOURCE-REFERENCES.md)
R-01 19 고유 source/test A=D SAME_BLOB, B 17 동일/2 비동일(install.sh/test_cockpit_http.py), ADAPT 후보·포팅 미승인. R-02 web/index.html 및 web/app.js 지정 줄 직접 조회, local vendor/mode/vitals/507 force-retry 차이 기록, 기존 B05/B06/B08 유지. R-03 동일 P7 구현 미확인, INDEPENDENT/N/A, 기존 접근/G7/복원 UNKNOWN. CT24+UI26+CL26+CA14=90, [20 위험](../P7-cockpit/P7-RISK-TRACE.md), [P9 이관](../P7-cockpit/P7-PLAN-ACCEPTANCE.md), F10. 단일 authority, typed intent, no unauthorized effect. -7 전수 의미/줄 확인 별도.

## 부분 H — P8
- P8: [계획](../P8-release/implement_plan.md), [원본·분석](../P8-release/SOURCE-REFERENCES.md)
- P8.1: [계획](../P8-release/P8.1-installer/implement_plan.md), [원본·분석](../P8-release/P8.1-installer/SOURCE-REFERENCES.md)
- P8.2: [계획](../P8-release/P8.2-backup-recovery/implement_plan.md), [원본·분석](../P8-release/P8.2-backup-recovery/SOURCE-REFERENCES.md)
- P8.3: [계획](../P8-release/P8.3-hardware-acceptance/implement_plan.md), [원본·분석](../P8-release/P8.3-hardware-acceptance/SOURCE-REFERENCES.md)
- P8.4: [계획](../P8-release/P8.4-release-readiness/implement_plan.md), [원본·분석](../P8-release/P8.4-release-readiness/SOURCE-REFERENCES.md)
R-01 19 A=D, B 12 동일/7 변경, 프로젝트 4 별도. R-02 3 지정 줄 직접 조회, R-03 직접 대응 미확인 및 기존 G7/복원 제한. F01/F11/F12, [94 그룹](../P8-release/P8-PLAN-ACCEPTANCE.md), [45 위험](../P8-release/P8-RISK-TRACE.md), 승인 및 원 시험 조건 유지.

## 부분 I — P9
- P9: [계획](../P9-validation/implement_plan.md), [원본·분석](../P9-validation/SOURCE-REFERENCES.md)
- P9.1: [계획](../P9-validation/P9.1-unit-contract/implement_plan.md), [원본·분석](../P9-validation/P9.1-unit-contract/SOURCE-REFERENCES.md)
- P9.2: [계획](../P9-validation/P9.2-cpu-integration/implement_plan.md), [원본·분석](../P9-validation/P9.2-cpu-integration/SOURCE-REFERENCES.md)
- P9.3: [계획](../P9-validation/P9.3-gb10-engine/implement_plan.md), [원본·분석](../P9-validation/P9.3-gb10-engine/SOURCE-REFERENCES.md)
- P9.4: [계획](../P9-validation/P9.4-performance-stability/implement_plan.md), [원본·분석](../P9-validation/P9.4-performance-stability/SOURCE-REFERENCES.md)
- P9.5: [계획](../P9-validation/P9.5-install-recovery/implement_plan.md), [원본·분석](../P9-validation/P9.5-install-recovery/SOURCE-REFERENCES.md)
- P9.6: [계획](../P9-validation/P9.6-release-acceptance/implement_plan.md), [원본·분석](../P9-validation/P9.6-release-acceptance/SOURCE-REFERENCES.md)
47개 계획별 참조, 44개 고유 경로. A=D SAME_BLOB 35, B 31 동일/4 변경, project ADAPT 4/PROJECT_ONLY 5. 572 원/134 자체 그룹 유지, 외부 원 Phase 근거 재사용. 연결 작성 50/50, -6 전역 정합성 및 -7 검증 별도.

## 부분 J — 전역 정합성 (부분 수용)
[전역 검토](../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../workflow/UPSTREAM-SYNC-REGISTER.md). 위험/권리/시험 ID 및 원 주요 목적지 대조, F/교차 계약과 갱신 backlog 연결. Delta child 직접 추적 보강 및 단계 수용 잔여.

## 잔여 및 재개
다음 -6 부분 J: 전체 F01~12/88 위험/24 후보/G1~8/572+134 그룹·교차 계약/원본 갱신 구간 및 보류 backlog 전역 대조. -6 완료 후 -7 독립 전수 검증, -8 최종 평가 및 동일 PR 종료. 실제 P1~P9 TODO, 운영 NOT_CERTIFIED. [기존 갱신 경계](SOURCE-SYNC-BOUNDARIES.md), [변경 영향](../../audits/P0.8-CONSISTENCY-REVIEW-B.md).
