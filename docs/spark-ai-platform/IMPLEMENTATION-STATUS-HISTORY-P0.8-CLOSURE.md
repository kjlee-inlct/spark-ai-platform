# Implementation status — 최신 요약

2026-12-16. Scope: SOURCE_ONLY. [task.md](../../task.md), [CURRENT](workflow/CURRENT.md), [세션 로그](workflow/SESSION-LOG.md), [기존 감사](audits/EXTERNAL-SOURCE-AUDIT.md).

| 항목 | 최신 상태 | 근거 |
|---|---|---|
| P0.1, GOV-01, P0.2, GOV-02, P0.3 | DONE (각 수용 범위) | task.md / 이전 기록 |
| P0.4 | DONE 8/8, PR #5 MERGED | develop 5c5bfa09c519ea8690ab0dab507be0e5300f8426 / CI 49001461437 SUCCESS |
| P0.5 | DONE 8/8, PR #6 MERGED | [최종 수용](audits/EXTERNAL-SOURCE-AUDIT-P0.5-8.md), 단계 4 DONE_WITH_LIMITATIONS, 실제 채택 게이트 유지 |
| SA08-F05 | CLOSED / PASS_SOURCE_ONLY | 원래 FAIL 이력 보존 |
| P0.6 | DONE 7/7 / PR #7 MERGED | [계획](plans/P0.6-lane-mapping/implement_plan.md), [비교 입력](INTEGRATION-MATRIX.md) |
| P0.7 | DONE 7/7 / PR #8 MERGED | [계획](plans/P0.7-p1-scope/implement_plan.md), [기능 추적](research/decisions/FEATURE-ADOPTION-MATRIX.md) |
| P0.8 | DONE 16/16(계획), 통합 대기 / P0.8-1~4 및 -5.1~5.9/-6 DONE(계획), [P1 계획 수용](plans/P1-core/P1-PLAN-ACCEPTANCE.md), [공통 경계](plans/P0.8-phase-closure/COMMON-IMPLEMENTATION-BOUNDARIES.md); -5.2 부분 A/B/C [P2.1](plans/P2-resources/P2.1-resource-observation/implement_plan.md), [P2.2](plans/P2-resources/P2.2-memory-policy/implement_plan.md), [구현·검증 정책](workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 적용/작성된 계획 정합화 완료, [P2.3](plans/P2-resources/P2.3-ple-storage/implement_plan.md) 작성, [P2.4](plans/P2-resources/P2.4-resource-acceptance/implement_plan.md) 및 [P2 계획 수용](plans/P2-resources/P2-PLAN-ACCEPTANCE.md) 완료(4/4, 39 그룹), -5.3 부분 A [P3.1](plans/P3-orchestration/P3.1-runtime-journal/implement_plan.md) 작성(RJ12), [P3.2](plans/P3-orchestration/P3.2-lifecycle-manager/implement_plan.md) 작성(LM14), [P3.3](plans/P3-orchestration/P3.3-admission-queue/implement_plan.md) 작성(AQ14), [P3.4](plans/P3-orchestration/P3.4-pin-ttl/implement_plan.md) 작성(PT12), [P3.5](plans/P3-orchestration/P3.5-runtime-acceptance/implement_plan.md) 및 [P3 계획 수용](plans/P3-orchestration/P3-PLAN-ACCEPTANCE.md) (5/5, 62 그룹, 50 위험), -5.3 DONE(계획), -5.4 부분 A [P4.1](plans/P4-gateway/P4.1-native-gateway/implement_plan.md) 작성(NG16), [P4.2](plans/P4-gateway/P4.2-openai-anthropic/implement_plan.md) 작성(PA18), [P4.3](plans/P4-gateway/P4.3-ollama-adapter/implement_plan.md) 작성(OL18), [P4.4](plans/P4-gateway/P4.4-litellm-integration/implement_plan.md) 작성(LGW16, optional OFF), [P4.5](plans/P4-gateway/P4.5-gateway-acceptance/implement_plan.md) 및 [P4 계획 수용](plans/P4-gateway/P4-PLAN-ACCEPTANCE.md) (5/5, 80 그룹, 10 위험), -5.4 DONE(계획), -5.5 부분 A [P5.1](plans/P5-registry/P5.1-registry/implement_plan.md) 작성(IR18), [P5.2](plans/P5-registry/P5.2-sparkrun-import/implement_plan.md) 작성(SI20), [P5.3](plans/P5-registry/P5.3-recipe-forge/implement_plan.md) 작성(FA22), [P5.4](plans/P5-registry/P5.4-registry-acceptance/implement_plan.md) 및 [P5 계획 수용](plans/P5-registry/P5-PLAN-ACCEPTANCE.md) (4/4, 74 그룹, 18 위험), -5.5 DONE(계획), -5.6 부분 A [P6.1](plans/P6-lab/P6.1-benchmark/implement_plan.md) 작성(BM22), [P6.2](plans/P6-lab/P6.2-tool-agent-eval/implement_plan.md) 작성(EV24), [P6.3](plans/P6-lab/P6.3-auto-fix/implement_plan.md) 작성(AF22), [P6.4](plans/P6-lab/P6.4-optimizer/implement_plan.md) 작성(OP22), [P6.5](plans/P6-lab/P6.5-lab-acceptance/implement_plan.md) 및 [P6 계획 수용](plans/P6-lab/P6-PLAN-ACCEPTANCE.md) (5/5, 104 그룹, 2 위험), -5.6 DONE(계획), -5.7 부분 A [P7.1](plans/P7-cockpit/P7.1-control-api/implement_plan.md) 작성(CT24), [P7.2](plans/P7-cockpit/P7.2-cockpit/implement_plan.md) 작성(UI26), [P7.3](plans/P7-cockpit/P7.3-cli-profiles/implement_plan.md) 작성(CL26), [P7.4](plans/P7-cockpit/P7.4-ui-acceptance/implement_plan.md) 및 [P7 계획 수용](plans/P7-cockpit/P7-PLAN-ACCEPTANCE.md) (4/4, 90 그룹, 20 위험), -5.7 DONE(계획), -5.8 부분 A [P8.1](plans/P8-release/P8.1-installer/implement_plan.md) 작성(IN28), [P8.2](plans/P8-release/P8.2-backup-recovery/implement_plan.md) 작성(BR28), [P8.3](plans/P8-release/P8.3-hardware-acceptance/implement_plan.md) 작성(HW20), -5.8 DONE(계획), -5.9 DONE(계획 6/6), 다음 -6; [최종 평가·원본 연결](plans/P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md) -6/-7/-8 필수 | [Phase 0 종합 점검 및 P1~P9 계획](plans/P0.8-phase-closure/implement_plan.md) |
| 원본 보존 준비 | private mirror 3/3, 보호 tag/commit 4/4 원격 확인; R-01/R-02 사용자 로컬 복원 PASS, R-03 후속 Bundle/복원 UNKNOWN | [최신 보존 상태](workflow/UPSTREAM-ARCHIVE-STATUS.md) |
| P1~P8 | TODO / 소스 구현 우선 | P0.8 16/16 및 통합 후 순차 착수, SOURCE_VERIFIED/TEST_DEFERRED 별도 |
| P9 | TODO / 집중 검증 예약 | [P9 계획](plans/P9-validation/implement_plan.md), P8 소스 수용·통합 후 |
| 전체 CPU·운영 | P9 집중 검증 / NOT_CERTIFIED | 신규 제품/실기 시험 없음, 별도 승인 |

상세 이력은 아래 분할 원문 및 세션 로그에 보존한다. 본 파일은 최신 요약을 갱신하며 반복적인 동일 기록을 계속 추가하지 않는다.

2026-12-15: P0.6 통합 SHA fea1f077a4701472bac21cfadce3a691d93a0f46 / CI 49252791010 SUCCESS. P0.7-1 완료 (계획 추적 범위), P1~P8 재검토 배치 연결. P0.7-2 SA-03/07/11 정적 검토 완료, 9+12+6 blob 일치 및 최신 ADR 4개. 계획 조정: P0.7 P1 기술 설계, P0.8 전체 P0 검토 및 -5.1~5.8 Phase별 상세 계획. P0.7-3 직접 위험 4/88, 직접 권리 후보 9/24 및 공통 경계 선별 완료. P1 착수 미충족. P0.7-4 vLLM/llama.cpp 합성 fixture 및 29개 수용시험 그룹 명세 완료. P0.7-5 4개 child/9개 논리 모듈/10개 연산 및 후속 Phase 책임 기술 경계 완료. P0.7-6 기존 ADR/기술 결정/미확정 상세/승인 경계 이관 완료. P0.7-7 [종료 수용](audits/P0.7-CLOSURE.md) 완료(원본/참고 갱신 정책 포함). PR #8 최종 CI/검토·통합 검증 후 P0.8. [상세 로그](workflow/SESSION-LOG-P0.7-01.md). 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 분할 원문 및 인덱스
분할 입력 commit: 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob: b744a41e3864e8a33d9f8b86b6cb21c105445c4a. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/3c74302f94abc302a03861528e926f242e64ba63/docs/spark-ai-platform/IMPLEMENTATION-STATUS.md). 분할 전 원문 줄을 연속 구간으로 보존하고 분할 전 본문을 정확히 복원하여 일치 확인했다. 각 파일은 원본과 같은 디렉터리에 두어 기존 상대 링크 의미를 유지한다.

