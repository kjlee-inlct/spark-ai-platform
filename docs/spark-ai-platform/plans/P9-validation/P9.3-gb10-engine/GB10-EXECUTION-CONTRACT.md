# P9.3 — 실제 GB10 실행 승인 및 기능 증거 계약 (계획)

[계획](implement_plan.md), [P8.3 준비](../../P8-release/P8.3-hardware-acceptance/GB10-TRIAL-PROTOCOL.md), [P8 복구](../../P8-release/P8.2-backup-recovery/BACKUP-RECOVERY-CONTRACT.md), [P9 등록부](../TRANSFER-GROUP-INDEX.md), [결과 계약](../P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md). SOURCE_ONLY. Device not accessed; actual values/approvals NOT_RUN, never infer from CI.

## 1. 원 시험 경로
P8.3 HW-01/02/03/04/05/06/09/10/11/12/17 (11 groups) and P8.4 RA-09/10/11/12 (4 groups) explicitly include P9.3 in original major route. [원 그룹](../TRANSFER-GROUPS-P5-P8.md) includes remaining P9 destinations without alteration. HW-17 and RA-09 actual recovery boundary shared with P9.5, not double-counted; HW-04/05/10/11 and RA-10 performance boundary shared with P9.4. P1~P7 supplemental actual variants must be resolved from original owner plans and contracts at -6, not inferred from major route alone.
| Owner acceptance | Actual P9.3 applicability |
|---|---|
| [P1](../../P1-core/P1-PLAN-ACCEPTANCE.md) | actual recipe/engine contract and legacy lane identity where supported |
| [P2](../../P2-resources/P2-PLAN-ACCEPTANCE.md) | actual memory/ATS/PLE/storage/release |
| [P3](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md) | actual ownership/lifecycle/lease/terminal evidence |
| [P4](../../P4-gateway/P4-PLAN-ACCEPTANCE.md) | actual protocol, auth, cancellation, serving identity |
| [P5](../../P5-registry/P5-PLAN-ACCEPTANCE.md) | pinned recipe activation, approved artifact/rights |
| [P6](../../P6-lab/P6-PLAN-ACCEPTANCE.md) | only functional evidence/identity needed here, actual metrics P9.4 |
| [P7](../../P7-cockpit/P7-PLAN-ACCEPTANCE.md) | approved actual control read/intent and CLI/UI parity |
15 explicit major-route groups are not full actual variant count. All 572 remain in registry, original owner/ID and prior FAIL unchanged.

## 2. 승인 및 선행 조건
Separate explicit approval must bind trial ID, operator, host/installation identity, exact source/tree/release/engine/image/model/tokenizer/recipe hashes, rights, endpoint/credential reference, permitted commands and effects, workload and maximum duration/concurrency/context/tokens, memory/disk/thermal/power limits, observation interval/missing deadline, abort authority, approved recovery and expiry. All actual numeric values and capabilities TBD/BLOCKED until observed and approved. Do not choose thresholds from legacy comments. Pre-existing verified candidate or separately approved setup; if absent block P9.3 instead of automatically installing. P9.5 still owns full install/update/migration/recovery. Ensure independent operator access, protected-resource baseline, known prior generation and verified recovery prerequisites. No arbitrary privilege, downloading, external API, reboot, kernel/driver changes or production effect.

