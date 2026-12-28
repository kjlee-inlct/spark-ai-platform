# P8.4 — 릴리스 후보 준비 및 P9 인계

상태 TODO / P0.8-5.8 부분 D 계획. 입력 47ba24b07f58986c27417e4fd1489033d458bd88, PR #9 Draft, platform-ci 49819969538 SUCCESS(policy SUCCESS, 선택 job 2개 SKIPPED). 실제 선행 P8.3 SOURCE_VERIFIED/통합 CI/READY. 예약 branch docs/p8.4-release-readiness, PR [P8.4] docs: 릴리스 후보 준비 및 P9 인계, base develop. 실제 PR 미생성. SOURCE_ONLY.

## 1. 목표 및 경계
[상위](../implement_plan.md), [P8 수용](../P8-PLAN-ACCEPTANCE.md), [위험 추적](../P8-RISK-TRACE.md), [설치 계약](../P8.1-installer/INSTALL-MIGRATION-CONTRACT.md), [복구 계약](../P8.2-backup-recovery/BACKUP-RECOVERY-CONTRACT.md), [GB10 절차](../P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md), [P9](../../P9-validation/implement_plan.md). P8.4 prepares version-bound candidate evidence and source readiness, not actual release/hardware acceptance. P9.6 final acceptance and separate main/tag/publish approval. No archive upload, external issue, download, build, installation, GPU or operation here.

