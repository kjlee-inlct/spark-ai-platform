# P9.6 — 최종 증거·판정 및 릴리스 경계 (계획)

[계획](implement_plan.md), [등록부](../TRANSFER-GROUP-INDEX.md), [ledger 계약](../P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md), [P8 후보 준비](../../P8-release/P8.4-release-readiness/implement_plan.md), [검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). 입력 e8808cf0ccf2a5084af19059b6810781b9f2c32f. SOURCE_ONLY, 실제 구현/검증/승인 NOT_RUN.

## 1. Evidence identity
| 기록 | 필수 필드 |
|---|---|
| candidate | source commit/tree/base, artifact digest, component pins/rights, build recipe/toolchain/lock, config/profile, known-good/recovery generation |
| expected inventory | owner_task:original_group_id, variant_id/spec revision, source/contract/risk/rights, destinations, expected assertions, required/optional |
| observed evidence | attempt, exact SHA/tree, artifact/config/fixture/environment digest, host/engine identity, approval scope, command/selector/timeout/count/rc/assertions, evidence hash and restricted locator |
| impact | old/new candidate, changed paths/contracts/requirements, direct/transitive affected variants, invalidation/new attempts, historical failures, reviewer |
| decision | exact candidate/inventory revision, accepted/excluded features/platforms, required failures/unknown/blocked/not-run, rights/risks, rollback, review/owner/next action |
| release authorization | separate operator decision, candidate/artifacts/target/effects/validity/stop/recovery and result receipt |

Canonical strict manifest digest binds stable fields; raw evidence stays in approved storage, Git holds redacted refs/hashes. Separate source, artifact, installed and runtime identity. Rebuild with different digest is a new candidate even if source unchanged. No secrets/private archive locators/customer data.

## 2. Final routing
16 명시 major P9.6 원 그룹: P8.3:HW-01, P8.3:HW-19, P8.3:HW-20, P8.4:RA-01, P8.4:RA-02, P8.4:RA-03, P8.4:RA-04, P8.4:RA-05, P8.4:RA-06, P8.4:RA-11, P8.4:RA-12, P8.4:RA-13, P8.4:RA-14, P8.4:RA-16, P8.4:RA-17, P8.4:RA-18. 전체 572 original groups는 major route와 별도로 final disposition 필수; final aggregator가 다른 단계의 승인 없는 시험을 실행하지 않는다. 기존 P9 자체 110(VL16/IV22/GV22/PV24/RV26) 및 FV24 별도. 보충 variant/destination과 원 조건의 의미적 완전성은 -6/-7 전수 대조.

## 3. Invalidation and correction
Freeze candidate. Compare source/tree/artifact, tests/fixture/config, runner/toolchain, hardware/engine, permissions. Direct/transitive affected conditions including negative/safety reopen. Unknown impact expands retest or blocks. Prior PASS historical only; obtain required exact evidence. Original FAIL immutable; new correction and attempt references, no retry-until-green or after-the-fact threshold edits. Owned reviewed non-force correction PR, mandatory CI and relevant approved reruns; no relabeling failures optional.

## 4. Decision
| 층 | 충족 조건 | 불충족 |
|---|---|---|
| source acceptance | mandatory policy/minimum tests/review/transfer ledger | CHANGE_REQUIRED/BLOCKED, not certification |
| verification | applicable required variants, actual exact evidence, regression, no mandatory unresolved failure | FAIL/BLOCKED/NOT_RUN per scope |
| operational | approved actual target/effects, functional/quality/resource/install/recovery evidence, rights/limits | NOT_CERTIFIED for unverified scope |
| release readiness | exact artifact reproducibility/provenance, notice/distribution rights, supported scope/recovery and approved residual limits | BLOCKED |
| release operation | distinct operator approval of target/artifact/effects and executor | no main merge/tag/publish/deploy |

NOT_APPLICABLE needs reviewed original requirement comparison. SKIPPED_BY_POLICY not PASS. Exclusions visible; partial acceptance cannot include blocked features. Mandatory failure/unknown safety or rights cannot be waived by agent. SOURCE_ONLY report may record blocked result without actual acceptance. PR merge not authorization for release.

## 5. Execution and handoff
Read-only evidence collection and validation first; synthetic contract tests isolated, allowlisted, 120s timeout. P9.1~5 execution approvals stay with owner; reruns use approved commands/limits/stop criteria. Report exact candidate/manifest digest/counts/missing or stale receipts, verified scope, risks, correction/retest, rollback and separate release authorization. After merge confirm actual develop SHA/CI/delta; material change triggers reevaluation. Maintenance/source sync does not extend certification. Actual release separately approved. All actual outcomes NOT_RUN, NOT_CERTIFIED at planning time.

## P0.8-7 C9-B 최종 증거 경계
FV synthetic test는 C9-A의 독립 수집/외부 watchdog/owned cleanup 적용. 평가 input SHA/tree와 해당 증거 문서를 포함하는 evidence commit/ref를 분리하여 자기 참조 hash 금지; 실제 통합 SHA/CI와 영향 delta/필요 재시험은 사후 증거로 기록한다. 미래 SHA 예측 또는 인증 자동 승격 금지. pin-watch는 manual 외부 조회/issue write이므로 최종 aggregator 자동 dispatch 금지. [검증](../../P0.8-phase-closure/EXECUTION-VERIFICATION-P9-B.md).
