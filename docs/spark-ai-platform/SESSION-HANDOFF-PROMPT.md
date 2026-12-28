# Next session handoff

1. [AGENTS.md](../../AGENTS.md), [agent.md](../../agent.md), [rules.md](../../rules.md), [task.md](../../task.md), [CURRENT](workflow/CURRENT.md)를 먼저 읽고 실제 GitHub refs·PR/CI를 대조한다. 대화 이력보다 최신 고정 근거가 우선.
2. [세 프로젝트 융합 수용](workflow/PHASE-FUSION-ACCEPTANCE.md) 및 [참고 소스 우선](workflow/REFERENCE-REUSE-STANDARD.md) 필수. Alzeo 누적 패치 형태로 타 프로젝트 강점을 실제 제품 caller에 융합한다. 새 독립 관리자/registry/queue를 계획 파일명만 보고 구현하지 않는다.
3. GOV-04 문서 감사 통합/동기화 확인 후 [GOV-05](plans/GOV-05-p1-p2-fusion-review/implement_plan.md) P1/P2 원 계획 대비 정식 융합 검토를 재개한다. 기존 P3.1 #18 Draft의 독립 검토는 별도 가능; [CURRENT](workflow/CURRENT.md)의 실제 1/5 및 2-F/2-G 재개 위치와 영향받는 구현 차단을 확인한다. 기존 소스 수용 이력과 실제 융합 CHANGE_REQUIRED 구분.
4. SOURCE_ONLY. 실제 장비, 모델/엔진 실행·다운로드, 운영 변경/삭제/배포/릴리스는 별도 승인. P2 HOLD, R03 G7/복원 UNKNOWN, P9 및 기존 실패/미실행 기록 보존. 변경 관련 검사와 원격 exact CI/검토/정상 Git 게이트 적용.
5. [계획 인덱스](plans/README.md), [상태](IMPLEMENTATION-STATUS.md), [세션 로그](workflow/SESSION-LOG.md), [문서 감사](audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md). 독립적인 승인 범위의 업무는 지속하고, 차단 및 해소 조건을 영구 문서에 기록한다.

이전 develop 인계 원문: [SESSION-HANDOFF-HISTORY-GOV-03.md](SESSION-HANDOFF-HISTORY-GOV-03.md)(byte exact). 이전 #18 인계 원문은 [고정 SHA](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ed8fe57bbc6fa4ee6d6205084402b23911e89ca/docs/spark-ai-platform/SESSION-HANDOFF-PROMPT.md)에서 확인. 이전 날짜의 계획/CI 대기/체크포인트를 현재 상태로 해석하지 않는다.

[활성 #18 동기화 이전 원문](SESSION-HANDOFF-PROMPT-HISTORY-GOV-03-P3.1.md) — 역사 기록; 최신 실행 위치가 아니다.