| 상세 문서 | 분할 전 원문 줄 | 파일 크기(bytes) |
|---|---|---:|
| [구현 상태 P0.1~P0.3 및 GOV](IMPLEMENTATION-STATUS-HISTORY-P0.1-P0.3.md) | 1–76 | 6,700 |
| [구현 상태 P0.4 전반](IMPLEMENTATION-STATUS-HISTORY-P0.4-01.md) | 77–143 | 14,237 |
| [구현 상태 P0.4 후반 및 종료](IMPLEMENTATION-STATUS-HISTORY-P0.4-02.md) | 144–185 | 13,218 |
| [구현 상태 P0.5-1](IMPLEMENTATION-STATUS-HISTORY-P0.5-01.md) | 186–199 | 3,086 |


2026-12-16 P0.8-5.8 DONE(계획 4/4, IN28+BR28+HW20+RA18=94 그룹, 45 위험); 다음 P0.8-5.9 P9.1 전체 unit/contract 계획. 입력 47ba24b07f58986c27417e4fd1489033d458bd88 / CI 49819969538 SUCCESS(policy SUCCESS). [P8.4](plans/P8-release/P8.4-release-readiness/implement_plan.md), [P8 수용](plans/P8-release/P8-PLAN-ACCEPTANCE.md), [45 위험](plans/P8-release/P8-RISK-TRACE.md). 실제 P1~P9 TODO, 제품/fixture/GB10 NOT_RUN, 운영 NOT_CERTIFIED; PR #9 Draft.


