# GOV-04 — 전체 영구 문서 정합성 검토 및 정정

상태 DONE (문서 감사 산출물, 원격 CI/통합은 별도 확인) / SOURCE_ONLY / 2026-12-28. 사용자 요청 "영구문서 전체 검토". 선행 GOV-03 MERGED #19; develop fc073a65dca0e03c231d900e782096a30a7e209e, P3.1 #18 Draft head 1ed8fe57bbc6fa4ee6d6205084402b23911e89ca. 공통 문서는 develop에서 독립 정책 정정 후 #18 non-force 동기화. 기존 제품 및 운영 범위 미변경.

- [x] 양 브랜치/PR/CI 및 원본 baseline 고정; 전 추적 Markdown/프로젝트 JSON, 링크, 계획/Task/branch, 문서 크기와 원본 보존 범위 조사.
- [x] 상위 Agent/제품 목표·설계·권리·참조·검증/CI·문서 규약 및 전체 61개 계획의 최신 진입/상태·수용 책임 대조; 이전 설계 표와 최신 규칙, 실제 소스 수용 vs Phase 융합 분리.
- [x] 드리프트 정정: CURRENT/인계/상태/라우팅/계획 인덱스와 향후 Phase 종료 평가·템플릿에 직접 연결, 원본 계획 및 역사 증거 보존. 과대 위험 원장 상세 이력 분리.
- [x] [감사 근거 및 잔여](../../audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md) 기록, [GOV-05 정식 재평가](../GOV-05-p1-p2-fusion-review/implement_plan.md) 별도 책임 추적. 경량 문서/정책·레이아웃 검증, diff review; exact CI/merge 및 #18 동기화는 실제 원격 확인.

수용: 구조 검사 및 직접 검토한 활성 규범/계획과 현재 원격 상태 정합, 기존 원문/위험·권리·보류·실패 유지, 제품 diff 0. 전 외부 링크의 네트워크 접속 확인·개별 역사 검증 재실행·P1/P2 실제 기능 정식 재평가·P9/실기/운영 인증은 본 Task 아님. 필요 시 정상 revert PR.

로컬 근거: [감사 검증](../../audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md), 문서/경로 1543 PASS, 정책 10/10, layout 8/8, diff-check PASS, 위험/원문 재결합 및 63/63 Task/계획/index/map 일치. 변경 Markdown만.

2026-12-28 GOV-04 PR #20 MERGED: head cb496709ed9feb5e641a385794f5c39e7041117a / [PR CI 52196901606](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52196901606) SUCCESS (policy 36/36, 선택 2 SKIPPED), develop d0b1391aabd830c91482d37587d340a46cd484ad / tree b14d5c8916c1d1be2ff7986b2393a5fc72cbefb9 exact, [push CI 52197308187](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52197308187) 진행 중(기록 시점). 기존 #18 head 1ed8fe57bbc6fa4ee6d6205084402b23911e89ca / CI 52187210532 SUCCESS(36/36) 기반으로 10개 Markdown 충돌을 양쪽 원문/정정 보존하여 해소. 제품 diff 0, 로컬 문서/정책·레이아웃 PASS. P3.1 기존 1/5, 2-F 증거 및 독립 2-G 후보 유지. GOV-05 정식 재평가 TODO, 영향 구현 READY 보류. 본 동기화 head 및 CI는 실제 원격 확인.
