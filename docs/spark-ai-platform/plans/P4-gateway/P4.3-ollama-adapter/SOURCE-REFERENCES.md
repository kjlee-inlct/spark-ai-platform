# P4.3 — 원본 코드 및 원본 분석 근거

P0.8-6 부분 D / 입력 a47d58b0dd645dc72017585537817e51cc4747fd, CI 49921361841 SUCCESS. SOURCE_ONLY / 계획 근거, 실제 구현·시험 NOT_RUN. [개별 계획](implement_plan.md), [전수 기준](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). 책임 F05, OL-01~18. NDJSON typed terminal, read-only tags/show/ps, keep_alive hint not ownership.

## R-01 계승 및 비교 원본
A = Alzeo 계승 d4d82c196e378133670f1c8825537845974c0ce5, B = 비교 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D = project 입력 a47d58b0dd645dc72017585537817e51cc4747fd. 세 비절단 tree의 blob 동일성 재대조. 지정 줄은 기존 -5.4 및 P3.3/SA 본문 검토 범위 재사용; 현재 전체 분기 재감사/실행 아님. SAME_BLOB은 원본 동일성, 운영/권리/프로토콜 인증 아님.
| A 원본 / blob SHA | D 계승 / B 비교 | 요구·시험 |
|---|---|---|
| [servers/keepalive-proxy.py](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L1496-L1567) / `bc2de50ed1c94f623475da4e550037740924ba8d` | [servers/keepalive-proxy.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/a47d58b0dd645dc72017585537817e51cc4747fd/servers/keepalive-proxy.py#L1496-L1567) / [servers/keepalive-proxy.py](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/servers/keepalive-proxy.py#L1496-L1567) / SAME_BLOB | NG-01~04/08/15, LGW-03~08: key map/auth/credential; L8366~8460/10715~10782 route/auth-before-body, L10418~10454 budget, L10093~10170 pool/token, L8110~8150 backpressure. |
| [tests/test_proxy_keepalive.py](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_keepalive.py#L1-L65) / `07b06d25414fb2786e43de60495058e591bbb046` | [tests/test_proxy_keepalive.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/a47d58b0dd645dc72017585537817e51cc4747fd/tests/test_proxy_keepalive.py#L1-L65) / [tests/test_proxy_keepalive.py](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/tests/test_proxy_keepalive.py#L1-L65) / SAME_BLOB | PA-13~17, OL-11/12, LGW-11/12, GA-06/07: SSE silence/cut; Ollama NDJSON-specific coverage not established. |
| [tests/test_proxy_abort.py](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_abort.py#L1-L60) / `def241ffedf1e0b482a138bf0f30ca4fd887f327` | [tests/test_proxy_abort.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/a47d58b0dd645dc72017585537817e51cc4747fd/tests/test_proxy_abort.py#L1-L60) / [tests/test_proxy_abort.py](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/tests/test_proxy_abort.py#L1-L60) / SAME_BLOB | NG-12/13, PA-17, OL-12, LGW-12, GA-07/08: fake abort ordering/rid, ack≠terminal. |

[proxy 추가 지정 범위](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L8024-L8084), [계승 범위](https://github.com/kjlee-inlct/spark-ai-platform/blob/a47d58b0dd645dc72017585537817e51cc4747fd/servers/keepalive-proxy.py#L8024-L8084), 동일 blob. L1583~1591 route, L3420~3423/4497~4500 alias/model, L5595~5604 excludes SSE hold, L5982 regex done, L8024~8084 whole-line/incomplete. OL-01~16: typed top-level NDJSON, no synthetic SSE/terminal.


## R-02 직접 조회 / 독립 설계
R-02 Studio의 Ollama 직접 대응 원본/호환 확인 없음. C-06의 안정된 endpoint 개념만 참고, Ollama 전용 구현 INDEPENDENT/N/A.

## R-03 역사적 근거 — 현재 접근 UNKNOWN / 채택 BLOCKED
이번 complexity_hook.py 고정 contents 재조회 HTTP 404. 앞선 tree/launcher/gpu_admission 404 유지. 아래는 [P0.5-1 A](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-1-A.md) 및 [R-03](../../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md)의 기존 blob/선별 선언 기록, 현재 본문 재검증 아님.
| 기존 고정 원본 / 기록 blob | 관련 계약·차이 |
|---|---|
| [LiteLLM/pin_guard.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/pin_guard.py#L17-L39) / `748c0115bf83bd8216f5543409f0533f6ce5fe43` | OL-14~16, LGW-08/09: historical pin guard, actual P3 scope and TTL separate. |
| [README.md](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/README.md#L74-L84) / `905ca98dc8d07da70e19418f086060f293fb5b00` | C-06 historical LiteLLM/Ollama/tiers, L278/L673; actual API conformance unverified. |
R09 G7/B02 및 R-03 복원 UNKNOWN 유지. P4.4 공식 LiteLLM/llama-swap upstream 버전/릴리스/package/image digest·전이 권리/CVE/설정·실제 conformance 미확정(별도 D01 G2/G6, B01/B08 BLOCKED). P4.2 OpenAI/Anthropic 및 P4.3 Ollama 공식 API/SDK/client 버전·지원 범위 역시 구현 전 exact ref 고정 및 계약 검증 책임; 현재 특정 공식 버전 채택 주장 없음. 외부 코드 복제·설치/운영 금지. -7 접근/의미 재확인, 실제 채택 전 담당 게이트.

## 분석·계약·시험·권리
- [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md) §대표 경계 및 F01~07: bind/identity/public routes/peer/relay/stream; [SA-02 runtime callers](../../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-02-RUNTIME-CALLERS.md) recovery/lease; [SA-09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md) client/relay boundary, P7 별도 권한.
- [R-01](../../../research/repositories/ALZEO-ANALYSIS.md), [R-02](../../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [C-06](../../../research/comparisons/GATEWAY-COMPARISON.md), [C-05](../../../research/comparisons/ORCHESTRATION-COMPARISON.md), [D-02](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [D-03](../../../research/decisions/SOURCE-REUSE-CANDIDATES.md), [P0.8 delta](../../../audits/P0.8-CONSISTENCY-REVIEW-B.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md): P08-C01 raw rewrite 금지, R01-DELTA-04 close/cancel·DELTA-05 semantic mutation 미채택, 기존 C02/C03/P3 identity 유지.
- [GATEWAY](../../../contracts/GATEWAY.md), [RUNTIME](../../../contracts/RUNTIME.md), [ORCHESTRATION](../../../contracts/ORCHESTRATION.md), [ADR-0004](../../../adr/ADR-0004-NATIVE-GATEWAY.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [P3 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [P4 80 그룹](../P4-PLAN-ACCEPTANCE.md), [10 위험](../P4-RISK-TRACE.md). 원 시험 ID/variant/owner 및 P9.1/2와 별도 승인 실제 검증 유지.
- [권리 G1~8](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [보존](../../../workflow/UPSTREAM-ARCHIVE-STATUS.md), [고지](../../../THIRD-PARTY-LICENSES.md). F05 R02/I02 G1/G6, F06 I02/D01/B01/B08 기존 G1/G2/G6/G8 유지. R01 계승 고지 보존; native ADAPT는 실제 변경 검토 후, 신규 managed adapters/harness INDEPENDENT/N/A 동일 upstream 구현. P4.4 optional OFF, P7 relay/peer/P8 actual migration 권한 별도.

## 상태
LINKED_WITH_LIMITATIONS. 실제 제품 구현/프로토콜/외부 API/운영 시험 NOT_RUN. -7 전수 의미·줄/variant/권리 확인 및 구현 전 최신 delta 검토; 실제 SOURCE_VERIFIED/READY 미판정.