## 2. 고정 기존 소스 및 분석
| 고정 project source / blob | 관측 및 설계 요구 |
|---|---|
| [platform-ci.yml](https://github.com/kjlee-inlct/spark-ai-platform/blob/47ba24b07f58986c27417e4fd1489033d458bd88/.github/workflows/platform-ci.yml#L1-L25) / 78383a21827adfbb80f7ff2d8d1f5092f2c0a36e | PR/dispatch, policy and restricted credential persistence; exact SHA only |
| [pin-watch.yml](https://github.com/kjlee-inlct/spark-ai-platform/blob/47ba24b07f58986c27417e4fd1489033d458bd88/.github/workflows/pin-watch.yml#L11-L60) / 5df6ad0ffdfc216425f8e158df9962f04c228836 | manual trigger and issue-write authority; separately approved scope |
| [check-pins.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/47ba24b07f58986c27417e4fd1489033d458bd88/tools/check-pins.sh#L137-L161) / 1bef47f017adad9e1d08286224f83a481fbf368e | external credentials and endpoint requests; no live pin checking |
| [test_layout.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/47ba24b07f58986c27417e4fd1489033d458bd88/tests/test_layout.py#L176-L186) / bfa3409f34da9f6624ca4d23babb0ca2863c7728 | moved-folder policy guard; preserve original CI |
| [THIRD-PARTY-LICENSES](https://github.com/kjlee-inlct/spark-ai-platform/blob/47ba24b07f58986c27417e4fd1489033d458bd88/docs/spark-ai-platform/THIRD-PARTY-LICENSES.md#L3-L11) / 7eebcd3365324e7774be99f96ffe7338685227df | unknown distribution rights blocked; author permission report distinct from verified scope |
원본 분석: [SA-01](../../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [SA-02](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA-10](../../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md), [원본 정책](../../../UPSTREAM-POLICY.md), [보존 현황](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md). Project baseline evidence is not upstream origin equivalence. -6/-7 [전수 원본 연결 및 평가](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md) reconciles repo/commit/path/blob/range and detailed analysis. P8.1~3 evidence retained; actual Task reviews delta and updates SA index.

## 3. 실제 Task 예정 산출물 및 순서
- [ ] P8.3 integrated/READY, P1~8 exact source/diff/시험 이관 및 권리 상태 확인.
- [ ] Versioned candidate manifest: source SHA/tree/base, component ID/version/digest, build recipe/toolchain/lock, source/notice/license scope, config/profile/compatibility, prior generation/recovery, approval scope, evidence index and remaining blockers. Immutable digest binds nonvolatile manifest fields; evidence envelope separately records run identity/time. Unknown explicit, no mutable alias as proof.
- [ ] Source acceptance report with mandatory checks, actual result/NOT_RUN/FAIL/TEST_DEFERRED and rollback boundaries. Proposed paths in this Task directory: RELEASE-READINESS.md and RELEASE-EVIDENCE-MANIFEST.json (not created); schema/retention fixed at Task start. Evaluated exact input SHA/tree/base distinct from evidence commit/ref and final integrated SHA/affected reruns; no manifest self-hash cycle. Redacted metadata/opaque approved refs only; raw evidence protected separately.
- [ ] Minimum synthetic manifest validation (proposed tests/contract/test_release_handoff.py): stale SHA, missing variant/rights/approval/ownership/backup/limits, forbidden external write, false PASS rejection; affected legacy representative and exact platform-ci.
- [ ] P9.1~6 original condition transfer, P9 plan evaluation READY/CHANGE_REQUIRED/BLOCKED, integration CI before next branch. P9.6 final release readiness and separate operator approval.

## 4. RA18 준비·수용 검증 (NOT_RUN)
| ID | 준비 조건 | 부정/차단 조건 | P9 목적지 |
|---|---|---|---|
| RA-01 | 정확 후보 SHA/tree/base 및 immutable component manifest; source sync와 release/device 분리 | foreign/mutable/ref drift 차단 | P9.6 |
| RA-02 | 빌드 recipe/toolchain/dependency lock 및 artifact digest, 재현 명세 | 누락/다른 digest 차단 | P9.2/6 |
| RA-03 | 원본 경로·blob·notice 및 third-party/model/image/dataset/UI license와 배포 권리 | unknown/blocked 권리 차단 | P9.6 |
| RA-04 | source archive/복원 증거 및 보존 정책 | private locator 비공개, R-03 미확인 유지 | P9.5/6 |
| RA-05 | CI exact SHA/trigger/required jobs 및 선택 시험 상태 | stale green/skip-as-pass 차단 | P9.1/2/6 |
| RA-06 | credential persistence/권한·외부 endpoint/쓰기 scope | 미승인 pin-watch/issue/upload 없음 | P9.2/6 |
| RA-07 | 설치 Profile 및 호환 matrix, migration preflight와 typed plan | unsupported/unknown/Enterprise 차단 | P9.5 |
| RA-08 | 복구 manifest 및 prior generation/보호 자원 | 백업만으로 복원 인정 금지 | P9.5 |
| RA-09 | runtime/gateway/management/peer/secret 및 serving readiness | wrong identity/부분 상태 차단 | P9.3/5 |
| RA-10 | GB10 trial target/승인/limits/abort/recovery | 실기 미승인/미확정 조건 차단 | P9.3/4/5 |
| RA-11 | 원 시험 group/variant/owner/destination 및 원 조건 | 누락·중복·orphan 차단 | P9.1~6 |
| RA-12 | 실제 result ledger와 evidence identity/rc/count/환경 | fake/plan/미실행 PASS 금지 | P9.1~6 |
| RA-13 | 45 위험과 기존 rights gate, 신규 결함/영향 재검증 | 미해결 필수 위험은 release 차단 | P9.6 |
| RA-14 | 버전 문서·지원 범위·알려진 제한 및 rollback 안내 | 운영 인증 과장/unsupported claim 차단 | P9.5/6 |
| RA-15 | 설치/백업/실기 관련 최소 대표 및 negative 회귀 | 기존 기능/권한 회귀 차단 | P9.2/5 |
| RA-16 | P9 인계 exact integrated SHA 및 계획 READY 평가 | P8 source acceptance와 실제 인증 구분 | P9.1/6 |
| RA-17 | 최종 배포 승인 분리 및 release/tag/publish 보호 | 승인 없는 main merge/tag/deploy 금지 | P9.6 |
| RA-18 | 재현 가능 evidence manifest, retention 및 redaction | secret/private locator 원문 공개 금지 | P9.6 |
RA is a planning group, not execution. RA owner+ID distinct from P2/P5 RA. Contract test invokes actual manifest validation path; missing/duplicate/stale/wrong scope/rights/approval/limits/restore and fake/skip/NOT_RUN-as-PASS negatives. Temporary fixture/report and exact count/rc/selector; no live external write. Proposed minimum command `python3 -m unittest discover -s tests/contract -p 'test_release_handoff.py' -v` (Python 3.12, tempdir/fakes, offline, 120s); exact `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py` per policy when actual Task begins. Required core negative/contract checks not deferred. Full variants, hardware, performance, install/recovery and final evidence to P9.1~6; no invented numerical acceptance threshold; separate authorization.

## 5. 위험·권리·판정
[45 위험](../P8-RISK-TRACE.md), [기능](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [검증](../../../workflow/VERIFICATION-GATES.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). F01/F11/F12 original candidates and blocked B01/B03/B08 unchanged; R-03 G7/restore UNKNOWN. Actual P8 SOURCE_VERIFIED only after mandatory tests and explicit TEST_DEFERRED ledger; no automatic VERIFIED/CERTIFIED. Incomplete mandatory evidence or failed safety checks block source acceptance; missing operator authorization blocks corresponding P9 action. Revert owned Git changes only; actual recovery separately approved. Actual P8.4 TODO, P8 plan 4/4, next -5.9.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

### P0.8-6 원본 변경 후보 직접 추적 (계획)
P08-C04 / R01-DELTA-03/04: RA-02/03/05/06/09/13: 2.4.3→2.5.1 source/binary/arm64·x64 digest/SBOM·rights와 실제 permission/egress/session/rollback 검증 분리, 미확인 후보 제외/차단. bounded wait와 실제 terminal/release assertion 구분, 기존 경량 CI·수동 전체 시험 정책 보존. exact evidence 없으면 release readiness 미수용. [원 차단 및 책임](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [전역 추적](../../../audits/P0.8-GLOBAL-TRACE-REVIEW.md), [원본 갱신 등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md). 기존 원 그룹에 추가 부정/회귀 variant로 보존, 신규 그룹/권리 승인 아님. 실제 실행 NOT_RUN.

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P8-RELEASE.md): 기존 CI/pin/notice/installed receipt와 현재 platform-ci/test_layout 변경 참조 보존·차이 대조. 후보 manifest/SBOM/rights/actual installed identity/backup/evidence, OpenCode 2.4.3 vs 2.5.1. RA18, 94 총 그룹, no main/tag/deploy or pin-watch dispatch; P9.6 separate approval. 실제 TODO, 선행·원 체크박스·수용 조건 불변.

## Phase 융합 수용 직접 연결 (GOV-04)
기존 마지막 종료 평가 체크에 [필수 융합 수용](../../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
