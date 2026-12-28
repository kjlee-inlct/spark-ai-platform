# Implementation plans

모든 Task의 최신 상태는 [task.md](../../../task.md), [CURRENT](../workflow/CURRENT.md), 실제 원격 PR 기준. 아래는 경로 인덱스이며 계획/구현/실기 수용을 혼동하지 않는다. [참고 코드 재사용](../workflow/REFERENCE-REUSE-STANDARD.md) 및 [Phase 융합 수용](../workflow/PHASE-FUSION-ACCEPTANCE.md) 필수.

기존 P0.8 상세 계획/계약 인덱스는 [PLANNING-INDEX-HISTORY-GOV-03.md](PLANNING-INDEX-HISTORY-GOV-03.md) byte exact 보존; 당시 TODO 및 계획 작성 시점은 역사적 상태. [계획 템플릿](TEMPLATE.md), [전체 문서 감사](../audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md).

## 거버넌스
- [GOV-01 — Git governance and task routing](GOV-01-git-governance/implement_plan.md)
- [GOV-02 — Task closure consistency correction](GOV-02-task-closure/implement_plan.md)
- [GOV-03 — 세 프로젝트 융합 목표 및 Phase 수용 보강](GOV-03-phase-fusion-acceptance/implement_plan.md)
- [GOV-04 — 전체 영구 문서 정합성 검토 및 정정](GOV-04-document-audit/implement_plan.md)
- [GOV-05 — P1/P2 원래 계획 대비 세 프로젝트 융합 정식 재평가](GOV-05-p1-p2-fusion-review/implement_plan.md)

## Phase 0
- [P0.1 — Foundation and Git baseline](P0.1-foundation/implement_plan.md)
- [P0.2 — Source inventory and history parity](P0.2-inventory/implement_plan.md)
- [P0.3 — CI and CPU baseline](P0.3-ci-baseline/implement_plan.md)
- [P0.4 — Installer, ownership and security audit](P0.4-safety-audit/implement_plan.md)
- [P0.5 — External source and license audit](P0.5-provenance/implement_plan.md)
- [P0.6 — Lane mapping and ADRs](P0.6-lane-mapping/implement_plan.md)
- [P0.7 — P1 technical scope and acceptance](P0.7-p1-scope/implement_plan.md)
- [P0.8 — Phase 0 closure and P1–P9 execution planning](P0.8-phase-closure/implement_plan.md)

## Phase 1
- [P1 — Recipe and engine adapters](P1-core/implement_plan.md)
- [P1.1 — Recipe schema and digest](P1-core/P1.1-recipe-schema/implement_plan.md)
- [P1.2 — Engine contract and fixtures](P1-core/P1.2-engine-contract/implement_plan.md)
- [P1.3 — Legacy Lane adapters](P1-core/P1.3-lane-adapters/implement_plan.md)
- [P1.4 — Core acceptance](P1-core/P1.4-core-acceptance/implement_plan.md)

## Phase 2
- [P2 — GB10 resource manager](P2-resources/implement_plan.md)
- [P2.1 — Resource observation](P2-resources/P2.1-resource-observation/implement_plan.md)
- [P2.2 — Memory policy and unified accounting](P2-resources/P2.2-memory-policy/implement_plan.md)
- [P2.3 — PLE, ATS, storage and reservation/release](P2-resources/P2.3-ple-storage/implement_plan.md)
- [P2.4 — Fake GB10 resource acceptance](P2-resources/P2.4-resource-acceptance/implement_plan.md)

## Phase 3
- [P3 — Runtime and orchestration](P3-orchestration/implement_plan.md)
- [P3.1 — Runtime journal and ownership](P3-orchestration/P3.1-runtime-journal/implement_plan.md)
- [P3.2 — Lifecycle manager and model switching](P3-orchestration/P3.2-lifecycle-manager/implement_plan.md)
- [P3.3 — Admission and queue](P3-orchestration/P3.3-admission-queue/implement_plan.md)
- [P3.4 — Pin priority and TTL](P3-orchestration/P3.4-pin-ttl/implement_plan.md)
- [P3.5 — Runtime recovery and concurrency acceptance](P3-orchestration/P3.5-runtime-acceptance/implement_plan.md)

