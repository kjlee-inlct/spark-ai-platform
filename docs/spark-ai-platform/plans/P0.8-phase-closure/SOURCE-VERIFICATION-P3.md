# P0.8-7 B3 — P3 원본 및 분석 근거 전수 확인

상태 VERIFIED_WITH_LIMITATIONS (계획 근거). 입력 29d6578a804a38cdf218281629a3eaee170af92b, CI 49947265148 SUCCESS. [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [P3 수용](../P3-orchestration/P3-PLAN-ACCEPTANCE.md). SOURCE_ONLY, 실제 구현/장비/시험 NOT_RUN.

## 1. 고정 객체 및 계획 pin

6개 plan과 전용 SOURCE-REFERENCES 확인. A=d4d82c196e378133670f1c8825537845974c0ce5, B=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D=fec0385e99efc62676f17cacec541d5e464c8ba6, Studio=6062680394b43e487a175c55c877350929fad2b6. 4개 고정 원본 tree 및 입력 프로젝트 tree 비절단. 입력 문서 기준 URL 발생 수와 고유 repo/ref/path를 구분한다.

| 근거 문서 | URL 발생 | 접근/blob 확인 | UNKNOWN | 상대 경로 |
|---|---:|---:|---:|---:|
| [P3](../P3-orchestration/SOURCE-REFERENCES.md) | 36 | 32 | 4 | 42 |
| [P3.1](../P3-orchestration/P3.1-runtime-journal/SOURCE-REFERENCES.md) | 24 | 22 | 2 | 37 |
| [P3.2](../P3-orchestration/P3.2-lifecycle-manager/SOURCE-REFERENCES.md) | 26 | 23 | 3 | 37 |
| [P3.3](../P3-orchestration/P3.3-admission-queue/SOURCE-REFERENCES.md) | 23 | 19 | 4 | 37 |
| [P3.4](../P3-orchestration/P3.4-pin-ttl/SOURCE-REFERENCES.md) | 17 | 12 | 5 | 37 |
| [P3.5](../P3-orchestration/P3.5-runtime-acceptance/SOURCE-REFERENCES.md) | 46 | 43 | 3 | 37 |
| 합계 | 172 | 151 | 21 | 227 |

고유 58 중 50 접근 확인: Alzeo 16경로 A=D, B 12 동일/4 변경(lanes/run.sh, switch-model.sh, lanes/vllm-lane.sh, lanes/prepare-lane.sh), 48 repo/ref/path 조합, Studio 2. R-03 8 UNKNOWN. 선언 blob 및 SAME_BLOB 불일치 0, 상대 경로 누락 0. B 다른 blob은 ADAPT 후보, 같은 줄/동작 가정 및 전체 delta 검증 아님.

초기 계획 입력 tree에서 P3.1 9535dee3c270f2d364614fb591fb5a4bd7b6129f 7쌍, P3.2 e83e4f6d0087459b9d498cdb0abf495e54c921a9 6쌍, P3.3 ea20633068680232961a37a9041177b76c334a9c 5쌍, P3.4 781c6e3c36a439d2e8529e5f446199b3dc2a5ded 4쌍, P3.5 0107678ce51a1127d22f74e6b3bfd7aabb2318a1 상속 16경로 각각 일치. 22 직접+16 상속(중복 별도). 모두 비절단.

## 2. 기존 고정 줄 직접 확인

18 고유 blob/anchor 지정 줄 수 및 blob 일치. 동일 blob에서 중복 anchor를 재조회하지 않는다. 이는 정적 입력 확인이며 실행·동시성·운영 적합성 인증 아님.

| 직접 고정 줄 | blob | 책임/관찰 |
|---|---|---|
| [dashboard/lifecycle.py:L654–721](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/lifecycle.py#L654-L721) | `39671d1ecb574593fca4513692d44f77fc282439` | RJ/LM/OA: missing stopped default와 BUSY/orphan guard |
| [dashboard/cockpit.py:L5574–5748](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L5574-L5748) | `5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4` | RJ/LM/PT/OA: action table/argv, 직접 명령 및 timeout |
| [lanes/lanes.sh:L1310–1403](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/lanes.sh#L1310-L1403) | `d75c47ba8ab76d76bab06bbda481a70a25d92814` | RJ/OA: PID/start marker 및 rename, local marker≠lease |
| [systemd/qwen38-sglang.service.template:L10–25](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/systemd/qwen38-sglang.service.template#L10-L25) | `8def25df64d5b5d9a3f0b2c32ed69de98c0a6305` | RJ/LM/OA: Conflicts 및 이름 기반 rm, generation fence 아님 |
| [lanes/run.sh:L120–150](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/run.sh#L120-L150) | `78b89624a493a9bf4d19780db0be6f27c0b77b2f` | RJ/OA: check-to-act 및 SMI 실패 빈 값, foreground 실행 |
| [dashboard/registry.py:L587–625](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/registry.py#L587-L625) | `14c9f22c35d28bbb8ec873b2a8e95482d46ad202` | RJ/OA: plan apply, 삭제와 .refs rewrite 다단계 effect |
| [lanes/engine-preflight.sh:L152–220](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/engine-preflight.sh#L152-L220) | `e0087ccea2029c0754867fb1420b5a9ae82f1f67` | RJ/LM/OA: holder/orphan 추정, rc0≠settled release |
| [switch-model.sh:L289–346](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/switch-model.sh#L289-L346) | `2bc44c0102b505e117d60dc056b3b7416575848f` | LM/PT/OA: staged unit/boot 선택, serving 별도 |
| [lanes/vllm-lane.sh:L362–455](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/vllm-lane.sh#L362-L455) | `52c3ba9a792b9bd2194064e2a727e225669dfe6a` | LM/OA: actual proof/start/restart 및 EXIT restore |
| [dashboard/static/js/base.js:L1325–1420](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/static/js/base.js#L1325-L1420) | `9cbcfa809d7451f02ce48501f583d14989449cb4` | LM/PT/OA: OCR beside/turn, UI 여러 job |
| [lanes/prepare-lane.sh:L241–308](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/prepare-lane.sh#L241-L308) | `a788acea32b383f0d2af3d0e6ec357466a3862dd` | LM/OA: fetch/patch/pending side effects |
| [servers/keepalive-proxy.py:L7754–7814](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L7754-L7814) | `bc2de50ed1c94f623475da4e550037740924ba8d` | AQ/PT/OA: bounded hold, engine answer≠same identity |
| [tests/test_proxy_hold.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_hold.py#L1-L85) | `959383a2360950b281f05c4d2782315ae37859bd` | AQ: fake engine/hold 입력 |
| [tests/test_proxy_rejudge_after_hold.py:L1–85](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_rejudge_after_hold.py#L1-L85) | `f07ea9150d80613370c0f1edc8c681a18084e68e` | AQ: lane switch 후 vocab 검증 |
| [tests/test_proxy_connection_ceiling.py:L1–65](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_connection_ceiling.py#L1-L65) | `eca0bf4ffb42809e78c22b7159d5d547c64fc3b3` | AQ: connection limit harness |
| [tests/test_proxy_abort.py:L1–60](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_abort.py#L1-L60) | `def241ffedf1e0b482a138bf0f30ca4fd887f327` | AQ: rid/abort ordering 설명 및 fake |
| [runners.py:L119–190](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/runners.py#L119-L190) | `23585a37785ffaaf291061fd02d0def14c40d9b0` | LM/AQ: free-port socket, log markers, memory estimate |
| [recovery.py:L72–124](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recovery.py#L72-L124) | `1cef4272cabe854cbb494272448a587ec3d10f4c` | RJ/LM/OA: active job 확인, prefix 후보 삭제 |

## 3. 보충 본문/시험 의미 및 발견

- RJ/LM: [dashboard/lifecycle.py:L1–90](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/lifecycle.py#L1-L90) 표시 stage/ETA, [dashboard/cockpit.py:L9078–9151](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L9078-L9151) process-local action/lock, [dashboard/cockpit.py:L4456–4578](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L4456-L4578) canary/idle/autoheal, [systemd/qwen38-sglang.service.template:L81–89](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/systemd/qwen38-sglang.service.template#L81-L89) name-based stop/Restart. 기존 plain-text L81~90은 요청에 9줄 반환 및 전체 파일 89줄(끝 LF 제외) 확인하여 L81~89 정정. P3.1 본문과 P3/P3.1 근거에 반영. 선언 lock/marker/boot/port/log는 durable exact owner/fence/ready generation 아님. P08-C02/C03 및 UNKNOWN_HELD 유지.
- LM/PT: [dashboard/static/js/base.js:L1601–1698](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/static/js/base.js#L1601-L1698) browser job chain, OCR 별도 승인 및 실패 중지. prepare/fetch/restore의 side effect는 P3 단일 승인, scoped ownership, P2 positive release 및 새 generation 확인이 필요. boot pin과 resident pin 별개.
- AQ/PT: [servers/keepalive-proxy.py:L6520–6536](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L6520-L6536), [servers/keepalive-proxy.py:L6667–6699](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L6667-L6699) connection ceiling/loopback, [servers/keepalive-proxy.py:L7484–7534](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L7484-L7534), [servers/keepalive-proxy.py:L7562–7602](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L7562-L7602) rid/abort/close race, [servers/keepalive-proxy.py:L10534–10584](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/servers/keepalive-proxy.py#L10534-L10584) body budget. transport hold/body budget과 durable queue/fairness/lease/TTL 분리. cancel ack/close/timeout 또는 idle 표시는 backend terminal/release 증거가 아님.
- 기존 시험 근거가 harness 서두 중심이므로 4개 파일 전체 직접 조회 및 assertion 범위를 추가했다: [tests/test_proxy_hold.py:L273–293](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_hold.py#L273-L293) engine 복귀 전 무전송, 복귀 후 1회 relay 및 DONE; [tests/test_proxy_rejudge_after_hold.py:L127–146](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_rejudge_after_hold.py#L127-L146) 새 lane vocab에 맞춘 재판정 및 기존 잘못된 입력 미전송; [tests/test_proxy_connection_ceiling.py:L160–193](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_connection_ceiling.py#L160-L193) loopback 구분, 연결 초과 503/Retry-After; [tests/test_proxy_abort.py:L292–319](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/tests/test_proxy_abort.py#L292-L319) exact rid 및 abort-before-close. 각각 동일 blob, 실제 test NOT_RUN. 신규 P3 durable queue/lease/generation/terminal proof의 대체 아님.
- Studio runner/recovery: free-port probe와 readiness marker, active job 보호/이름 prefix 기반 삭제 등 관찰. P3 independent exact owner로 구현하며 외부 실제 mutation 호출 금지. G1/G2/G6 별도.

## 4. 원본 분석/계약/권리

227개 상대 경로 확인 및 고유 분석/계약/ADR 29개 본문 조회·관련 근거 대조. [SA-02 진입점](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-01-ENTRYPOINTS.md), [runtime callers](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-02-RUNTIME-CALLERS.md), [UI/정리](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-03-UI-DELETE-CLEANUP.md), [registry](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-04-REGISTRY-CLOSURE.md), [SA-05](../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-04](../../audits/source-analysis/SA-04-RESOURCES-STORAGE.md), [SA-06](../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA-09](../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [CA/CD](../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [C-05](../../research/comparisons/ORCHESTRATION-COMPARISON.md), [C-06](../../research/comparisons/GATEWAY-COMPARISON.md), [F02/03/04/06](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [D-03](../../research/decisions/SOURCE-REUSE-CANDIDATES.md). [RUNTIME](../../contracts/RUNTIME.md), [ORCHESTRATION](../../contracts/ORCHESTRATION.md), [RESOURCE](../../contracts/RESOURCE.md), [GATEWAY](../../contracts/GATEWAY.md), [ADR-0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0004](../../adr/ADR-0004-NATIVE-GATEWAY.md)과 단일 권한·intent·lease 및 선택 adapter OFF 의미 일치. RJ12+LM14+AQ14+PT12+OA10=62 그룹과 [50 위험](../P3-orchestration/P3-RISK-TRACE.md) 기존 책임 보존. [권리](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md) 원 R02/R03/R09/I01/I02/D01/D02/B01/B02/B03/B08 조건과 기존 R01 고지 유지. 전체 코드/권리 감사 및 실제 테스트 아님.

### R-03 접근 제한

8개 고유 경로 모두 고정 eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd Contents 직접 조회 HTTP 404: LiteLLM/gpu_admission.py, LiteLLM/gpu_priority_hook.py, LiteLLM/headroom_hook.py, LiteLLM/priority_hook.py, LiteLLM/pin_guard.py, llama-swap/scripts/guard-large-model.sh, llama-swap/scripts/guard-flashnext-memory.sh, scripts/pin-model.sh. 21 URL 발생에 대응. [역사 분석](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md), [P0.5-1 A](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-1-A.md), [C](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-1-C.md) 기록만 유지. 원문 line/blob UNKNOWN, 실제 채택 BLOCKED, G7/R09/B02 권리 및 복원 UNKNOWN. 현재 접근 실패를 삭제/변경 없음/복원 PASS로 해석하지 않는다. 독립 journal/transition/queue/pin 구현은 그 코드의 채택을 필수로 하지 않는다. P3.3 등 담당 Task에서 실제 채택 전 G1/G7/G6 및 해당 G8, 별도 공식 의존성 D01 G2/G6 확인. 제2 runtime authority 및 외부 포팅 미승인.

결론: P3 6/6 계획 근거 VERIFIED_WITH_LIMITATIONS. 누적 16/50. -7 미체크, 14/16. 다음 B4 P4 6개. 실제 fixture/제품/실기/채택 NOT_RUN, 운영 NOT_CERTIFIED. C 단계에서 실행 명령 및 환경·variant 검증.
