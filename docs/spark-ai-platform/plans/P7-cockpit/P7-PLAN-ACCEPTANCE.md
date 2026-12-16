# P7 — P0.8-5.7 계획 수용 및 P9 추적

계획 범위 수용 / P7 및 4 child 실제 TODO. 입력 0b477dca6d542faa8de6a8dd29cf722c6010189a, PR #9 Draft, platform-ci 49799595559 SUCCESS. [상위](implement_plan.md), [공통 규칙](../P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 제품/fixture/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 1. 4/4 child 및 의존
| Child / 선행 | 계획 / 계약 | 실제 |
|---|---|---|
| P7.1 / P6 | [Control API](P7.1-control-api/implement_plan.md), [계약](P7.1-control-api/CONTROL-API-CONTRACT.md) | TODO |
| P7.2 / P7.1 | [Cockpit](P7.2-cockpit/implement_plan.md), [계약](P7.2-cockpit/COCKPIT-VIEW-CONTRACT.md) | TODO |
| P7.3 / P7.2 | [CLI/Profile](P7.3-cli-profiles/implement_plan.md), [계약](P7.3-cli-profiles/CLI-PROFILE-CONTRACT.md) | TODO |
| P7.4 / P7.3 | [통합 수용](P7.4-ui-acceptance/implement_plan.md) | TODO |
P6 actual SOURCE_VERIFIED/통합 CI/READY → P7.1→7.2→7.3→7.4→P8 READY. Existing reserved branches/PR routing, no actual child branch created. P7 umbrella no separate PR.

## 2. 원 76 + CA14 = 90 시험 그룹
고정 input child plan blobs CT a13846d0e42807cfc4b14db573328dfd522838bd / UI 053710357cd69917e6579c250fa6b789b3c7d3a1 / CL 29cc0c81faa38c86368338ebbc8cdb9a329196a3. 원 ID/순서/고유성 76/76 정적 대조. Original conditions and minimum representative checks remain in exact child plans. Below is ID/owner/destination index, not test results.
| ID | 책임 | P9 목적지 |
|---|---|---|
| CT-01 | P7.1 | P9.1/2 |
| CT-02 | P7.1 | P9.1/2 |
| CT-03 | P7.1 | P9.1/2 |
| CT-04 | P7.1 | P9.1/2 |
| CT-05 | P7.1 | P9.1/2 |
| CT-06 | P7.1 | P9.1/2 |
| CT-07 | P7.1 | P9.1/2 |
| CT-08 | P7.1 | P9.1/2 |
| CT-09 | P7.1 | P9.1/2 |
| CT-10 | P7.1 | P9.1/2 |
| CT-11 | P7.1 | P9.1/2 |
| CT-12 | P7.1 | P9.1/2 |
| CT-13 | P7.1 | P9.1/2 |
| CT-14 | P7.1 | P9.1/2 |
| CT-15 | P7.1 | P9.1/2 |
| CT-16 | P7.1 | P9.1/2 |
| CT-17 | P7.1 | P9.1/2 |
| CT-18 | P7.1 | P9.1/2 |
| CT-19 | P7.1 | P9.1/2 |
| CT-20 | P7.1 | P9.1/2 |
| CT-21 | P7.1 | P9.1/2 |
| CT-22 | P7.1 | P9.1/2 |
| CT-23 | P7.1 | P9.1/2 |
| CT-24 | P7.1 | P9.1/2 |
| UI-01 | P7.2 | P9.1/2 |
| UI-02 | P7.2 | P9.1/2 |
| UI-03 | P7.2 | P9.1/2 |
| UI-04 | P7.2 | P9.1/2 |
| UI-05 | P7.2 | P9.1/2 |
| UI-06 | P7.2 | P9.1/2 |
| UI-07 | P7.2 | P9.1/2 |
| UI-08 | P7.2 | P9.1/2 |
| UI-09 | P7.2 | P9.1/2 |
| UI-10 | P7.2 | P9.1/2 |
| UI-11 | P7.2 | P9.1/2 |
| UI-12 | P7.2 | P9.1/2 |
| UI-13 | P7.2 | P9.1/2 |
| UI-14 | P7.2 | P9.1/2 |
| UI-15 | P7.2 | P9.1/2 |
| UI-16 | P7.2 | P9.1/2 |
| UI-17 | P7.2 | P9.1/2 |
| UI-18 | P7.2 | P9.1/2 |
| UI-19 | P7.2 | P9.1/2 |
| UI-20 | P7.2 | P9.1/2 |
| UI-21 | P7.2 | P9.1/2 |
| UI-22 | P7.2 | P9.1/2 |
| UI-23 | P7.2 | P9.1/2 |
| UI-24 | P7.2 | P9.1/2 |
| UI-25 | P7.2 | P9.1/2 |
| UI-26 | P7.2 | P9.1/2 |
| CL-01 | P7.3 | P9.1/2 |
| CL-02 | P7.3 | P9.1/2 |
| CL-03 | P7.3 | P9.1/2 |
| CL-04 | P7.3 | P9.1/2 |
| CL-05 | P7.3 | P9.1/2 |
| CL-06 | P7.3 | P9.1/2 |
| CL-07 | P7.3 | P9.1/2 |
| CL-08 | P7.3 | P9.1/2 |
| CL-09 | P7.3 | P9.1/2 |
| CL-10 | P7.3 | P9.1/2 |
| CL-11 | P7.3 | P9.1/2 |
| CL-12 | P7.3 | P9.1/2 |
| CL-13 | P7.3 | P9.1/2 |
| CL-14 | P7.3 | P9.1/2 |
| CL-15 | P7.3 | P9.1/2 |
| CL-16 | P7.3 | P9.1/2 |
| CL-17 | P7.3 | P9.1/2 |
| CL-18 | P7.3 | P9.1/2 |
| CL-19 | P7.3 | P9.1/2 |
| CL-20 | P7.3 | P9.1/2 |
| CL-21 | P7.3 | P9.1/2 |
| CL-22 | P7.3 | P9.1/2 |
| CL-23 | P7.3 | P9.1/2 |
| CL-24 | P7.3 | P9.1/2 |
| CL-25 | P7.3 | P9.1/2 |
| CL-26 | P7.3 | P9.1/2 |
| CA-01 | P7.4 | P9.2 |
| CA-02 | P7.4 | P9.2 |
| CA-03 | P7.4 | P9.2 |
| CA-04 | P7.4 | P9.2 |
| CA-05 | P7.4 | P9.2 |
| CA-06 | P7.4 | P9.2 |
| CA-07 | P7.4 | P9.2 |
| CA-08 | P7.4 | P9.2 |
| CA-09 | P7.4 | P9.2 |
| CA-10 | P7.4 | P9.2 |
| CA-11 | P7.4 | P9.2 |
| CA-12 | P7.4 | P9.2 |
| CA-13 | P7.4 | P9.2 |
| CA-14 | P7.4 | P9.2 |
P9.3 approved actual ingress/auth/relay/client/runtime: CT03~10/15/18~22, UI03/05~07/14~21/24, CL02~04/09~12/20~25, CA02~03/06~10/13. P9.4 stream/concurrency/stability: CT09/17~20, UI12~17/20/22~23, CL10~11/22~23, CA07~10/13. P9.5 config/session/peer/migration/recovery: CT06/10/18/22~23, UI15~17/20/24~25, CL17~23/26, CA03/07~08/11~14. P9.6 all evidence and affected reruns. All remain NOT_RUN; exact variants/commands/approval at -5.9/-6 and actual implementation. Mandatory core auth/role/CSRF/authority/state/error and negative/legacy representatives plus CA14 not deferred. Manifest ID+variant+destination+exact SHA/command/env/selector/count/rc/expected/actual/scope/approval/rights/reason. No PASS from skip/fake/plan alone.

