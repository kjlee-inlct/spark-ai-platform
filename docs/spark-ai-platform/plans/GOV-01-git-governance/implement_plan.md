# GOV-01 — Git governance and task routing

Status: DONE. Dependency: P0.1. Scope: SOURCE_ONLY; 문서 및 사용자 승인 CI 재구성.
Branch: docs/git-workflow-policy. PR: #1 (MERGED). Target: integration (develop).

- [x] Define dynamic branch selection, commit/PR policy and template (commit 53545d8c6ef1def7a8ad6d646fd200243a90656c).
- [x] Verify task routing map, checklist, resume cursor, Korean messages and documentation standard in resulting remote commit.
- [x] Inspect exact PR head CI and review; address blockers.
- [x] 상시 위임 및 모든 필수 게이트 충족 시 자동 Merge; verify integration ref.
- [x] Record merged SHA and advance CURRENT to P0.2.

No runtime operations, no server-side protection changes. If review/CI/scope gate missing, leave PR open and record blockers. P0.2 branch created only after GOV-01 integrated.

- [x] 경량 platform-ci 및 정책 검사 회귀시험 통과, 기존 CI 적용 범위 확인.

- 일반 Merge 조건: 경량 platform-ci 및 변경 관련 검토/시험. 전체 CPU 회귀와 운영 인증은 별도 수용이며 이 PR의 필수 요소가 아니다.

검증 근거: platform-ci run 48741143690 SUCCESS, PR #1 MERGED, 통합 SHA 8d47e5e271bc4320606a4761ff4a74f232974ce3. 전체 CPU 및 운영 인증은 별도 검증. P0.2 체크포인트에서 기록.
