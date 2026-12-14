# Master task checklist

P0.5 DONE 8/8 / PR #6 MERGED. P0.6 DONE 7/7 / PR #7 MERGED. P0.7 DONE 7/7 / PR #8 통합 대상(원격 확인). P0.8 TODO 0/15 (Phase별 실행 계획 -5.1~5.8, P1 착수 전). [CURRENT](docs/spark-ai-platform/workflow/CURRENT.md) 및 [Task별 세션 로그](docs/spark-ai-platform/workflow/SESSION-LOG.md)를 최신 기준으로 사용한다. 문서 크기·분할은 [문서 규약](docs/spark-ai-platform/workflow/DOCUMENTATION-STANDARD.md) 및 [정리 현황](docs/spark-ai-platform/workflow/DOCUMENT-SIZE-REGISTER.md)을 따른다. 다음부터 상세 체크포인트는 해당 로그/근거 파일에 보존하고 이 요약/체크리스트만 갱신한다.

Canonical task IDs and completion checklist. Current pointer: [CURRENT.md](docs/spark-ai-platform/workflow/CURRENT.md). Detailed plans are linked below. Phase-level P1–P8 plans are initial drafts; expand into numbered subtasks before implementation. P0.1 DONE applies only to original foundation documentation and observed baseline, not full history/CI validation.

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [x] | P0.1 | Foundation and Git baseline | DONE | — | [plan](docs/spark-ai-platform/plans/P0.1-foundation/implement_plan.md) | `docs/p0.1-foundation` | Historical direct |
| [x] | GOV-01 | Git governance and task routing | DONE | P0.1 | [plan](docs/spark-ai-platform/plans/GOV-01-git-governance/implement_plan.md) | `docs/git-workflow-policy` | #1 MERGED |
| [x] | P0.2 | Source inventory and history parity | DONE | P0.1,GOV-01 | [plan](docs/spark-ai-platform/plans/P0.2-inventory/implement_plan.md) | `docs/p0.2-source-inventory` | #2 MERGED |
| [x] | GOV-02 | Task closure consistency correction | DONE | P0.2 | [plan](docs/spark-ai-platform/plans/GOV-02-task-closure/implement_plan.md) | `docs/gov-02-task-closure` | Merge 대상 |
| [x] | P0.3 | CI and CPU baseline | DONE | P0.2,GOV-02 | [plan](docs/spark-ai-platform/plans/P0.3-ci-baseline/implement_plan.md) | `test/p0.3-ci-baseline` | #3 종료 산출물 수용 / 통합 대상 (원격 확인) |
| [x] | P0.4 | Installer, ownership and security audit | DONE | P0.2 | [plan](docs/spark-ai-platform/plans/P0.4-safety-audit/implement_plan.md) | `docs/p0.4-safety-audit` | #5 MERGED |
| [x] | P0.5 | External source and license audit | DONE | P0.2 | [plan](docs/spark-ai-platform/plans/P0.5-provenance/implement_plan.md) | `docs/p0.5-source-provenance` | #6 MERGED |
| [x] | P0.6 | Lane mapping and ADRs | DONE | P0.3,P0.4,P0.5 | [plan](docs/spark-ai-platform/plans/P0.6-lane-mapping/implement_plan.md) | `docs/p0.6-lane-mapping` | #7 MERGED |
| [x] | P0.7 | P1 technical scope and acceptance | DONE | P0.6 | [plan](docs/spark-ai-platform/plans/P0.7-p1-scope/implement_plan.md) | `docs/p0.7-p1-scope` | #8 종료 산출물 수용; 7/7; 통합 대상(원격 확인) |
| [ ] | P0.8 | Phase 0 closure and P1–P8 execution planning | TODO | P0.7 | [plan](docs/spark-ai-platform/plans/P0.8-phase-closure/implement_plan.md) | `docs/p0.8-phase-closure` | PLANNED 0/15 |
| [ ] | P1 | Recipe and engine adapters | TODO | P0.8 | [plan](docs/spark-ai-platform/plans/P1-core/implement_plan.md) | `feat/p1-core` | Umbrella; child PRs planned |
| [ ] | P2 | GB10 resource manager | TODO | P1 | [plan](docs/spark-ai-platform/plans/P2-resources/implement_plan.md) | `feat/p2-resources` | Umbrella; child PRs planned |
| [ ] | P3 | Runtime and orchestration | TODO | P2 | [plan](docs/spark-ai-platform/plans/P3-orchestration/implement_plan.md) | `feat/p3-orchestration` | Umbrella; child PRs planned |
| [ ] | P4 | Gateway and protocols | TODO | P3 | [plan](docs/spark-ai-platform/plans/P4-gateway/implement_plan.md) | `feat/p4-gateway` | Umbrella; child PRs planned |
| [ ] | P5 | Registry and Forge | TODO | P4 | [plan](docs/spark-ai-platform/plans/P5-registry/implement_plan.md) | `feat/p5-registry` | Umbrella; child PRs planned |
| [ ] | P6 | Benchmark and AI Lab | TODO | P5 | [plan](docs/spark-ai-platform/plans/P6-lab/implement_plan.md) | `feat/p6-lab` | Umbrella; child PRs planned |
| [ ] | P7 | Cockpit and CLI | TODO | P6 | [plan](docs/spark-ai-platform/plans/P7-cockpit/implement_plan.md) | `feat/p7-cockpit` | Umbrella; child PRs planned |
| [ ] | P8 | Installation and operational acceptance | TODO | P7 | [plan](docs/spark-ai-platform/plans/P8-release/implement_plan.md) | `feat/p8-release` | Umbrella; child PRs planned |