2026-12-17 P0.8-5.9 부분 A [P9.1](plans/P9-validation/P9.1-unit-contract/implement_plan.md) 및 [원 그룹 등록부](plans/P9-validation/TRANSFER-GROUP-INDEX.md) 계획 작성(1/6), 입력 3380872de5c15f4be0611cddb0cd985334831d86 / CI 49826539192 SUCCESS. 35 child/572 qualified groups, 원 ID 단독 550개, RA 14 labels 충돌(22 excess); owner_task:original_group_id 키로 원 ID 보존, VL16 별도. 실제 variant/명령/시험 미확정, -6/-7 전수 검증 유지. 다음 P9.2 CPU/Fake 통합 계획. P0.8 12/16, -5.9 미체크, 실제 P1~P9 TODO/NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-17 P0.8-5.9 부분 B [P9.2](plans/P9-validation/P9.2-cpu-integration/implement_plan.md) 및 [CPU 실행 격리 계약](plans/P9-validation/P9.2-cpu-integration/CPU-INTEGRATION-CONTRACT.md) 계획 작성(2/6), 입력 1891e3b99fa71bb663d2d50c529243a0273f5252 / CI 49827582096 SUCCESS. 12 고정 project source/test/workflow blob, IV22 신규 자체 검증 그룹, 원 572 그룹/VL16 유지. 기존 top-level glob의 신규 하위 시험 누락 가능성 및 외부 호출/권한 작업을 포함한 수동 CI 실행 경계 명시. 현재 파일 인벤토리 root 294 Python, dashboard 93 Python/10 mjs(실행 수 아님). 실제 시험/fixture/외부 호출 NOT_RUN. 다음 P9.3 실제 GB10/Engine 계획. P0.8 12/16, -5.9 미체크, 실제 P1~P9 TODO, 운영 NOT_CERTIFIED.


