# 영구 문서 크기 관리 현황

상태: ACTIVE / SOURCE_ONLY — 우선 분할 8/8 DONE; 지속 관리. 사용자 지시 2026-12-13. [문서 규약 12절](DOCUMENTATION-STANDARD.md), [CURRENT](CURRENT.md). 입력 3c74302f94abc302a03861528e926f242e64ba63, recursive tree에서 신규 플랫폼 Markdown 88개 관측(truncated=false). UTF-8 byte 기준이며 변경 예정 파일의 최종 크기는 원격 검증 후 갱신한다.

## P1.5 대표 상태·세션 로그 분할 (2027-01-02 KST)

입력 `IMPLEMENTATION-STATUS.md` blob `2061778502fa11807f8e42e1ff0a2d6cf1ef99f9` 33,603 bytes의 L3–90을 같은 디렉터리 [P1.5 구현 상태 이력 01](../IMPLEMENTATION-STATUS-P1.5-01.md)로 원문 이동(SHA256 `1fcebe8b8eee9f3235d334af40242f190fb5fd22471cae427eb7a0c92cc45d03`). 입력 `SESSION-LOG.md` blob `94afb67ba0a2ae99a6308bfd32f1852f0b119eb4` 33,668 bytes의 L3–98을 [P1.5 세션 로그 01](SESSION-LOG-P1.5-01.md)로 이동(SHA256 `d4ae6f017fc36501532b3dfa007f6b8631eb972b11473850b29edb305f87505d`). 각 신규 파일 `## 이동 원문` 뒤에서 종료 표식 전까지 입력 연속 구간과 byte exact, 원 상대 링크는 동일 디렉터리에서 유지한다. 대표 경로는 최신 커서와 이력 링크를 보유하며 다른 Task·체크리스트 상태는 변경하지 않는다. 분할 후 이번 기록을 포함한 대표 두 파일은 각각 17,130/17,101 bytes, 상세 두 파일은 17,340/17,489 bytes. `task.md` 31,511 bytes와 P1.5 계획 30,398 bytes는 다음 갱신 시 분할 검토 대상이다. 제품 `826425c7434520d39b82c61ff5649fcdaf69febd` [CI 53212606807](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53212606807) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도 확인.

## 최초 정리 (이력)
EXTERNAL-SOURCE-AUDIT.md (19,532), CURRENT.md (24,868), SESSION-LOG.md (48,731), IMPLEMENTATION-STATUS.md (35,684): 기존 본문을 연속 구간으로 분할하여 원문 보존; 대표 경로는 인덱스/최신 요약. 기존 상대 경로 유지, 분할 전 본문 정확 재결합 확인. 실제 신규 CI/원격 검증은 후속 체크포인트.

## 기존 대형 문서 정리 및 검토 현황
아래는 입력 tree에서 관측한 기존 문서 크기이며 이번 변경에서 역사적 Task 완료를 변경하지 않는다. 32 KiB 초과를 우선하고 16 KiB 이상은 다음 갱신 시 구조 검토. 표 형식 등록부는 ID/행 보존 및 검색성에 따라 예외 또는 분할 검토.

| 문서 | 입력 bytes | 정리 방향 | 상태 |
|---|---:|---|---|
| [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md) | 120881 | 6개 주제별 상세, 대표 5192 bytes | SPLIT / CI 49005227227 SUCCESS |
| [CI-BASELINE](../audits/CI-BASELINE.md) | 36843 | 5개 주제별 상세, 대표 7712 bytes | SPLIT / CI 49005394155 SUCCESS |
| [SA 인덱스](../audits/source-analysis/README.md) | 35664 | 5개 이력 파일, 대표 6015 bytes | SPLIT / CI 49005677466 SUCCESS |
| [SA-02](../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md) | 33046 | 4개 주제별 상세, 대표 4496 bytes | SPLIT / CI 49005918656 SUCCESS |
| [P0.4 계획](../plans/P0.4-safety-audit/implement_plan.md) | 32702 | 정식 체크리스트 보존, 상세 이력 분리 | REVIEW |
| [task.md](../../../task.md) | 31271 | 정식 체크리스트/규칙 유지, 이력 분리 및 상대 링크 검증 | REVIEW |
| [RISK-REGISTER](../audits/RISK-REGISTER.md) | 30384 | 안정 ID/행/검색성 보존, 표 분할 필요성 평가 | REVIEW |
| [SA-05](../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md) | 28119 | unit/launcher/권한 상세 분할 | REVIEW |
| [SESSION-HANDOFF-PROMPT](../SESSION-HANDOFF-PROMPT.md) | 22755 | 최신 인수인계와 과거 기록 분리 | REVIEW |
| [SECURITY-AUDIT](../audits/SECURITY-AUDIT.md) | 19125 | 경계/상세 근거 분리 검토 | REVIEW |
| [RUNTIME-OWNERSHIP-AUDIT](../audits/RUNTIME-OWNERSHIP-AUDIT.md) | 16485 | 소유권/경계/이력 분리 검토 | REVIEW |

