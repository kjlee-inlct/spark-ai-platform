# P2.4 체크 1 — 실제 착수 입력·원본 및 시험 자산 대조

2026-12-27 KST / SOURCE_ONLY. 실제 base develop `b902f06b606470790baea89dfb098b1800a8e927`, tree `83878af667941e7e4c2f985239b71dd94961c45d`, [P2.3 PR #16](https://github.com/kjlee-inlct/spark-ai-platform/pull/16) MERGED, 부모 be3d51d89127201d07f12b0dfba8b05544e43aac 및 d080371415506d5a8e6abf2fb38e1314b7977113, [PR CI 52050277966](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52050277966) SUCCESS policy 160939443858 35/35, [develop push CI 52050621953](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52050621953) SUCCESS policy 160940565750 35/35, 선택 각 2 SKIPPED. 실제 remote ref/independent fetch/merge tree/Alzeo ancestor 확인, 0 변경 worktree. P2.1 PR #14/MERGED CI 50505974144, P2.2 PR #15/MERGED CI 50688314815, P1 실제 수용/통합 이력 선행 기록. [P2.3 최종 평가](../P2.3-ple-storage/FINAL-EVALUATION.md), [범위 처분](../P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md). 기존 open PR 없음·예약 branch 없음 확인 뒤 `test/p2.4-resource-acceptance`를 정확 merge SHA에서 생성.

## 원본 실제 source, 참고 비교 및 선택

[원본 링크](SOURCE-REFERENCES.md), [SA-04](../../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [F01/F02/F11](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [권리](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md). R01 baseline `d4d82c196e378133670f1c8825537845974c0ce5` 실제 고정 Git source 조회 및 현재 blob 대조. 변경된 P2.1~2.3 실제 제품 코드 기능·권한/안전 범위는 선행 source 검증 및 대표 시험으로 참조하며 새로운 제품 계층은 작성하지 않는다.

| 실제 원본 경로 | 고정 원본 blob → 현재 blob | 판단 |
|---|---|---|
| lanes/boxmem.py L74~112 | 510af274be3da0048c212d9b0c6d81d41d958f26 → 동일 | MemTotal/class/target 지원은 판정 근거일 뿐 headroom/권한 승인 아님. KEEP/기존 시험 REUSE |
| lanes/engine-preflight.sh L150~220 | e0087ccea2029c0754867fb1420b5a9ae82f1f67 → 0c094bf43729ae76a727399c3b5fa450aec2233d | 기존 holder/remnant/timeout 경로 및 P2.2 최소 보강, stable release/authority 아님. REUSE 격리 시험 |
| lanes/flash-ats-check.sh L19~32 | d9f5e43919383884d2c241ee1a70908f204ae828 → a0db003ffe032efd707f2474f303e0c668029b9e | ATS/HMM/NONE·unknown 및 legacy rc0 경계, PS/P2.3 시험 REUSE |
| dashboard/lifecycle.py | 39671d1ecb574593fca4513692d44f77fc282439 → 2961937f14f705d81efedcb80027a41c24d34a10 | 실제 기존 pool/floor/ownership 경계, durable CAS 미구현 |
| dashboard/registry.py | 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 → 18aa490595fb779b499d956a4e1372e7853600f7 | P2.3 device/inode/partial/refs/UNKNOWN 보강, actual reader/physical/authority 불인증 |
| tests/test_boxmem.py | 30e983112362a83ecba16fbd06410c4d9ffa145c → 동일 | 실제 기존 class/target synthetic fixture REUSE, 신규 RA 전체 PASS 아님 |

R02 Spark-Studio 고정 `6062680394b43e487a175c55c877350929fad2b6`의 실제 원문 3개 직접 재조회(기존 pinned blob exact):
- [hostinfo.py L42~88](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/hostinfo.py#L42-L88) 25597ffc87aa8ea5b8a352f4e248d8efd6577c2a: SMI 실패 빈 목록, UMA total fallback 및 실패 0.0; 기존 P2 UNKNOWN/total/available 분리의 부정 입력만 참조. 코드 채택 없음.
- [vitals.py L21~66](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/vitals.py#L21-L66) c45328b8bfada16e54db0249f006029f3b9485ff: N/A→None 및 wall timestamp·rounded metrics, P2 monotonic/complete/identity 판단과 분리.
- [oomguard.py L1~66](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/oomguard.py#L1-L66) f2481cf3508b61e2f3d4a4fe0dc44043aecbfec5: 실제 procfs write 기반 best effort, P2 시험에서는 금지·no-effect spy로 검증할 경계. R02 기존 권리 조건 유지, 새 코드/의존성 복사·실행 없음.
- R03 고정 eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd의 llama-swap/scripts/launch-vllm-auto.sh L137~160 실제 재조회 HTTP 404. 기존 [비교 근거](SOURCE-REFERENCES.md)만 보존, 관측/권리/복원 UNKNOWN, G7/R09/B02 차단, 복원/권리 PASS 아님. 신규 참고 채택 금지. F01/F02/F11과 SA-04/05 기존 P2 RO/MP/PS/RL 및 실기/P3/P5/P8 책임 원 조건 유지.

## 현재 원장 및 P1 시험 자산

실제 3 index/31 shard에서 원 group, variant disposition/result 확인. P9.1 155 / P9.2 65. 모든 결과 NOT_RUN. RA-01~08은 별도 신규 횡단 그룹이며 기존 31/220을 대체하지 않는다.

| 입력 | 그룹 | 의미 변형 | TEST_DEFERRED | BLOCKED |
|---|---:|---:|---:|---:|
| P2.1 RO | 8 | 80 | 80 | 0 |
| P2.2 MP | 10 | 63 | 30 | 33 |
| P2.3 PS/RL | 13 | 77 | 29 | 48 |
| 합계 | 31 | 220 | 139 | 81 |

P1 `tests/p1_acceptance.py` blob 8bf5e8d242b41c32dedb69fe1deb752616d6442f L41~218: CaseKey/CaseSpec/CaseOutcome/RunContext, strict load_manifest, collect_outcomes, evaluate_acceptance의 독립 expected identity/누락/중복/비0 exit/spies 등 재사용 검토. `tests/p1_acceptance_runner.py` 37a53aa8bbade1161927329eecfa1857f048c843 L112~119/155~209/264~271: 고정 HARNESS 2 cases, independent known-answer, isolated worker, manifest data-only; **P1 runner를 P2 원장이나 실행기 selector로 사용하지 않는다.** P2.4는 기존 순수 evidence helper만 REUSE, 별도 테스트 전용 기대 목록/명시 selector/receipt, 기존 caller의 실제 격리 시험 및 RA-08 검증에 필요한 작은 test-only adapter만 EXTEND. 실제 소스 미구현 범위(RA-04 등) 테스트 전용 구현으로 승격하지 않고 BLOCKED 기록. 새 product manager/authority/engine/운영 실행 금지.

## 실제 입력 회귀

격리 SOURCE_ONLY, Python3.12.16, PYTHONDONTWRITEBYTECODE=1, rc0:
- `python3 -m unittest discover -s tests/unit -p 'test_resource*.py' -q`: 49 PASS.
- `python3 -m unittest discover -s tests/contract -p 'test_resource*.py' -q`: 8 PASS.
- `python3 -m unittest discover -s tests/unit -p 'test_memory*.py' -q`: 26 PASS (동결 합성 자산, 실제 consumer 승인 아님).
- `python3 tests/test_boxmem.py -q`: 15 PASS.
- `python3 tests/test_p23_transfer_manifest.py -q`: 9 PASS; P1 clean exact acceptance 2/2 run de18aeb1bf88418cbc2f6c8acbea5902 (4 assertions, 12 spies/0 attempts). 실제 P9 variant/RA 실행 아님.

**체크 1 DONE (입력/source 및 기존 검증 증거 대조)**, 1/5. 다음 체크 2: 독립 expected 31 원 그룹/220 variant와 RA8 신규 항목 및 실제 기존 scope·BLOCKED 구분 원장, P1 helper 기반 test-only harness/fixtures 설계·작성 후 실제 관련 시험. P2.2 D1~D5 HOLD 및 P2.3 48 BLOCKED, 기존 MP33 BLOCKED 유지. P9 NOT_RUN, GB10 NOT_RUN, 운영 NOT_CERTIFIED. P3 READY는 현 Task 종료 및 통합 뒤 별도 판정. 이 Task의 최신 commit/PR/CI는 제출 실제 결과 확인 후 기록.

2026-12-27 제출 확인: PR [#17](https://github.com/kjlee-inlct/spark-ai-platform/pull/17) Draft, head 5f5b857c62e7440aa392c7e303e749b1a54eeb75 / tree 2b698e2a48f38d816639c68e94e431b1a5d9bd81, 11/11 SHA exact·독립 fetch, base b902f06b606470790baea89dfb098b1800a8e927. 문서/Task/경로 1520 및 diff-check PASS. [CI 52051291408](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52051291408) 최초 queued 관측, 최신 receipt head CI 별도 확인. 1/5 input review, 다음 체크 2; P9/RA NOT_RUN.