2026-12-17 P0.8-5.9 부분 C [P9.3](plans/P9-validation/P9.3-gb10-engine/implement_plan.md) 및 [실기 실행 계약](plans/P9-validation/P9.3-gb10-engine/GB10-EXECUTION-CONTRACT.md) 계획 작성(3/6), 입력 f38d099171a41188ab4f8aa0b8910860018c9c21 / CI 49830078029 SUCCESS. 8 고정 project source/test blob, GV22, HW11+RA4 명시 P9.3 major route 및 P1~P7 보충 variant 추적. ATS unknown legacy success와 새 fail-closed 조건 차이, PLE copy 효과, 단일 runtime authority, health/semantic 및 secret mount 경계 명시. 실제 장비/승인/수치/시험 NOT_RUN/TBD, 운영 NOT_CERTIFIED. 다음 P9.4 성능·안정성 계획. P0.8 12/16, -5.9 미체크, 실제 P1~P9 TODO.


2026-12-17 P0.8-5.9 부분 D [P9.4](plans/P9-validation/P9.4-performance-stability/implement_plan.md) 및 [측정 실행 계약](plans/P9-validation/P9.4-performance-stability/PERFORMANCE-STABILITY-CONTRACT.md) 계획 작성(4/6), 입력 b04956feb834c84250e508c98c9944dd0be40c07 / CI 49894667913 SUCCESS. 8 고정 project source/test blob, PV24, HW8+RA3 명시 P9.4 major route 및 P2~P7 보충 경로 연결. Monotonic/token/estimate 구분, cache/quality/denominator/controlled comparison, bounded concurrency/soak/UMA 및 실제 승인 한계 명시. 실제 benchmark/장비/승인/수치 NOT_RUN/TBD, 운영 NOT_CERTIFIED. 다음 P9.5 설치·복구 검증 계획. P0.8 12/16, -5.9 미체크, 실제 P1~P9 TODO.


2026-12-17 P0.8-5.9 부분 E [P9.5](plans/P9-validation/P9.5-install-recovery/implement_plan.md) 및 [설치·복구 실행 계약](plans/P9-validation/P9.5-install-recovery/INSTALL-RECOVERY-EXECUTION-CONTRACT.md) 계획 작성(5/6), 입력 41f043a3fbf0234e0f53cd26ee8122dc8913e156 / CI 49898953807 SUCCESS. 10 고정 project source/test blob, RV26, IN28+BR28+HW6+RA9=71 명시 P9.5 major route 및 P2~P7 보충 경로 연결. Installed receipt vs clone, atomic file vs transaction, no-boot/pending, backup/isolated restore/live recovery 및 선택 제거 별도 승인. 실제 설치/backup/restore/삭제/승인/시험 NOT_RUN/TBD, 운영 NOT_CERTIFIED. 다음 P9.6 최종 검증·릴리스 수용 계획. P0.8 12/16, -5.9 미체크, 실제 P1~P9 TODO.

