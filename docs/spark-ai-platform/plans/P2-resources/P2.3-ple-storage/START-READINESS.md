# P2.3 착수 입력 — 원본 PLE·ATS·Storage 및 예약/반환 경계

2026-12-21 KST / SOURCE_ONLY / 0/5 (착수 준비).

P2.2 5/5 DONE 원본 패치 SOURCE_VERIFIED + TEST_DEFERRED, PR #15 MERGED, 최종 head `e9f13f6878953d8c87df34812ea02558767e39b8` / [PR CI 50688076263](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50688076263) SUCCESS; develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, tree `961d39e018fff34d63560cede4fd86a20c39ab39`, [push CI 50688314815](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50688314815) SUCCESS, policy 156409442306 30/30, 선택 2 SKIPPED. Merge 부모 3037677434886a569dd64232cde22311cc80db23 및 e9f13f6878953d8c87df34812ea02558767e39b8, Alzeo baseline ancestor 보존. D1~D5 HOLD/33 BLOCKED/30 TEST_DEFERRED/MP 63 전체 P9 NOT_RUN; 신설 실제 자동 관리/권한 증명 아님. SOURCE_ONLY, GB10 NOT_RUN, 운영 NOT_CERTIFIED.

## 착수 판단
- [P2.2 최종 평가](../P2.2-memory-policy/FINAL-EVALUATION.md), [실제 caller 인계](../P2.2-memory-policy/CHECK-5-MP-TRANSFER.md), [MP 원장](../../../../../tests/manifest/p9/p2.2-mp-transfer.json). 현재 선행 통합 조건 충족. 기존 Alzeo 패치 누적 및 중간 운용 호환 원칙 유지; 준비 branch `feat/p2.3-ple-storage`, base develop, PR #16 Draft. 신규 제품/fixture/시험 NOT_RUN.
- 체크 1: [SOURCE-REFERENCES](SOURCE-REFERENCES.md) 9개 고정 원문과 최신 입력 blob/caller/시험 delta 대조, SA-04/05/01/02/F01/F02/F11, P1/P2.1 observed scope, MP 보류 항목과 실제 source contract/권리. 실제 R-01/R-02/R-03 원문·시험 비교, 각 필요 차이에 REUSE/ADAPT/EXTEND/DEFER 선정 및 권리 제한 기록. 구체적인 제품 수정은 체크 1 이후.
- 기존 flash-ats-check.sh/lanes.sh 및 launcher: native ATS/HMM/None/unknown 호환 경계와 신규 automated 승인 evidence 분리; 기존 tests/test_flash_ats_check.py 우선.
- 기존 ple-table.py/install-flash-local.sh/registry/cockpit: table_files, where, replacement, room, whole_copy, scan_hf_cache, hub_bytes의 실제 경로/manifest/FS 및 원본 회귀 대조. 크기/존재/기존 manual rc0는 신뢰된 새 admission proof 아님. 새 독립 PLE/storage 관리자를 전제하지 않으며 delete/copy/mount/서비스 및 운영 변경 금지.
- 기존 preflight/typed P2.1 read-only observation: durable authority/lease/confirmed release 아님. 새 proposal/ledger writer를 없는 상태에서 가정하지 않는다. P3 권한과 P5/P8 별도 승인 유지. D1~D5 보호 pin 재확인, 자동 mode 및 R03 G7/B02/B03 복사 금지.
- 원 PS-01~08/RL-01~05 및 모든 기존 위험·권리, P9 합격 조건 보존. 최초 준비 head exact CI 및 실제 PR 확인 후 체크 1 착수; 0/5이다.

실제 PR #16 Draft [링크](https://github.com/kjlee-inlct/spark-ai-platform/pull/16), 최초 source head f5a6de7f42b28271e677d5acef71728bc4108b21/tree 6078ffacba224961a8d5c9fd7e59bc4a8c0be0d3, 독립 fetch exact, 12/12 blob 일치. [최초 CI 50688681244](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50688681244) 진행 중. 이번 PR 번호 반영 head exact CI까지 확인 후 체크 1, 0/5.

2026-12-21 준비 head a37e04be592a88fb2d67d356ddbc133e41f3ed9f / CI 50688764203 SUCCESS, 30/30 policy 및 선택 2 SKIPPED. [체크 1](CHECK-1-INPUT-REVIEW.md) 완료 1/5; 이 파일의 0/5 및 진행 중은 착수 당시 이력.
