# 소스 분석 통합 인덱스

상태: ACTIVE / SOURCE_ONLY. 관련 Task: P0.2 및 후속 개발 Task. 분류 기준 입력 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3.

이 파일은 파트별 분석의 유일한 탐색 인덱스다. 파일 전체 목록은 [소스 인벤토리](../source-inventory.json), 재사용 후보는 [매트릭스](../REUSE-REFACTOR-MATRIX.md), 규칙은 [문서 규약](../../workflow/DOCUMENTATION-STANDARD.md)을 따른다. 인덱스는 상세 분석을 복제하지 않는다. 아래 경로는 조사 후보이며 완전한 파일 배정 또는 실제 호출 관계를 의미하지 않는다.

| ID | 파트 | 상세 문서 | 상태 | 연계 Task |
|---|---|---|---|---|
| SA-01 | 설치·업데이트 | [INSTALL-UPDATE 및 분할 상세 인덱스](SA-01-INSTALL-UPDATE.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4 |
| SA-02 | 실행·정지·전환·정리 | [LIFECYCLE-CLEANUP 및 분할 상세 인덱스](SA-02-LIFECYCLE-CLEANUP.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4 |
| SA-03 | 엔진·Lane·모델 준비 | [ENGINE-ADAPTERS](SA-03-ENGINE-ADAPTERS.md) | REVIEWED (P0.7-2 P1 계약 차이; P0.6 근거 재사용) | P0.6, P0.7, P1 |
| SA-04 | GB10 자원·메모리·PLE·저장소 | [RESOURCES-STORAGE](SA-04-RESOURCES-STORAGE.md), [P2.2 전체 Lane 메모리](SA-04-P2.2-ALL-LANE-MEMORY.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4, P2 |
| SA-05 | Systemd·Docker·소유권·권한 | [SERVICES-OWNERSHIP](SA-05-SERVICES-OWNERSHIP.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4, P3 |
| SA-06 | Gateway·API·프로토콜 | [GATEWAY-PROTOCOLS](SA-06-GATEWAY-PROTOCOLS.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4, P4 |
| SA-07 | Registry·Recipe·모델 설정 | [REGISTRY-RECIPES](SA-07-REGISTRY-RECIPES.md) | REVIEWED (P0.7-2 strict schema/identity/관측 경계) | P0.6, P0.7, P1, P5 |
| SA-08 | Benchmark·테스트·CI | [BENCH-TEST-CI](SA-08-BENCH-TEST-CI.md) | REVIEWED (P0.3 범위; P6 미검토) | P0.3, P6 |
| SA-09 | Cockpit·CLI·클라이언트 | [COCKPIT-CLIENTS](SA-09-COCKPIT-CLIENTS.md) | REVIEWED (합의된 P0.4-1 분석 범위; 잔여 경계 명시) | P0.4, P7 |
| SA-10 | 외부 소스·이미지·라이선스 | [PROVENANCE-LICENSE](SA-10-PROVENANCE-LICENSE.md) | REVIEWED (P0.5 정적 분석 범위; 권리 미확인 유지) | P0.5 |
| SA-11 | 기존 문서·설계·계약 | [DOCUMENTATION-CONTRACTS](SA-11-DOCUMENTATION-CONTRACTS.md) | REVIEWED (P0.7-2 제품 문서·6계약·최신 4ADR 및 P1 범위) | P0.6, P0.7 |

## 운영 방법
- 분석 전 담당 파트와 기존 기록을 확인하고, 실제 확인한 파일 및 함수, 기준 SHA, 줄 범위, 호출 관계, 제약 및 미확인 사항을 상세 문서에 추가한다.
- 여러 파트에 걸친 파일은 주 분석 문서에 근거를 기록하고 다른 파트에서 링크한다. 인벤토리의 전 파일을 검토 완료로 간주하지 않는다.
- 상태는 NOT_RUN, IN_PROGRESS, REVIEWED, STALE로 관리한다. REVIEWED는 명시된 범위의 소스 검토를 뜻하며 시험 PASS 또는 운영 인증이 아니다.
- 소스 변경 시 영향받은 기록의 SHA를 비교하여 STALE 또는 재검토 상태를 기록하고 인덱스와 상세 문서를 같은 커밋에서 갱신한다.
- 새 결함/개선 사항은 안정적인 식별자와 후속 Task 연결을 부여한다. Task 완료 여부는 task.md에서 관리한다.

## Task 내부 배치와 누적 기록
[task.md](../../../../task.md)의 분석 배치 및 해당 계획을 따른다. 기존 상세 근거는 삭제하지 않고 날짜, Task, 기준 SHA별로 추가한다. 정정된 결론도 기존 근거와 연결한다. 인덱스는 최신 상태 요약이며 과거 기록을 대체하지 않는다.

## 최신 범위 수용 및 후속 작업
- P0.2 주요 진입점 및 이력 감사: 기존 수용 범위 유지. [변경 및 보존 검토](../P0.2-CLOSURE.md).
- P0.3 SA-08: REVIEWED (CI/선별 CPU 범위), PASS_WITH_LIMITATIONS, 전체 CPU NOT_RUN, P6 Benchmark 상세 미검토. [CI 기준선](../CI-BASELINE.md). SA08-F05의 원본 FAIL 및 후속 P0.4 CLOSED/PASS_SOURCE_ONLY 별도 보존.
- P0.4: DONE 8/8, PR #5 MERGED, develop 5c5bfa09c519ea8690ab0dab507be0e5300f8426 / CI 49001461437 SUCCESS. SA-01/02/04/05/06/09 REVIEWED는 사용자 승인된 정적 분석/문서 범위에 한정한다. 미확인 caller/server/client 및 세부 분기, 과거 수용 보류와 범위 정정은 아래 이력에서 확인한다. 위험 88개(87 REVIEW/NOT_RUN, SA08-F05만 CLOSED/PASS_SOURCE_ONLY), 운영 NOT_CERTIFIED. [위험 등록부](../RISK-REGISTER.md), [종료 근거](SA-INDEX-HISTORY-05-P0.4-CLOSURE.md).
- P0.5: DONE 8/8 (정적 감사 범위, 단계 4 제한 수용), PR #6 MERGED, SA-10 REVIEWED (P0.5 범위), P0.5 develop ea0a534ed7cfb1b5827928dd85196ca53e64645f / CI 49203048971 SUCCESS. [외부 감사](../EXTERNAL-SOURCE-AUDIT.md), [CURRENT](../../workflow/CURRENT.md).

- P0.6-2 DONE: SA-03/07/11 REVIEWED (선별 정적 범위); SA-11 제품 문서 12개·6계약·4ADR, 설계 입력 5개. 후속 Lane 매핑 완료; 아래 P0.6 종료 참조. [계획](../../plans/P0.6-lane-mapping/implement_plan.md). 신규 시험 NOT_RUN.

## 분할 원문 및 인덱스
분할 입력 commit 468244601d91515b39ad77a2490b5535c5def9f2, 원본 blob 62fee5e1be16c50a8a6c06e422fb435cb5940392. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/468244601d91515b39ad77a2490b5535c5def9f2/docs/spark-ai-platform/audits/source-analysis/README.md). 기존 188줄을 연속 구간으로 보존하고 재결합 EXACT 확인. 기존 대표 경로, SA ID 11개, 상대 링크 및 기존 분석 상태 유지. 분할 상세와 대표 문서에서 증거를 함께 검색한다. 다음부터 인덱스는 최신 상태 및 링크만 갱신하며 상세 진행 이력은 해당 SA/Task 문서 및 활성 세션 로그로 누적한다.

| 상세 이력 | 원래 줄 | bytes |
|---|---|---:|
| [초기 인덱스·규칙 및 P0.2/P0.3 기록](SA-INDEX-HISTORY-01-P0.2-P0.3.md) | 1–38 | 4594 |
| [P0.4 초기 감사 및 재점검](SA-INDEX-HISTORY-02-P0.4-INITIAL.md) | 39–84 | 6036 |
| [P0.4 범위·누락 후보·이전 수용 게이트](SA-INDEX-HISTORY-03-P0.4-GATES.md) | 85–122 | 7067 |
| [P0.4 부분 분석 A~F-B2-B](SA-INDEX-HISTORY-04-P0.4-CHECKPOINTS.md) | 123–163 | 11854 |
| [P0.4 F/G/H·수용 정정·위험·종료](SA-INDEX-HISTORY-05-P0.4-CLOSURE.md) | 164–188 | 8289 |

2026-12-14 P0.6-4: 기존 SA-01/02/03/05/06/09 근거 재사용, 43개 고유 명시 path/blob 일치, 추가 선별 조회. [Adapter 및 제어권 지도](../LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md). SA 상태 및 이전 실패/미확인 범위 유지; 신규 시험 NOT_RUN.

2026-12-14 P0.6-7 종료: P0.6 DONE 7/7 (정적 분석·설계 산출물 수용): 입력 c71db21b924d9d06ac6ae50e4be882c9bc9a432c, platform-ci 49249089782 SUCCESS. 전체 PR 입력 Markdown 29개, 신규 10/수정 19/삭제 0, 상대 경로 529/529, 원본 SA 9개 및 문서/계약 18개, Lane unit/installer 22/22 행 blob 일치. 기존 위험·권리 미변경. 종료 head의 CI/검토 및 PR #7 통합 후 P0.7. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [종료 근거](../P0.6-CLOSURE.md). 기존 SA 상태·이력 및 제한을 보존한다.

2026-12-15 P0.7-2 DONE: 입력 718212908c458bf3d8971e772689093e31bb1423 / CI 49357545106 SUCCESS. SA-03/07 원본 9개 고유 blob 및 SA-11 제품 문서 12개/계약 6개 일치, 최신 ADR 4개 ACCEPTED_DESIGN 재조회. 기존 GAP 및 P1 child 후보별 수용 입력 누적. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. 다음 P0.7-3 전체 P0 게이트/미해결 차단 검토.

2026-12-15 P0.7-7 DONE: 입력 019b07134e18ffa035f156e8230775a97fe9053d / platform-ci 49380889890 SUCCESS. [종료 보고서](../P0.7-CLOSURE.md)의 기술 설계 수용 및 원본·참고 갱신 절차 연결. 기존 분석 본문·위험·권리·실패 보존, P1 실제 구현 전 관련 변경만 재검토. P0.8 최종 계획 수용 전 P1 착수 금지. 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

2026-12-15 P0.8-2: [종합 정합성 및 R-01 영향](../P0.8-CONSISTENCY-REVIEW-B.md) 수용. SA-01~11의 기존 범위 및 제한 유지. 신규 변경 후보는 관련 SA/위험/F/계약과 연결, 실제 채택 및 제품 시험 미실행. 다음 -3에서 책임/해소 기준 분류.

2026-12-18 P1.1 체크 5 검토: SA-03/07/11 기존 분석 범위 유지, 고정 원본 3/3 및 계약 3/3 일치, Reader 결함 2건 수정, 입력 8ea0fea6eb925451bcfa0beafa83a7d53384e795 / CI 50089669007 SUCCESS / 48 tests OK. [소스 검토](../../evidence/P1.1/2026-12-18-SOURCE-REVIEW.md). P1.1 독립 소스/합성 범위만, 전체 P9 NOT_RUN 및 운영 NOT_CERTIFIED. 최종 수용/통합은 체크 6.

2026-12-18 SA-03 P1.2 확장성 중간 검토: [ADR-0005](../../adr/ADR-0005-ENGINE-EXTENSIBILITY.md) 및 [계획](../../plans/P1-core/P1.2-engine-contract/ENGINE-EXTENSIBILITY.md). 5A exact CI 50177385991 SUCCESS, 5B-1 검증 대기. 기존 외부 원본 분석 및 권리 불변.

2026-12-18 5R-1B 원본 기반 중간 재평가: [Engine/artifact](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1B1-ENGINE-ARTIFACT.md), [service boundaries](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1B2-SERVICE-BOUNDARIES.md), [caller boundaries](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1B3-CALLER-BOUNDARIES.md). SA-03/04/05/06/07 기존 근거 보존, 22/29 정적 declaration 및 대표 실제 호출 대조. 실기·전수 variant/참고 비교 및 계획 판정 미완료, 기존 권리/실패 불변.

2026-12-18 5R-2A SA-03/07/11 현재 계약 및 기존 소비 경계 대조: [P1 계약 및 최소 보강](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [Legacy 수용 및 회귀](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md). 고정 source의 실제 함수/제한, 새 gap ID와 owner/검증/보류, 기존 SA 증거 유지. 계획 검토만 완료, 제품/운영 인증 아님.

2026-12-18 5R-2B1 [P2 자원](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P2-RESOURCES.md)/[P3 Runtime](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P3-RUNTIME.md) 9개 child 계획 대조, SA-02/04/05/06 및 C-04/05 기존 근거·44/44 참조 blob 일치, R-02 ADAPT 후보/R-03 접근·권리 차단 유지. 실제 채택/시험 없음; 다음 P4/P5.

2026-12-18 5R-2B2 [P4](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P4-GATEWAY.md)/[P5](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P5-REGISTRY.md) 9개 child, SA-06/07/10 근거 및 project 24/24·external 12/12 참조 일치. 기존 권리/회귀 유지, 실제 적용/시험 없음; 다음 P6/P7.

2026-12-18 5R-2B3 [P6](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P6-LAB.md)/[P7](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P7-COCKPIT.md) 9개 child, SA-08/09/06 및 project 39/39·Studio 16/16 참조 일치. 기존 권리/회귀 유지, 실제 채택/시험 없음; 다음 P8/P9.

2026-12-18 5R-2B4 [P8](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P8-RELEASE.md)/[P9](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md) 10개 child, SA-01/02/04/05/06/08/09/10, 68/72 참조 일치·4 현재 delta(2 paths) 대조. 원 그룹/권리/회귀·승인 유지; 계획만 완료, 다음 5R-3.

2026-12-18 [5R-3 종합 판정](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R3-DISPOSITION.md) DONE, P1G-01~06와 37/37 child 계획/원 그룹 보존. 5B-1 기존 mock 준비 실패만 정정, exact CI 50235248135 SUCCESS(46 Engine/48 Recipe/6 교차). 5B-2 한정 READY, 실제 제품/운영/권리 수용 아님.

2026-12-18 5B-2 SA-03/07 [형식 검증 원본 계승 및 구현 근거](../../evidence/P1.2/2026-12-18-TRUSTED-FORMAT-HANDLERS.md). 기존 실제 경로/고정 blob·함수/reader·guard 연결, 신규 trusted snapshot만 보강. 로컬 및 exact CI 50245164717 58/46/6 PASS; 5B-2 DONE, 외부 채택/운영 수용 없음.

2026-12-18 5B-3 SA-03/07 [Capability/Resource 구현·원본 의미 및 소비 경계](../../evidence/P1.2/2026-12-18-NAMESPACED-CAPABILITY-RESOURCE.md): 현재 고정 blob, 5R-1B2 CPU/thread/static fraction·GMU/nontext 차이, 기존 profile 동일 비교 재사용 및 typed optional namespace. 로컬 및 exact CI 50246890205 58/56/6 PASS; 5B-3 DONE. 외부 채택/운영 없음.

2026-12-18 5C SA-03/07 [CA01 자체 합성 확장 통합](../../evidence/P1.2/2026-12-18-SGLANG-SYNTHETIC-EXTENSION.md): P1G-05의 native/text·static fraction/DFLASH 차이를 좁은 합성 계약으로 표현; 실제 vendor/pin/format/code 채택 없음. 기존 소스 불변, 로컬 및 exact CI 50249128524 58/56/14 PASS, 5C DONE.

2026-12-19 5D SA-03/07/08 [EA/RC 확장성 검증 이관](../../evidence/P1.2/2026-12-19-EA-TRANSFER.md): 원 EA12, RC11/64 참조, P9.1 93/P9.2 17 stable variant, 59 현재 blob/128 method 및 8 주요 CI run(FAIL 2/정정) 연결. 기존 소스/권리/FAIL/전체 P9 NOT_RUN 보존. 이관 5D DONE / exact CI 50409344839 SUCCESS, 원장 7/7 및 기존 374/374 blob 일치.

2026-12-19 체크 6 SA-03/07/11 및 관련 SA-04/08 [소스 검토](../../evidence/P1.2/2026-12-19-SOURCE-REVIEW.md), [P1.2 최종 평가](../../plans/P1-core/P1.2-engine-contract/FINAL-EVALUATION.md): 173 paths, 기존 비문서 4만 수정/삭제 0, 59 pins 및 P1.3 계획 9 pins 일치, exact CI 50409669486 SUCCESS(128 methods). 제한 SOURCE_VERIFIED + TEST_DEFERRED; 실제 운영·권리·전수 P9 수용 아님.

2026-12-19 P1.3 체크 1 SA-03/07/11 및 F01/F03 [착수 원본 계승 판단](../../plans/P1-core/P1.3-lane-adapters/START-READINESS.md), [고정 pin](../../plans/P1-core/P1.3-lane-adapters/START-READINESS-SOURCE-PINS.md). 현재 9/9 SAME_BLOB, 22/29/8/9/9, 원본 caller/권리/SA 보존, P1.2 통합 CI 50411576964 SUCCESS. P1.3 구현/시험 NOT_RUN, R-01 README-only 추가 관측 및 기존 ds4 DEFER.

2026-12-19 P1.3 PR #12 Draft: 체크 2 Catalog/독립 golden 구현·로컬 22+15 PASS, exact PR CI PENDING(1/6 유지). [SA-03/07/11 구현 및 검증 근거](../../evidence/P1.3/2026-12-19-LEGACY-CATALOG.md). 기존 source/권리 및 P9 NOT_RUN 보존.

2026-12-19 체크 2 마감: P1.3 2/6 / PR #12 Draft, head b4b9ee29c277af94352826a2532db2474186b46a, CI 50418856195 SUCCESS; 165 methods(58/56/14/22/15), tree exact. 다음 체크 3 profile/alias/target resolver 및 strict synthetic provider 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후). [근거](../../evidence/P1.3/2026-12-19-LEGACY-CATALOG.md).

2026-12-19 P1.3 체크 3 profile/target/alias 및 합성 provider 구현·로컬 183 PASS, exact PR CI PENDING(2/6 유지). [SA-03/07/11 근거](../../evidence/P1.3/2026-12-19-LEGACY-PROFILE-PROVIDER.md). 기존 권리/FAIL/운영 미검증 유지.

2026-12-19 체크 3 마감: P1.3 3/6 / PR #12 Draft. 구현 head aad1aaf96be4c6a674ad125d166a96941780e2b9, tree abd647f26017d2a1e212f1cae4778913665bfc46, [CI 50421809311](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50421809311) SUCCESS; policy job 155573708425 step 3~15 SUCCESS. 실제 checkout a6363d112f24dd9d058976d7d06194c08e096a7f tree 및 두 부모 exact; Recipe 58/Engine 56/교차 14/Legacy unit 31/Legacy contract 9/boxmem 15 = 183 methods OK, SA08-F05 guard PASS. 다음 체크 4 read-only observation projection 및 P08-C02/C03 fallback/note/identity 부정 시험 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후). P9 NOT_RUN / 운영 NOT_CERTIFIED. [SA-03/07/11 근거](../../evidence/P1.3/2026-12-19-LEGACY-PROFILE-PROVIDER.md).

2026-12-19 체크 4 구현 제출: 체크 4 read-only observation projection 및 LG-05 대표 13개 로컬 PASS / exact PR CI PENDING (3/6 유지). 다음 exact CI 및 체크 4 마감; 체크 5 보류. 선행 마감 head 7a04df7c1692da034ac82b6902df22501adda7ed, [CI 50426289555](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50426289555) SUCCESS, 183 methods, tree exact. 기존 실행 경로·권리·FAIL/운영 미검증 유지. [SA-02/03/05/07/09/11 근거](../../evidence/P1.3/2026-12-19-LEGACY-OBSERVATION.md).

2026-12-19 체크 4 DONE(합성 관측 범위), P1.3 4/6, PR #12 Draft; CI 50449081535 SUCCESS, 196 methods. 다음 체크 5 LG-01~05 및 관련 RC/EA 필수 기존 회귀·diff/no-effect·P9 원 명세 이관 한정 READY(마감 문서 exact CI 및 최신 pin/delta 확인 후). [SA-02/03/05/07/09/11 근거](../../evidence/P1.3/2026-12-19-LEGACY-OBSERVATION.md).

2026-12-19 SA-03/07/11 및 SA-02/05/09 관련 계승 교차 계약. 체크 5 교차 계약 3개 추가·로컬 관련 184 methods PASS, 기존 35 Lane Registry method 경량 CI 추가, exact PR CI PENDING(4/6 유지). 다음 CI/기존 회귀 판정 및 P9 이관 등록. [근거](../../evidence/P1.3/2026-12-19-LEGACY-REGRESSION.md).

2026-12-19 체크 5 DONE(필수 회귀/이관 범위), CI 50450965294 SUCCESS(주요 234 methods), LG-01~05 47 variants(P9.1 33/P9.2 14) 등록, P9 NOT_RUN. 다음 체크 6 최종 SA/수용 검토 한정 READY(마감 head exact CI 확인 후). P1.3 5/6, PR #12 Draft. 구현 head `11d9018b2ee7d209a862bd0b21e16bced969ec7e`, tree `425244730696488bba53599702caa9e09b238237`, [CI 50450965294](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50450965294) SUCCESS; policy job 155668773702 step 3~16 SUCCESS. 실제 checkout `47244e99c2a6b2c85ee60264443f0be0ce8d1ac9`, tree 및 develop/head 부모 exact. [근거](../../evidence/P1.3/2026-12-19-LEGACY-REGRESSION.md). 마감 head CI 재확인, 최종 SA/수용 전 Merge 보류. P9 NOT_RUN, 권리/FAIL/운영 상태 불변.

2026-12-19 P1.3 산출물 DONE 6/6, SOURCE_VERIFIED + TEST_DEFERRED, PR #12 최종 gate 대기. 체크 5 마감 head 534dd2da7598d59a32da618740e7f34a10f5d6e8 / CI 50451501706 SUCCESS(주요 234 methods). 평가 head `534dd2da7598d59a32da618740e7f34a10f5d6e8`, tree `8d29863993103a685657c0fa35075d35faff695c`, [CI 50451501706](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451501706) SUCCESS, policy job 155670466709, 실제 checkout `0f4439ee56db2c3eea4397fc56706a89915336e0`, tree 및 develop/head 부모 exact. [최종 평가](../../plans/P1-core/P1.3-lane-adapters/FINAL-EVALUATION.md). 실제 Merge/통합 CI는 원격에서 별도 확인. P1.4 조건부 READY(통합 CI 이후만 착수), P9 NOT_RUN/운영 NOT_CERTIFIED.

2026-12-19 P1.3 DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #12 MERGED, 최종 head fec034cf05ad341af7fe6a6a51fa7b45b8273e34 / [PR CI 50451866306](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451866306) SUCCESS, develop e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5, tree 43a34cc7fd20f1d6b3cd0e0856f92295c6521e04, [push CI 50451962177](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451962177) SUCCESS(주요 234 + 별도 34 unittest methods, SA08-F05 guard PASS). 실제 checkout/부모 exact. P1.4 PR #13 착수 준비; SA/F/위험/권리 재검토는 체크 1. [착수 입력](../../plans/P1-core/P1.4-core-acceptance/START-READINESS.md). 실제 운영 및 P9 NOT_RUN.

2026-12-19 체크 5 DONE(Phase 1 소스 종료 평가, SA-03/07/11, 원본/실패·위험·권리·29/242 이관 대조), P1.4 5/6. 입력 CI 50474900028 SUCCESS(31 integration methods 및 기존 필수 검사); 평가 문서 exact CI 후 체크 6 P2 계획 평가/최종 통합. P9 NOT_RUN, 운영 NOT_CERTIFIED. SA-03/07/11 상세 및 [P1 종료 평가](../P1-CLOSURE.md). 기존 분석/원본 경계 보존, 실제 운영 수용 아님.

2026-12-19 P2.1 체크 1: [현재 head 소스·호출자·계승 판단](../../plans/P2-resources/P2.1-resource-observation/CHECK-1-INPUT-REVIEW.md), 입력 c44dac25e78e890cfeb86a728b7f71da36aad8eb. SA04-F01/02/03/06/09/11/15, SA05-F03/F04 기존 근거/위험 유지. 신규 typed observation 독립 합성 계층, 기존 실행/표시 기능 KEEP, 실제 권한/실기/시험 NOT_RUN.

2026-12-20 P2.1 소스 수용: [최종 평가](../../plans/P2-resources/P2.1-resource-observation/FINAL-EVALUATION.md), 입력 `cdf24cd0d6a8466b87b42c7a87b015487e1e41ea`, CI 50505591647 SUCCESS. SA04-F01/02/03/06/09/11/15·SA05-F03/F04 연결, 기존 caller KEEP 및 신규 read-only 합성 typed observer/소유권 증거 확인. RO-01~08 80 variant TEST_DEFERRED, 기존 위험/권리/운영 미확인 원문 유지. P2.1 SOURCE_VERIFIED, 실제 P2.1 통합/GB10/운영 검증과 구분.

2026-12-28 [P3.1 체크 2-E D-P31-05](../../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-E-ACTION-IDENTITY.md): 2-D exact CI 52114796433 SUCCESS 36/36; 기존 부팅 target 귀속/activation timestamp 재현 2 FAIL, 국소 수정 및 중간 InvocationID 회귀 정정 후 191+28+8 local PASS. 실제 P1/P2 caller 결합 부재, D1~D5 HOLD, durable authority BLOCKED, RJ05/11 진단 부분만. 다음 2-F marker/PID-start/preflight actual input. 제출 CI 대기, P3.1 1/5, PR #18 Draft.

2026-12-28 [P3.1 체크 2-F D-P31-06](../../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-F-MARKER-IDENTITY.md): 2-E exact CI 52182556826 SUCCESS 36/36; 기존 marker filename/body PID 불일치 및 손상 started/type 오류 재현(6 FAIL+2 ERROR), Cockpit reader 국소 수정, 9+4+10 local PASS. 기존 shell 충돌 검사 유지, 실제 authority/ownership/P2 HOLD 및 G7 불변. 제출 CI 대기, 1/5, 다음 2-G preflight actual query/UNKNOWN.