2026-12-17 P0.8-5.9 DONE(계획 6/6): [P9.6](plans/P9-validation/P9.6-release-acceptance/implement_plan.md), [P9 계획 수용](plans/P9-validation/P9-PLAN-ACCEPTANCE.md). 입력 e8808cf0ccf2a5084af19059b6810781b9f2c32f / CI 49899872799 SUCCESS. 원 572 복합 키/35 child 유지, P9 자체 134 그룹(VL16/IV22/GV22/PV24/RV26/FV24), P9.6 major route 16, 고정 project blob 6개. 실제 variant/권리/실행 가능성 및 50개 원본 연결 -6/-7, 종합 평가 -8. 실제 P1~P9 TODO, 제품/GB10/릴리스 NOT_RUN, 운영 NOT_CERTIFIED. P0.8 13/16, 다음 P0.8-6.


[P0.8-6 부분 A~H 이력](IMPLEMENTATION-STATUS-HISTORY-P0.8-06-A-H.md) — 동일 폴더 원문 분할, 입력 f2fbc9e9d8a35967c67807567ae6e9590b8f0eec / blob aad3e037a32801cb2a92fc20ca924e6febb49205, 원문 재결합 EXACT.

2026-12-17 P0.8-6 부분 I: P9 상위+6 child, 누적 50/50 직접 연결. 입력 797922ff0e2eeea2bf631dd402a5fb39b51d89cb / CI 49931130947 SUCCESS. 47 계획 참조/44 고유 경로, A=D 35, B 31 동일/4 변경, project ADAPT 4/PROJECT_ONLY 5. 572 원/134 자체 그룹 및 88 위험/24 후보/G1~8 유지. R-02/R-03 원 Phase 근거 재사용. 다음 -6 부분 J 전역 정합성, -6 미체크/13/16, 실제 TODO/NOT_RUN, NOT_CERTIFIED. [추적](plans/P0.8-phase-closure/SOURCE-TRACE-INDEX.md).

2026-12-17 P0.8-6 DONE(계획 추적 범위): 50/50 원본 연결, F01~12, 88 위험(87 REVIEW/NOT_RUN, 1 역사적 CLOSED), 172 Phase-owner 책임, 24 후보/G1~8, 원 572/572 복합 키·주요 route 차이 0, P9 자체 134, 6 계약/4 ADR/7 교차 관계. R-01/02 main 동일, R-03 404 UNKNOWN, 신규 포팅 없음. 원본 갱신 등록부, 5 delta/4 차단 담당 child 추적 보강. 입력 db1c27267116fe21b6a19fd6f520a4de58a135bc / CI 49935404660 SUCCESS; 전역 검토 33f6c9f16814bf6ce9b2ed835af8fd3644559ebc / CI 49935235292 SUCCESS. 14/16, 다음 -7 독립 전수 검증. 실제 TODO/NOT_RUN, NOT_CERTIFIED. [전역 검토](audits/P0.8-GLOBAL-TRACE-REVIEW.md), [등록부](workflow/UPSTREAM-SYNC-REGISTER.md).

[P0.8-7 부분 A~B4 이력](IMPLEMENTATION-STATUS-HISTORY-P0.8-07-A-B4.md) — 입력 e79a8b11e9eed3b08904400f265592a2d6650c60 / blob 44be13c81926dcaa469956a659a27b0830dbdf47, 동일 폴더 원문 분할(60행~EOF), 재결합 EXACT. 이전 기록 유지.

