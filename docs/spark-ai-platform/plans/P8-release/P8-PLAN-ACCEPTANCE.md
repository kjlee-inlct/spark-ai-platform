# P8 — P0.8-5.8 계획 수용 및 P9 추적

계획 범위 수용 / 실제 P8 및 4 child TODO. 입력 47ba24b07f58986c27417e4fd1489033d458bd88, PR #9 Draft, platform-ci 49819969538 SUCCESS. [상위](implement_plan.md), [공통 규칙](../P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P9](../P9-validation/implement_plan.md). 제품/fixture/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

| Child / 선행 | 계획 / 계약 | 실제 |
|---|---|---|
| P8.1 / P7 | [Installer](P8.1-installer/implement_plan.md), [계약](P8.1-installer/INSTALL-MIGRATION-CONTRACT.md) | TODO |
| P8.2 / P8.1 | [Backup](P8.2-backup-recovery/implement_plan.md), [계약](P8.2-backup-recovery/BACKUP-RECOVERY-CONTRACT.md) | TODO |
| P8.3 / P8.2 | [Hardware preparation](P8.3-hardware-acceptance/implement_plan.md), [절차](P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md) | TODO |
| P8.4 / P8.3 | [Release readiness](P8.4-release-readiness/implement_plan.md) | TODO |
P7 actual SOURCE_VERIFIED/통합 CI/READY → P8.1→8.2→8.3→8.4→P9.1. P8 umbrella no separate PR.

