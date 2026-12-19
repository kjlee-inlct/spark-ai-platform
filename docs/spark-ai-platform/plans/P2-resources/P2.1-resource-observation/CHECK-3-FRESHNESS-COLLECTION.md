# P2.1 체크 3 부분 A — freshness/collection 및 swap counter delta

2026-12-20 KST / SOURCE_ONLY / [체크 2](CHECK-2-HOST-METADATA.md), [관측 계약](OBSERVATION-CONTRACT.md).
입력 `d9a4944fd6c11d818acfa2077a9cd19c01358749`, tree `f5b88564c90524a44a204c65865601bba92cf0d2`; [CI 50497767336](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50497767336) SUCCESS, policy job 155814104088 필수 steps 3~19 성공. PR #14 Draft, 2/5.

## 실제 구현
- `freshness.py`: ClockContext(host/boot/SampleTime), immutable FreshnessPolicy(5s fast, 30s filesystem/PLE/cache, 2s span, 1s read, 5s total 상한) 및 evaluate_freshness. P1 freshness 재사용, oldest started 기준(age=limit 허용), 미래/도메인/재부팅 UNKNOWN, 다른 host/과도한 sample span INVALID, STALE 분리. UTC는 기록용, wall clock 변경은 freshness에 영향 없음. Swap delta는 same source/host/boot/domain/provider/scope, 다른 collection ID, 비중첩 순차 samples, 양쪽 fresh/complete, page size 같음만 허용. Reset/rollover/불확실 차분은 UNKNOWN/None.
- `collection.py`: CollectionRequest(1~32 요청, 동일 host/boot/collection, source-kind/scope 중복 금지), SourceObservation 및 immutable ResourceSnapshot(원 field stamps 유지). 공통 P1 Deadline에 per-read deadline 부여, clock monotonic/domain/cancel 및 read 전후 check, source mismatch/cached prior read/future stamp 거부, source failure는 non-OK data 없음, mixed provider version/partial/collection span은 PARTIAL, 모든 source 실패는 non-OK/None. current_complete는 consumer가 다시 time context와 각 source stamp를 평가할 때만 해당 requested scope complete 진단, resource admission/ownership/READY 아님.
- 기존 cockpit wall-clock cache 및 preflight 부분 조회 의미(SA04-F02/F09, F11/F15, SA05-F03/F04)와 대조. 실제 IO, systemd/docker/SMI, OS clock 호출 없음. Injected provider 자체가 bounded 반환을 준수할 책임; caller가 blocking IO를 강제 종료한다는 주장 아님. PROC_IDENTITY parser 및 actual authority join은 부분 B 예정. Snapshot의 complete는 요청 범위에 한정하며 모든 필요한 source가 요청됐다는 별도 consumer 검증은 체크 4/P2.2/3 범위.
- `test_resource_freshness.py`: 신규 11 methods, RO-01 reset 및 RO-03/07 대표 케이스, stale refresh/partial empty/timeout/혼합 scope·provider 등. 기존 selector 유지.

## 실행 및 미완료
격리 Windows Python 3.13.15, `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests/unit -p 'test_resource*.py' -v`, 40/40 PASS (신규 11 + 기존 29), exit 0, 0.071s. 신규 head Linux CI 결과는 별도 확인. 실제 GB10 및 운영 NOT_CERTIFIED, P9 NOT_RUN. 체크 3 부분 A만 제출, 공식 2/5. 다음 B: typed PROC_IDENTITY, same process start/boot/namespace/full container/service/cgroup, trusted expected generation mapping, read freshness/collection skew, explicit external/ambiguous protection, exact GPU workload join.