[상태 이력 B5~B8](IMPLEMENTATION-STATUS-HISTORY-P0.8-07-B5-B8.md), 분할 입력 29440604f58116f87f52d4e56fc3b4bf189cf334, 원본 blob bb5208010c3ba120b99fd515ed5a73bb07cb933b, 62행~EOF, 재결합 EXACT.

[상태 이력 B9~C3](IMPLEMENTATION-STATUS-HISTORY-P0.8-07-B9-C3.md) — 분할 입력 b1311bbefcda41983e655c9b785eb515e7fb6cb6, 원본 blob df7266c2aecdec099ba0bc367c710135c33d9ab3, 64행~EOF 동일 디렉터리 원문 이동, 재결합 EXACT.

[상태 이력 C4~C7](IMPLEMENTATION-STATUS-HISTORY-P0.8-07-C4-C7.md) — 분할 입력 c2b99e4dc486ea3dcbf9cb8556e9fc246551736a, 원본 blob 63fdca1e2cb4218a564faa6c5cf689d592cd15fe, 66행~EOF 동일 디렉터리 원문 이동, 재결합 EXACT.

[상태 이력 C8~C9](IMPLEMENTATION-STATUS-HISTORY-P0.8-07-C8-C9.md) — 분할 입력 181af398fe3b4535d2d0c6e1a6bdcfc4b38c3a78, 원본 blob 70767703c084f86d4da9ca1fb2cb0d1616f86451, 68행~EOF 동일 디렉터리 원문 이동, 재결합 EXACT.

2026-12-17 P0.8-7 D 정적 시나리오 검토 완료(제한 명시), 정상/실패/전환/외부 갱신·복원 18개 시나리오. 입력 181af398fe3b4535d2d0c6e1a6bdcfc4b38c3a78 / CI 50007202557 SUCCESS. develop/base 일치, ahead 99/behind 0, R-01/02 관측 동일, R-03 404 UNKNOWN. 정책의 P9 적용 및 현재 16 checkpoint/41 child 표기, 모호한 CI 차단 범위 보강. 실제 P1 착수 BLOCKED(현 Phase 미통합), 복원/제품/실기 NOT_RUN, 운영 NOT_CERTIFIED. -7 미체크/14/16, 다음 E. [검증](plans/P0.8-phase-closure/AUTONOMOUS-SCENARIO-VERIFICATION.md).

2026-12-17 P0.8-7 E DONE(계획 검증, 제한 명시): A~D 50 계획/41 child/18 시나리오 수용, 입력 504106d5e6a4846f0c4e70d676263b834b328c77 / CI 50008481469 SUCCESS. 최신 50/50 직접 링크, 상대 경로 1178/1178, child 완료 체크 0, 572 원+134 자체 그룹 및 위험/권리 원문 유지. 원본 접근/권리·실제 variant/승인 제한 미해소. P0.8 15/16, 다음 -8 자체 종합 평가·P1 준비 및 종료 게이트. 실제 NOT_RUN/NOT_CERTIFIED, PR #9 Draft. [전수 수용](plans/P0.8-phase-closure/PLAN-VERIFICATION-ACCEPTANCE.md).

2026-12-17 P0.8-8 산출물 수용 DONE 16/16(계획·제한 명시), 통합 전 종료 체크포인트. 입력 1ed12a72540fa46654849328c408068c45bf805c / CI 50029656592 SUCCESS. 50 계획/41 child/706 그룹, 88 위험/24 후보/G1~8, 18 시나리오; P1 기존 pin 16/16 및 예정 42 경로 부재. P1 계획 준비 PASS(독립 범위), 실제 착수 BLOCKED until PR #9 merge/develop CI/delta/READY. 최종 head 필수 CI·검토 후 merge, 실제 통합 미발생. 제품/실기 NOT_RUN, 운영 NOT_CERTIFIED. [최종 평가](plans/P0.8-phase-closure/P0.8-FINAL-EVALUATION.md).