새 P0.5-2 이후 상세 근거는 단계별 분할 파일을 사용한다. 이 등록부의 문서 정리 대기 상태는 P0.5 감사 자체의 완료 판정과 분리한다. 문서 크기 기준은 사용자 지시에 따른 관리 원칙이며 자동 CI 도입은 이번 범위 아님.

## 정리 B
2026-12-13 문서 크기 정리 B: 입력 daebf153fee8672aeb5c42922d8f9c9b6feb4397, PR #6 Draft, 이전 platform-ci 49004929732 SUCCESS. SA-01 원문 120881 bytes를 6개 주제별 연속 구간으로 분할, 대표 경로 및 상태 유지. 재결합 EXACT, 상대 링크 동일 디렉터리 유지, 원격 검증 및 신규 CI 대기. P0.5 1/8 유지, 다음 문서 정리 CI-BASELINE/SA 인덱스/SA-02; 감사 재개 P0.5-2 SA-10. 제품·시험·운영 변경 없음.

## 정리 C
2026-12-13 문서 크기 정리 C: 입력 4ec329f4c8974e29d71d5352d8927adcb152a6d5, PR #6 Draft, platform-ci 49005227227 SUCCESS, 이전 SA-01 분할 원격 diff 확인. CI-BASELINE 원문 36843 bytes/672줄을 5개 주제별 상세로 분할, 원래 경로 및 기존 P0.3 FAIL/후속 P0.4 PASS/미실행 상태 보존, 재결합 EXACT. 신규 CI 및 원격 검증 대기. 다음 문서 정리 SA 통합 인덱스/SA-02, 감사 재개 P0.5-2 SA-10, 1/8 유지. 제품·시험·운영 변경 없음.

## 정리 D
2026-12-13 문서 크기 정리 D: 입력 468244601d91515b39ad77a2490b5535c5def9f2, PR #6 Draft, platform-ci 49005394155 SUCCESS, 이전 CI-BASELINE 분할 원격 diff 확인. SA 통합 인덱스 원문 35664 bytes/188줄을 5개 이력 구간으로 분할(정확한 bytes는 등록부), 대표 경로 및 SA-01~11 상태/링크 유지, 재결합 EXACT. 신규 CI 및 원격 검증 대기. 다음 SA-02 분할 및 최종 문서 정합성 확인, 감사 재개 P0.5-2 SA-10, 1/8 유지. 제품·시험·운영 변경 없음.

## 정리 E
2026-12-13 문서 크기 정리 E: 입력 7ca443b84b2c367e53882e583151c978a1cd6322, PR #6 Draft, platform-ci 49005677466 SUCCESS, 이전 SA 통합 인덱스 분할 원격 diff 확인. SA-02 원문 33046 bytes/205줄을 4개 주제별 상세로 분할, 대표 경로 및 기존 수용/미확인 상태 유지, 재결합 EXACT. 우선 8개 문서 분할 반영 완료(신규 CI 및 최종 원격 크기/링크 정합성 검증 대기). 다음 최종 문서 정합성 확인 후 P0.5-2 SA-10 재개, 1/8 유지. 제품·시험·운영 변경 없음.

