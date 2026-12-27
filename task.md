# Master task checklist

최신 P2.2 5/5 DONE (원본 패치 SOURCE_VERIFIED + TEST_DEFERRED, D1~D5 HOLD, 33 BLOCKED; PR #15 통합 확인 대기) [최종 평가](docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/FINAL-EVALUATION.md). 이전 후속 재점검: P1 4/4, P2.1 4/4, [SR-04-A/B/C](docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/CHECK-4-ORIGINAL-GPU-OBSERVATION.md) 및 [SR-04-D/E](docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/CHECK-4-ORIGINAL-PRESSURE-BOUNDARY.md) 관련 6+361 PASS; P2.2 4/5, D1~D5 HOLD, CI 50680729275 SUCCESS, 체크 5 A [MP 이관 및 후속 경계](docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/CHECK-5-MP-TRANSFER.md) 제출(10/63; 30 TEST_DEFERRED/33 BLOCKED), 최종 수용/CI 잔여.

P0.5 DONE 8/8 / PR #6 MERGED. P0.6 DONE 7/7 / PR #7 MERGED. P0.7 DONE 7/7 / PR #8 MERGED. P0.8 DONE 16/16 / PR #9 MERGED·통합 CI SUCCESS. P1.1 DONE 6/6 (SOURCE_VERIFIED/TEST_DEFERRED, PR #10 MERGED·통합 CI SUCCESS; SOURCE_ONLY). P1.2 DONE 6/6 (PR #11 MERGED·CI SUCCESS). P1.3 DONE 6/6 (SOURCE_VERIFIED/TEST_DEFERRED; PR #12 MERGED·통합 CI SUCCESS). P1/P1.4 DONE(4/4, 6/6 SOURCE_VERIFIED/TEST_DEFERRED; PR #13 MERGED·통합 CI SUCCESS), P2.1 DONE 5/5 (SOURCE_VERIFIED/TEST_DEFERRED, PR #14 MERGED·통합 CI SUCCESS), P2.2 DONE 5/5 (PR #15 MERGED/CI SUCCESS, 원본 패치 한정). P2.3 IN_PROGRESS 3/5 체크 2/3 SOURCE_VERIFIED + TEST_DEFERRED, D-P23-08/10 해소/CI SUCCESS; [3-C2](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md) installer 100 PASS, [3-D1](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md) HF cache 97 PASS, [3-D2A](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) fallback 104 PASS(로컬, 제출 CI FAIL); [3-D2B1](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) Text/vLLM 및 단위 시험 정정 284 PASS/3 XFAIL (CI 50932417905 SUCCESS); [3-D2B2](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 멀티모달 292 PASS/3 XFAIL (CI 50940263516 SUCCESS); [3-D3A](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) Registry partial/alloc 101 PASS (CI 50946783483 SUCCESS); [3-D3B1](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) root/snapshot/caller unknown 188 PASS, CI 51874325734 SUCCESS; [3-D3B2](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) refs/plan/hub 131 PASS; [3-D3C](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D3C-PLE-SIZE-BOUNDARY.md) PLE 66 PASS/2 XFAIL; [4](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md) authority BLOCKED, [5](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13 그룹 예비 이관; 소스 CI 51926000510 SUCCESS, [D-P23-08/10 처분](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md) 좁은 수정/5 XFAIL 정상 해소, CI 51928825336 SUCCESS; 다음 [3-E](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video SOURCE_VERIFIED, 213+129 PASS/CI 51979245304 SUCCESS; [3-F](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md) H3 SOURCE_VERIFIED, 127+56 PASS/CI 52030412223 SUCCESS; 체크 3 기존 소스 수용(TEST_DEFERRED), 다음 체크 4 authority BLOCKED 및 [체크 5-A](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13/77 의미 원장(29 TEST_DEFERRED/48 BLOCKED, 5-A CI 52042087944 SUCCESS, 5-B 교차 위험 7개·정적 8+대표 67 PASS, CI 52042775311 SUCCESS·권한 순환 의존 BLOCKED); 최종 수용 미완료. [CURRENT](docs/spark-ai-platform/workflow/CURRENT.md) 및 [Task별 세션 로그](docs/spark-ai-platform/workflow/SESSION-LOG.md)를 최신 기준으로 사용한다. 문서 크기·분할은 [문서 규약](docs/spark-ai-platform/workflow/DOCUMENTATION-STANDARD.md) 및 [정리 현황](docs/spark-ai-platform/workflow/DOCUMENT-SIZE-REGISTER.md)을 따른다. 다음부터 상세 체크포인트는 해당 로그/근거 파일에 보존하고 이 요약/체크리스트만 갱신한다.

Canonical task IDs and completion checklist. Current pointer: [CURRENT.md](docs/spark-ai-platform/workflow/CURRENT.md). Detailed plans are linked below. Phase-level P1–P8 plans are initial drafts; expand into numbered subtasks before implementation. P0.1 DONE applies only to original foundation documentation and observed baseline, not full history/CI validation.

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [x] | P0.1 | Foundation and Git baseline | DONE | — | [plan](docs/spark-ai-platform/plans/P0.1-foundation/implement_plan.md) | `docs/p0.1-foundation` | Historical direct |
| [x] | GOV-01 | Git governance and task routing | DONE | P0.1 | [plan](docs/spark-ai-platform/plans/GOV-01-git-governance/implement_plan.md) | `docs/git-workflow-policy` | #1 MERGED |
| [x] | P0.2 | Source inventory and history parity | DONE | P0.1,GOV-01 | [plan](docs/spark-ai-platform/plans/P0.2-inventory/implement_plan.md) | `docs/p0.2-source-inventory` | #2 MERGED |
| [x] | GOV-02 | Task closure consistency correction | DONE | P0.2 | [plan](docs/spark-ai-platform/plans/GOV-02-task-closure/implement_plan.md) | `docs/gov-02-task-closure` | #4 MERGED |
| [x] | P0.3 | CI and CPU baseline | DONE | P0.2,GOV-02 | [plan](docs/spark-ai-platform/plans/P0.3-ci-baseline/implement_plan.md) | `test/p0.3-ci-baseline` | #3 MERGED |
| [x] | P0.4 | Installer, ownership and security audit | DONE | P0.2 | [plan](docs/spark-ai-platform/plans/P0.4-safety-audit/implement_plan.md) | `docs/p0.4-safety-audit` | #5 MERGED |
| [x] | P0.5 | External source and license audit | DONE | P0.2 | [plan](docs/spark-ai-platform/plans/P0.5-provenance/implement_plan.md) | `docs/p0.5-source-provenance` | #6 MERGED |
| [x] | P0.6 | Lane mapping and ADRs | DONE | P0.3,P0.4,P0.5 | [plan](docs/spark-ai-platform/plans/P0.6-lane-mapping/implement_plan.md) | `docs/p0.6-lane-mapping` | #7 MERGED |
| [x] | P0.7 | P1 technical scope and acceptance | DONE | P0.6 | [plan](docs/spark-ai-platform/plans/P0.7-p1-scope/implement_plan.md) | `docs/p0.7-p1-scope` | #8 MERGED; 7/7 |
| [x] | P0.8 | Phase 0 closure and P1–P9 execution planning | DONE | P0.7 | [plan](docs/spark-ai-platform/plans/P0.8-phase-closure/implement_plan.md) | `docs/p0.8-phase-closure` | PR #9 MERGED; DONE 16/16 |
| [x] | P1 | Recipe and engine adapters | DONE | P0.8 | [plan](docs/spark-ai-platform/plans/P1-core/implement_plan.md) | `feat/p1-core` | 4/4 SOURCE_VERIFIED + TEST_DEFERRED; PR #13 MERGED·push CI SUCCESS |
| [ ] | P2 | GB10 resource manager | IN_PROGRESS | P1 | [plan](docs/spark-ai-platform/plans/P2-resources/implement_plan.md) | `feat/p2-resources` | P2.1 DONE 5/5, P2.2 5/5 소스 수용, 2/4 child DONE (PR #15 MERGED/CI SUCCESS); P2.3 3/5 |
| [ ] | P3 | Runtime and orchestration | TODO | P2 | [plan](docs/spark-ai-platform/plans/P3-orchestration/implement_plan.md) | `feat/p3-orchestration` | Umbrella; child PRs planned |
| [ ] | P4 | Gateway and protocols | TODO | P3 | [plan](docs/spark-ai-platform/plans/P4-gateway/implement_plan.md) | `feat/p4-gateway` | Umbrella; child PRs planned |
| [ ] | P5 | Registry and Forge | TODO | P4 | [plan](docs/spark-ai-platform/plans/P5-registry/implement_plan.md) | `feat/p5-registry` | Umbrella; child PRs planned |
| [ ] | P6 | Benchmark and AI Lab | TODO | P5 | [plan](docs/spark-ai-platform/plans/P6-lab/implement_plan.md) | `feat/p6-lab` | Umbrella; child PRs planned |
| [ ] | P7 | Cockpit and CLI | TODO | P6 | [plan](docs/spark-ai-platform/plans/P7-cockpit/implement_plan.md) | `feat/p7-cockpit` | Umbrella; child PRs planned |
| [ ] | P8 | Installation and release preparation | TODO | P7 | [plan](docs/spark-ai-platform/plans/P8-release/implement_plan.md) | `feat/p8-release` | Umbrella; child PRs planned |
| [ ] | P9 | Integrated validation and stabilization | TODO | P8 | [plan](docs/spark-ai-platform/plans/P9-validation/implement_plan.md) | `feat/p9-validation` | Umbrella; 6 child PRs reserved |

## P1 child (순차 구현)

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [x] | P1.1 | Recipe schema and digest | DONE | P0.8 | [plan](docs/spark-ai-platform/plans/P1-core/P1.1-recipe-schema/implement_plan.md) | `feat/p1.1-recipe-schema` | 6/6 DONE; PR #10 MERGED; 48 tests PASS; SOURCE_VERIFIED/TEST_DEFERRED |
| [x] | P1.2 | Engine contract and fixtures | DONE | P1.1 | [plan](docs/spark-ai-platform/plans/P1-core/P1.2-engine-contract/implement_plan.md) | `feat/p1.2-engine-contract` | 6/6; PR #11 MERGED; SOURCE_VERIFIED/TEST_DEFERRED |
| [x] | P1.3 | Legacy Lane adapters | DONE | P1.2 | [plan](docs/spark-ai-platform/plans/P1-core/P1.3-lane-adapters/implement_plan.md) | `refactor/p1.3-lane-adapters` | 6/6; SOURCE_VERIFIED/TEST_DEFERRED; PR #12 MERGED |
| [x] | P1.4 | Core acceptance | DONE | P1.3 | [plan](docs/spark-ai-platform/plans/P1-core/P1.4-core-acceptance/implement_plan.md) | `test/p1.4-core-acceptance` | 6/6 SOURCE_VERIFIED + TEST_DEFERRED; PR #13 MERGED·push CI SUCCESS |

## P2 예약 child (계획 4/4 작성, 실제 착수 금지)

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [x] | P2.1 | Resource observation | DONE | P1 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.1-resource-observation/implement_plan.md) | `feat/p2.1-resource-observation` | 5/5; SOURCE_VERIFIED/TEST_DEFERRED, PR #14 MERGED·CI SUCCESS |
| [x] | P2.2 | Memory policy and unified accounting | DONE | P2.1 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/implement_plan.md) | `feat/p2.2-memory-policy` | 5/5 원본 패치 SOURCE_VERIFIED + TEST_DEFERRED; [최종 평가](docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/FINAL-EVALUATION.md), D1~D5 HOLD, MP 30 TEST_DEFERRED/33 BLOCKED, CI 50688076263 SUCCESS; PR #15 MERGED, develop CI 50688314815 SUCCESS |
| [ ] | P2.3 | PLE, ATS, storage and reservation/release | IN_PROGRESS | P2.2 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/implement_plan.md) | `feat/p2.3-ple-storage` | 3/5 체크 2-D 과거 141 PASS/2 XFAIL, D-P23-08 해소/CI SUCCESS; 독립 [3-A](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-A-REGISTRY-DEVICE-INODE.md) 33 PASS, [3-B](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-B-DISK-AVAILABILITY.md) 62 PASS, [3-C1](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md) 121 PASS/3 XFAIL(D-P23-10 Switch pin BLOCKED), [3-C2](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md) 100 PASS; [3-D1](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md) 97 PASS; [3-D2A](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) 104 PASS(로컬, 제출 CI FAIL); [3-D2B1](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) Text/vLLM 및 단위 시험 정정 284 PASS/3 XFAIL (CI 50932417905 SUCCESS); [3-D2B2](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 멀티모달 292 PASS/3 XFAIL (CI 50940263516 SUCCESS); [3-D3A](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) Registry partial/alloc 101 PASS (CI 50946783483 SUCCESS); [3-D3B1](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) root/snapshot/caller unknown 188 PASS, CI 51874325734 SUCCESS; [3-D3B2](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) refs/plan/hub 131 PASS; [3-D3C](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-D3C-PLE-SIZE-BOUNDARY.md) PLE 66 PASS/2 XFAIL; [4](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md) authority BLOCKED, [5](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13 그룹 예비 이관; 소스 CI 51926000510 SUCCESS, [D-P23-08/10 처분](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md) 좁은 수정/5 XFAIL 정상 해소, CI 51928825336 SUCCESS; 다음 [3-E](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video SOURCE_VERIFIED, 213+129 PASS/CI 51979245304 SUCCESS; [3-F](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md) H3 SOURCE_VERIFIED, 127+56 PASS/CI 52030412223 SUCCESS; 체크 3 기존 소스 수용(TEST_DEFERRED), 다음 체크 4 authority BLOCKED 및 [체크 5-A](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13/77 의미 원장(29 TEST_DEFERRED/48 BLOCKED, 5-A CI 52042087944 SUCCESS, 5-B 교차 위험 7개·정적 8+대표 67 PASS, CI 52042775311 SUCCESS·권한 순환 의존 BLOCKED); 최종 수용 미완료; [근거](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md), PR #16 Draft |
| [ ] | P2.4 | Fake GB10 resource acceptance | TODO | P2.3 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.4-resource-acceptance/implement_plan.md) | `test/p2.4-resource-acceptance` | Reserved |

## P3 예약 child (계획 작성 완료, 실제 착수 금지)

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P3.1 | Runtime journal and ownership | TODO | P2 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.1-runtime-journal/implement_plan.md) | `feat/p3.1-runtime-journal` | Reserved |
| [ ] | P3.2 | Lifecycle manager and model switching | TODO | P3.1 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.2-lifecycle-manager/implement_plan.md) | `feat/p3.2-lifecycle-manager` | Reserved |
| [ ] | P3.3 | Admission and queue | TODO | P3.2 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.3-admission-queue/implement_plan.md) | `feat/p3.3-admission-queue` | Reserved |
| [ ] | P3.4 | Pin priority and TTL | TODO | P3.3 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.4-pin-ttl/implement_plan.md) | `feat/p3.4-pin-ttl` | Reserved |
| [ ] | P3.5 | Runtime recovery and concurrency acceptance | TODO | P3.4 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.5-runtime-acceptance/implement_plan.md) | `test/p3.5-runtime-acceptance` | Reserved |

