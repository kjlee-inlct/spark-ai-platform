# P6.3 — Proposal-only Auto-Fix 상세 실행 계획

상태 TODO / P0.8-5.6 부분 C 계획. 입력 47f225f1bb1863ccbd68365785ee1e4cddc7d26e, PR #9 Draft, platform-ci 49750019497 SUCCESS. 선행 P6.2 SOURCE_VERIFIED/통합 CI/READY. 예약 branch feat/p6.3-auto-fix, PR [P6.3] feat: 제안 전용 Auto-Fix, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 경계
[상위](../implement_plan.md), [제안 계약](AUTO-FIX-PROPOSAL-CONTRACT.md), [BM](../P6.1-benchmark/BENCHMARK-MEASUREMENT-CONTRACT.md), [EV](../P6.2-tool-agent-eval/TOOL-AGENT-EVAL-CONTRACT.md), [P5 Forge](../../P5-registry/P5.3-recipe-forge/FORGE-ACTIVATION-CONTRACT.md), [P5 수용](../../P5-registry/P5-PLAN-ACCEPTANCE.md), [P3 lifecycle](../../P3-orchestration/P3.2-lifecycle-manager/LIFECYCLE-TRANSITION-CONTRACT.md), [P2 reservation](../../P2-resources/P2.3-ple-storage/RESERVATION-RELEASE-CONTRACT.md), [RECIPE](../../../contracts/RECIPE.md), [RUNTIME](../../../contracts/RUNTIME.md), [RESOURCE](../../../contracts/RESOURCE.md), [C-08](../../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA-09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md).
Failure diagnosis and minimal typed recipe change proposal from exact immutable identity and bounded redacted evidence. Deterministic rules-first, optional provider disabled by default, no shell/agent authority. P5 Forge only creates/validates proposal candidate; explicit registration/stage/catalog activation/rollback/runtime start separate P5/P3 intents; P2 reserves, P4 requests. P6.3 never changes catalog/runtime/config/source/cache, downloads, builds, restarts/stops, invokes real CLI or sends external data. P6.1/2 controlled regression evidence, P6.4 optimizer separate. Source-only synthetic diagnosis/proposal and fake ports, actual trial/agent approval and sandbox proof separately P8/P9. Preserve FAIL, unknown held and original serving state.