## 최종 수용 — 우선 분할 8/8
2026-12-13 문서 크기 정리 최종 수용: 입력 f3518bcb33d77013d7ec46c7f131f67edfd8c1a0, PR #6 Draft, platform-ci 49005918656 SUCCESS. 원격 tree 전체(비절단) 신규 플랫폼 및 root 운영 Markdown 128개, 32 KiB 초과 0, 16~32 KiB 12개. 정리 시작 전 head 3c74302f94abc302a03861528e926f242e64ba63 대비 48개 변경 모두 Markdown. 원격 분할 상세 35개를 각 원본 고정 ref와 재결합하여 8/8 EXACT, 대표 인덱스 연결 35/35 확인(활성 세션 로그 후속 append 제외하고 원래 범위 동일). task.md 체크리스트 17개, P0.5 계획 8개, SA 상태 11개 동일. 우선 문서 정리 DONE 8/8, P0.5 개발 1/8 유지. 다음 P0.5-2 SA-10 출처/이미지/pin/라이선스 분석. 신규 제품/시험/운영 변경 없음. 이 종료 기록 자체의 CI는 원격 확인 대상.
16~32 KiB 검토 대상은 아래 12개(입력 tree): task.md 31860; P0.4 계획 32702; RISK-REGISTER 30384; SA-05 28119; SESSION-HANDOFF-PROMPT 22755; SECURITY-AUDIT 19125; RUNTIME-OWNERSHIP-AUDIT 16485; SA-01 상세 02/03/04/05 각각 23270/24447/26456/17983; SESSION-LOG-HISTORY-P0.4-02 20998. 기존 원문 보존형 상세는 변경 시에만 재분할 검토한다. 자동 CI 크기 게이트 미도입. 별도 작업 확대 없이 SA-10 재개.

2026-12-13 P0.5-4 B3d2: SESSION-LOG-P0.5-01.md 15625 bytes 보존, 신규 SESSION-LOG-P0.5-02.md 활성화 및 인덱스 갱신. 기존 본문 이동/삭제 없음. task.md 체크리스트 및 최신 포인터만 갱신.

## 2026-12-15 P0.8 준비 문서 분할
입력 4c59987b62eb156a2bba320f8767c4088ffc1c35, CI 49383909904 SUCCESS. 사용자 요청으로 상위 계획/과거 이력을 분할했다. 기존 상대 링크 디렉터리 유지, 이동 구간 EXACT 비교 및 분할 전 고정 원문/줄 범위는 각 대표 인덱스에 기록. 실제 P0.8 단계 1 미착수.

| 대표 문서 | 이전 bytes | 변경 예정 bytes | 상세 |
|---|---:|---:|---|
| [P0.8 계획](../plans/P0.8-phase-closure/implement_plan.md) | 16390 | 13123 | [규칙](../plans/P0.8-phase-closure/PLANNING-RULES.md), [갱신](../plans/P0.8-phase-closure/UPSTREAM-REVIEW-PLAN.md), [완료 기준](../plans/P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md) |
| [task.md](../../../task.md) | 32244 | 8859 | [이력 1](TASK-HISTORY-01.md), [이력 2](TASK-HISTORY-02.md) |
| [인수인계](../SESSION-HANDOFF-PROMPT.md) | 30598 | 3478 | [이력 1](../SESSION-HANDOFF-HISTORY-01.md), [이력 2](../SESSION-HANDOFF-HISTORY-02.md) |

신규/이동 상세의 크기: PLANNING-RULES.md 9839 bytes; UPSTREAM-REVIEW-PLAN.md 3707 bytes; CHECKPOINT-ACCEPTANCE.md 6005 bytes; TASK-HISTORY-01.md 13776 bytes; TASK-HISTORY-02.md 10555 bytes; SESSION-HANDOFF-HISTORY-01.md 9092 bytes; SESSION-HANDOFF-HISTORY-02.md 18065 bytes. 16 KiB 이상 원문 이력은 추가 append 없이 보존하고 필요 시 재분할한다. 원격 diff 및 CI는 커밋 후 확인한다.

2026-12-15 분할 위치 정정: 입력 e88aeedd8eb23d8f4eaa310a84918eeae1704417, CI 49385750100 FAILURE, policy job 151996209579 / tests/test_layout.py::test_approved_files_and_a_folder_per_role (root의 TASK-HISTORY-01/02.md 2개). 두 파일을 workflow/로 이동, 이력 1 상대 링크 15개만 docs/spark-ai-platform/ → ../ 재기준화(역변환 EXACT), 이력 2 byte 동일. 원본/최초 분할 blob 및 기록 보존. 이력 1 13476 bytes, 이력 2 10555 bytes. root 허용 목록/CI/제품 코드 변경 없음. 재검증은 신규 head에서 확인.

