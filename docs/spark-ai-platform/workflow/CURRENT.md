# Current resume pointer

- Project: Spark AI Platform
- Integration branch (initial role): develop
- Active task branch: docs/git-workflow-policy for GOV-01; P0.2 reserved docs/p0.2-source-inventory (not created)
- Active task PR: #1 for GOV-01; NONE for P0.2
- Governance change: GOV-01, docs/git-workflow-policy, PR #1 OPEN (last observed); resolve before P0.2 starts
- Immutable base: d4d82c196e378133670f1c8825537845974c0ce5
- Last verified prior checkpoint: 059210eaee4416219bcc1a9cc4c688d24e87c014 (상시 위임 및 문서 규약)
- Scope: SOURCE_ONLY
- Active task: GOV-01 (IN_PROGRESS, policy PR pending); P0.2 queued, no inventory evidence yet
- Plan: [GOV-01](../plans/GOV-01-git-governance/implement_plan.md); next [P0.2](../plans/P0.2-inventory/implement_plan.md)
- Checklist: [task.md](../../../task.md)
- Next exact action: verify PR #1 review/CI and merge automatically when all gates pass under standing SOURCE_ONLY delegation; after integration, retrieve selected P0.2 task branch recursive tree, verify completeness, enumerate tracked blobs/gitlinks with SHA and categories; produce file-level inventory and reuse/refactor classification with REVIEW for unresolved files. Separately verify historical refs/tags/LFS using local git if available; record connector limitation otherwise.
- Blockers: full ref parity and local fsck not verified; baseline CI not run; external code license audit incomplete. No hardware approval.
- Do not merge existing diverged branches or modify upstream code during this audit.

This document is a resume cursor, not a moving HEAD declaration. A commit cannot contain its own SHA; record prior verified checkpoint and verify current HEAD at entry. See [session log](SESSION-LOG.md).

Routing: [TASK-BRANCH-PR-MAP.md](TASK-BRANCH-PR-MAP.md).

상시 위임: 정상 Task 브랜치·커밋·PR·조건 충족 Merge 자동 수행. 한국어 메시지 및 [문서 규약](DOCUMENTATION-STANDARD.md) 적용.

GOV-01: CI 범위 재구성, 실제 최신 platform-ci 결과 확인 후 조건 충족 Merge. 기존 전체 회귀 제외는 정책에 따른다.

사용자 정책 정정: 전체 CPU 회귀 및 운영 인증은 일반 Merge 필수 요소가 아님. 이전 Head 89426b9057ead27b08fc3f1a879433ac2c864714의 platform-ci PASS(run 48732644580) 확인; 정책 변경 이후 최신 Head의 필수 검사 및 검토 확인 필요.
