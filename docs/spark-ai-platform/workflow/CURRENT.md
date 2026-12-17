# 현재 작업 재개 위치

- 통합 브랜치: develop `4c59987b62eb156a2bba320f8767c4088ffc1c35` / platform-ci 49383909904 SUCCESS.
- 직전 완료: P0.7 DONE 7/7, PR #8 MERGED, 최종 head 8a525f3a3f4f68e2906682d05b11cae1ff78989e / CI 49381518965 SUCCESS. [종료 보고서](../audits/P0.7-CLOSURE.md), [이력 로그](SESSION-LOG-P0.7-01.md). P0.6 및 이전 통합 기록 유지.
- 다음 Task: P0.8 IN_PROGRESS 14/16, `docs/p0.8-phase-closure` 생성 확인. 기준 SHA 4c59987b62eb156a2bba320f8767c4088ffc1c35. PR #9 OPEN Draft. 준비 문서 분할 CI 49385750100 FAILURE(root layout), 이력 파일 위치 정정. 단계 1 DONE. 신규 head/CI는 원격 확인.
- [상위 계획](../plans/P0.8-phase-closure/implement_plan.md), [공통 규칙](../plans/P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../plans/P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [외부 갱신](../plans/P0.8-phase-closure/UPSTREAM-REVIEW-PLAN.md), [현재 로그](SESSION-LOG-P0.8-05.md).
- 공통 정책 보강: [자율 개발·Phase 전환](AUTONOMOUS-DEVELOPMENT.md), 계획/실패/변경/재개 판단 및 다음 Phase 계획 재평가. P0.8 기존 단계에 연결; 단계 1 DONE.
- 추가 보완: [원본 소스 보존·복원 정책](UPSTREAM-SOURCE-PRESERVATION.md), 고정 원본 객체/독립 보존·복원 및 변경 비교/채택 추적. 정책 수립 당시 CI 49388333134 SUCCESS 및 실제 구축/복원 미실행(역사적 기록); 현재 상태는 다음 항목 참조.
- 원본 보존: [최신 보존 상태](UPSTREAM-ARCHIVE-STATUS.md), [실행 절차](UPSTREAM-ARCHIVE-RUNBOOK.md). 사용자 별도 private mirror 3/3, 원격 고정 보호 tag/commit 4/4 확인. R-01/R-02 로컬 복원 PASS 사용자 출력, R-03 후속 Bundle/복원 UNKNOWN 및 G7 유지. 기존 DNS 차단은 역사적 기록. 재확인 입력 head 1ab9937ed53de708c41fe58f01e89dda825dce70 / CI 49431639971 SUCCESS. 전체 객체·서버 보호 설정·Bundle 독립 검증 미실행.
- 다음 정확 업무: P0.8-7 C4 — P4.1~4.5 실제/예정 파일, 명령/cwd/환경/fixture·expected/timeout/rollback·승인 및 SA·이관(80 그룹) 검증. C3 13/41(제한 명시), [P3 실행 검토](../plans/P0.8-phase-closure/EXECUTION-VERIFICATION-P3.md), [전수 인덱스](../plans/P0.8-phase-closure/PLAN-VERIFICATION-INDEX.md). B 전체 50/50 제한 명시 완료, -7 미체크.
- 최신 C 근거: P0.8-7 C3(P3) 실행 계획 제한 명시 검토, 누적 13/41 child. 기존 20/20, 신규 예정 59 경로(56+package 3) 부재, 원 62 그룹/5 owner 및 주요·보충 이관 확인. 입력 4b21a164b4df0884f8bc01d94083be1bd2d83086 / CI 49977849942 SUCCESS. package/선행 확장 경로·harness·실제 writer 경합/격리 조건 보강. 실제 NOT_RUN/NOT_CERTIFIED, -7 미체크/14/16, 다음 C4 P4.1~4.5.
- 이전 C2 근거: P0.8-7 C2(P2) 실행 계획 제한 명시 검토, 누적 8/41 child. 기존 18/18, 신규 예정 41 경로(정정 전 40 + package 1) 부재, 원 39 그룹/4 owner 및 주요·보충 이관 확인. 입력 f79fd589b6da87f64677927f9219bc95a20f2361 / CI 49975069001 SUCCESS. package/경로/runner·selector 및 격리 안전 조건 보강. 실제 NOT_RUN/NOT_CERTIFIED, -7 미체크/14/16, 다음 C3 P3.1~3.5. [검증](../plans/P0.8-phase-closure/EXECUTION-VERIFICATION-P2.md).
- 최신 근거: P0.8-7 B9(P9) 제한 명시 완료, B 전체 50/50. 129 URL/122 고유 tree/blob 확인, A=D 35/B 31 동일·4 변경, project ADAPT 4/ONLY 5, 46 고유 줄 범위/47 직접 pin/44 path, EOF 5건, 17 분석, 상대 경로 208/208. 입력 29440604f58116f87f52d4e56fc3b4bf189cf334 / CI 49970121873 SUCCESS. 근거 commit 18a5265c6c169aa535cd5e5af3f7c66e7898611f. -7 미체크/14/16, 다음 C 41 child 실행 가능성/이관. 원 572/자체 134 그룹, 88 위험/24 후보 및 권리 제한 유지. 실제 NOT_RUN/NOT_CERTIFIED. [검증](../plans/P0.8-phase-closure/SOURCE-VERIFICATION-P9.md).
- 직전 근거: P0.8-7 B8(P8) 제한 명시 완료, 누적 43/50. 85 URL/68 고유 tree/blob 일치, A=D 19/B 12 동일·7 변경, Studio 3, project 4, 31 줄 범위/6 시험 파일, EOF 2개 정정, 초기 직접 pin 25 및 4 tree legacy 19 일치, 16 분석, 상대 경로 97/97. 입력 63a07e43035e442f79d9c2d0ff74fd969e9ba1d8 / CI 49964035110 SUCCESS. -7 미체크/14/16, 다음 B9 P9 7개. 권리/복원 제한 유지, 실제 NOT_RUN/NOT_CERTIFIED. [검증](../plans/P0.8-phase-closure/SOURCE-VERIFICATION-P8.md).
- 직전 근거: P0.8-7 B7(P7) 제한 명시 완료, 누적 38/50. 133 URL/59 고유 모두 접근/blob 확인, A=D 19/B 17 동일·2 변경, Studio 2, 21 anchor/6 보충 구간/4 시험 파일, EOF 2개 정정, 초기 pin 19 직접+19 상속 일치, 25 분석/계약, 상대 경로 189/189. 입력 24bfb1d8b7fa73578adbda69f92e392fde856afc / CI 49960452806 SUCCESS. -7 미체크/14/16, 다음 B8 P8 5개. R-03 직접 대응 미확인 및 권리 제한 유지. 실제 NOT_RUN/NOT_CERTIFIED. [검증](../plans/P0.8-phase-closure/SOURCE-VERIFICATION-P7.md).
- [P0.8 상세 재개 이력 02](CURRENT-HISTORY-P0.8-02.md) — B6~B1 및 -7 A/-6 원문. 분할 입력 29440604f58116f87f52d4e56fc3b4bf189cf334, blob 5fe68476210e98fa24b770103e3e5544aea4e0cd, 13–30행, 재결합 EXACT.
- 직전 -5.9 근거: P0.8-5.9 DONE(계획 6/6): [P9.6](../plans/P9-validation/P9.6-release-acceptance/implement_plan.md), [P9 계획 수용](../plans/P9-validation/P9-PLAN-ACCEPTANCE.md). 입력 e8808cf0ccf2a5084af19059b6810781b9f2c32f / CI 49899872799 SUCCESS. 원 572 복합 키/35 child 유지, P9 자체 134 그룹(VL16/IV22/GV22/PV24/RV26/FV24), P9.6 major route 16, 고정 project blob 6개. 실제 variant/권리/실행 가능성 및 50개 원본 연결 -6/-7, 종합 평가 -8. 실제 P1~P9 TODO, 제품/GB10/릴리스 NOT_RUN, 운영 NOT_CERTIFIED. P0.8 13/16, 다음 P0.8-6.
- 직전 P9.5 근거: P0.8-5.9 부분 E [P9.5](../plans/P9-validation/P9.5-install-recovery/implement_plan.md) 및 [설치·복구 실행 계약](../plans/P9-validation/P9.5-install-recovery/INSTALL-RECOVERY-EXECUTION-CONTRACT.md) 계획 작성(5/6), 입력 41f043a3fbf0234e0f53cd26ee8122dc8913e156 / CI 49898953807 SUCCESS. 10 고정 project source/test blob, RV26, IN28+BR28+HW6+RA9=71 명시 P9.5 major route 및 P2~P7 보충 경로 연결. Installed receipt vs clone, atomic file vs transaction, no-boot/pending, backup/isolated restore/live recovery 및 선택 제거 별도 승인. 실제 설치/backup/restore/삭제/승인/시험 NOT_RUN/TBD, 운영 NOT_CERTIFIED. 다음 P9.6 최종 검증·릴리스 수용 계획. P0.8 12/16, -5.9 미체크, 실제 P1~P9 TODO.
- 직전 근거: P0.8-5.9 부분 D [P9.4](../plans/P9-validation/P9.4-performance-stability/implement_plan.md) 및 [측정 실행 계약](../plans/P9-validation/P9.4-performance-stability/PERFORMANCE-STABILITY-CONTRACT.md) 계획 작성(4/6), 입력 b04956feb834c84250e508c98c9944dd0be40c07 / CI 49894667913 SUCCESS. 8 고정 project source/test blob, PV24, HW8+RA3 명시 P9.4 major route 및 P2~P7 보충 경로 연결. Monotonic/token/estimate 구분, cache/quality/denominator/controlled comparison, bounded concurrency/soak/UMA 및 실제 승인 한계 명시. 실제 benchmark/장비/승인/수치 NOT_RUN/TBD, 운영 NOT_CERTIFIED. 다음 P9.5 설치·복구 검증 계획. P0.8 12/16, -5.9 미체크, 실제 P1~P9 TODO.
- [P0.8 상세 재개 이력 01](CURRENT-HISTORY-P0.8-01.md) — P9.1~3 및 기존 P0.8 상세 근거 원문 보존.



- 이전 P0.7 재개 기록: [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/4c59987b62eb156a2bba320f8767c4088ffc1c35/docs/spark-ai-platform/workflow/CURRENT.md); 상세는 [종료 보고서](../audits/P0.7-CLOSURE.md)와 해당 계획/로그.

## 분할 원문 및 인덱스
분할 입력 commit: 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob: 0c0ec38be1790a1c9469c2875182c2ad3b76a6be. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/3c74302f94abc302a03861528e926f242e64ba63/docs/spark-ai-platform/workflow/CURRENT.md). 분할 전 원문 줄을 연속 구간으로 보존하고 분할 전 본문을 정확히 복원하여 일치 확인했다. 각 파일은 원본과 같은 디렉터리에 두어 기존 상대 링크 의미를 유지한다.

| 상세 문서 | 분할 전 원문 줄 | 파일 크기(bytes) |
|---|---|---:|
| [재개 위치 기록 1 (이전 P0.4/P0.3/GOV-02)](CURRENT-HISTORY-01.md) | 1–83 | 7,312 |
| [재개 위치 기록 2 (이전 P0.2~P0.4)](CURRENT-HISTORY-02.md) | 84–173 | 16,093 |
| [재개 위치 기록 3 (P0.5-1)](CURRENT-HISTORY-P0.5-01.md) | 174–184 | 2,582 |