## 2026-12-15 P0.8-4 상위 계획 2차 분할
사용자 요청, 입력 9188b40255caa07b359d54d694cd69f0b23d67f7 / CI 49486081026 SUCCESS. [대표 계획](../plans/P0.8-phase-closure/implement_plan.md) 17835 → 14965 bytes, [이력 01](../plans/P0.8-phase-closure/PLAN-HISTORY-01.md) 4946 bytes(분할 전 65–87행 원문). 원래 blob b87a2b6ce23bcf8c5d8069481fb024a93addccf8, 동일 디렉터리 상대 링크 유지. 분할 전 원문 두 구간 재결합 EXACT, 체크리스트 ID/문구 15/15 유지(-4 상태만 DONE). 신규 [공통 경계](../plans/P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md) 17037 bytes, [보존·갱신 경계](../plans/P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md) 8817 bytes. 상위 계획은 최신 상태/체크리스트/인덱스 위주, 향후 상세는 해당 Phase/child 및 로그 문서에 기록; 이력 원문은 append 금지. 실제 코드/시험 변경 없음. 원격 diff 및 CI는 새 head 확인.

## 2026-12-16 P0.8-5.1 부분 C — P1.3 계획 분할
입력 68dd8026f7cae8bf5d0d7134e7cba8aa6f3aec59, 원문 blob fab6ef2cc0410d2e97ff674712b920ff3b60482b, 17513 bytes. [P1.3 대표 계획](../plans/P1-core/P1.3-lane-adapters/implement_plan.md) 13071 bytes, [인터페이스 상세](../plans/P1-core/P1.3-lane-adapters/LEGACY-INTERFACES.md) 5334 bytes. 원문 L39~49를 동일 디렉터리로 그대로 이동, 원문 재결합 EXACT. 체크리스트/시험/권리/제한 보존, 제품 변경 없음. CI는 신규 head 원격 확인.

## 2026-12-16 P0.8-5.2 부분 A — P2.1 계획 분할
입력 385955490dcdd25fcaa29551cd8b358fa071efe0, 원문 blob 910044294fb96fb8eb3dcc946309bbb4fda6bb74, 16812 bytes. [대표 계획](../plans/P2-resources/P2.1-resource-observation/implement_plan.md) 9658 bytes, [관측 계약](../plans/P2-resources/P2.1-resource-observation/OBSERVATION-CONTRACT.md) 8060 bytes. 원문 L19~34 동일 디렉터리로 그대로 이동, 재결합 EXACT. 체크리스트/시험/권리/제한 보존. 최신 CI 원격 확인.

## 2026-12-16 P0.8 계획 목표·수용 분할
입력 21973b5984c349fe70efe109844805d7d3347441, 정책 정합화 후 본문 16392 bytes, [대표](../plans/P0.8-phase-closure/implement_plan.md) 13885 bytes, [목표·수용](../plans/P0.8-phase-closure/PHASE-GOALS-AND-ACCEPTANCE.md) 3061 bytes. 이동 구간 그대로 재결합 EXACT(정책 정합화 후 기준), 변경 전 원문 고정 SHA 보존. 체크리스트 16개(기존 15+신규 -5.9).

## 2026-12-16 정책 반영 중 상세 분할
기준 e89c2aca4022d823c0d47a4a6ef372b98ac332c3, 동일 디렉터리 원문 이동·정책 조정 후 재결합 EXACT.
- [공통 경계](../plans/P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md) 13304 bytes, [교차 의존](../plans/P0.8-phase-closure/CROSS-PHASE-BOUNDARIES.md) 5066 bytes, 원문 17766 bytes 재결합 EXACT.

## 2026-12-16 P2.2 계획 상세 분리
[대표](../plans/P2-resources/P2.2-memory-policy/implement_plan.md) 11220 bytes, [상세](../plans/P2-resources/P2.2-memory-policy/MEMORY-POLICY-CONTRACT.md) 16248 bytes. 처음부터 계약/실행 계획 분리, 원문 이동 또는 삭제 없음. P0.8 로그/상위 문서는 16 KiB 기준 확인.

## 2026-12-16 P2.3 상세 분리 및 로그 전환
[대표](../plans/P2-resources/P2.3-ple-storage/implement_plan.md) 11531 bytes, [PLE/저장소](../plans/P2-resources/P2.3-ple-storage/PLE-STORAGE-CONTRACT.md) 13379 bytes, [예약/반환](../plans/P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md) 13197 bytes. 처음부터 분리 작성, 원문 삭제 없음. [로그 01](SESSION-LOG-P0.8-01.md) 16,098 bytes 원본문 유지 + 다음 링크, [로그 02](SESSION-LOG-P0.8-02.md) 1146 bytes. 기준 fea588cb464715d84bc16ccf06b8de503136545e, 기존 이력 01 전체 보존.

## 후속 분할 이력
[문서 크기 이력 01](DOCUMENT-SIZE-HISTORY-01.md) — P0.8-5.4 부분 E~5.7 부분 B 원문 보존(동일 폴더, EXACT).

