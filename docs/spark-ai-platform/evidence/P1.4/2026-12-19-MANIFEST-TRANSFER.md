# P1.4 체크 4 — 전체 그룹 추적 및 P9 이관

SOURCE_ONLY / 2026-12-19. [계획](../../plans/P1-core/P1.4-core-acceptance/implement_plan.md), [체크 3](2026-12-19-CORE-E2E.md). 입력 `3d2a407727bc1d328b298f3816ba5b4dc8d69a72`, tree `264f118da0653b69d444b9e1c5211f7adc19b0a5`, develop `e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5`, [CI 50473388166](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50473388166) SUCCESS, PR #13 Draft.

## 등록 및 독립 추적
[정적 manifest](../../../../tests/fixtures/p1/transfer_trace.json), [LG-06 소유 원장](../../../../tests/manifest/p9/p1.4-lg06-transfer.json), [검증 시험](../../../../tests/integration/test_p1_transfer_trace.py). 기존 RC index 1, EA index+4 shards, LG index+5 shards의 Git blob 12개 및 원 28 그룹/221 variant ID·route를 고정. 원장 변경 없이 LG-06의 21 고유 의미 단위를 신규 등록: 10개 identity field mismatch/missing, scope 및 explicit N/A, 5 history 상태, cross-family/합성 no-promotion/legacy endpoint/retry history. 모든 결과 NOT_RUN, TEST_DEFERRED; 기존 5C의 EA 확장 40 포함, 복제 없음. 원 572/35 child 및 P9 자체 134 불변.

| Owner | Group | Variant | P9.1 | P9.2 |
|---|---:|---:|---:|---:|
| P1.1 | 11 | 64 | 54 | 10 |
| P1.2 | 12 | 110 | 93 | 17 |
| P1.3 | 5 | 47 | 33 | 14 |
| P1.4 | 1 | 21 | 17 | 4 |
| 합계 | 29 | 242 | 197 | 45 |

정적 판정: 원 P0.7 ID/순서, expected qualified variants와 등록 ID/route, index/shard membership 및 blob, NOT_RUN/disposition, 10개 EngineAdapter operation 선언·E2E call site, 3 family/9 모듈 실제 Python 파일 AST, 독립 legacy golden 22/29/8/9를 대조한다. 기존 필수 Legacy 실제 소스 및 3 family E2E 시험 유지. 기존 HARNESS 2 cases는 독립 실행 seed이며 242 의미 variant와 합산하지 않는다. 신규 6 methods의 정상/부정 검사는 manifest 누락/중복, blob 변화, LG-06 누락/중복/route/결과 승격, duplicate JSON 등을 검증한다. P9의 독립 expanded fixture/case selector, full per-variant assertions, exact input, 한국어/기존 명세, 120s deadline 및 stage supervisor 검증은 별도. 기존 권리/위험/FAIL 보존; 실제 runtime, GB10, model, 서비스/삭제 및 제품 코드 변경 없음.

## 검증 상태
로컬 pinned checkout NOT_RUN, 기존 policy CI integration discovery에 포함된 신규 시험은 exact PR CI PENDING. 공식 3/6, 체크 4 미체크. 전체 CPU SKIPPED_BY_POLICY, P9 NOT_RUN, 운영 NOT_CERTIFIED. 관련 실패 시 수정·재검증 후 체크 4 마감.
