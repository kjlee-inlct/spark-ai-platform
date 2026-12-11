# Upstream and branch policy

Origin: kjlee-inlct/spark-ai-platform. Upstream: hasso5703/alzeo. Baseline branch upstream/alzeo-baseline at d4d82c196e378133670f1c8825537845974c0ce5 is read-only by project policy; preserve original SHA and inherited history. main is stable integration/release branch; develop is the initial integration branch; task branches and PR rules are defined in [Git workflow](workflow/GIT-WORKFLOW.md). Existing diverged branches are preserved and audited before any merge.

Use non-force commits and task PRs by default. No rewriting original authorship or tags, no force push, no branch deletion unless explicitly approved. Keep inherited release tags separate from new project tags (e.g. spark-ai-platform/v0.1.0); no claim that inherited release artifacts belong to the new project.

Local upstream configuration: git remote add upstream https://github.com/hasso5703/alzeo.git (if absent); git remote set-url --push upstream DISABLED. Fetch with --no-tags for routine comparisons. Prefer small cherry-picks with -x or documented independent ports after review. Prioritize security, GB10 memory, ATS/PLE, engine pins, compatibility and regression fixes. Do not blindly merge upstream main.

For each port record upstream SHA, affected paths, compatibility impact, tests, and rollback plan. Review upstream URLs in installer/updater before rebranding; do not redirect a production install to unreviewed branches. Branch protection and remote push restrictions are recommended but not configured by this documentation commit.

정상 Task PR 통합은 Git 정책의 상시 위임과 검증 게이트에 따른다. 한국어 커밋·PR·Merge 메시지를 사용하며 기존 upstream 이력은 그대로 유지한다.