## 3. 계획 명령 및 증거
Commands below are examples of bounded read-only observations for the actual authorized host, not executed now. Exact argv/cwd/tool version, timeout, output redaction and approval are recorded before use; unavailable field or unsupported command remains UNKNOWN and blocks required capability.
| 관측 | 예정 명령 / 합격 기준 |
|---|---|
| source | `git rev-parse HEAD`, `git rev-parse HEAD^{tree}`, `git status --porcelain` in verified checkout; match candidate receipt |
| OS/arch | `uname -a`, `cat /etc/os-release`; kernel/architecture and release recorded |
| memory | `cat /proc/meminfo` plus approved P2 typed observation; units/coverage/time/owner, no double-counting |
| GPU | `nvidia-smi --query-gpu=driver_version,addressing_mode --format=csv,noheader` with bounded timeout; exact field support verified, missing is UNKNOWN |
| storage | `findmnt --target <approved-path>`, `df -B1 <approved-path>`; exact volume/ownership and available bytes, no write |
| service/container | approved read-only typed P3/observer command on owned exact identity only; do not enumerate or log foreign secrets, raw command/env |
| functional | approved future P3 typed intent and P4/P7 exact API/CLI selectors from integrated contract; bounded request, credential reference not argv, only owned test endpoint |
Proposed observation timeout 15s per simple read-only query subject to approved host/tool; no indefinite retry. Actual lifecycle/request/terminal and overall budgets require approved per-variant values, not arbitrary defaults. Never directly run switch-model.sh, ple-table.py copy, install, service restart or raw privileged commands as a generic test. Legacy scripts are reference only; actual control via P3 authority. No automatic dispatch. Static CI commands remain mandatory, synthetic manifest test proposed only.

## 4. Critical source delta and fail-closed gates
Legacy flash-ats-check.sh returns success for unreported mode and defers to engine. For ATS-required file backend, P2/P3 must require positive observed ATS plus actual compatibility evidence; HMM/None/N/A, missing field, timeout and ambiguous/multiple device observations cannot authorize launch. Record as source behavior vs required new contract, not a newly proven product defect. Legacy engine-preflight allows beside mode and repeated systemd starts; actual platform must not allow a second runtime authority or retry after unknown-held release. PLE plan vs copy/mount and owned old-copy removal are distinct effects; no implicit staging/delete. Read-only config mount is not confidentiality; verify minimal authorized mounts and no credential exposure. Health success is not semantic generation or correct identity; verify non-generation health and separate authorized smoke.
No actual OOM, driver hang, power cut or destructive crash induction in functional scope. Fault cases use P9.2 synthetic proof unless a distinct safe actual scenario is explicitly approved. Abort on identity drift, resource/thermal/power/timeout limit, lost telemetry/lease, wrong response or unexpected effect; stop new work, request authorized cancellation, observe terminal/release. Unknown-held blocks new admission; do not kill foreign process or auto-reset/reboot. Escalate to operator; restore only exact approved prior generation under P8.2/P9.5 boundary.

## 5. Evidence and handoff
Record trial/group/variant/stage/attempt, source and installation/engine/model/tokenizer/recipe identity, approval reference, expected/actual outcome and counts, timestamps/monotonic intervals, command/tool/env/limits/rc, before/after resource and owned terminal observations, effects/abort/recovery and protected evidence digest/locator. No secret or raw private path in Git. Wrong identity, missing proof, unapproved effect, unknown release or timeout never PASS; historical failures remain immutable. P9.4 receives accepted functional identity and observed baseline, but performance/stability not measured here. P9.5 receives any approved prerequisite setup or unresolved recovery and retained resource baseline. P9.6 final candidate exact rerun and certification only within evidence/approval. Actual scope NOT_RUN and NOT_CERTIFIED.

## P0.8-7 C9-B 실행 경계
예정 synthetic selector `python3 -m unittest discover -s tests/contract -p 'test_gb10_trial_manifest.py' -v` (root, Python 3.12-compatible, 120s 계획 case ceiling, [C9-A](../../P0.8-phase-closure/EXECUTION-VERIFICATION-P9-A.md)의 외부 watchdog/독립 수집/owned cleanup 적용). 실제 파일 미생성. GPU 관측은 approved device UUID/identity와 설치/세대에 결합하며 첫 출력 행을 임의 채택하지 않는다. 매 효과 전 identity/lease/승인 유효성 재검증, 만료/철회/telemetry loss 시 신규 효과 중지. 기존 승인에 명시된 bounded safe settlement만 허용, 그 외 operator escalation; 복구 권한 자동 생성 금지. [검증](../../P0.8-phase-closure/EXECUTION-VERIFICATION-P9-B.md).