## 2. 고정 소스 근거 (static only)
Input tree nontruncated; R-02 Studio pin 6062680394b43e487a175c55c877350929fad2b6. 5 distinct Studio + 2 legacy blobs retrieved selected body, not execution or full audit. [R-02](../../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [F09](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md).
| path / blob | 관측 및 신규 설계 |
|---|---|
| Studio server.py / 0c79b978202f13e216a42eb00d53d4166e4c2152 | 1634–1790 GET SSE autofix loop, last 300 lines, default 3 (clamp 1–5), mutable recipes_upsert/start_run, force stop on silent hang and ready vs still-starting success; replace with read-only diagnosis and typed proposal, no auto-effect, no unverified READY or hang inference |
| Studio agents.py / d73223a4f09c68549261da63eb4dbb8be3a8e75f | 336–463 inherited env CLI/permission bypass/fallback and output temp file; 563–620 local images/schema/registry/mod/log context; 676–796 permissive JSON extraction, auto-provider fallback, timeout unchanged body and image fallback; no CLI or raw context, strict bounded complete JSON, explicit provider, exact pinned image, no default substitutions |
| Studio doctor.py / 153ffa341b0bfc8ab6ee76fb391c364ce7261ada | 1–160 typed health status/probe helper, host command/home config/socket/driver observation; consume existing scoped receipts only, no probe execution and no observation→effect |
| Studio recipe_guard.py / 9c456d049c6d5433087a1841afff50ec49357f18 | 121–203 snapshot copies, prune and restore overwrite; P5 immutable prior digest/epoch/refs, no direct file backup/restore/prune |
| Studio tests/test_agents_auth.py / 5007fb61451b18ca8030bb2bb77040618d03dbbe | 1–111 mocked public identity and no token leak/browser flow; retain concept, no login/token acquisition or external auth |
| tools/extras/opencode/auto-continue.js / 489db43ad0b975beacc9d7d8a530e6d62a78efa9 | 153–208 error/compaction/idle triggers and refusal limit; no automatic resume on any event, fresh explicit scope/terminal proof |
| tests/test_engine_health_no_generation.py / 36d185de832c1a444cc2693a27faf42fb4f94951 | 1–end existing SGLang health-no-generation static guard; no implicit generation through diagnostic probe, no new SGLang support |
Existing C08 historical 300 lines/3 retries observed, not copied thresholds or approval. R07/I02/D03 conditional, B06 blocked. No upstream source copied; no actual provider/agent dependency chosen. P6.4 will re-review Optimize separately.

## 3. 예정 파일/순서
| 예정 경로 | 책임 |
|---|---|
| lab/autofix/__init__.py, lab/autofix/evidence.py, redact.py | typed scoped diagnostic envelope, bounded allowlist/minimization, secret/path/log injection handling |
| lab/autofix/classifier.py, rules.py | evidence-driven failure family, versioned deterministic rules and missing facts |
| lab/autofix/proposal.py, policy.py | exact base/typed diff/allowlist/lineage, P1 validator + P5 proposal port, no effect |
| lab/autofix/provider.py, attempts.py | OFF/fake provider port, strict output, budget/attempt/reconcile ledger |
| lab/autofix/report.py | immutable diagnosis/proposal/result refs, redacted status, P6.4/P7 projection |
| tests/unit/test_autofix_evidence.py, test_autofix_rules.py, test_autofix_proposal.py | synthetic diagnostics, rule and diff goldens, rejection |
| tests/contract/test_autofix_boundary.py, tests/fixtures/p6/autofix/ | injected fake ports, effect spies, stale/retry/rollback handoff |
- [ ] P6.2 integrated source/CI/READY and BM/EV/P5/P3 interfaces, SA08/09/F09 rights and pinned delta review.
- [ ] build scoped evidence schema/redactor and typed deterministic classifier, unknown/ambiguous no speculative remedy.
- [ ] typed proposal schema/allowlist and independent P1/P5 validation, immutable base/rights/evidence, no activation.
- [ ] bounded proposal attempts and mock provider, regression requirement and separate approval/reconciliation, no runtime side effects.
- [ ] mandatory tests/CI/SA/P9 ledger and P6.4 handoff.

## 4. 시험 명세 (NOT_RUN)
| ID | 원 조건 및 합격 | 개발 중 최소 대표 |
|---|---|---|
| AF-01 | exact diagnostic request/recipe/model/engine/plan/generation/lease and evidence identity | stale/mixed identity reject |
| AF-02 | typed failure classification, authority source/observed vs hypothesis/unknown | missing facts NO_PROPOSAL |
| AF-03 | bounded log collection through scoped existing read port, incomplete/rotated logs | no host scan, no health generation |
| AF-04 | allowlisted structured extraction, secret/token/header/URI/env/path/content redaction and truncation | canary absent in output/provider/report |
| AF-05 | untrusted log/tool/model text, prompt injection and malicious commands | never execute, no privilege escalation |
| AF-06 | deterministic rule id/version/evidence applicability and engine-specific capability | no generic fallback or hidden defaults |
| AF-07 | strict complete typed provider output, duplicate/unknown/size/depth/nonfinite checks | malformed rejects, no substring recovery |
| AF-08 | explicit provider OFF/fake, conditional external rights/consent/endpoint isolation | no auto selection/login/send |
| AF-09 | minimal typed diff allowed path and expected old value, protected fields | arbitrary raw cmd/env/hooks/mount/secret denied |
| AF-10 | exact candidate immutable identity and P1 validation/Adapter compile, pinned model/image | missing/invalid artifact no substitution |
| AF-11 | source/rights/capability/policy/approval freshness, stale base and CAS boundary | no P5 writer or register without authority |
| AF-12 | rule/provider diagnosis not verified root cause or V-level | proposal only, no auto PASS |
| AF-13 | bounded attempts/time/bytes/tokens, duplicate/no-op/cycle/repeated failure | stop without next effect |
| AF-14 | cancellation/timeout/unknown terminal and retry ledger, process-tree proof for actual | no blind replay or auto resume |
| AF-15 | P3/P2 sole runtime/admission and no side-lane stop, no cleanup or live change | forbidden-effect spies zero |
| AF-16 | separate register/stage/activate/start/rollback approvals, exact prior refs | proposal cannot activate or rollback |
| AF-17 | independent BM/EV regression plan, comparable baseline/candidate, quality/safety thresholds | candidate unverified until required evidence |
| AF-18 | failure/partial/blocked/unsupported/skip and rc/evidence persistence | no false repaired/READY, FAIL retained |
| AF-19 | duplicate/concurrent proposal, idempotent exact operation and ambiguous receipt | reconcile, no overwrite |
| AF-20 | rollback recommendation to P5/P3/P8, revoked/missing prior and active lease | no automatic restore/fallback |
| AF-21 | redacted report/export, rights and all attempts, legacy effect-free regression | no raw credentials/provider leak |
| AF-22 | P6.4 proposal policy, P6.5 trace/P9 variants and P7 controls | immutable evidence and typed no-effect status |
AF22; BM22+EV24 retained. P9.1/2 all synthetic/contract variants, P9.3 separately approved actual provider/engine/isolated execution and attestation if adopted, P9.4 matched performance/quality/stability, P9.5 rollback/recovery and P9.6 evidence. Mandatory minimum related safety/negative/contract/regression checks during implementation; no prior FAIL/rights waiver.
예정 Python 3.12 stdlib, fake clock/providers/ports and tempdir, PYTHONDONTWRITEBYTECODE=1, 120s/command. `python3 -m unittest discover -s tests/unit -p 'test_autofix*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_autofix_boundary.py' -v`, affected P5/BM/EV contract selectors, `python3 tests/test_engine_health_no_generation.py`, `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. Verify paths/selectors/safe scope before actual execution. Nonempty required tests, exact SHA/env/command/rc/count/expected/actual/scope/evidence and forbidden-effect spies zero. No external CLI, login, actual model, network, generated code execution or host diagnostics.

## 5. 위험/권리/수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [등록부](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md). SA08-F02→AF12/17/18/21/22; SA09-F08→AF03/05/08/13~16/19/20; REVIEW/NOT_RUN retained, P6.5 trace. F09 R07 G1/G2/G6, I02 G1/G6, D03 G2/G6 conditional/independent; B06 G2/G8 blocked. F08 predecessor rights and P5 R-03/G7/restore/YAML unchanged. No direct reuse or actual provider selected. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md).
Acceptance: exact scoped evidence, redaction before any provider, deterministic proposal or explicit no-proposal, protected fields, P1/P5 validation, no mutation/dispatch, bounded attempts, independent regression/approval handoff, mandatory tests/CI/SA/P9 ledger. Owned non-force Git revert only; operational rollback separate P5/P3/P8/P9. Next P6.4 Optimizer; P6 3/5(68 groups), P0.8 9/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B3 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P6-LAB.md): Studio autofix와 기존 diagnostics/auto-continue 대비: typed scoped read-only evidence와 hypothesis→allowlisted diff→P1 validator/P5 proposal만 ADAPT. provider OFF, no raw context/CLI/login/auto resume/force-stop/registry write/rollback. Silence와 terminal 독립. AF22 유지. 실제 TODO, 선행·원 체크박스·수용 조건 불변.
