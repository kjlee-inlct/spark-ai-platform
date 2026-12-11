# P0.2 — Source inventory and history parity

Status: DONE. Dependencies: P0.1, GOV-01. Scope: SOURCE_ONLY unless separate approval.

## Goal
Produce complete tracked-file inventory and separate history verification.

## Read first
Read BASELINE-AUDIT.md, upstream docs/repo-map.md, recursive Git tree at exact SHA.

## Implementation checklist
- [x] Retrieve tree, confirm truncated=false, distinguish blobs, trees and gitlinks; record SHA and counts.
- [x] Create machine-readable inventory for every tracked file, with path, blob SHA, category, proposed KEEP/EXTEND/ADAPT/REFACTOR/REPLACE/DEPRECATE/REVIEW and rationale; distinguish inspected source from path-only inference.
- [x] 소스 분석 인덱스 및 파트별 문서 구조를 등록하고 문서 규약에 연결한다 (문서 구조만 완료, 분석 미완료).
- [x] 소스 분석 체크포인트 (SA-01, SA-02, SA-05): 인벤토리 작성 후 진입점 매핑 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 진입점 및 주요 호출 관계만 검토; 상세 안전 감사는 P0.4.
- [x] Map launch/stop/cleanup and key dependency entry points for P0.4; flag unresolved files REVIEW.
- [x] Compare captured upstream refs/tags, check LFS/submodules and git fsck when local capability exists; record incomplete evidence explicitly.
- [x] Validate inventory completeness against tree (no duplicate/missing paths), commit audit and update checklist.

- [x] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
audits/SOURCE-INVENTORY.md, audits/source-inventory.json, audits/REUSE-REFACTOR-MATRIX.md; local history evidence if available.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
입력 4f28c319bbb99d0d4b53984b3989f6851591208f에서 885 entries, 828 blobs, 57 trees, truncated=false. 경로 기반 초안 및 생성 시 유일성 검사를 수행. [인벤토리](../../audits/SOURCE-INVENTORY.md). 독립 검증, 실제 소스 검토, tag/LFS/fsck 미완료.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

GOV-01 통합 완료: 8d47e5e271bc4320606a4761ff4a74f232974ce3. 예약 브랜치 docs/p0.2-source-inventory. PR #2 Draft; 인벤토리 초안 작성.

파트별 분석은 [통합 인덱스](../../audits/source-analysis/README.md) 및 [문서 규약](../../workflow/DOCUMENTATION-STANDARD.md)에 따른다. P0.2는 실행 진입점 매핑 범위를 우선 검토하며 후속 Task의 상세 감사 범위를 선완료 처리하지 않는다.

2026-12-11: SA-01/02/05에 대표 실제 진입점 부분 검토를 누적했다. 저장 JSON과 원격 tree 재조회 대조 828/828 및 부정 사례 4/4 거부. 전체 매핑, 영구 검증기 및 이력 제한 검토가 남아 체크리스트는 유지한다.

2026-12-11: 영구 검증기 tools/source_inventory.py 및 tests/test_source_inventory.py를 구현하고 platform-ci에 연결했다. 신규 CI 결과 확인 전 검증 완료 체크는 유지한다. Git 이력 및 나머지 실행 경로는 별도 미완료.

2026-12-11: 영구 검증기 포함 platform-ci 48753745357 SUCCESS. 주요 진입점 매핑 범위 완료; 미검토 launcher/helper 내부는 REVIEW로 기록. SA-01/02/05 전체 분석 상태는 IN_PROGRESS (P0.4 후속). 이력 및 분석 마감은 미완료.

2026-12-11 정정: 이력 체크보다 후속 인벤토리 검증을 먼저 수행했다. 순차 실행 지시에 어긋난 순서였으며 기존 성공 근거는 보존한다. 첫 미완료 이력 항목으로 복귀하여 원격 ref/tree 대조와 로컬 접근을 시도했다. [이력 감사](../../audits/GIT-HISTORY-PARITY.md): tags/DNS/LFS/fsck 제한으로 전체 이력 미검증, 체크 유지. 다음 단계로 넘어가지 않는다.

2026-12-11: 첫 미완료 이력 항목의 차단 해소를 위해 격리 CI history-evidence job 및 읽기 전용 감사 도구/회귀시험을 구현했다. 실행 결과 확인 전 이력 체크는 유지한다. 후속 분석 마감으로 넘어가지 않는다.

2026-12-11: 이력 체크 완료 PASS_WITH_LIMITATIONS. 격리 CI 48757178944의 실제 로그에서 fsck rc=0, non-shallow, 기준 조상 확인, upstream 371 refs (3 heads, 192 tags, 176 peeled) 일치, LFS pointer 빈 목록 확인. 최초 migration manifest 및 LFS object/서버 전체 객체 인증은 미확인으로 [이력 감사](../../audits/GIT-HISTORY-PARITY.md)에 보존했다. 다음 첫 미완료 항목은 분석 마감이다.

2026-12-11: [마감 검토](../../audits/P0.2-CLOSURE.md) 완료. 8개 체크리스트 완료, PR 통합 전 IN_PROGRESS 유지. 최종 head CI 및 PR 검토 후 통합한다.

## 2026-12-11 실제 통합 및 종료 정정
PR #2 MERGED 768efaa32344a63d76ee5231b99f5cb569407b6f; PR head 237e767feea0a2e020acc5c161ca634ae877d333, PR CI 48760921302, develop push CI 48762593579 SUCCESS. 8/8 완료, 이력 PASS_WITH_LIMITATIONS. 종료 상태를 PR #2에 포함하지 못한 오류는 GOV-02 정정 PR로 복구한다. 이미 통합된 PR #2를 소급 수정하지 않는다. P0.3에 이전 Task 종료 책임을 전가하지 않는다.
