# 영구 문서 크기 관리 현황

상태: ACTIVE / SOURCE_ONLY. 사용자 지시 2026-12-13. [문서 규약 12절](DOCUMENTATION-STANDARD.md), [CURRENT](CURRENT.md). 입력 3c74302f94abc302a03861528e926f242e64ba63, recursive tree에서 신규 플랫폼 Markdown 88개 관측(truncated=false). UTF-8 byte 기준이며 변경 예정 파일의 최종 크기는 원격 검증 후 갱신한다.

## 이번 정리
EXTERNAL-SOURCE-AUDIT.md (19,532), CURRENT.md (24,868), SESSION-LOG.md (48,731), IMPLEMENTATION-STATUS.md (35,684): 기존 본문을 연속 구간으로 분할하여 원문 보존; 대표 경로는 인덱스/최신 요약. 기존 상대 경로 유지, 분할 전 본문 정확 재결합 확인. 실제 신규 CI/원격 검증은 후속 체크포인트.

## 기존 대형 문서 정리 대기
아래는 입력 tree에서 관측한 기존 문서 크기이며 이번 변경에서 역사적 Task 완료를 변경하지 않는다. 32 KiB 초과를 우선하고 16 KiB 이상은 다음 갱신 시 구조 검토. 표 형식 등록부는 ID/행 보존 및 검색성에 따라 예외 또는 분할 검토.

| 문서 | 입력 bytes | 정리 방향 | 상태 |
|---|---:|---|---|
| [SA-01](../audits/source-analysis/SA-01-INSTALL-UPDATE.md) | 120881 | 6개 주제별 상세, 대표 5192 bytes | SPLIT / CI 49005227227 SUCCESS |
| [CI-BASELINE](../audits/CI-BASELINE.md) | 36843 | 5개 주제별 상세, 대표 7712 bytes | SPLIT / CI 49005394155 SUCCESS |
| [SA 인덱스](../audits/source-analysis/README.md) | 35664 | 5개 이력 파일, 대표 6015 bytes | SPLIT / CI 49005677466 SUCCESS |
| [SA-02](../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md) | 33046 | 4개 주제별 상세, 대표 4496 bytes | SPLIT / 신규 CI 대기 |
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