## Phase 4
- [P4 — Gateway and protocols](P4-gateway/implement_plan.md)
- [P4.1 — Native gateway generalization](P4-gateway/P4.1-native-gateway/implement_plan.md)
- [P4.2 — OpenAI and Anthropic protocol](P4-gateway/P4.2-openai-anthropic/implement_plan.md)
- [P4.3 — Ollama Adapter](P4-gateway/P4.3-ollama-adapter/implement_plan.md)
- [P4.4 — Optional LiteLLM integration](P4-gateway/P4.4-litellm-integration/implement_plan.md)
- [P4.5 — Gateway acceptance](P4-gateway/P4.5-gateway-acceptance/implement_plan.md)

## Phase 5
- [P5 — Registry and Forge](P5-registry/implement_plan.md)
- [P5.1 — Immutable Registry](P5-registry/P5.1-registry/implement_plan.md)
- [P5.2 — Safe SparkRun import](P5-registry/P5.2-sparkrun-import/implement_plan.md)
- [P5.3 — Recipe Forge and activation](P5-registry/P5.3-recipe-forge/implement_plan.md)
- [P5.4 — Registry acceptance](P5-registry/P5.4-registry-acceptance/implement_plan.md)

## Phase 6
- [P6 — Benchmark and AI Lab](P6-lab/implement_plan.md)
- [P6.1 — Benchmark](P6-lab/P6.1-benchmark/implement_plan.md)
- [P6.2 — Tool / Agent Eval](P6-lab/P6.2-tool-agent-eval/implement_plan.md)
- [P6.3 — Proposal-only Auto-Fix](P6-lab/P6.3-auto-fix/implement_plan.md)
- [P6.4 — Proposal-only Optimizer](P6-lab/P6.4-optimizer/implement_plan.md)
- [P6.5 — AI Lab acceptance](P6-lab/P6.5-lab-acceptance/implement_plan.md)

## Phase 7
- [P7 — Cockpit and CLI](P7-cockpit/implement_plan.md)
- [P7.1 — Control API and authentication](P7-cockpit/P7.1-control-api/implement_plan.md)
- [P7.2 — Cockpit UI](P7-cockpit/P7.2-cockpit/implement_plan.md)
- [P7.3 — CLI and profiles](P7-cockpit/P7.3-cli-profiles/implement_plan.md)
- [P7.4 — UI and CLI acceptance](P7-cockpit/P7.4-ui-acceptance/implement_plan.md)

## Phase 8
- [P8 — Installation and release preparation](P8-release/implement_plan.md)
- [P8.1 — Installer and migration](P8-release/P8.1-installer/implement_plan.md)
- [P8.2 — Backup and recovery](P8-release/P8.2-backup-recovery/implement_plan.md)
- [P8.3 — Hardware trial preparation](P8-release/P8.3-hardware-acceptance/implement_plan.md)
- [P8.4 — Release candidate readiness and P9 handoff](P8-release/P8.4-release-readiness/implement_plan.md)

## Phase 9
- [P9 — Integrated validation and stabilization](P9-validation/implement_plan.md)
- [P9.1 — Full unit and contract validation](P9-validation/P9.1-unit-contract/implement_plan.md)
- [P9.2 — Full CPU and Fake GB10 integration](P9-validation/P9.2-cpu-integration/implement_plan.md)
- [P9.3 — Approved GB10 and engine validation](P9-validation/P9.3-gb10-engine/implement_plan.md)
- [P9.4 — Approved performance and stability validation](P9-validation/P9.4-performance-stability/implement_plan.md)
- [P9.5 — Approved install and recovery validation](P9-validation/P9.5-install-recovery/implement_plan.md)
- [P9.6 — Final validation and release acceptance](P9-validation/P9.6-release-acceptance/implement_plan.md)
