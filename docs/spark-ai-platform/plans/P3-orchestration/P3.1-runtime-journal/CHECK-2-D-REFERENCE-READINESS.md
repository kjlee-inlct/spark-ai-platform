# P3.1 체크 2-D — 고정 참고 원본 보존본 재조회와 authority 재개 조건

2026-12-27 KST / SOURCE_ONLY. 입력 `5f3d21458e67deafe0263b65adfcbd83cb63597b`, [CI 52114035347](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52114035347) policy 161143388904 SUCCESS 36/36, history/probe SKIPPED. [2-C](CHECK-2-C-JOURNAL-TAIL.md). 현재 P3.1 1/5, PR #18 Draft. 기존 네 실제 결함(D-P31-01~04) 국소 수정/검증과 별개로 영속 authority CHECK 2~5는 미완료. 실제 권한 변경/포팅/외부 시험/운영 NOT_RUN.

## 1. R-03 원본 접근 차단의 부분 해소 (권리 및 복원과 별개)

[기존 보존 상태](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md)에는 운영자 관리 비공개 mirror 3/3과 보호 ref/이전 일부 원문 확인이 존재한다. 현재 연결된 GitHub 계정에서 소유자 관련 3개 mirror를 발견했고 R-03 보존본의 **private + pull 권한**을 도구로 확인. 논리 ID만 기록(공개 제품 repo에 비공개 locator/원문/허가 자료 기록 금지). exact commit `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd` 조회 성공. 아래 5개의 exact contents 읽기 성공, 역사 blob 모두 일치. 개별 원문 분석이며 전체 tree/Bundle/복원/권리 검증이나 코드 실행은 아님. R-03 공개 원본의 HTTP 404/최신 HEAD UNKNOWN은 유지.

| R-03 고정 path | blob / 확인 범위 | 판단 |
|---|---|---|
| `LiteLLM/gpu_admission.py` | `f48193f2d928137c92a0fc06654e5b20a6ca614f`, L23–78 Redis 스크립트 및 L81–190 GPUAdmission/GPULease | atomic queue mutation, Redis clock과 priority/FIFO·ticket UUID·conditional claim/renew/remove; 타 holder remove 방지. 그러나 PX/heartbeat 종료는 실제 backend exit, memory/storage 반환, generation fence, all-domain CAS를 증명하지 않는다. 기본 slot 외 선택적 P0 slot도 Alzeo 단일 engine invariant의 해법 아님. REFERENCE; 별도 Redis 의존성/queue/authority ADOPT 불가, TTL 자동 반환 의미 REJECT. |
| `llama-swap/scripts/guard-large-model.sh` | `531d51f4b07d970850c44b638f91d9332a16d0e0`, L11–22 flock/세 차례 meminfo/check-only, L26–45 cidfile/cleanup, L47–82 actual run/watchdog | stack-local lock, preflight과 해당 launch의 container ID 제한은 참고. GPU/host 관측과 소유권이 완전하지 않고 종료 오류를 무시; 외부/이전 generation 및 실제 반환을 입증하지 않는다. 기존 Alzeo systemd/CLI/preflight와 중복 실행 경로 창설 REJECT. |
| `tests/test_gpu_admission.py` | `427a02ba4e6ad09a42d7c919e3f756ca3a00ec52`, L42–76 order/idempotent, L78–147 cancel/limit/expiry/stale owner, L152–201 storage/renew/P0 slot | 비교 요구 RJ03/04/07/08, AQ fairness 등 설계 참고. Redis TTL에 따른 slot 재사용을 실제 settlement 합격 조건으로 쓰지 않는다. 실제 테스트 실행 NOT_RUN. |
| `tests/test_gpu_lease_renewal.py` | `f7d7f5f662b944f7638612d0dfc078bf53577060`, L11–31 모의 eval, 일시 renewal 오류 후 retry·TTL loss | lease-loss 시 기존 owner/fence 재평가 및 admission closed의 비교 요구, 자동 release 금지. 실행 NOT_RUN. |
| `tests/test_large_model_guard.py` | `0f0d8ee9bb813353699d3679366e863e0445de59`, L47–61 low mem/no Docker, check-only, lock blocking, owned-only watchdog | 기존 Alzeo 관련 isolated fixture/관측 경계와 비교; 실제 GPU/독립 writer/owner 보장 시험으로 승격 금지. 실행 NOT_RUN. |

보존본 같은 ref의 LICENSE 조회도 HTTP 404, 사용자 보고 MIT 허가 이력 보존, G7 권리자/허가 원문/범위/제3자 확인 및 G1/G6/G8/B02/B01/B08 해소는 별도. 신규 외부 코드 복사·변형·설치·공개 없음. **원문의 접근/비교만 RECHECKED; 복원/권리/채택은 UNKNOWN/BLOCKED**. 독립 기존 R01 문제 수정과 별도이며, G7 미해소 자체만으로 권리와 무관한 SOURCE_ONLY 국소 정정을 차단하지 않는다.

