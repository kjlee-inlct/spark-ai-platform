# P0.7 — P1 scope and acceptance

Status: DONE (7/7, 기술 설계 산출물 수용; PR #8 통합 대상, 원격 확인). Dependencies: P0.6. Scope: SOURCE_ONLY unless separate approval.

## Goal
P1의 최소 기술 설계 범위(Recipe, Engine Adapter, 두 distinct engine fixture, 계승 Lane 호환 및 수용 조건)를 정의·수용한다. 전체 P0 게이트/미해결 차단의 최종 검토, Phase 간 정합성 및 P1~P8 child별 상세 실행 계획은 [P0.8](../P0.8-phase-closure/implement_plan.md)의 책임이다. P0.7의 기술 설계·필수 수용 조건은 유지하며 P0.8은 기존 결과를 재사용한다.

## Read first
Read P0 evidence, roadmap and contract drafts.

## Implementation checklist
- [x] [기능 채택 추적표](../../research/decisions/FEATURE-ADOPTION-MATRIX.md)의 각 기능을 Task, 계약, 수용시험 및 라이선스/미확인 근거에 연결한다. 후속 Task 계획에 해당 비교 재검토 시점을 명시한다.
- [x] 소스 분석 체크포인트 (SA-03, SA-07, SA-11): P1 범위 및 수용 조건 확정 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 계약과 구현의 차이.
- [x] P1 직접 관련 게이트·위험·선행조건 선별: 기존 P0 감사/권리/검증 근거를 활용해 P1 설계·fixture·호환 범위에 영향을 주는 조건, 차단/미확인 및 책임을 기록한다. 전체 P0 게이트와 모든 미해결 차단의 종합 검토는 P0.8-1~3으로 이관한다. 필수 게이트 면제·권리 승격 금지.
- [x] 두 distinct engine fixture 및 Recipe Schema/Engine Adapter 수용시험 명세: 엔진 선택 근거, 정상·부정·회귀 사례와 예상 결과를 기술적으로 정의한다. Fixture 제작·시험 실행은 P1, child별 실행 파일·명령·일정·추적 구체화는 P0.8-5.1 책임.
- [x] P1 기술적 구현 단위·모듈 경계 설계: 예약 P1.1~P1.4의 기술 범위, 입력/출력 계약 및 기술적 선후관계, 제외 범위를 정의한다. 최종 child별 독립 계획, 대상 파일, 브랜치/PR 경로 및 세부 검증 실행 계획은 P0.8-5.1에서 확정한다. 기존 예약 ID·의존성·수용 조건 유지.
- [x] P1 설계 결정 및 이관: 기존 승인된 설계와 이번 기술 결정, 미결정 사항·운영자 검토 필요 사항을 구분하고 P0.8-3/4/5.1에 연결한다. 전체 Phase의 차단 해소/운영자 승인 판정은 P0.8 및 지정 후속 Task 책임.

- [x] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
P0.7 기술 설계 범위 수용 보고서(P0.8 최종 점검 입력), P1 기술 계획 및 수용시험 명세, P1.1~P1.4 기술 단위/의존성/미결정 목록. P0.8-5.1에서 이 결과를 재사용해 child별 상세 실행 계획과 master checklist를 확정한다. P0.8 통합 전 P1 구현/브랜치 활성화 금지.

## P0.7 ↔ P0.8 책임 조정 (2026-12-15, 사용자 승인)
기존 단계 번호 1~7 및 DONE 2개를 그대로 유지한다. [조정 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/78ee2e9f4a00825cceed1e6468e483faf85888df/docs/spark-ai-platform/plans/P0.7-p1-scope/implement_plan.md)의 모든 수용 요구사항을 아래에 대응시키며 삭제/면제하지 않는다. 완료 근거는 변경하지 않는다.

| 기존 단계 | P0.7 책임 | P0.8 재사용/이관 책임 |
|---|---|---|
| 1~2 | DONE: 기능 추적·SA-03/07/11 분석 | P0.8-2/6 기존 근거 링크, 변경·누락만 확인 |
| 3 | P1 직접 관련 위험·선행조건 | P0.8-1~3 전체 P0 게이트/미해결 차단 검토 |
| 4 | 두 엔진 Fixture, schema/adapter 기술 수용 명세 | P0.8-5.1 실행 계획으로 구체화, -6 전체 추적 정합성 |
| 5 | P1 기술 단위·모듈 경계 및 기술 의존성 | P0.8-5.1 child별 상세 실행 계획, -7 전체 의존성 검증 |
| 6 | P1 설계 결정 및 미결정/승인 필요 사항 | P0.8-3/4 전체 차단·공통 경계 분류, -5.1 실행 반영 |
| 7 | 기존 소스 분석 마감 및 P1 설계 범위 수용 | P0.8-7/8 종합 검증·최종 수용, 기존 근거 재사용 |

P0.7-7의 소스 분석 마감 조건(신규 근거, 변경 영향, 이전 분석·실패·수용 조건 보존)은 그대로 유지한다. 새 설계 이슈 없이 기존 완료 분석을 반복하지 않는다.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
입력 fea1f077a4701472bac21cfadce3a691d93a0f46; PR #7 MERGED, 최종 head efabf8b015d198329e230906b7a6af837d920792 / CI 49252606580 SUCCESS, develop push CI 49252791010 SUCCESS. 기존 P0.7 branch 동일 입력에서 재개. P0.7-1 부분: F01~F12 12/12, P0.5-7 후보 24/24 고유·합집합 확인, 6 계약 및 수용시험 계획을 [기능 추적표](../../research/decisions/FEATURE-ADOPTION-MATRIX.md)에 연결. 다음 P1~P8 계획의 재검토 시점 갱신 후 단계 1 체크. 신규 제품 시험 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. 이번 head의 PR/CI는 원격 확인. Phase 0 final closure is P0.8; retain all P0.7 acceptance conditions.

2026-12-15 P0.7-1 DONE (계획 추적 범위): 입력 `7c537e0bb60d60685b18c3d2d2f599a1c3fe723d`, PR #8 OPEN Draft. F01~F12의 기존 관련 Phase를 8개 후속 계획에 연결하고 예약 child별 구현 전 및 Phase 수용 재검토 배치를 기록했다. 기존 체크리스트/권리/위험/Task 의존성 유지. 실제 제품 시험 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. 다음 단계 2 SA-03/07/11 계약·구현 차이 검토. 최종 head의 문서 CI는 원격 확인.

2026-12-15 P0.7-2 DONE (정적 범위): 입력 `718212908c458bf3d8971e772689093e31bb1423` / platform-ci 49357545106 SUCCESS. [SA-03/07/11](../../audits/source-analysis/README.md)의 기존 근거를 재사용하고 9개 고유 원본의 관련 줄 및 blob, 12개 제품 문서·6계약 blob, 최신 4 ADR을 대조했다. GAP01~05 각 파트 및 Adapter 경계를 P1 후보 child/후속 Phase에 연결. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. 다음 단계 3 P0 게이트 및 미해결 차단 검토.

2026-12-15 계획 조정(사용자 승인): 입력 `78ee2e9f4a00825cceed1e6468e483faf85888df` / platform-ci 49360772719 SUCCESS. P0.7-3~6 책임을 P1 기술 범위에 한정, 전체 P0 종합 검토 및 child 실행 상세는 P0.8로 이관. P0.7 2/7 유지, P0.8 TODO 0/15(분할된 내부 단계). 이 변경은 계획 조정이며 새로운 단계 완료가 아니다. 다음 P0.7-3 P1 직접 관련 게이트·위험·선행조건 선별.

2026-12-15 P0.7-3 DONE (정적 선별): 입력 `4eb6451faf9cb692dec9e3f9953dba37513d6243` / platform-ci 49364260038 SUCCESS. [P1 게이트·위험·선행조건](P1-GATES-AND-RISKS.md)에서 88개 등록부 중 P1 직접 책임 4개, 24개 권리 후보 중 P1 직접 책임 9개 및 대표 공통 경계, P1 착수/검증/권리 조건을 연결했다. P1은 후속 Phase의 공통 Recipe/Adapter 기반이며 P2~P8의 전체 위험·계획 검토는 P0.8에 유지. 기존 위험/권리·정책 미변경. P0.7 3/7, P0.8 0/15, P1 착수 미충족. 다음 P0.7-4 두 distinct engine fixture 및 schema/adapter 수용시험 명세. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

2026-12-15 P0.7-4 DONE (기술 명세): 입력 `719be9fcef2a70b0d4359c58b127e7c4ae8c0bf6` / platform-ci 49368565824 SUCCESS. [P1 Fixture 및 수용시험](P1-FIXTURE-ACCEPTANCE.md)에서 vLLM(CA02)/llama.cpp(CA03) 합성 fixture 선정, 기존 unit/installer 4개 blob 및 관련 줄 재조회·일치. Recipe 11/Adapter 12/Lane 회귀 6의 총 29개 기술 시험 그룹과 예상 결과, ENGINE 10개 연산, 4개 직접 위험 및 권리/실행 제한을 연결했다. Fixture 제작/제품 시험 NOT_RUN, P0.8 0/15, P1 착수 미충족. P0.7 4/7, 다음 P0.7-5 기술 단위·모듈 경계 설계. 정확한 구현 파일/명령/세부 canonicalization 및 child 실행 계획은 P0.8-5.1/P1에 유지.

2026-12-15 P0.7-5 DONE (기술 경계): 입력 `8c4d97cb1c977642ef9603ee3c8fce37fe859763` / platform-ci 49370342813 SUCCESS. [P1 모듈 경계](P1-MODULE-BOUNDARIES.md)에 예약 child 4개 순서 및 입출력/제외 범위, 논리 모듈 9개, ENGINE 10개 연산, P2~P8 소비·책임, 29개 시험 그룹을 연결했다. P0.8-5.1 상세 파일/자료형/명령/child 수용 계획 및 P0.8-4/6/7 전체 정합성에서 후속 Phase 요구의 실제 차이를 P1 계획에 반영한다. 기존 조건 보존, 실제 구현·시험 NOT_RUN, P0.8 0/15, P1 착수 미충족. P0.7 5/7, 다음 P0.7-6 설계 결정 및 이관.

2026-12-15 P0.7-6 DONE (설계 이관): 입력 `bd7bd9d9ae362514cc58219f8878fead718b2112` / platform-ci 49376569661 SUCCESS. [설계 결정 및 이관](P1-DESIGN-HANDOFF.md)에 기존 ACCEPTED_DESIGN ADR 4개, P0.7 기술 결정 6개 범주, 미확정 실행 상세와 P0.8 책임 11개 범주, 별도 승인·증거 필요 항목을 연결했다. 새 ADR/권리/위험 판정 없음. P0.8-3/4/5.1 및 후속 Phase 피드백·최종 수용 연결. P0.7 6/7, P0.8 0/15, P1 착수 미충족. 다음 P0.7-7 소스 분석 마감 및 P1 기술 설계 수용. 제품/fixture 시험 NOT_RUN, 운영 NOT_CERTIFIED.

2026-12-15 사용자 추가 요구(원본 저장소 신규 commit 대응): 입력 `c9f64898fd9c1e47ba77defccacbf035f9708755` / CI 49378999773 SUCCESS. [UPSTREAM-POLICY](../../UPSTREAM-POLICY.md)의 기존 선별 포팅 정책에 발견·SHA별 분류·추적·별도 PR·검증·rollback·활성 Task 재개 절차를 보강하고 P0.8 및 P8 계획에 연결했다. P0.7-7 최종 검토 중 추가 요구 반영으로 6/7 유지. 원본 신규 commit 실조회/포팅·자동화·운영 미실행. 다음 P0.7-7에서 이 변경 포함 최종 문서 검토 및 수용.

2026-12-15 사용자 범위 확대: 입력 `a4b81bb12f3b8c0eae9559faf608540702bf46c4` / CI 49380483933 SUCCESS. [UPSTREAM-POLICY](../../UPSTREAM-POLICY.md) 및 [연구 인덱스](../../research/README.md)에 R-02 Spark Studio/R-03 Orchestration Stack 지속 갱신 검토·권리/독립 포팅 경계를 추가하고 P0.8 공통 인덱스 및 기존 단계에 연결했다. 실제 외부 조회/포팅/자동화 없음. P0.7 6/7 유지, 다음 P0.7-7 최종 수용.

2026-12-15 P0.7-7 DONE: 입력 `019b07134e18ffa035f156e8230775a97fe9053d` / platform-ci 49380889890 SUCCESS. [종료 보고서](../../audits/P0.7-CLOSURE.md) 및 SA 상세/인덱스에 마감 근거 누적. 원본/참고 저장소 갱신 절차 포함 전체 문서 범위 수용, 기존 위험·권리·실패 및 수용 조건 보존. P0.7 DONE 7/7, PR #8 최종 head 필수 CI/검토 및 통합 대기(실제 원격 확인). P0.8 0/15, P1 착수 미충족. 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