## P4 예약 child (계획 작성 중, 실제 착수 금지)

| Done | ID | Task | Status | Dependencies | Plan | Branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P4.1 | Native gateway generalization | TODO | P3 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.1-native-gateway/implement_plan.md) | `refactor/p4.1-native-gateway` | Reserved |
| [ ] | P4.2 | OpenAI and Anthropic protocol | TODO | P4.1 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.2-openai-anthropic/implement_plan.md) | `feat/p4.2-openai-anthropic` | Reserved |
| [ ] | P4.3 | Ollama Adapter | TODO | P4.2 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.3-ollama-adapter/implement_plan.md) | `feat/p4.3-ollama-adapter` | Reserved |
| [ ] | P4.4 | Optional LiteLLM integration | TODO | P4.3 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.4-litellm-integration/implement_plan.md) | `feat/p4.4-litellm-integration` | Reserved |
| [ ] | P4.5 | Gateway acceptance | TODO | P4.4 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.5-gateway-acceptance/implement_plan.md) | `test/p4.5-gateway-acceptance` | Reserved |

## P5 예약 child (계획 작성 중, 실제 착수 금지)

| Done | ID | Task | Status | Dependencies | Plan | Branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P5.1 | Immutable Registry | TODO | P4 | [plan](docs/spark-ai-platform/plans/P5-registry/P5.1-registry/implement_plan.md) | `feat/p5.1-registry` | Reserved |
| [ ] | P5.2 | Safe SparkRun import | TODO | P5.1 | [plan](docs/spark-ai-platform/plans/P5-registry/P5.2-sparkrun-import/implement_plan.md) | `feat/p5.2-sparkrun-import` | Reserved |
| [ ] | P5.3 | Recipe Forge and activation | TODO | P5.2 | [plan](docs/spark-ai-platform/plans/P5-registry/P5.3-recipe-forge/implement_plan.md) | `feat/p5.3-recipe-forge` | Reserved |
| [ ] | P5.4 | Registry acceptance | TODO | P5.3 | [plan](docs/spark-ai-platform/plans/P5-registry/P5.4-registry-acceptance/implement_plan.md) | `test/p5.4-registry-acceptance` | Reserved |