R-01 보존본 B 비교 pin `56c3b64d7d5c8728bbc2ee8361f7553fef3658d4`도 직접 확인: `dashboard/cockpit.py` L9107–9151 blob `5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4`, `dashboard/lifecycle.py` L654–721 blob `39671d1ecb574593fca4513692d44f77fc282439`, 계승 A와 일치. `install.sh` blob `efa744e274ebe7569937800292adfcdb5c78a187`, L2566–2590 기존 audit reader에서도 비object/ID/action 위험 동일. 현재 D-P31-01~04는 실제 R01 기존 기능 국소 보완으로 타당; 전체 upstream delta/동기화나 원본 복원 인증 아님.

## 2. 실제 남은 최소 authority 경계

계획의 [상세 계약](JOURNAL-AUTHORITY-CONTRACT.md), [P2 실제 입력 평가](../../P2-resources/P2.4-resource-acceptance/P3-READINESS-REVIEW.md), [P2.2 D1~D5 HOLD](../../P2-resources/P2.2-memory-policy/SOURCE-FIRST-ARCHITECTURE-HOLD.md). 기존 기능 KEEP, 새로운 구현/ADAPT는 다음 실제 결합 판단을 먼저 완결한다.

| 실제 기존 경계 | 가능 재사용/차이 | 다음 해소 조건 |
|---|---|---|
| Cockpit start_action / Job / JOB_LOCK / audit + HTTP·autoheal·zombie | closed enum, existing argv/UX/state/audit reuse. process-local ID·lock 및 best-effort log는 immutable intent, durable atomic event/result 아니며 기존 standalone 경로 보존 | 기존 validated action의 exact P1 recipe/identity/generation과 P2 observation/proposal가 연결되는 actual caller를 좁혀서 managed/legacy 경계를 명시. 기록 가능한 실제 command/receipt shape, 기존 read/write 실패 및 위험 테스트. 신규 daemon/별도 Runner 자동 생성 금지. |
| lanes/run.sh, unit preflight/systemd, installer, CLI switch/prepare | 기존 사전검사/owned marker는 보존; 별도 process와 service automatic restart는 Cockpit slot 공유 안 함 | 실제 모든 mutation caller의 관리모드 authority/권한 범위를 특정; 미전환 caller는 external/unknown 보호 및 혼용 금지. 실제 service/permission migration은 P8 승인. 별도 lock만으로 전체 ownership READY 판정 금지. |
| core/contracts/identity.py, recipe_provider, core/resources/ownership·observation·memory_estimate | typed input/검증 재사용 가능, 실제 composed proposal/atomic reservation/release methods 부재 및 D1~D5 HOLD | 실제 대상/owner/generation 및 all-domain liability의 최소 proposal 소비 함수, stale/revision 실패, exact memory/storage settlement의 책임/검증을 P2 HOLD 규약 내 재평가. 기존 pure input 유지. 예정 파일명/admission ledger/새 independent manager를 먼저 구현하지 않음. |
| R02 run DB/recovery 및 R03 Redis/ticket/watchdog | 원문 비교 완료, 참고 설계만. R02 absence-based terminal, R03 TTL automatic release/추가 authority 불수용 | 실제 남는 기능으로 independent NEW가 필요한지, Alzeo 기존 증분 경로와 계약이 충족하는지 판단. 권리/의존성/안전 조건 없이 코드 이식 금지. P3.2/4 소비 포트 최소 및 RJ 시험 원장 보존. |

결론: 원본 접근 하위 차단 부분 해소, **full implementation CHANGE_REQUIRED/BLOCKED 유지**. 외부 권리/restore와 P2.2/PS·RL actual authority는 각각 별도 해소. 다음 체크 2-E: 위 첫 번째 실제 Cockpit action/identity 소비자를 좁혀 P2.2 HOLD 해소 여부와 기존 경로 확장 최소 계약(예정 파일명이 아님)을 재평가. 신규 독립 DB/manager를 먼저 만들거나 체크 2를 완료 처리하지 않는다. 아직 P3.2~3.5 착수, PR Ready/Merge, 운영 권한 변경 불가. 기존 4건 소스 회귀는 exact CI/근거로만 인정, RJ01~12/P9 전체 및 운영 인증 NOT_RUN/BLOCKED.

문서/Task/경로 1540개 PASS, layout 8/8, policy 10/10, staged diff-check PASS. 이번 제출 제품/fixture/CI selector diff 없음, 제출 exact CI 별도 확인 대기.