## 3. 교차 계약
| 경계 | 대조 |
|---|---|
| P1/P5→P7 | typed immutable recipe/model/artifact/catalog/alias and provenance; exact expected revision, unavailable not empty |
| P2/P3/P4→P7 | P2 observation/UMA/headroom and release; P3 journal/generation/lease/receipt/sole lifecycle; P4 route status and management realm separation |
| P6→P7 | scoped redacted immutable evidence/report/attempt and proposal-only, no raw logs, auto bench/agent resume or activate |
| P7.1→7.2/3 | shared typed read/intent, role/scope/session-bound CSRF, CLI explicit management credential, no alternate authority |
| P7.2↔7.3 | UI/CLI state/error/receipt parity; presentation/role/install/runtime mode independent, server journey, legacy parity and partial reconcile |
| P7→P8 | exact component manifest/base/diff/rights/approval, config provenance and per-target receipt, session migration/revocation, no implicit install/restart/delete/rollback; explicit ownership and dry-run |
| P7→P9 | 90-group manifest, 20 risk IDs and rights, exact scope/variant/evidence; actual TLS/relay/browser/remote/stability/recovery separately approved |
P8 plan starts -5.8; actual P8 READY only after P7 source acceptance and integrated CI. CLI name/exit and profile labels/config precedence are proposed, confirm compatibility before adoption. Enterprise excluded, Full/Custom cannot bypass, Manual exclusive default. No new API signature or effects approved.

## 4. 위험/권리 및 계획 수용
[20 위험 추적](P7-RISK-TRACE.md), [F10](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [보존](../../workflow/UPSTREAM-ARCHIVE-STATUS.md). Original R04/I02/D03/D05/B05/B06/B08 and G1/G2/G4/G5/G6/G8. B05/B06/B08 BLOCKED, no new copy/dependency/asset adoption. R-03 G7/restore UNKNOWN, P5 YAML restrictions and P6 data/provider gates remain. All 20 risk IDs original REVIEW/NOT_RUN including SA09-F08 shared P6, SA09-F07 shared P8.
4/4 independent plans, 76+14 groups, 20/20 risks and rights, P8 exact proposed manifest and recovery handoff. P0.8-5.7 DONE(계획), P0.8 11/16; next -5.8 P8.1 Installer [P8 상위](../P8-release/implement_plan.md). Input CI SUCCESS; new head CI verify before next checkpoint. -5.9/-6/-7/-8 recheck retained. Actual P1 blocked until P0.8 accepted/integrated.