## P0.4 최신 내부 단계 상태 (2026-12-13)
8/8 — P0.4 DONE (SOURCE_ONLY 문서 범위). 종료 근거는 PR #5에 포함; 통합 완료. P0.5 DONE (정적 감사 범위). [계획](docs/spark-ai-platform/plans/P0.4-safety-audit/implement_plan.md).

## Completion rules
- DONE requires checked plan acceptance steps, evidence and commit verification; a blocked gate remains unchecked.
- IN_PROGRESS is the active documentation/audit cursor, not proof an execution has started.
- Update checklist, active plan, CURRENT, implementation status and session log in one change. Keep task IDs stable; record split/added tasks and dependencies here.
- Hardware approval is separate; a phase may have source-only evidence without operational certification.

Branch and PR selection follows [Git workflow](docs/spark-ai-platform/workflow/GIT-WORKFLOW.md). The active task branch and PR are recorded in CURRENT.md; discover live state before work.

See [task branch and PR map](docs/spark-ai-platform/workflow/TASK-BRANCH-PR-MAP.md) for exact routing and proposed child reservations. GOV-01 및 P0.2 통합 완료. GOV-02는 종료 문서 정정 전용이며 P0.3 실제 작업은 정정 통합 후 재개한다.

신규 Task는 문서 규약에 따라 계획/브랜치 예약/PR 제목을 함께 등록한다. 정상 Task Git 작업은 상시 위임 아래 자동 수행하며 신규 메시지는 한국어로 작성한다.

소스 분석은 [파트별 통합 인덱스](docs/spark-ai-platform/audits/source-analysis/README.md)와 문서 규약에 따라 영구 기록한다. 분석 문서 생성은 Task 완료를 뜻하지 않는다.

## Task별 소스 분석 체크포인트
기존 Task 순서와 수용 조건을 유지한다. 분석은 별도 일괄 Phase가 아니라 해당 Task의 내부 단계이며 아래 시점에 필요한 범위만 수행한다. 각 implement_plan.md에 체크포인트를 삽입하고 P1~P8 child Task 생성 시 상속한다.

| Task | 분석 파트 | 실행 시점 |
|---|---|---|
| P0.2 | SA-01/02/05 | 진입점 매핑 전 |
| P0.3 | SA-08 | CI 및 CPU 시험 전 |
| P0.4 | SA-01/02/04/05/06/09 | 설치·권한·보안 감사 전 |
| P0.5 | SA-10 | 출처 및 라이선스 판단 전 |
| P0.6 | SA-03/07/11 | Lane 매핑 및 ADR 전 |
| P0.7 | SA-03/07/11 | 범위 및 수용 조건 확정 전 |
| P0.8 | SA-01~11 (기존 근거·변경 영향 중심) | Phase 0 종합 점검 및 후속 계획 확정 전 |
| P1 | SA-03/07 | Recipe 및 Adapter 구현 전 |
| P2 | SA-04/05 | 자원 정책 구현 전 |
| P3 | SA-02/05 | Lifecycle 및 Journal 구현 전 |
| P4 | SA-06 | 프로토콜 구현 전 |
| P5 | SA-07/10 | Registry 및 Forge 구현 전 |
| P6 | SA-08 | Benchmark 및 평가 구현 전 |
| P7 | SA-09/06 | Cockpit 및 CLI 구현 전 |
| P8 | SA-01/02/05/08/10 | 설치·복구·릴리스 준비 전 |

구현 전 기존 분석과 기준 SHA를 확인하고 검증 후 변경 근거를 누적한다. 기존 기록을 삭제하거나 요약으로 대체하지 않는다.

종료 규칙: 해당 Task PR의 최종 head에서 DONE/8개(또는 해당 계획의 전체) 체크 및 상태 문서를 일치시킨다. DONE은 수용된 작업 산출물 상태이며 PR 통합 여부는 별도 필드와 원격 PR 기록으로 구분한다. 미발생 merge SHA 또는 MERGED 상태는 예측 기록하지 않는다. GOV-02의 완료 표시는 이 정정 PR의 수용 대상이며 통합 결과는 원격 확인한다.

