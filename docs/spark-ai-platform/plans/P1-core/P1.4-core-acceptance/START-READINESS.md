# P1.4 — 착수 입력 및 선행 통합 확인

2026-12-19, SOURCE_ONLY. [계획](implement_plan.md), [원본 근거](SOURCE-REFERENCES.md), [P1.3 최종 평가](../P1.3-lane-adapters/FINAL-EVALUATION.md), [P9 인계](../P1.3-lane-adapters/TRANSFER-AND-CONSUMER-HANDOFF.md). P1.4 0/6 / 착수 준비. 체크 1 실제 변경 API·SA/F/위험/권리 세부 검토 후 체크; 신규 harness/fixture/시험 NOT_RUN.

## 선행 실제 통합 및 CI
| Task | PR | 실제 Merge/develop SHA | push CI |
|---|---|---|---|
| P1.1 | #10 MERGED | 7cc21a1d7d4ffdf5ca3c4e99b32b4928e1ca041c | [50158413670](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50158413670) SUCCESS(기존 수용 근거) |
| P1.2 | #11 MERGED | 103a56670a436a339d0247bfe6af5f758fbdd4b0 | [50411576964](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50411576964) SUCCESS(기존 수용 근거) |
| P1.3 | #12 MERGED | e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5 | [50451962177](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451962177) SUCCESS |

P1.3 최종 head fec034cf05ad341af7fe6a6a51fa7b45b8273e34 / [PR CI 50451866306](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451866306) SUCCESS, policy 155671611570, checkout d785ff7a882105a406dcacaf0ceda6631840cf0e. 실제 Merge tree 43a34cc7fd20f1d6b3cd0e0856f92295c6521e04, 부모 103a56670a436a339d0247bfe6af5f758fbdd4b0 및 최종 head exact. 통합 push policy 155671894106, checkout e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5, step 3~16 SUCCESS, 234 주요 + 34 별도 unittest methods 및 명시 revision guard PASS. 조건부 jobs skipped, 전체 CPU SKIPPED_BY_POLICY, P9 NOT_RUN, 운영 NOT_CERTIFIED.

## 신규 작업 위치 및 고정 입력
예약 branch `test/p1.4-core-acceptance` 검색 ref 404/해당 head open+closed PR 0 확인 후 최신 develop Merge SHA에서 새 branch 생성. Draft PR #13 생성, 최초 head `74dbf7d5430b61e3cd9b54bffb4eae4a3d5524e2`, tree `d17314bbc9b9cf1a24efee5bebf01a4d467aee33`. 원 생산 파일/실행/fixture 변경 없음. 현재 원 pin/변경 입력:
| path | 실제 develop blob |
|---|---|
| `tools/platform_ci.py` | `a74bd42c07d7979cc1b7d9d1ffc0a096ee514002` |
| `tests/test_layout.py` | `e4321dba6700a331eaa44cc0f079d1c669e613da` |
| `.github/workflows/platform-ci.yml` | `53164094b01da12eff91465642b4ed567cda004a` |
| `tests/test_lane_registry.py` | `875251e11333786589b94d1f236deafc9a4a88c6` |
| `tests/test_boxmem.py` | `30e983112362a83ecba16fbd06410c4d9ffa145c` |
| `tests/test_patch_yarn.py` | `746a507bf7d39e11fb73110a0ce5144a23a845b1` |
| `tests/test_patch_kv.py` | `e380b58e29ec22dfcdc5303c6e2dbff569836d14` |
| `tests/test_platform_ci.py` | `365c0fbe91c0a57d949a531ea37d475f731a5af8` |
| `tests/test_source_inventory.py` | `f1ac460f9adea49f03af088c85996491cbdd57fe` |
| `tools/source_inventory.py` | `ce96134c549f0df6df6bac3024e7df247a81b761` |
| `tests/manifest/p9/p1.1-rc-transfer.json` | `24d458fb04788b6e9f4a93a940805d4297b445b8` |
| `tests/manifest/p9/p1.2-ea-transfer.json` | `e3f194134974c56b31942978c94774d397b5a523` |
| `tests/manifest/p9/p1.3-lg-transfer.json` | `bdab61ec405b1be07ad4696620cf1594b1d28439` |
기존 계획 tools/platform_ci.py exact, layout 및 platform-ci는 선행에 의한 정당한 delta(engines root, Recipe/Engine/Legacy 최소 회귀 및 Lane Registry). 체크 1에서 실제 API/검증/원본 변경 영향 추가 확인. RC11/64 + EA12/110 + LG5/47 = 28/221(180/41), RC/EA 참조 중복 소유 금지, LG-06 P1.4 책임. 독립 manifest/ledger/runner/harness 및 negative tests, 29 그룹/10연산/9모듈/22·29·8·9 경계; 전체 P9 실행/selector/timeout 별도. 권리/FAIL/실제 P08-C02/C03 미해결 유지, R03 UNKNOWN/G7/B02. 실제 P2 계획 평가 및 Phase 수용은 P1.4 후반. 새 제품 코드, 모델/실제 엔진/service/DGX/배포/삭제 금지.

현재 공식 0/6, 준비 문서 exact head CI 확인 후 체크 1 상세 검토. PR #13 Draft 유지.


2026-12-19 **최신:** P1.4 IN_PROGRESS 1/6, PR #13 Draft. 체크 1 DONE(정적 입력 검토), 체크 2 독립 manifest/ledger/runner 및 부정 시험 한정 READY(새 문서 head exact CI SUCCESS 이후). 신규 P1.4 harness/fixture/시험 NOT_RUN; P9 NOT_RUN, 운영 NOT_CERTIFIED. 평가 입력 `85151f70104752e0a953164e7d35a4969cc55f3f`, [CI 50452210680](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50452210680) SUCCESS. 13/13 pins, RC11/64+EA12/110+LG5/47=28/221 unique, LG-06 책임 및 위험·권리 보존. [체크 1 근거](CHECK-1-INPUT-REVIEW.md).
