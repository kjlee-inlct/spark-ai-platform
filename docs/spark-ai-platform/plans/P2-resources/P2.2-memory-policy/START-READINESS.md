# P2.2 착수 입력 — 메모리 정책 및 단일 Unified Pool 회계

2026-12-20 KST / SOURCE_ONLY / 0/5, 착수 준비.
P2.1 DONE 5/5 SOURCE_VERIFIED + TEST_DEFERRED, PR #14 MERGED, 최종 head `11103fbde4cdd0d4679eb43e19de8749244b03e1` / [PR CI 50505882244](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505882244) SUCCESS; develop `3037677434886a569dd64232cde22311cc80db23`, tree `f7ed02b42fe7fb5a11c5f05f3293d5254015d620`, [push CI 50505974144](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505974144) SUCCESS, policy job 155839490539 checkout exact, 필수 steps 3~20 및 Resource 49+7 methods PASS. Merge 부모 63c20c902e263d1190c127bb3590768b971745fa 및 11103fbde4cdd0d4679eb43e19de8749244b03e1. P9 NOT_RUN, 운영 NOT_CERTIFIED.

## 착수 판단
- 실제 P2.1 통합/필수 CI/이관 8 group·80 variants 확인. P1 수용 이력 유지. [P2.1 최종 평가](../P2.1-resource-observation/FINAL-EVALUATION.md), [이관/소비자 인계](../P2.1-resource-observation/TRANSFER-AND-CONSUMER-HANDOFF.md). 실제 장비/서비스/GPU/모델/릴리스/삭제 미승인.
- 예약 branch `feat/p2.2-memory-policy` 기존 ref 404, open PR 0 확인 후 최신 develop에서 생성. 실제 PR #15 Draft 생성 확인. 계획 [P2.2](implement_plan.md), [메모리 계약](MEMORY-POLICY-CONTRACT.md), [P1→P2 평가](../P1-TO-P2-READINESS.md).
- 조건부 READY가 실제 선행 통합 CI로 SOURCE_ONLY 착수 READY. 최초 체크 1은 기존 Alzeo 8개 source/caller/시험 및 SA-04/05, F01/F02, 관련 권리·P1 ResourceEstimate·P2.1 exact observed source/pressure/capability/owner 경계를 최신 SHA에서 대조하는 작업; 아직 미수행/0/5.
- MemAvailable은 kernel estimate, pressure_hint/platform/CUDA headroom UNKNOWN, GPU/host unified pool은 중복 가산 금지. P2.2는 independent required scope, exact identity, reservation view 및 explicit pressure/capability 검증; 실제 필수 evidence 부족은 BLOCKED, 명시 synthetic fixture만 시험. 실제 P2.2 구현/fixture/test NOT_RUN, P3 single authority 변경 없음.
- 다음: 이번 branch의 준비 문서 exact CI 및 PR #15 Head 확인 후 체크 1. SOURCE_ONLY, 전체 CPU SKIPPED_BY_POLICY, P9 NOT_RUN, 운영 NOT_CERTIFIED.

2026-12-20 실제 PR #15 Draft 생성, 최초 head `eda0d20110ef35d5bccc1eace47196c9d0aff16a`, tree `93fc082ae8a24d1b91f1cd7eb3867aad60105c09`, 11/11 원격 exact. [최초 CI 50506167659](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50506167659) 진행 중. 이번 번호 정합화 head exact CI 확인 후 체크 1, 공식 0/5, 신규 제품/시험 NOT_RUN.
