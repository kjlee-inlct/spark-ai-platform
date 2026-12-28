# P0.6 — Lane mapping and ADRs

**GOV-04 원격 관측 기준:** PR #7 MERGED (7/7 설계 범위). [CURRENT](../../workflow/CURRENT.md) 및 실제 PR이 최신 상태 기준이며 아래 기존 입력/통합 대기·TODO 등은 당시 기록이다. 이전 수용·시험 및 기능 차단 이력 보존.

Status: DONE (7/7; SOURCE_ONLY design acceptance; PR #7 integration pending final gate). Dependencies: P0.3,P0.4,P0.5. Scope: SOURCE_ONLY unless separate approval.

## Goal
Map inherited lanes and decisions into proposed contracts.

## Read first
Read audits, lanes/ scripts, systemd templates, dashboard/lifecycle.py, contracts/.

## Implementation checklist
- [x] [외부 비교 분석](../../research/README.md)의 C-01~C-10 및 D-01~D-04를 P0.5 검증 근거와 대조하여 채택/미채택, 단일 실행 권한, Recipe, Gateway 및 migration ADR에 연결한다. 원래 비교 기록을 보존한다.
- [x] 소스 분석 체크포인트 (SA-03, SA-07, SA-11): Lane 매핑 및 ADR 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 엔진별 차이 및 기존 계약.
- [x] Map all lanes and unique execution/resource capabilities. [Lane 지도](../../audits/LANE-CONTRACT-MAP.md), [정적 수용](../../audits/LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md).
- [x] Identify compatibility adapters and duplicate control paths. [Adapter 및 제어권 지도](../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md).
- [x] Write ADRs for Alzeo base, single authority, universal recipe and gateway. [ADR-0001](../../adr/ADR-0001-ALZEO-BASE.md), [ADR-0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [ADR-0004](../../adr/ADR-0004-NATIVE-GATEWAY.md).
- [x] Define migration order preserving inherited behavior; review risk and rollback. [Migration/rollback 설계](MIGRATION-ROLLBACK.md).

- [x] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
audits/LANE-CONTRACT-MAP.md; adr/ADR-0001 through ADR-0004; [migration/rollback](MIGRATION-ROLLBACK.md).

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
선행 Task P0.3/P0.4/P0.5 수용 및 통합 확인. P0.5 PR #6 MERGED, develop `ea0a534ed7cfb1b5827928dd85196ca53e64645f`, platform-ci 49203048971 SUCCESS.

2026-12-14: P0.6 0/7 (첫 체크리스트 부분 진행): C-01~C-10 및 D-01~D-04 14/14 입력과 ADR 예정 번호·기술 방향 연결. F01~F12별 상세 채택/제외·권리 게이트 대조 및 첫 체크리스트 수용 판단 남음. SA-03/07/11, Lane 매핑, ADR 파일, migration 미착수. 제품 변경 없음; 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [비교 입력 추적](../../INTEGRATION-MATRIX.md). 실제 권리 G1~G8 미통과 상태 유지. 신규 제품 시험 없음. 기존 체크리스트·수용 기준 변경 없음.

2026-12-14: P0.6-1 DONE (비교 및 ADR 입력 연결 범위), P0.6 1/7. 입력 cf8ab420f515d6fdd97f05a75ffa29dffa1731f5, platform-ci 49204272578 SUCCESS. C/D 14개·F01~F12·후보 24개·G1~G8 역매핑 정합성 확인, 누락/중복 후보 0. 예정 ADR 4개 입력 초안 생성(PROPOSED, 최종 작성/수용은 단계 5). 실제 권리 미통과/차단 및 기존 분기 판정 유지. 다음 P0.6-2 SA-03/07/11 소스 분석. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [기능별 선정 및 ADR 입력](../../INTEGRATION-MATRIX.md). 단계 5~7은 미완료 유지.

2026-12-14: 입력 ebc3e4611b37dd28676297fe348ccae8e6984672 / platform-ci 49204640098 SUCCESS. P0.6 1/7, 단계 2 부분 진행: SA-03 REVIEWED (엔진 공통 helper 6개 관련 범위 직접 검토, 기존 lanes/경로+blob 39/39 동일 확인). Registry 22개 Lane 선언, 엔진별 준비/실행/관측 경계 및 Adapter 계약 차이 기록. 다음 SA-07 registry/recipe, 이후 SA-11. P0.6-2 체크박스 미완료 유지. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [SA-03 상세](../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md). 기존 체크리스트 유지.

2026-12-14: 입력 1697db7ba218203686830191ecfe8c1795986d15 / platform-ci 49213244430 SUCCESS. P0.6 1/7, 단계 2 부분 진행: SA-03/07 REVIEWED. SA-07 실제 파일 4개 조회, 기존 Recipe 2 Lane/1 engine/9 builtin과 Registry 22 Lane 경계, identity/검증/관측/activation/증거 계약 입력 SA07-GAP01~05 기록. 다음 SA-11 문서·계약 정합성. P0.6-2 체크박스 미완료 유지. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [SA-07 상세](../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md). 기존 체크리스트 유지.

2026-12-14: 입력 ea5c0000e2b7f6640a74b95af758815eae53faa1 / platform-ci 49215657226 SUCCESS. P0.6-2 DONE (SA-03/07/11 정적 체크포인트), P0.6 2/7. SA-11 제품 문서 12개·계약 6종·ADR 입력 4종 대조, SA11-GAP01~05를 후속 기존 단계에 연결. 문서 21 Lane vs registry 22 선언 차이 및 OCR/CPU side-service, 실행권한·Gateway·증거 경계 기록. 다음 P0.6-3 전체 Lane 실행/자원 기능 매핑. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [SA-11 상세 및 단계 2 수용](../../audits/source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md). 단계 3~7 미완료 유지.

2026-12-14: P0.6-3 부분 진행: 입력 7d1641e1ad38e40a623d27856b189173b46e2e52, platform-ci 49216349585 SUCCESS. Registry 22/22 Lane의 unit/installer 경로 존재 및 blob, 29개 고유 switch target, engine/kind/port/served/provider/b12x/fits_64 선언을 LANE-CONTRACT-MAP에 연결했다. GPU switch 18, GPU side-service 1, CPU side-service 3. 실제 template/target별 세부 실행 인자 및 resource 계약 대조 남음. P0.6 2/7 유지, 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [Lane 지도](../../audits/LANE-CONTRACT-MAP.md).

2026-12-14: P0.6-3 DONE (정적 실행/자원 매핑 범위): 입력 45690edb075f013e617948ff8a19ef7eef2faaa6, platform-ci 49224057018 SUCCESS. 22개 Lane unit 본문 및 추가 template/launcher 4개 선별 조회, 29/29 switch target의 registry 지도·boxmem·switch parser 일치, 64GB 허용 Lane 3개 및 heavy target 2개 제한 확인. 실행 인자·preflight·stop·engine별 자원 계약 및 UNKNOWN 기록. P0.6 3/7, 다음 P0.6-4 호환 Adapter 및 중복 제어 경로. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [상세 근거](../../audits/LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md).

2026-12-14: P0.6-4 DONE (정적 호환 Adapter·중복 제어 경로 식별): 입력 c99998eca7da86e390b4ef5636741a964e0fe995, platform-ci 49224497604 SUCCESS. 22/22 Lane을 8개 Adapter 군에 연결, 12개 주요 제어 경로군 및 목표 권한·위험·후속 책임 기록. 기존 명시 path/blob 43/43 일치. P0.6 4/7, 다음 P0.6-5 ADR 4종 상세 작성·수용. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [상세 근거](../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md). 단계 5~7 미완료 유지.

2026-12-14: P0.6-5 DONE (ADR 설계 결정 범위): 입력 79dc365b641989690529f921fbfa1d48bf37af33, platform-ci 49235531259 SUCCESS. ADR-0001~0004를 PROPOSED 입력 초안에서 ACCEPTED_DESIGN으로 구체화. 각 결정의 대안·이유·영향·불변조건·후속 검증과 CA01~08/CD01~12, F01~F12, G1~G8 연결을 기록. 실제 구현/권리/운영 승인 아님. P0.6 5/7, 다음 P0.6-6 migration 및 rollback 설계. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [통합 매트릭스](../../INTEGRATION-MATRIX.md).

2026-12-14: P0.6-6 DONE (migration/rollback 설계 범위): 입력 9da9c9d84c388b3c233ddb570977b7a0af63e567, platform-ci 49244848672 SUCCESS. MG00~08 개발·검증 순서, RC00~06 승인된 운영 전환 후보 게이트, 단일 authority 인계·기존 동작 보존 및 rollback/실패 조건을 CA/CD·ADR·기존 위험에 연결. P0.6 6/7, 다음 P0.6-7 소스 분석·영향·검증 마감. 실제 전환/시험 NOT_RUN, 운영 NOT_CERTIFIED. [상세 근거](MIGRATION-ROLLBACK.md). 단계 7 미완료 유지.

2026-12-14: P0.6 DONE 7/7 (정적 분석·설계 산출물 수용): 입력 c71db21b924d9d06ac6ae50e4be882c9bc9a432c, platform-ci 49249089782 SUCCESS. 전체 PR 입력 Markdown 29개, 신규 10/수정 19/삭제 0, 상대 경로 529/529, 원본 SA 9개 및 문서/계약 18개, Lane unit/installer 22/22 행 blob 일치. 기존 위험·권리 미변경. 종료 head의 CI/검토 및 PR #7 통합 후 P0.7. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [종료 근거](../../audits/P0.6-CLOSURE.md).

## Resume
모든 단계 수용 완료. PR #7 최종 head 검증 및 merge/develop 확인 후 P0.7로 이동; P0.6 반복 금지. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
