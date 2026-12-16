# 현재 작업 재개 위치

- 통합 브랜치: develop `4c59987b62eb156a2bba320f8767c4088ffc1c35` / platform-ci 49383909904 SUCCESS.
- 직전 완료: P0.7 DONE 7/7, PR #8 MERGED, 최종 head 8a525f3a3f4f68e2906682d05b11cae1ff78989e / CI 49381518965 SUCCESS. [종료 보고서](../audits/P0.7-CLOSURE.md), [이력 로그](SESSION-LOG-P0.7-01.md). P0.6 및 이전 통합 기록 유지.
- 다음 Task: P0.8 IN_PROGRESS 13/16, `docs/p0.8-phase-closure` 생성 확인. 기준 SHA 4c59987b62eb156a2bba320f8767c4088ffc1c35. PR #9 OPEN Draft. 준비 문서 분할 CI 49385750100 FAILURE(root layout), 이력 파일 위치 정정. 단계 1 DONE. 신규 head/CI는 원격 확인.
- [상위 계획](../plans/P0.8-phase-closure/implement_plan.md), [공통 규칙](../plans/P0.8-phase-closure/PLANNING-RULES.md), [완료 기준](../plans/P0.8-phase-closure/CHECKPOINT-ACCEPTANCE.md), [외부 갱신](../plans/P0.8-phase-closure/UPSTREAM-REVIEW-PLAN.md), [현재 로그](SESSION-LOG-P0.8-04.md).
- 공통 정책 보강: [자율 개발·Phase 전환](AUTONOMOUS-DEVELOPMENT.md), 계획/실패/변경/재개 판단 및 다음 Phase 계획 재평가. P0.8 기존 단계에 연결; 단계 1 DONE.
- 추가 보완: [원본 소스 보존·복원 정책](UPSTREAM-SOURCE-PRESERVATION.md), 고정 원본 객체/독립 보존·복원 및 변경 비교/채택 추적. 정책 수립 당시 CI 49388333134 SUCCESS 및 실제 구축/복원 미실행(역사적 기록); 현재 상태는 다음 항목 참조.
- 원본 보존: [최신 보존 상태](UPSTREAM-ARCHIVE-STATUS.md), [실행 절차](UPSTREAM-ARCHIVE-RUNBOOK.md). 사용자 별도 private mirror 3/3, 원격 고정 보호 tag/commit 4/4 확인. R-01/R-02 로컬 복원 PASS 사용자 출력, R-03 후속 Bundle/복원 UNKNOWN 및 G7 유지. 기존 DNS 차단은 역사적 기록. 재확인 입력 head 1ab9937ed53de708c41fe58f01e89dda825dce70 / CI 49431639971 SUCCESS. 전체 객체·서버 보호 설정·Bundle 독립 검증 미실행.
- 다음 정확 업무: P0.8-6 부분 G — P7 상위 및 P7.1~4 원본 코드/분석 직접 연결.
- 최신 근거: P0.8-6 부분 F: [추적 인덱스](../plans/P0.8-phase-closure/SOURCE-TRACE-INDEX.md) P6 상위+5 child, 누적 33/50. 입력 bfd1c571c30edfc0deca48d5623e4d9523d45aba / CI 49925892137 SUCCESS. R-01 A=B=D 19/19, R-02 11 고정 tree blob 일치(기존 본문 근거), R-03 동등 Lab 미확인/독립, 기존 G7·복원 제한. F08/F09, 104 그룹·2 위험, dataset/runner/provider 권리 및 proposal-only 유지. 다음 P7 5개. -6 미체크, 13/16, 실제 TODO/NOT_RUN, 운영 NOT_CERTIFIED.
- 직전 근거: P0.8-6 부분 E: [추적 인덱스](../plans/P0.8-phase-closure/SOURCE-TRACE-INDEX.md) P5 상위+4 child, 누적 27/50. 입력 d14168a0105dd2defd3e1c83ec77e50506c67e35 / CI 49923860797 SUCCESS. R-01 A=B=D 6/6, R-02 6 및 official SparkRun 6 고정 tree blob 일치(기존 줄 근거), R-03 recipe_tool contents 404/기존 G7·복원 제한. F01/F07, 74 그룹·18 위험, YAML 및 실제 채택 조건 유지. 다음 P6 6개. -6 미체크, 13/16, 실제 TODO/NOT_RUN, 운영 NOT_CERTIFIED.
- 직전 근거: P0.8-6 부분 D: [추적 인덱스](../plans/P0.8-phase-closure/SOURCE-TRACE-INDEX.md) P4 상위+5 child, 누적 22/50. 입력 a47d58b0dd645dc72017585537817e51cc4747fd / CI 49921361841 SUCCESS. R-01 A=B=D 14/14, R-02 server.py 지정 줄, R-03 complexity_hook contents 404 및 기존 G7/복원 제한. F05/F06, 80 그룹·10 위험, optional OFF/공식 API·dependency pin 미확정 유지. 다음 P5 5개. -6 미체크, 13/16, 실제 TODO/NOT_RUN, 운영 NOT_CERTIFIED.
- 직전 근거: P0.8-6 부분 C: [추적 인덱스](../plans/P0.8-phase-closure/SOURCE-TRACE-INDEX.md) P3 상위+5 child 연결, 누적 16/50. 입력 fec0385e99efc62676f17cacec541d5e464c8ba6 / CI 49919598697 SUCCESS. R-01 A=D 16/16, B 12 동일/4 변경; R-02 2 고정 본문, R-03 gpu_admission contents 404, 기존 8개 후보 기록·G7/복원 제한 유지. F02/F03/F04/F06, 62 그룹·50 위험 원 조건 유지. 다음 P4 6개. -6 미체크, 13/16, 실제 TODO/NOT_RUN, 운영 NOT_CERTIFIED.
- 직전 근거: P0.8-6 부분 B: [추적 인덱스](../plans/P0.8-phase-closure/SOURCE-TRACE-INDEX.md) P2 상위+4 child 연결, 누적 10/50. 입력 42ab37575e40a61f8aa6b4499f888c356dab9af9 / CI 49905614713 SUCCESS. R-01 A=B=D 15/15(코드·시험 12/보고 문서 3), R-02 3 고정 본문, R-03 launcher contents 404/기존 G7 및 복원 제한 유지. F01/F02/F11, 39 그룹·23 위험 기존 추적 유지. 다음 P3 6개. -6 미체크, P0.8 13/16, 실제 TODO/NOT_RUN, 운영 NOT_CERTIFIED.
- 직전 근거: P0.8-6 부분 A: [원본 추적 인덱스](../plans/P0.8-phase-closure/SOURCE-TRACE-INDEX.md), P1 상위+4 child 5/50 직접 연결(LINKED_WITH_LIMITATIONS). 입력 1ad0392948e5b0516bf3be62e5cc53f64f5460d6 / CI 49902362241 SUCCESS. R-01 13 SAME_BLOB(A=D), B 4 변경/9 동일, R-02 3개 지정 줄, R-03 공개 tree 404(기존 원본/권리·복원 제한 유지). 원 조건/권리·체크리스트 보존. 다음 P2 5개; -6 미체크, P0.8 13/16, 실제 P1~P9 TODO/NOT_RUN, 운영 NOT_CERTIFIED.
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
