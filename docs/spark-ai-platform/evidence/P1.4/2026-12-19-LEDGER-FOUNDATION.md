# P1.4 체크 2 부분 A — 수용 원장 기반 구현

2026-12-19 / SOURCE_ONLY / [계획](../../plans/P1-core/P1.4-core-acceptance/implement_plan.md) / [체크 1](../../plans/P1-core/P1.4-core-acceptance/CHECK-1-INPUT-REVIEW.md). 입력 `474dcea2418106f24ae8e8aa6aee980b99be8530` tree `ef48b24a161e7c678f97083ebe7529f3fec2354c`, [CI 50455467452](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50455467452) completed SUCCESS 원격 확인. PR #13 Draft, base develop e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5.

## 변경
- [tests/p1_acceptance.py](../../../../tests/p1_acceptance.py): 독립 manifest data-only decoder, immutable case/context/run 원장, exact external expected identity 및 context, 중복·누락·예상외·빈 집합·0/다른 assertion count·skip/NOT_RUN/BLOCKED/FAIL·nonzero exit·identity mismatch·spy 누락/비정상/실행을 fail closed. raw exception/operational readiness 파생 없음.
- [seed](../../../../tests/fixtures/p1/acceptance_manifest.json): 독립 명시 2개 HARNESS self-test 사례, 실제 P9 의미 variant 또는 제품 acceptance coverage 아님. 실제 29 그룹 manifest 확정은 체크 4, LG-06 scope-specific Receipt API 연결은 체크 3.
- [tests](../../../../tests/integration/test_p1_evidence_acceptance.py): 10 unittest methods, normal/exact count, missing/empty/extra, duplicate, fail/skip/notrun/blocked, malformed assertions, identity, stale/exit, spies, strict manifest, immutable history.
- [CI](../../../../.github/workflows/platform-ci.yml): 기존 모든 steps와 triggers/permissions 유지, 단일 좁은 integration discovery step 추가.

## 실제 검증
로컬 Windows 격리 임시 workspace에서 위 3 파일 복사, Python 3.13.15, PYTHONDONTWRITEBYTECODE=1. `python -m unittest discover -s tests/integration -p 'test_p1*.py' -v`: Ran 10 tests in 0.018s, OK, exit 0, 실패/오류/skip 0. 이는 신규 원장 정적/합성 API에 대한 좁은 검증이며 repository 전체 checkout/Ubuntu Python 3.12/실제 P1 E2E 실행은 아니다. CI exact head 미확인, 기존 234 + 34 관련 methods는 이전 head 결과. 실제 test runner/CLI 독립 collection과 per-case assertion 계측, timeout supervision 및 spy hook은 아직 구현 미완료; 실행된 시험 count와 synthetic outcomes의 count는 다른 의미. 현재 `collect_outcomes`는 신뢰된 관측을 보존하지만 선언된 결과를 실제 실행 증거로 인증하지 않는다. P1.4 체크 2 공식 미체크. 원 28/221 원장 불변; P9/GB10/actual engine NOT_RUN, 운영 NOT_CERTIFIED.

## 다음
부분 A 최신 exact CI와 diff 확인 → 부분 B runner/collector 실제 case scheduling 및 outcome/timeout/identity/spies의 독립 수집, CLI report 경계 및 test 등록 보강/관련 CI → 체크 2 마감. 부분 B 이전 체크 3 본격 E2E/LG-06 미착수. 외부 source/rights/운영 변경 없음.
