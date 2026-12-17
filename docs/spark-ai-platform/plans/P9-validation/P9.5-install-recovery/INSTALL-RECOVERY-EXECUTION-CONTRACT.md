# P9.5 — 설치·복구 실기 실행 및 증거 계약 (계획)

[계획](implement_plan.md), [P8.1](../../P8-release/P8.1-installer/INSTALL-MIGRATION-CONTRACT.md), [P8.2](../../P8-release/P8.2-backup-recovery/BACKUP-RECOVERY-CONTRACT.md), [P9.3](../P9.3-gb10-engine/GB10-EXECUTION-CONTRACT.md), [등록부](../TRANSFER-GROUP-INDEX.md), [결과 계약](../P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md). SOURCE_ONLY; no real access, backup, removal or restore.

## 1. 원 그룹 이관
[원 그룹](../TRANSFER-GROUPS-P5-P8.md) major route P9.5: P8.1 IN-01~28, P8.2 BR-01~28, P8.3 HW-03/04/07/08/17/18, P8.4 RA-04/07/08/09/10/11/12/14/15 = 71 groups (56+6+9). Not 71 actual variants; applicability/authority per original owner. P8.3/4 shared routes preserve all stages. Other supplemental route prose directly linked:
| Owner | P9.5 보충 경로 |
|---|---|
| [P2](../../P2-resources/P2-PLAN-ACCEPTANCE.md) | PS-03~07, RL-02/04, RA-06/07 |
| [P3](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md) | RJ-02/03/09/10, LM-03/05/06/08/11/12, AQ-11, PT-11, OA-04/07~09 |
| [P4](../../P4-gateway/P4-PLAN-ACCEPTANCE.md) | NG-01/04/08/15/16, OL-14~18, LGW-01/05/15/16, GA-01/03/09~11 |
| [P5](../../P5-registry/P5-PLAN-ACCEPTANCE.md) | IR-04~07/11/17/18, SI-16~19, FA-12~20, RA-06~07/10~13 |
| [P6](../../P6-lab/P6-PLAN-ACCEPTANCE.md) | BM-14/17/20, EV-19/22, AF-14/16/18~20, OP-18~20, LA-11~12 |
| [P7](../../P7-cockpit/P7-PLAN-ACCEPTANCE.md) | CT06/10/18/22~23, UI15~17/20/24~25, CL17~23/26, CA03/07~08/11~14 |
P1 [원 수용](../../P1-core/P1-PLAN-ACCEPTANCE.md) has no explicit P9.5 supplemental list; -6/-7 review applicable child variants. Owner-qualified IDs and exact source retained. LGW optional if adopted/rights only; no PASS from skip. All 572 remain. Actual variants and selectors not fixed by group count.

## 2. Authority and approval
Separate per-operation explicit approval binds actor/host/installation/target scope, exact source/tree/release/artifact/profile and previous generation, plan digest/base/lease, ordered effects/command IDs, backup coverage/exclusions and destination, protected resources/refs, budget (storage/time/timeout/maintenance window), recovery access and expiry. Plan/diff/doctor read-only; stage, install, update, migration, activation, backup copy, isolated restore, live restore, removal, irreversible discard and external fetch distinct. Recheck before each irreversible effect; changed base/digest/owner/refs invalidates approval. P3 single runtime authority, P2 reservation/release, P5 immutable revisions/aliases, P8 transaction. No automatic privilege escalation or host settings. No real action without exact approval and recovery prerequisites. Actual capacities, RPO/RTO and limits TBD/BLOCKED until verified and approved. Independent recovery access/target required; same-device copy only local rollback aid. Prior approved P9.3/4 setup does not authorize full P9.5.