## 원 76 + RA18 = 94 계획 그룹
IN/BR/HW original ID/order 76/76 from exact child blobs 52276c3d1900cb51731a827564a39bb11750af53 / e9e1726ceaddb903b43685f380317783b0c6f03a / 20acde766c2e8e642fa194b16420af858c95a0e0. Original conditions remain in child plans. IN/BR full synthetic P9.1/2 and applicable real install/recovery P9.5; HW original actual route kept, preparation schema/negative also P9.1/2. All groups P9.6 evidence; exact variants at -5.9/-6.
| ID | 책임 | P9 주요 목적지 |
|---|---|---|
| IN-01 | P8.1 | P9.1/2/5 |
| IN-02 | P8.1 | P9.1/2/5 |
| IN-03 | P8.1 | P9.1/2/5 |
| IN-04 | P8.1 | P9.1/2/5 |
| IN-05 | P8.1 | P9.1/2/5 |
| IN-06 | P8.1 | P9.1/2/5 |
| IN-07 | P8.1 | P9.1/2/5 |
| IN-08 | P8.1 | P9.1/2/5 |
| IN-09 | P8.1 | P9.1/2/5 |
| IN-10 | P8.1 | P9.1/2/5 |
| IN-11 | P8.1 | P9.1/2/5 |
| IN-12 | P8.1 | P9.1/2/5 |
| IN-13 | P8.1 | P9.1/2/5 |
| IN-14 | P8.1 | P9.1/2/5 |
| IN-15 | P8.1 | P9.1/2/5 |
| IN-16 | P8.1 | P9.1/2/5 |
| IN-17 | P8.1 | P9.1/2/5 |
| IN-18 | P8.1 | P9.1/2/5 |
| IN-19 | P8.1 | P9.1/2/5 |
| IN-20 | P8.1 | P9.1/2/5 |
| IN-21 | P8.1 | P9.1/2/5 |
| IN-22 | P8.1 | P9.1/2/5 |
| IN-23 | P8.1 | P9.1/2/5 |
| IN-24 | P8.1 | P9.1/2/5 |
| IN-25 | P8.1 | P9.1/2/5 |
| IN-26 | P8.1 | P9.1/2/5 |
| IN-27 | P8.1 | P9.1/2/5 |
| IN-28 | P8.1 | P9.1/2/5 |
| BR-01 | P8.2 | P9.1/2/5 |
| BR-02 | P8.2 | P9.1/2/5 |
| BR-03 | P8.2 | P9.1/2/5 |
| BR-04 | P8.2 | P9.1/2/5 |
| BR-05 | P8.2 | P9.1/2/5 |
| BR-06 | P8.2 | P9.1/2/5 |
| BR-07 | P8.2 | P9.1/2/5 |
| BR-08 | P8.2 | P9.1/2/5 |
| BR-09 | P8.2 | P9.1/2/5 |
| BR-10 | P8.2 | P9.1/2/5 |
| BR-11 | P8.2 | P9.1/2/5 |
| BR-12 | P8.2 | P9.1/2/5 |
| BR-13 | P8.2 | P9.1/2/5 |
| BR-14 | P8.2 | P9.1/2/5 |
| BR-15 | P8.2 | P9.1/2/5 |
| BR-16 | P8.2 | P9.1/2/5 |
| BR-17 | P8.2 | P9.1/2/5 |
| BR-18 | P8.2 | P9.1/2/5 |
| BR-19 | P8.2 | P9.1/2/5 |
| BR-20 | P8.2 | P9.1/2/5 |
| BR-21 | P8.2 | P9.1/2/5 |
| BR-22 | P8.2 | P9.1/2/5 |
| BR-23 | P8.2 | P9.1/2/5 |
| BR-24 | P8.2 | P9.1/2/5 |
| BR-25 | P8.2 | P9.1/2/5 |
| BR-26 | P8.2 | P9.1/2/5 |
| BR-27 | P8.2 | P9.1/2/5 |
| BR-28 | P8.2 | P9.1/2/5 |
| HW-01 | P8.3 | P9.3/6 |
| HW-02 | P8.3 | P9.3 |
| HW-03 | P8.3 | P9.3/5 |
| HW-04 | P8.3 | P9.3/4/5 |
| HW-05 | P8.3 | P9.3/4 |
| HW-06 | P8.3 | P9.3 |
| HW-07 | P8.3 | P9.5 |
| HW-08 | P8.3 | P9.5 |
| HW-09 | P8.3 | P9.3 |
| HW-10 | P8.3 | P9.3/4 |
| HW-11 | P8.3 | P9.3/4 |
| HW-12 | P8.3 | P9.3 |
| HW-13 | P8.3 | P9.4 |
| HW-14 | P8.3 | P9.4 |
| HW-15 | P8.3 | P9.4 |
| HW-16 | P8.3 | P9.4 |
| HW-17 | P8.3 | P9.3/5 |
| HW-18 | P8.3 | P9.5 |
| HW-19 | P8.3 | P9.6 |
| HW-20 | P8.3 | P9.6 |
| RA-01 | P8.4 | P9.6 |
| RA-02 | P8.4 | P9.2/6 |
| RA-03 | P8.4 | P9.6 |
| RA-04 | P8.4 | P9.5/6 |
| RA-05 | P8.4 | P9.1/2/6 |
| RA-06 | P8.4 | P9.2/6 |
| RA-07 | P8.4 | P9.5 |
| RA-08 | P8.4 | P9.5 |
| RA-09 | P8.4 | P9.3/5 |
| RA-10 | P8.4 | P9.3/4/5 |
| RA-11 | P8.4 | P9.1~6 |
| RA-12 | P8.4 | P9.1~6 |
| RA-13 | P8.4 | P9.6 |
| RA-14 | P8.4 | P9.5/6 |
| RA-15 | P8.4 | P9.2/5 |
| RA-16 | P8.4 | P9.1/6 |
| RA-17 | P8.4 | P9.6 |
| RA-18 | P8.4 | P9.6 |

## 교차 계약 및 계획 판정
- P7→P8 exact immutable component manifest, config provenance, credentials/revoke and per-target receipt; no alternate mutation authority.
- P8.1→8.2 plan/approval/lease/journal, prior generation, protected ownership and recovery separate; no hidden stage effect or name-based deletion.
- P8.2→8.3 verified backup/isolated restore distinct, exact target identity, limits/abort and positive terminal/release proof.
- P8.3→8.4 HW20 trial preparation, actual approval/limits not assumed; source sync/release/device update independent.
- P8→P9 94 groups and original variants, actual install/recovery/hardware/performance separately approved; evidence SHA/tree/digest, environment/command/rc/count/expected/actual, approval, rights, reason and retention. Mandatory child safety/negative/contract and CI remain. P9.6 certification/release approval separate.

[45 위험 추적](P8-RISK-TRACE.md), [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [보존](../../workflow/UPSTREAM-ARCHIVE-STATUS.md). Original 45/45 REVIEW/NOT_RUN, F01/F11/F12 union preserved, B01/B03/B08 BLOCKED and R-03 G7/restore UNKNOWN. P8 4/4 plan, 94 groups, P0.8-5.8 DONE(계획), P0.8 12/16. Next -5.9 six detailed P9 plans. -6/-7/-8 source trace, full reconciliation and final evaluation remain. New head CI verify before next checkpoint, actual P1 blocked until P0.8 acceptance/integration.