P0.4 사용자 승인 결함 보완: SA08-F05 SOURCE_ONLY CLOSED / PASS (수정 검증 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d, CI 48921488203 SUCCESS); P0.3 원본 FAIL 이력 보존. P0.4 3/7 유지, 다음 단계 4. 운영 미인증.

2026-12-12 최신 P0.4: 4/7, 위 SA08-F05 종료 시점 3/7은 역사적 기록. 단계 1 재점검 [근거](docs/spark-ai-platform/audits/source-analysis/README.md). PR #5 Draft, 단계 5 부분 기록 수용 검토 다음, 단계 6/7 미완료.

2026-12-12 P0.4 범위 정정: 사용자 지시: SA-01/02는 P0.4에서 전체 소스 감사 범위를 마감하고, SA-04/05/06/09는 P0.4 관련 안전 경계 전체를 마감한다. 기존 대표 근거와 단계 2~4 수용 기록은 보존하되 단계 1을 보완 OPEN으로 되돌린다(현재 3/7, 이전 4/7은 역사적 범위 수용). 단계 5 부분 결과도 보존. 후속 P2~P8 구현/실기 및 별도 승인과 소스 감사 종료를 혼동하지 않는다. [필수 마감 범위](docs/spark-ai-platform/audits/source-analysis/README.md). 단계 1의 미완료 분석부터 진행한다.

사용자 지시 2026-12-12: 다른 세션에서 P0.4-1 재점검 중. 이 세션은 단계 5~7의 독립 가능한 작업을 진행하되, 단계 1 재수용과 신규 위험/근거 대조가 끝나기 전에는 단계 7 최종 수용 및 Task DONE을 강제하지 않는다. 7/7 달성하더라도 PR #5 Merge 금지, Draft 유지, 사용자 별도 명시 승인까지 MERGE_HOLD. 기존 상시 Merge 위임에 대한 이 PR 한정 예외이며 다음 P0.5 착수/통합도 보류. 각 커밋 직전 최신 PR head를 확인하고 non-force CAS로 병행 기록을 보존한다.
단계 5 소스 검토/이전 제안 수용, 현재 4/7 (단계 1 OPEN, 단계 2~5 DONE). 단계 6/7 진행 중에도 병행 근거 보존 및 최종 수용 재대조.

2026-12-12 P0.4 단계 1 보완 A: 입력 c4d5874c1f5240ca8d130ddd07ee4ec8fe894e9a, CI 48928397912 SUCCESS. systemd 25 unit/2 launcher 실제 조회 및 고정 인벤토리 blob 27/27 일치, 추가 unit 3개 조회. SA-05에 지시문·선별 launcher 내부 및 위험 근거 누적, SA04-F09 후보 추가. 단계 1 OPEN, 전체 4/7(병행 단계 5 수용 유지), 운영 NOT_RUN. 다음 단계 1: SA-01/02 installer 모드·helper 및 unit/launcher 렌더·설치 호출자, 제거·복구 분기. 병행 단계 6 위험 등록부에 신규 후보 최종 대조 필요. MERGE_HOLD 유지. [근거](docs/spark-ai-platform/audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md).

2026-12-12 단계 1 보완 B: 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f CI 48929855169 SUCCESS. 20개 installer parser/render/install/remove, systemd 27 template 주요 생성 호출자, 추가 3 unit 호출자 및 공통 helper/pending 전환 근거 기록. SA05-F10 후보 추가, 단계 6 초안 53개에 신규 후보 1개 반영(54개, 최종 대조 미완료). 단계 1 OPEN, 전체 4/7, MERGE_HOLD 유지. 다음: 20개 installer 모드별 실제 부작용/실패/복구와 공통 helper 내부, root get/install/uninstall/switch 전체 분기. 운영 NOT_RUN. [근거](docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md).

## 외부 비교 분석 체크포인트 (2026-12-12)
[외부 연구 인덱스](docs/spark-ai-platform/research/README.md) 및 [채택 추적표](docs/spark-ai-platform/research/decisions/FEATURE-ADOPTION-MATRIX.md)를 추가한다. P0.5: R-01~03/D-03 exact source/license, P0.6: C-01~10/D-01~04 비교 및 ADR, P0.7: 기능/계약/Task/검증 추적, P1~P8: 각 계획의 관련 기능 구현 전 재검토. 기존 Task ID, 완료 상태, 의존성 및 기존 수용 조건 유지. P0.4의 단계 변경 없음, PR #5 MERGE_HOLD 및 P0.5 착수 보류 유지.