## P6 예약 Child 상세 계획
| Done | Task | 내용 | 상태 | 선행 | Plan | Branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P6.1 | Benchmark | TODO | P5 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.1-benchmark/implement_plan.md) | `feat/p6.1-benchmark` | Reserved |
| [ ] | P6.2 | Tool / Agent Eval | TODO | P6.1 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.2-tool-agent-eval/implement_plan.md) | `feat/p6.2-tool-agent-eval` | Reserved |
| [ ] | P6.3 | Proposal-only Auto-Fix | TODO | P6.2 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.3-auto-fix/implement_plan.md) | `feat/p6.3-auto-fix` | Reserved |
| [ ] | P6.4 | Proposal-only Optimizer | TODO | P6.3 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.4-optimizer/implement_plan.md) | `feat/p6.4-optimizer` | Reserved |
| [ ] | P6.5 | AI Lab acceptance | TODO | P6.4 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.5-lab-acceptance/implement_plan.md) | `test/p6.5-lab-acceptance` | Reserved |

## P7 예약 Child 상세 계획
| Done | Task | 내용 | 상태 | 선행 | Plan | Branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P7.1 | Control API and authentication | TODO | P6 | [plan](docs/spark-ai-platform/plans/P7-cockpit/P7.1-control-api/implement_plan.md) | `feat/p7.1-control-api` | Reserved |
| [ ] | P7.2 | Cockpit UI | TODO | P7.1 | [plan](docs/spark-ai-platform/plans/P7-cockpit/P7.2-cockpit/implement_plan.md) | `feat/p7.2-cockpit` | Reserved |
| [ ] | P7.3 | CLI and profiles | TODO | P7.2 | [plan](docs/spark-ai-platform/plans/P7-cockpit/P7.3-cli-profiles/implement_plan.md) | `feat/p7.3-cli-profiles` | Reserved |
| [ ] | P7.4 | UI and CLI acceptance | TODO | P7.3 | [plan](docs/spark-ai-platform/plans/P7-cockpit/P7.4-ui-acceptance/implement_plan.md) | `test/p7.4-ui-acceptance` | Reserved |