[문서 크기 이력 02](DOCUMENT-SIZE-HISTORY-02.md) — 기존 P0.8-5.7 부분 C~5.9 부분 A 원문 보존, 입력 1891e3b99fa71bb663d2d50c529243a0273f5252, blob c8856d74cc8d349637bc6bd9911b398609b2aa9c, 원문 83행~EOF, 동일 폴더 상대 링크 및 재결합 EXACT.

[문서 크기 이력 04](DOCUMENT-SIZE-HISTORY-04.md) — 입력 57735e7d200e7d2f41b76958054aa2d8fd838a80, blob 442bd11325558bcec8e7764d04e30b04b16ec53b, 원문 85행~EOF 동일 폴더 분할, 재결합 EXACT.

## 2026-12-18 P1.2 5R-3
[로그 01](SESSION-LOG-P1.2-01.md) 15,804 bytes 원문 그대로 보존, [02](SESSION-LOG-P1.2-02.md)로 신규 기록 전환. [5R-3 판정](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R3-DISPOSITION.md) 독립 문서. 원 Task/체크/근거 유지.

## 2026-12-19 P1.2 종료 문서 정리

[CURRENT 원문](CURRENT-HISTORY-P1.2-CLOSURE.md) 및 [인계 원문](../SESSION-HANDOFF-HISTORY-P1.2-CLOSURE.md) 입력 전체 EXACT 보존. [라우팅 이력 05](TASK-BRANCH-PR-MAP-HISTORY-05.md)에 기존 map `cdb338712e552d981eaec5455f11407bd7e2a14e`(18,208 bytes) L91~137 이동, 원문 유지. [계획 이력 03](../plans/P1-core/P1.2-engine-contract/PLAN-HISTORY-03.md)에 기존 16,261 bytes 문서 상태행 보존, 새 [최종 평가](../plans/P1-core/P1.2-engine-contract/FINAL-EVALUATION.md)/[별도 소스 검토](../evidence/P1.2/2026-12-19-SOURCE-REVIEW.md)로 상세 분리. 기존 Task/ID/권리/FAIL 보존.

2026-12-19 P1.3 착수 문서: [직전 P1.2 최종 CURRENT](CURRENT-HISTORY-P1.2-FINAL.md) blob 7564d03ff3525c48efe14485cff242540c88c53f 및 [최종 인계](../SESSION-HANDOFF-HISTORY-P1.2-FINAL.md) blob b9cb1b0a4947a09a2c2792ee1251dfc5e0847154 입력 103a56670a436a339d0247bfe6af5f758fbdd4b0 원문 EXACT 보존, active pointer 갱신. [착수 판단](../plans/P1-core/P1.3-lane-adapters/START-READINESS.md)/[별도 pin 목록](../plans/P1-core/P1.3-lane-adapters/START-READINESS-SOURCE-PINS.md) 분리, 상위 계획/Task 행 간결 유지.

2026-12-19 P1.4 체크 5 크기 검토: P1.4-core-acceptance/implement_plan.md 19853 B; workflow/TASK-BRANCH-PR-MAP.md 21603 B; spark-ai-platform/IMPLEMENTATION-STATUS.md 19064 B; source-analysis/SA-03-ENGINE-ADAPTERS.md 16625 B; source-analysis/SA-07-REGISTRY-RECIPES.md 17625 B; source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md 17158 B; source-analysis/README.md 19702 B. 32 KiB 초과 변경 Markdown 0, 상세 Phase 종료 근거는 별도 [P1-CLOSURE](../audits/P1-CLOSURE.md), 신규 상세 추가는 분할 파일 우선. 기존 큰 문서/역사 원문은 유지하며 후속 갱신 시 분할 검토; 대규모 이전 정리 Task 무단 재개 없음. 기존 기계 조회 LG-06 JSON/전체 trace는 구조화 원장 예외 및 인덱스에서 조회.

2026-12-19 P1.4 체크 6: 변경 문서 16 KiB 검토: task.md: 16535 B; docs/spark-ai-platform/plans/P1-core/P1.4-core-acceptance/implement_plan.md: 20634 B; docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/MEMORY-POLICY-CONTRACT.md: 16678 B; docs/spark-ai-platform/IMPLEMENTATION-STATUS.md: 19681 B; docs/spark-ai-platform/workflow/TASK-BRANCH-PR-MAP.md: 22279 B; docs/spark-ai-platform/workflow/SESSION-LOG.md: 16740 B. 기존 역사/링크 유지, 32 KiB 초과 없음. 상세 P2 재평가는 별도 [문서](../plans/P2-resources/P1-TO-P2-READINESS.md)로 분리했고 다음 Phase 착수 시 CURRENT/상태/맵의 이전 누적 이력을 분할 검토한다.