2026-12-12 사용자 지정: [P0.4-8](docs/spark-ai-platform/plans/P0.4-safety-audit/implement_plan.md) 최초 외부 비교 분석 영구 보존을 상위 P0.4의 8번째 내부 단계로 등록. 문서 복원 범위 DONE (커밋 ae6169018272c3b738dedbe8d210bf114dc86d76, CI 48931132991 SUCCESS). 기존 단계 1~7 및 역사적 7개 기준 기록 보존, 현재 5/8. P0.4 IN_PROGRESS, PR #5 Draft/MERGE_HOLD(8/8에도 적용), P0.5 착수 보류. 별도 브랜치/PR 없음. 외부 정밀 재감사는 후속 계획 유지.

2026-12-12 P0.4-1 보완 C1: 사용자 지시로 이 세션은 P0.4-1 소스 분석만 진행한다. 입력 ae6169018272c3b738dedbe8d210bf114dc86d76, CI 48931132991 SUCCESS. 7/20 installer(clipstral/embeddings/OCR/image/image-h3/video/speech) mode 내부 주요 변경·실패·복구 근거와 SA01-F11/F12 소스 후보 기록. 20개 parser/27 template 기존 근거 유지. 다음: 남은 13개 text installer 및 공통 helper, root 전체 분기 및 다른 SA 안전 범위. 단계 1 OPEN; 병행 단계 8 수용으로 5/8 유지, 다른 단계 판정/위험 등록부/제품/운영 변경 없음. MERGE_HOLD 유지. [근거](docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 C2: 입력 23604a99e945d5fcfda119813b6de7e437961ed0, CI 48931809717 SUCCESS. 나머지 13개 엔진 installer의 주요 mode 내부 변경/실패/복구 및 공통 helper 선별 근거 분석, C1 포함 20/20 주요 mode 경계 기록. SA01-F13/F14 상세 소스 후보, 기존 SA02/04/05 근거 보강. 전체 helper/root 및 다른 SA 안전 범위 미완료. 다음: 공통 fetch/patch/PLE/file-checker/cleanup helper 전수 및 root 분기. 단계 1 OPEN, 다른 단계 판정 및 위험 등록부/제품/운영 변경 없음, MERGE_HOLD 유지. [근거](docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D1: 입력 154616739c9f13f6aa0aa501674f5398d8198a52, CI 48932661517 SUCCESS. 이전 미커밋 분석과 재조회 결과를 SA-01/02/04/05에 누적. lanes.sh 주요 함수 그룹, sglang/llamacpp helper, engine-preflight/secrets 분석, SA02-F06/SA04-F10 상세 소스 후보. C2의 vLLM/TensorFold 근거 유지. 호출자 전수 및 Python helper/PLE/file checker/root/다른 SA 안전 범위 미완료. 다음 D2: ckpt-fetch.py/gguf-fetch.py 및 patch/helper 내부. 단계 1 OPEN, 위험 등록부 및 다른 단계 판정/제품/운영 미변경, MERGE_HOLD. [근거](docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D2: 입력 ddaee8e7a4ab4745c149c9e0d59d0bc5a483a1b5, CI 48940154074 SUCCESS. ckpt-fetch/gguf-fetch/hf-progress 3개 전체 본문과 직접 호출자 선별, 기존 fixture 이름 조회. SA01-F15/SA04-F11 상세 소스 후보 및 기존 F10 보강. 실제 다운로드/fixture 실행 NOT_RUN, GGUF 관련 시험 위치 전수 미완료. 다음 D3 patch/helper, D4 PLE/file checker, D5 호출자 및 root/다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부 및 다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D3: 입력 cb03f9272a9b358e46d0599d5843ea2905986d03, 병행 head ce7c5f99340c5089f1a474f79e65766c573e71d7 CI 48951472261 SUCCESS. patch-yarn/patch-kv/patch-template/build-token-map 4개 본문, 선별 호출자 및 7개 fixture 파일 조회. SA01-F16/F17 상세 후보, SA04-F10 및 SA05-F10/SA09 근거 보강. SA08-F05 CLOSED/PASS 유지. 병행 research 변경 보존. 실제 patch/fixture 실행 NOT_RUN. 다음 D4 PLE/file-checker, D5 호출자/root 및 다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D4: 입력 7fe342b3477ffdc3fb44b224f6fb5a59a8a89aaf, CI 48951742335 SUCCESS. PLE/file checker/ATS 5개 본문 및 inventory blob 5/5, 선별 호출자/서비스/시험 3개. SA04-F12/F13/F14 상세 소스 후보, 기존 SA04-F03/F04/F05/F10 근거 보강. 실제 PLE copy/delete/ATS/fixture NOT_RUN. 다음 D5 공통 helper 호출자 전수, root 분기 및 다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 D5-A: 입력 0068e40b25cdea30c56a5890c24dbde2807ce19f CI 48956253732 SUCCESS; parent a226cc85e199630c9ef40d333f615c33617d07c3. 독립 run/prepare 및 추가 helper 8개 주요 내부/호출 경계, fixture 7개 조회. SA02-F07/SA04-F15/SA01-F18 후보. 병행 research 변경 5개 보존. D5 caller 전수/conformity CLI/default parser 미완료. 다음 D5-B lane_registry 및 20 installer caller mapping, root 및 다른 SA 안전 범위. 실제 실행/fixture NOT_RUN, 단계1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 D5-B: 입력 594bc279aaca0e879f1a11f6f2a97c36edd9f465 CI 48964633856 SUCCESS, parent c7ad94ef126f8e0a16e3c10648351a5d2c5a4a67. lane_registry/conformity 잔여 및 20 installer 직접 helper 참조 인덱스, 기존 시험 소스, 6개 SA 기준 inventory gap 93/125(문자열 지표) 기록. SA09-F09 후보. 다음 E1 root install 전체 분기, E2-E4 및 G에서 간접/외부 caller 연결. 사용자 2026-12-12 명시: P0.4-1은 정적 소스 분석 및 문서 정리만 수행한다. 실제 Engine 실행, 서비스 전환, 신규 Fixture 시험 작성/실행 및 제품 코드 수정은 범위 제외. 기존 시험 소스와 기존 결과는 근거로 조회할 수 있으며 문서 CI 상태 확인은 유지. 신규 시험이나 실기 검증은 이 단계 완료 조건이 아니며 후속 Task의 검증 후보로만 기록한다. 기존 SA08-F05 수정 및 PASS 기록 보존. 단계1 OPEN, 다른 단계/위험 등록부/제품 미변경, MERGE_HOLD. [근거](docs/spark-ai-platform/audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 E1-A: 입력 8cc000eb94dc333702aad47351869ffd785851fe / CI 48972787885 SUCCESS, 상세 기록 c3f656df9d4e5df11c583ea4ac79dcfc66c9c647. install.sh 초기화/CLI/수렴/preflight/준비/secondary 주요 분기 정적 분석, SA01-F19 후보. E1-B client/proof/systemd/start 및 앞 구간 잔여, E2-E4/F/G/H 미완료. 단계1 OPEN, 5/8, MERGE_HOLD. 신규 시험/제품/운영 변경 없음.

2026-12-12 P0.4-1 E3: 입력 37d586186c52421d55f40bc01b1f91838589985f, CI 48979921323 SUCCESS. 최신 SA-01에 이미 반영된 E1-B/E2 보존 및 확인; uninstall.sh 460행 전체 주요 분기, SA01-F23/F24 상세 후보 및 교차 근거. 다음 E4 switch-model 전체 주요 분기, F/G/H 및 E1 세부 잔여. 사용자 재확인: 정적 소스 분석 및 문서 정리만; 신규 Fixture 작성/시험, 실제 Engine 실행, 서비스 전환, 제품 수정 제외(완료 조건 아님). 단계1 OPEN, 5/8, 위험 등록부/다른 단계 미변경, MERGE_HOLD.

2026-12-12 P0.4-1 E4: 입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18, CI 48982407014 SUCCESS. switch-model.sh 2989행 조회, 19개 주요 분기 범위 및 fetch/clients/general 부작용 지도, SA01-F25 및 기존 후보 교차 보강. E4 주요 지도 기록 완료. 다음 F SA01/02 수용 기준별 누락 검토, G SA04/05/06/09, H 최종 정합성. 세부 미확인 근거는 완료로 승격하지 않음. 문서 전용; 신규 시험/실기/제품 변경 제외. 단계1 OPEN, 5/8, MERGE_HOLD.

2026-12-12 P0.4-1 F-A: 입력 b3efe51149e6a841962e4e905cd9d4e90090d227, CI 48983489120 SUCCESS. dashboard/agent installer, 독립 host extras 및 build-image 총 12개 파일 주요 변경/실패/복구 경계, SA01-F26~F28 후보 및 교차 연결 기록. 기준 125개 선별 inventory SHA 문자열 대조 95/125(root4/4,lanes48/48,systemd27/27,dashboard11/15,clients2/19,servers3/12); 문자열 지표이며 분석 완료율 아님. 미발견 dashboard 4/clients17/servers9, 변경된 최신 blob 별도 대조. 다음 F-B UI/자동 lifecycle caller 및 extras 잔여/E1 세부/누락 판정, G/H. 단계1 OPEN, 5/8, MERGE_HOLD. 문서 전용, 신규 시험/제품/운영 제외, 위험 등록부 및 다른 단계 미변경.

2026-12-12 P0.4-1 F-B1: 입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1, CI 48985116824 SUCCESS. cockpit.py/lifecycle.py 및 UI base/lanes/ops 실제 소스 선별 분기, 18 action 및 자동 origin/직접 mutation 지도, SA02-F08/F09 후보와 pending/recovery/lock/취소 경계 연결. F-B2 삭제 handler/registry/direct abort/sweep 및 잔여 caller, 독립 도구 및 E1 세부/누락 판정, F-C/G/H 잔여. 문서 전용, 신규 시험/제품/운영 제외. 단계1 OPEN, 5/8, MERGE_HOLD, 위험 등록부/다른 단계 변경 없음.

2026-12-12 P0.4-1 F-B2-A: 입력 0b21964fbcced11b00d6d0847c5b08461ef83add, CI 48985512923 FAILURE(layout 검사: F-B1 상태 문서 6개 이동 경로 축약 표현). 해당 표현만 정정, 테스트/제품 변경 없음. cockpit/registry 삭제 계획·실행, reader/mount, shared refs, abort/flush/smoke/startup sweep 주요 근거 및 SA02-F10~F12 후보 기록. 다음 F-B2-B registry_snapshot/runtime helpers/image_plan/video busy 및 독립 도구 호출자와 E1 잔여, F-C/G/H. 단계1 OPEN, 5/8, MERGE_HOLD. 신규 시험/실기/제품 변경 제외, 위험 등록부 및 다른 단계 미변경.

2026-12-12 P0.4-1 F-B2-B: 입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2, CI 48985940240 SUCCESS(이전 문서 경로 정정 확인). 직전 실제 registry/PLE/cache/image/pending/video busy 및 cleanup 분석을 영구 문서에 반영; 기존 SA02-F10~F12/SA04/05 후보 보강, 신규 SA02-F13. 다음 F-B2-C 독립 도구 호출자/plugin 및 E1 세부 잔여, F-C/G/H. 단계1 OPEN, 5/8, MERGE_HOLD. 문서 전용, 신규 시험/실기/제품 변경 제외, 위험 등록부/다른 단계 미변경.

## 2026-12-12 P0.4-1 F 마감 및 범위 동결
입력 800b98044a611621227a0d4a0a83369172f4a211, CI 48987847346 SUCCESS. 최신 P0.4-8 계획 표기 정정 보존. 사용자 요청에 따라 F-B2-C 별도 진행 취소, A~F-B2-B 분석 기록 보존. F 산출물(SA-01/02 주요 mutation 경계/재사용 판단/잔여 범위) 정리 완료. 이후 G(4개 안전 범위 정리), H(최종 근거/정합성/수용 판정)만 진행하며 새 하위 단계 생성 금지. 기존 전체 수용 조건은 역사 및 현재 판정 기준으로 보존하고 미확인 안전 범위를 REVIEWED 또는 PASS로 승격하지 않는다. F 산출물 완료와 전체 파트 수용 구분; SA01/02 상태 IN_PROGRESS 유지, H에서 실제 근거 및 명시적 미확인으로 최종 판정. 신규 시험/제품/운영 제외, 위험 등록부/타 단계 미변경. 단계1 OPEN, 5/8, MERGE_HOLD.

## 2026-12-12 P0.4-1 G 마감 — 안전 범위 종합
입력 49bc0aae72e79aea71cf2dfd82b8fb878ec695db, CI 48988082315 SUCCESS. SA-04/05/06/09의 기존 후보와 실제 근거를 안전 경계별 REUSE/REFACTOR 및 미확인 범위로 종합 완료. F/G 산출물 마감, 다음은 H 최종 정합성/수용 판정 한 단계만 남음. 신규 하위 단계 없음. 전체 파트 수용을 아직 선언하지 않으며 안전 경계 미확인 및 운영 NOT_RUN을 보존한다. 단계1 OPEN, 5/8, MERGE_HOLD. 제품/시험/위험 등록부 및 타 단계 변경 없음.

## 2026-12-13 P0.4-1 H 최종 문서 마감
검토 입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 사용자 요청에 따른 F/G/H 산출물 정리 종료; F-B2-C 취소 유지, 추가 하위 단계 생성 금지. 주요 기능/호출/부작용/실패 경계, 실제 소스 근거, 재사용·재설계 판단, 미확인 범위 정리 완료. 단 기존 전체 안전 경계 수용 조건은 부분 충족이며 미확인 caller/server/client 내부 안전 범위가 존재한다. 따라서 P0.4-1 **문서 작업 종료 / 전체 수용 보류(OPEN)**, SA-01/02/04/05/06/09 IN_PROGRESS (검토 범위 SOURCE_REVIEWED), 전체 P0.4 5/8 유지. 사용자 요청의 분석 범위 동결을 전체 감사 면제나 무조건 DONE 승인으로 확대 해석하지 않는다. 추가 분석 작업을 자동 재개하지 않는다. 기존 수용 조건을 변경하려면 별도 사용자 범위 결정 필요. 실제 운영 NOT_RUN/NOT_CERTIFIED, 신규 fixture 미작성/미실행, 제품 변경 없음.
위험 등록부 읽기 대조: 기존 54행/고유 ID 54개. 지정 6문서의 자기 파트 명시 ID(정규식 문자 그대로, 범위 축약 미확장) 77개 중 미등록 34개: SA01-F11–F28(18), SA02-F06–F13(8), SA04-F10–F15(6), SA06-F07(1), SA09-F09(1). 82는 F/G의 번호 범위 집계이며 명시 문자열 집계와 다르다. 신규 후보의 실제 분류/통합은 P0.4-6 권한 범위, 이 커밋에서 등록부/타 단계 수용을 변경하지 않는다. P0.4-7 전체 수용은 보류. 기존 SA08-F05 CLOSED/PASS 및 P0.4-8 DONE 보존. PR #5 Draft/MERGE_HOLD, P0.5 미착수.

## 2026-12-13 P0.4-1 최종 수용 정정 (사용자 승인)
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자는 H 수용 보류 이유를 확인한 뒤, 합의한 정적 분석 및 문서 범위에서 P0.4-1 DONE으로 정정하는 제안에 진행을 승인했다. 이 판정은 이전 H의 OPEN 판단을 대체한다. P0.4-1 DONE / SOURCE_ONLY, P0.4 6/8 (단계 1–5 및 8 완료, 6/7 미완료). 지정 6개 SA 문서는 REVIEWED (합의된 P0.4-1 분석 범위); 주요 기능/호출/권한/부작용/실패, 실제 경로·blob·줄 근거, 재사용·재설계 및 미확인 범위 문서화를 수용 기준으로 한다. 전수 함수·분기 및 모든 안전 경계 검토 완료나 운영 안전성 PASS를 뜻하지 않는다. H/F/G의 미확인 caller/server/client 및 기타 세부 경계, 이전 전체 감사 요구와 근거를 삭제하지 않는다. 전체 감사 수용은 P0.4-7에서 남은 경계/위험과 함께 판정하며 미검토를 PASS로 승격하지 않는다. H의 위험 등록부 미반영 후보 34개는 P0.4-6 대조 대상; 위험 등록부 및 해당 단계 판정은 본 변경에서 유지. 신규 시험, 실기, 제품 변경 없음; 운영 NOT_RUN/NOT_CERTIFIED, 기존 SA08-F05 CLOSED/PASS 보존. 추가 F-B 단계 없음. PR #5 Draft/MERGE_HOLD, P0.5 미착수. 이번 작업은 단계 1 상태 정정만이며 단계 6/7 실행은 별도 작업이다.


## 2026-12-13 P0.4-6 위험 등록부 마감
2026-12-13 P0.4-6 문서 마감: 입력 70e3747a3652b5d2a556f74691f6761fca98f429, platform-ci 48995957305 SUCCESS. 기존 54행 보존 및 신규 34개 상세 후보 등록, 총 88행/고유 ID 88개. 7개 SA 상세 문서의 자기 파트 명시 ID와 대조하여 누락 0, 중복 ID 0; 축약 범위는 기존 번호 범위와 함께 보존. 동일 원인 후보는 개별 경로의 차이를 유지하고 연계 ID로 통합 대응한다. 심각도와 책임 Task는 잠정 제안이며 실제 담당자 승인/위험 해결/운영 인증이 아니다. SA08-F05 기존 CLOSED/PASS_SOURCE_ONLY 및 원본 FAIL 보존, 나머지 REVIEW/NOT_RUN. 신규 Fixture/시험/제품/Engine/서비스 변경 없음. 단계 6 DONE (등록부 문서 범위), 전체 7/8, 단계 7 최종 감사 및 최신 CI 확인 남음. PR #5 Draft/MERGE_HOLD 유지; 사용자 조건부 Merge 승인 기록, 조건 충족 전 해제 금지. P0.5 미착수.


## 2026-12-13 P0.4-7 최종 감사 마감
2026-12-13 P0.4-7 최종 감사: 입력 223f521868ce4485494efaf98821ec96b73dd678, platform-ci 48998746061 SUCCESS. P0.4-1~6 및 8 기존 수용 근거와 Installer/Runtime/Security audit, 위험 등록부 및 재사용·외부 연구 인덱스를 대조했다. 위험 88행/고유 88, 열 형식 오류 0, 책임 Task 미등록 0; 명시 ID 누락 0은 단계 6 근거 유지. 연구 트리 18개 파일 존재(원본별 3, 비교 10, 결정 4, 인덱스 1), 이전 연구 복원 CI 및 링크/후속 계획 근거 유지. 전체 PR diff의 비문서 변경은 이전 승인 SA08-F05 3개 경로뿐이며 이번 문서 변경은 신규 시험/제품/Engine/서비스 변경 없음. 기존 FAIL 및 SA08-F05 CLOSED/PASS_SOURCE_ONLY 보존. 나머지 위험 REVIEW/NOT_RUN, 실제 운영 NOT_CERTIFIED. 미확인 caller/server/client/세부 분기, 외부 정확 revision/license 및 성능 검증 한계 보존; 전수 안전 검토나 위험 해결을 선언하지 않는다. 사용자 승인된 문서 범위에서 P0.4-7 DONE, P0.4 8/8 DONE(산출물 수용), 통합 미실행. 사용자 조건부 Merge 승인에 따라 최신 최종 head 필수 CI 성공, 문서 정합성 및 차단 검토 없음 확인 후에만 MERGE_HOLD 해제. P0.5 미착수 및 착수 금지 유지.


## 2026-12-13 P0.4 통합 전 종료 기록
2026-12-13 통합 전 종료 체크포인트: P0.4 8/8 DONE / SOURCE_ONLY 문서 범위. 수용 head d806c0a18ffffb0145dfcfcc479a2def142dc43b, platform-ci 48999301335 SUCCESS; 기준 develop 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380. 위험 88개(87 REVIEW/NOT_RUN, SA08-F05만 CLOSED/PASS_SOURCE_ONLY), 연구 18개 문서, 기존 미확인 경계/FAIL 보존. 사용자 조건부 Merge 승인에 따라 이 종료 기록을 PR #5에 포함하고 해당 최종 head의 필수 CI 및 차단 검토/충돌 여부를 확인한 뒤 merge commit 방식으로 통합한다. 실제 Merge SHA와 결과는 아직 미발생이며 GitHub PR 기록 및 통합 커밋을 권위 있는 근거로 사용한다. 이 기록은 완료 처리의 책임을 다음 Task로 넘기지 않는다. 통합 후 P0.4 재개 금지, 활성 Task/브랜치 없음; P0.5는 TODO / 착수 금지(사용자 별도 지시 대기). 이번 변경은 문서만, 신규 시험/제품/운영 변경 없음.


2026-12-13 P0.5 착수: 사용자 진행 승인으로 기존 착수 보류 해제. PR #5 MERGED, develop 5c5bfa09c519ea8690ab0dab507be0e5300f8426, 통합 platform-ci 49001461437 SUCCESS. 기존 P0.5 브랜치 동일 SHA에서 재개. P0.5-1 부분 근거: 3개 LICENSE 원문 조회 및 Orchestration tree/개별 MIT 허가 사용자 확인. 0/8, 다음 D-03 후보 파일/함수/줄/의존성 대조. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 이 변경의 CI/PR은 원격 확인.


2026-12-13 P0.5-1 부분 대조 A: 입력 4bb69b4cd672a5d2a56d2d019c2028a349727109, PR #6 OPEN Draft, platform-ci 49002995392 SUCCESS. 외부 고정 revision 18개 파일(각 원본 6개)의 blob/선언 행/직접 import 근거 기록. 전체 함수 및 파일별 권리 감사 아님. 0/8 유지. 다음 Studio benchmark/agent/engine 및 Orchestration launcher/guard/recipe 후보, Alzeo 기존 SA 범주 대조. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 대조 B: 입력 2fe61dde642725688bc703e3a233a7d4a6d115ba, CI 49003260572 SUCCESS, PR #6 Draft. Studio 잔여 명시 후보 13개 조회 및 선언/선별 import/Blob 기록, 누적 31개(Alzeo 6/Studio 19/Orchestration 6). 사용자 지시: 각 부분 종료마다 상세 근거·잔여 파일·재개 위치를 동일 커밋에 기록. 다음 Orchestration launcher/guard/recipe 6개(정확한 목록은 감사 상세), 이후 Alzeo 범주별 SA 대조. 0/8 유지; 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 대조 C: 입력 e00de22205d5b904e0147253ef7e774ecccddd0f, CI 49003725910 SUCCESS, PR #6 Draft. Orchestration 잔여 6개 고정 revision 본문/Blob/선별 선언·명령 근거 기록. 누적 명시 후보 37/37 (Alzeo 6/Studio 19/Orchestration 12), 전체 함수/권리/의존성 수용 아님. 다음 Alzeo installer/Lane/systemd/diagnostic/bench/tests 기존 SA-01/02/04/05/08/09 근거 대조 및 단계 1 수용 조건 확인. 상세 감사 문서에 재개 위치 보존. 0/8 유지, 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 D 및 단계 1 수용: 입력 b9677a1ac523ffe594f70d2769519603d4dfb104, CI 49003978283 SUCCESS, PR #6 Draft. Alzeo 계승/외부 비교/프로젝트 tree 3개 대조, R-01 명시 22개 경로 기준선/프로젝트 blob 22/22 동일, 7개 SA 상세 근거 연결, 추가 5개 직접 조회(Studio hostinfo/vitals/db/sparkrun_service, Alzeo sudoers 시험). A–D 누적 42개 고유 직접 조회. 단계 1 비교 근거 범위 DONE, 1/8; 파일별 권리/전이 의존성 및 미확인 경계 유지. 다음 P0.5-2 SA-10 실제 출처·이미지·pin·라이선스 근거 누적. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.