[P7 계획 수용 이력](docs/spark-ai-platform/workflow/TASK-HISTORY-05.md) — 계획 완료, 실제 TODO.

## P8 예약 child (계획 작성 중, 실제 착수 금지)

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P8.1 | Installer and migration | TODO | P7 | [plan](docs/spark-ai-platform/plans/P8-release/P8.1-installer/implement_plan.md) | `feat/p8.1-installer` | Reserved |
| [ ] | P8.2 | Backup and recovery | TODO | P8.1 | [plan](docs/spark-ai-platform/plans/P8-release/P8.2-backup-recovery/implement_plan.md) | `feat/p8.2-backup-recovery` | Reserved |
| [ ] | P8.3 | Hardware trial preparation | TODO | P8.2 | [plan](docs/spark-ai-platform/plans/P8-release/P8.3-hardware-acceptance/implement_plan.md) | `test/p8.3-hardware-acceptance` | Reserved |
| [ ] | P8.4 | Release candidate readiness and P9 handoff | TODO | P8.3 | [plan](docs/spark-ai-platform/plans/P8-release/P8.4-release-readiness/implement_plan.md) | `docs/p8.4-release-readiness` | Reserved |

[P8 계획 완료 이력](docs/spark-ai-platform/workflow/TASK-HISTORY-06.md) — 기존 기록 원문 보존.

