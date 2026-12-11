# Baseline audit — 2026-12-11

## GitHub read evidence
Repository: https://github.com/kjlee-inlct/spark-ai-platform
Public, non-fork, MIT metadata, default main, connector push permission observed.

Alzeo upstream main, destination main/develop/upstream/alzeo-baseline all matched commit d4d82c196e378133670f1c8825537845974c0ce5 before this documentation commit. Git commit tree 540d71728bda96b1af131228c85d8c53d4b917bf; parent 15e5568d568c234ec1a05539ad8d6cc4c5e9778e was readable. Upstream changelog identifies v1.66.0 (2026-12-10). Recursive tree response had 808 entries (directories included), not truncated; 448 blobs under tests/ or dashboard/tests/ (not a test case count).

Existing branches, preserved:
- feat/platform-doctor: bc03cc8812430f433fed3870e596db4c31f1634f, diverged from develop (9 ahead/1845 behind at observation).
- claude/epic-mccarthy-evpuhg: c683c66e91bddf1cd73a348b7512614ddb9921e0, diverged (3 ahead/1480 behind).

Neither is merged by this work. Full tag/ref parity, Git LFS, full object integrity and local remotes are NOT verified; tag collection endpoint was rejected by connector. SHA match establishes identical referenced commit, not full mirror completeness.

## Source map (observed paths)
| Area | Existing path | Next audit |
|---|---|---|
| Install | get.sh, install.sh, uninstall.sh | hard-coded upstream, privilege, paths, cleanup |
| Engines | lanes/{vllm-lane,sglang-lane,llamacpp-lane,tensorfold-lane}.sh | adapter and pins |
| Switching | switch-model.sh, lanes/prepare-lane.sh, systemd/ | all launch paths, locks, recovery |
| Downloads | lanes/ckpt-fetch.py, lanes/gguf-fetch.py | revision, SHA, resume, ownership |
| Preflight | lanes/engine-preflight.sh, lanes/flash-ats-check.sh | compatibility and memory |
| API | servers/keepalive-proxy.py | protocol, auth, request lifecycle |
| UI | dashboard/cockpit.py, dashboard/lifecycle.py, dashboard/registry.py, dashboard/static/ | state, permissions, lifecycle bypass |
| Privilege | dashboard/sudoers-cockpit.template | least privilege |
| Bench | bench/, tests/, dashboard/tests/ | CPU and real GPU evidence |
| CI | tools/ci-local.sh, .github/workflows/ | trigger and side-effect audit |

## CI observations
ci.yml triggers on main pushes and PRs, not direct develop pushes. nightly.yml is scheduled and manually dispatchable. pin-watch.yml is scheduled and has issues:write (can file issues). Review upstream-specific endpoints, credentials, schedules and repo references before enabling workflows or deploying. This commit does not modify workflows.

## Required local verification (not executed)
```bash
git fetch origin --tags
git cat-file -t d4d82c196e378133670f1c8825537845974c0ce5
git merge-base --is-ancestor d4d82c196e378133670f1c8825537845974c0ce5 develop
git fsck --full
git for-each-ref refs/heads refs/tags
git ls-remote --heads --tags https://github.com/hasso5703/alzeo.git
```
Compare captured migration inventory, not a moving upstream tip. Read docs/TESTING.md and tools/ci-local.sh before executing CPU tests in isolated environment. No installer or GPU operation authorized by this record.

후속 실제 이력 검증 시도 및 제한: [GIT-HISTORY-PARITY](audits/GIT-HISTORY-PARITY.md). 기존 기록 유지.