## 3. Stages and expected evidence
| Stage | Required actual evidence / stop condition |
|---|---|
| Read-only preflight | exact candidate and previous release, dirty/untracked/local changes, installed receipt vs clone, owner/refs/mounts/capacity, credentials redacted; unknown blocks mutation |
| Backup | approved scope/category/exclusions, quiescence/lease, independent owned destination/ACL, manifest and per-payload hashes/metadata, verified complete publish, prior backups retained |
| Isolated restore | verify version/digest and payload, safe target/path/link/mount/owner/mode, dependency/compatibility, config transformation and ref graph; no production write or credential revival |
| Fresh install | distinct approved disposable target, pinned/prestaged artifact and minimal privileges, atomic per-file write and journal, exact config/installed receipt and actual readiness |
| Update/migration | exact old generation and base diff, preserve explicit operator/site/no-boot choices, unknown schema blocks; pending unit/stage not actual READY; no silent download/start |
| Interrupted/partial | approved bounded fault only in owned disposable target, or P9.2 synthetic when real fault unsafe; record pre/post effect receipts, reconcile observed state, no blind retry |
| Live recovery | separate approval and known-good backup/generation, P3 drain/terminal/release, validate stage, apply exact restore, actual readiness/semantic smoke and resource/retained witness |
| Service/config removal | scoped owned units/config/clock only if explicitly approved; protect external/shared/unknown and default model/image/cache/data |
| Selective cleanup | exact ownership/identity/complete ref graph, no active reader/writer/mmap/lease, positive absence per target and retained witness; no global prune or name/tag/path-only identity |
| Final witness | actual effect and protected state diff, independent trial and recovery outcomes, logical/allocated/reclaimable bytes by mount and uncertainty, affected regression |
An ordinary failed install may be reconciled without restoring; a successful trial followed by failed recovery does not imply recovery PASS. No unapproved data deletion. Separate irreversible discard only if policy permits and exact consent states unrecoverable items; backup requirements not waived. Test owned sacrificial data, not real user caches by default. No forced power cut, disk exhaustion, kernel crash, arbitrary kill or reboot.

## 4. Commands and bounds (proposed)
Read-only observation examples from P9.3: git rev-parse HEAD / HEAD^{tree}, git status --porcelain, findmnt --target <approved-path>, df -B1 <approved-path>; exact approved cwd/argv and timeout, suggested 15s simple query subject to validation. Product doctor/inventory/plan/backup/restore/apply/cleanup are logical typed operations; exact implemented P8/P7 selectors and manifest digests required before actual execution. Do not invent CLI switches or execute legacy install.sh/uninstall.sh as generic tests (even list semantics verify actual effects first). Legacy reclaim command strings are evidence, not runnable instructions. No direct sudo, Docker prune, cache deletion or remote fetch. Proposed synthetic manifest check `python3 -m unittest discover -s tests/contract -p 'test_install_recovery_trial_manifest.py' -v` (isolated 120s, confirm path/collection). Mandatory static CI plus relevant P9.1/2 affected safety regression. Actual per-step/overall timeouts, space and rollback limits predeclared from exact environment, never unlimited retries.
Record backup elapsed and consistency point, restore/recovery elapsed from defined start to verified readiness; actual RPO measured only from verified durable committed state and recovered state; no assertion from manifest timestamp or file copy alone. Measured RTO scope includes required readiness, not just command completion. Abort on stale identity/lease, unexpected effect, missing receipt, failed release, storage/timeout budget, invalid backup or retained witness drift. Stop further steps, reconcile exact observed state, request operator recovery authorization. UNKNOWN_HELD blocks new admission/deletion.

## 5. Evidence and P9.6 handoff
Bind owner/group/variant/stage/attempt, trial/source/tree/release, host/install/old-new generations, artifact/profile/config/schema/manifest hashes, command/env/limits/approval/rights, intent and receipt per step, expected/actual/rc/count/time, exact backup/restore verification scope, protected before/after/absence, recovery and RPO/RTO with uncertainties, redacted evidence digest and location. Do not export secrets or private raw paths. Source Git mirrors/protected tags/Bundle remain excluded; R-03 restore UNKNOWN preserved. Historical failure immutable; corrective commit reruns affected scope with new attempts. P9.6 exact final SHA and evidence, release/main/tag/deployment separate. Actual NOT_RUN/NOT_CERTIFIED.

## P0.8-7 C9-B 복구 경계
C9-A synthetic runner guard 적용. 각 write/restore/cleanup 직전 승인·lease·exact target identity, mount/경로·ref graph를 다시 대조한다. isolated restore destination이 symlink/bind mount 등을 통해 production과 alias하지 않는다는 긍정 증거 필요. 변경/만료/철회/UNKNOWN이면 추가 mutation 금지, 사전 승인된 bounded safe settlement 또는 operator escalation; rollback/cleanup 자동 승인 금지. [검증](../../P0.8-phase-closure/EXECUTION-VERIFICATION-P9-B.md).