## P9 예약 child (계획 6/6, 실제 착수 금지)

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P9.1 | Full unit and contract validation | TODO | P8 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.1-unit-contract/implement_plan.md) | `test/p9.1-unit-contract` | Reserved |
| [ ] | P9.2 | Full CPU and Fake GB10 integration | TODO | P9.1 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.2-cpu-integration/implement_plan.md) | `test/p9.2-cpu-integration` | Reserved |
| [ ] | P9.3 | Approved GB10 and engine validation | TODO | P9.2 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.3-gb10-engine/implement_plan.md) | `test/p9.3-gb10-engine` | Reserved |
| [ ] | P9.4 | Approved performance and stability validation | TODO | P9.3 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.4-performance-stability/implement_plan.md) | `test/p9.4-performance-stability` | Reserved |
| [ ] | P9.5 | Approved install and recovery validation | TODO | P9.4 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.5-install-recovery/implement_plan.md) | `test/p9.5-install-recovery` | Reserved |
| [ ] | P9.6 | Final validation and release acceptance | TODO | P9.5 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.6-release-acceptance/implement_plan.md) | `docs/p9.6-release-acceptance` | Reserved |

## P9 예약 및 시험 정책 (2026-12-16)
[구현·검증 정책](docs/spark-ai-platform/workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 및 [P9 상위 계획](docs/spark-ai-platform/plans/P9-validation/implement_plan.md). P1~P8 SOURCE_VERIFIED/TEST_DEFERRED 후 P9 집중 검증. P8.3/4 실기 및 릴리스 준비·인계, 원 시험 실행/승인 P9.3~6. P9.1~6 상세 계획/Task 등록, [P9 수용](docs/spark-ai-platform/plans/P9-validation/P9-PLAN-ACCEPTANCE.md). [이관 등록부](docs/spark-ai-platform/plans/P9-validation/TRANSFER-GROUP-INDEX.md) 572개 그룹/35 child, RA 원 ID 중복은 소유 Task와 복합 키로 구분. 기존 35 child 보존 + 6 = 41, parent 9개, 계획 50개. P0.8 기존 15개 + -5.9 = 16개, 13/16. 실제 P1~P9 TODO.

## Completion rules
[Task 완료 및 브랜치·분석 규칙](docs/spark-ai-platform/workflow/TASK-COMPLETION-RULES.md) — 기존 원문 및 동일 효력 보존. 체크리스트·실제 수용·운영 승인 분리 유지.

## Task별 소스 분석 체크포인트
[상세 체크포인트](docs/spark-ai-platform/workflow/TASK-SOURCE-ANALYSIS-CHECKPOINTS.md) — 기존 전수 표 및 분석 시점·누적 규칙의 원문을 분리 보존한다. 기존 Task 순서, 수용 조건 및 구현 전·후 분석 의무는 동일하다.

종료 규칙: 해당 Task PR의 최종 head에서 DONE/8개(또는 해당 계획의 전체) 체크 및 상태 문서를 일치시킨다. DONE은 수용된 작업 산출물 상태이며 PR 통합 여부는 별도 필드와 원격 PR 기록으로 구분한다. 미발생 merge SHA 또는 MERGED 상태는 예측 기록하지 않는다. GOV-02의 완료 표시는 이 정정 PR의 수용 대상이며 통합 결과는 원격 확인한다.


## 이전 Task 상세 이력 (원문 보존)
[TASK-HISTORY-03](docs/spark-ai-platform/workflow/TASK-HISTORY-03.md) — 기존 P0.4 종료 및 분할 이력 원문 보존, 이전 01/02 연결 유지. [TASK-HISTORY-04](docs/spark-ai-platform/workflow/TASK-HISTORY-04.md) — P1~P6 계획 수용 요약 원문 보존; 실제 TODO 및 선행 게이트 유지.