2026-12-19 P2.1 착수 준비: Phase 전환으로 최신 포인터/요약/PR 이력/로그 인덱스/인계 5개를 축약하고 원문을 동일 디렉터리의 별도 역사 파일에 exact 보존([P1 종료 입력](https://github.com/kjlee-inlct/spark-ai-platform/tree/63c20c902e263d1190c127bb3590768b971745fa)). CURRENT.md → CURRENT-HISTORY-P1-FINAL.md (blob f0e74fd55789077af09a2fecc6ed5eac545533eb); IMPLEMENTATION-STATUS.md → IMPLEMENTATION-STATUS-HISTORY-P1-FINAL.md (blob 8247848331c5bf307938423ac7b144a14ef101ef); SESSION-LOG.md → SESSION-LOG-HISTORY-P1-FINAL.md (blob d21ca1735f5367eb39103999e15d19556ac9d768); TASK-BRANCH-PR-MAP.md → TASK-BRANCH-PR-MAP-HISTORY-P1-FINAL.md (blob 64ef7c592afe3cb43d03c0409b1adb50a49d6d6d); SESSION-HANDOFF-PROMPT.md → SESSION-HANDOFF-HISTORY-P1-FINAL.md (blob 4ff2ed22d4ab278edce391c94556bc0553e2d860). 원문 링크·기존 정책/예약 유지; >32 KiB 없음. P1.4 20 KiB 및 P2.2 계약 16 KiB 이상 기록은 기존 리뷰 유지.

2026-12-20 P2.1 체크 3 수용 후 크기 검토: 입력 `e917c68be58c74a8c6644eff06b64f50196694e1`, [CI 50504585511](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50504585511) SUCCESS. [대표 계획](../plans/P2-resources/P2.1-resource-observation/implement_plan.md) 18276→12852 bytes, [이력 01](../plans/P2-resources/P2.1-resource-observation/PLAN-HISTORY-01.md) 6169 bytes, 원문 blob `6c2c8662ef952cb466ecfad9351d4c9eb510c74f` L67~86 그대로 이동, 재결합 EXACT, 동일 디렉터리 상대 링크 및 체크리스트 3/5 유지. task.md 16643 bytes 및 크기 등록부 16 KiB 이상 REVIEW 유지(정식 체크리스트/등록부, 32 KiB 미만); 다른 과거 대형 문서 별도 Task 재개 없음. 상세 기록은 체크별 근거/세션 로그에 유지. 제품·시험 변경 없음. 체크 4는 최신 head exact CI 확인 후 재개.

2026-12-20 P2.1 체크 5 수용: 입력 `cdf24cd0d6a8466b87b42c7a87b015487e1e41ea`, CI 50505591647 SUCCESS. 변경 Markdown 16 KiB 검토: task.md: 16693 B; docs/spark-ai-platform/audits/source-analysis/SA-04-RESOURCES-STORAGE.md: 16433 B; docs/spark-ai-platform/audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md: 28998 B; docs/spark-ai-platform/audits/source-analysis/README.md: 20581 B. 기존 정식 체크리스트/SA 이력은 원문 보존, 증거는 별도 [최종 평가](../plans/P2-resources/P2.1-resource-observation/FINAL-EVALUATION.md) 문서로 분리. 32 KiB 초과 변경 Markdown 없음(0건); 등록부 및 16 KiB 이상 문서 다음 갱신 시 REVIEW, 별도 과거 Task 무단 재개 없음.

2026-12-20 P1~P2.2 누적 계승 재평가 (입력 `f61f067ab200bfd890bc53ffa7630b6a1b938364`): [종합](../audits/P1-P2.2-SOURCE-REUSE-REASSESSMENT.md), [P1](../audits/P1-P2.2-SOURCE-REUSE-P1.md), [P2](../audits/P1-P2.2-SOURCE-REUSE-P2.md), [인벤토리](../audits/P1-P2.2-SOURCE-REUSE-INVENTORY.md) 각각 6869/10270/8501/12386 B로 분리. task.md 16854 B 기존 REVIEW 유지, 상세 내용은 분할 파일에 보존; 대표 P2.2 계획 16207 B. 기존 등록부 이력 보존, 32 KiB 초과 신규 문서 없음.

2026-12-20 참고 코드 ADAPT 규약/재평가: 신규 [세부 규약](REFERENCE-REUSE-STANDARD.md) 5881 B, P1/P2 기존 분할 감사 15984/15216 B. 16 KiB 검토: task.md 16912 B. 기존 대형 정식 체크리스트/상태·계획은 링크·요약만 수정, 상세는 분할 감사/규약에 보존; 32 KiB 초과 신규 문서 없음. 별도 과거 Task 재개 없음.

2026-12-20 Alzeo 누적 패치 계약 정합화: 세부 근거는 [분할 상세](../plans/P2-resources/P2.2-memory-policy/CHECK-3-PATCH-CONTRACT-ALIGNMENT.md) 11855 B에 기록. 16 KiB 이상 기존 문서(AUTONOMOUS-DEVELOPMENT, task.md, P2.2 대표 계획·상세 계약)는 요약/링크만 갱신하고 별도 원문 이동 없이 REVIEW 유지. RISK-REGISTER 32884→32900 B: 기존 32 KiB 초과 구조화 위험 원장, 안정 ID/행/검색 경로 보존을 위해 현 checkpoint에서 예외 유지(신규 위험 본문 추가 대신 상세 Task 링크/기존 위험 상태). 다음 정리 시 분할 검토. 제품/시험 코드 변경 없음.

2026-12-21 P2.3 준비: CURRENT 갱신 후보 16,556 bytes에서 원본 종료 본문 15,508 bytes(입력 be3d51d89127201d07f12b0dfba8b05544e43aac, blob ea4b4b607ae6670e2d5ea9818187ace606df438f, 줄 1~42)를 [동일 디렉터리 원문](CURRENT-HISTORY-P2.2-FINAL.md)에 byte exact 보존, [CURRENT](CURRENT.md)는 최신 재개/목차 2,126 bytes로 정리. 기존 상대 링크 유지, git blob 및 원문 bytes 일치 확인.

2026-12-21 P2.3 3-C2: 상세는 [독립 installer 검증](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md)에 분리. 변경 16 KiB 이상 기존 문서 task.md 18691 B, SA-04 18715 B, PLE-STORAGE-CONTRACT 16682 B, RISK-REGISTER 35570 B. 안정 ID·기존 실패·원문·링크 보존, 기존 32 KiB 초과 위험 원장은 구조화 원장 예외 유지(기존 행의 짧은 링크 갱신만, 별도 원문 이동 없음). 다음 정리 시 분할 REVIEW. 대표 P2.3 계획 16161 B로 상세 추가 대신 링크 유지.

2026-12-22 P2.3 3-D1: [HF cache 상세](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md)로 분리. 변경 16 KiB 이상 task.md 18914 B, SA-04 18899 B, PLE-STORAGE-CONTRACT 16922 B, RISK-REGISTER 35660 B; 기존 안정 ID/이력 보존형 원장 예외 및 분할 REVIEW 유지, 신규 상세는 대표 문서에 링크. 기존 DOCUMENT-SIZE-REGISTER도 16 KiB 이상 구조화 이력으로 REVIEW 유지.

2026-12-22 P2.3 3-D2A: [Fetch fallback 상세](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) 분리. 변경 16 KiB 이상 task.md 19149 B, SA-04 19138 B, PLE-STORAGE-CONTRACT 17168 B, RISK-REGISTER 35766 B. 기존 안정 ID/이력 보존형 원장 및 분할 REVIEW 유지, 신규 상세는 링크. 기존 DOCUMENT-SIZE-REGISTER는 구조화 변경 이력으로 REVIEW.

2026-12-22 P2.3 3-D2B1: [상세](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) 분리. 기존 16 KiB 이상 task.md 19505 B, SA-04 19269 B, PLE-STORAGE-CONTRACT 17290 B, RISK-REGISTER 35923 B는 고정 ID/이력 원장으로 분할 REVIEW 유지; 상세 신규 문서는 분리 링크.

2026-12-22 P2.3 3-D2B2: [상세](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 분리. 기존 16 KiB 이상 task.md 19819 B, SA-04 19378 B, PLE-STORAGE-CONTRACT 17479 B, RISK-REGISTER 36062 B는 고정 ID/이력 원장으로 분할 REVIEW 유지; 상세 신규 문서는 분리 링크.

2026-12-22 P2.3 3-D3A: [3-D3A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) 상세 분리. 기존 16 KiB 이상 task.md 20255 B, SA-04-RESOURCES-STORAGE.md 19681 B, PLE-STORAGE-CONTRACT.md 17797 B, RISK-REGISTER.md 36379 B 고정 ID/이력 원장 분할 REVIEW 유지; 신규 상세 문서 분리 링크.

2026-12-26 P2.3 3-D3B1: [3-D3B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) 상세 분리. 기존 16 KiB 이상 task.md 20595 B, SA-04-RESOURCES-STORAGE.md 20008 B, PLE-STORAGE-CONTRACT.md 18118 B, RISK-REGISTER.md 36796 B 고정 ID/이력 원장 분할 REVIEW 유지; 신규 상세 문서 분리 링크.

2026-12-26 P2.3 3-D3B2/C, 4/5 상세는 독립 체크 파일에 분리, 기존 고정 ID 장문 원장은 링크 요약만 추가. [대표 계획](../plans/P2-resources/P2.3-ple-storage/implement_plan.md).

2026-12-26 [D-P23-08/10 상세 분리](../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md): 원본/새 provenance·시험·차단 조건을 별도 체크 문서에 기록. 기존 장문 원장은 링크 요약만 갱신.

2026-12-26 [3-E 잔여 경계 RED](../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) 상세만 분리, 기존 원장 요약 갱신.

2026-12-27 [3-E](../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) 기존 상세 문서 갱신 및 장문 원장 요약; H3 잔여는 3-F 상세로 다음 단계 분리 예정.

2026-12-27 [3-F](../plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md) H3 상세를 별도 파일로 분리, 기존 원장의 최신 요약 및 관련 감사/계약 연결만 갱신.

2026-12-27 [체크 5-A](../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 기존 상세 파일 갱신, 13개 JSON shard로 의미 원장 분리, 기존 상위 장문 원장은 최신 짧은 링크 갱신.

2026-12-27 P2.3 [수용 범위 처분](../plans/P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md), [최종 평가](../plans/P2-resources/P2.3-ple-storage/FINAL-EVALUATION.md) 상세 분리 및 상위 요약 갱신, 기존 역사 증거 보존.

2026-12-28 GOV-03: 신규 [융합 수용 규약](PHASE-FUSION-ACCEPTANCE.md)과 [P1/P2 초기 재점검](../audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md)에 상세 분리. 변경 기존 대형 문서 task.md 19,219 B, AUTONOMOUS-DEVELOPMENT.md 18,438 B는 정식 체크리스트/공통 평가 표에 짧은 링크만 추가, 안정 경로와 과거 원문 유지하며 별도 분할 검토 대상. 본 Task에서 기존 대형 문서 전체 재작성하지 않음.

2026-12-28 GOV-04 전수 조사: 입력 P3.1 플랫폼/Agent Markdown 584개 중 16 KiB 이상 34개, 32 KiB 이상 1개(RISK-REGISTER 40,405 B). 88 stable rows/헤더 유지, [상세 이력](../audits/RISK-REGISTER-HISTORY-01.md) 분리 및 exact 재결합 확인. 기존 대형 ID/이력/계약 문서에 대해 단계적 검토 유지; 16 KiB 이상은 검토 기준, 무조건 분할/삭제 아님. [감사](../audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md).

## 2027-01-01 P1.5 CURRENT 이력 분할

입력 `feat/p1.5-native-fusion` head `596a3cb261404a49ce464bbedb6a7a00b18be676`, CURRENT blob `6e1771fd4507b71bc4571859fc7464897ee43768`, 32,752 bytes L1–180. 이전 최신 세 단락 L1–6은 대표 CURRENT에 유지하고, L7–180 원문 31,689 bytes를 동일 디렉터리의 [최근](CURRENT-HISTORY-P1.5-LATE.md) 13,184 bytes, [초기](CURRENT-HISTORY-P1.5-EARLY.md) 12,468 bytes, [착수·GOV](CURRENT-HISTORY-P1.5-START.md) 6,037 bytes에 연속 구간으로 이동했다. 각 파일의 이동 원문부터 종료 표식 직전까지 결합해 입력 L7–180과 byte exact 확인, 기존 상대 링크 기준·과거 실패/미실행/차단 이력 보존. CURRENT는 최신 재개 커서와 링크로 2,424 bytes. 분할 포함 제품 `3f993010` CI 53115691053 필수 37/37 SUCCESS·선택 2 SKIPPED; 본 증거 head CI 별도; P1.5 1/5 Draft/체크 2/3/4 [ ]·P8/P9 NOT_RUN 상태를 분할로 변경하지 않는다.
