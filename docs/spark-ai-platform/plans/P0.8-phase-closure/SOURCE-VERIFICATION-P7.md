# P0.8-7 B7 — P7 원본 및 분석 근거 검증

상태 VERIFIED_WITH_LIMITATIONS (계획 근거). 입력 24bfb1d8b7fa73578adbda69f92e392fde856afc, platform-ci 49960452806 SUCCESS. [검증 인덱스](PLAN-VERIFICATION-INDEX.md), [P7 수용](../P7-cockpit/P7-PLAN-ACCEPTANCE.md). SOURCE_ONLY, 실제 구현/fixture/운영 NOT_RUN.

## 1. 고정 객체 및 계획 pin

5개 계획과 전용 SOURCE-REFERENCES 본문 및 비절단 tree 대조. A=d4d82c196e378133670f1c8825537845974c0ce5, B=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D=4aadba3dffd005caaf0cc877a1c350a7c9665d52, Studio=6062680394b43e487a175c55c877350929fad2b6.

| 근거 | URL 발생 | 접근/blob 확인 | 상대 경로 |
|---|---:|---:|---:|
| [P7](../P7-cockpit/SOURCE-REFERENCES.md) | 32 | 32 | 41 |
| [P7.1](../P7-cockpit/P7.1-control-api/SOURCE-REFERENCES.md) | 17 | 17 | 37 |
| [P7.2](../P7-cockpit/P7.2-cockpit/SOURCE-REFERENCES.md) | 23 | 23 | 37 |
| [P7.3](../P7-cockpit/P7.3-cli-profiles/SOURCE-REFERENCES.md) | 23 | 23 | 37 |
| [P7.4](../P7-cockpit/P7.4-ui-acceptance/SOURCE-REFERENCES.md) | 38 | 38 | 37 |
| 합계 | 133 | 133 | 189 |

고유 59/59 tree/path/blob 확인, R-01 A=D 19/19, B 17 동일/2 변경, Studio 2. 선언 blob 불일치 0, 상대 경로 누락 0. B 변경 파일은 [install.sh](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/install.sh) efa744e274ebe7569937800292adfcdb5c78a187 및 [test_cockpit_http.py](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/dashboard/tests/test_cockpit_http.py) 6d3a79ca5af9d74cd5b02fce7c7d74e4605aad81. B 두 개는 고정 tree 객체만 확인; 전체 본문/신규 줄 대응/포팅 미확정. [기존 delta](../../audits/P0.8-CONSISTENCY-REVIEW-B.md) 및 [갱신 경계](SOURCE-SYNC-BOUNDARIES.md) 유지. 초기 P7.1 c9bcd4b1455f2deaddda9bb434f821ef97b09855 5 pin, P7.2 479e39c20ed51cfcd9a527e69d4d0402764185e1 7 pin, P7.3 f70a260b087595edde716385bbf24912602a897f 7 pin, P7.4 0b477dca6d542faa8de6a8dd29cf722c6010189a 상속 19 pin 일치. 모든 초기 project tree의 legacy 19/19 D와 일치. SAME_BLOB은 identity만 의미.

## 2. 고정 원본 직접 검토

21 고유 지정 구간을 A/Studio에서 직접 읽고 blob 확인. 동일 blob B/D의 중복 본문 조회 제외. 아래는 EOF 정정 후 유효 줄 기준.

| 원본 | blob | 관찰 |
|---|---|---|
| [dashboard/cockpit.py:L9088–9151](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L9088-L9151) | 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | typed action / process-local lock |
| [dashboard/agent_relay.py:L179–219](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/agent_relay.py#L179-L219) | ffd095efcde3bcf119f4d779bd14b43325c3cf3d | header boundary |
| [dashboard/cockpit-code.py:L71–131](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit-code.py#L71-L131) | e54c069a3784b4691a1cbed326b971336c1a2137 | caller/owner/lock and code persistence |
| [dashboard/static/index.html:L1–120](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/static/index.html#L1-L120) | 753d375551fac698dec76ba7556dd80c58f1ca2d | accessible layout |
| [dashboard/static/js/base.js:L1325–1390](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/static/js/base.js#L1325-L1390) | 9cbcfa809d7451f02ce48501f583d14989449cb4 | client journey planning |
| [dashboard/static/js/agent.js:L1–80](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/static/js/agent.js#L1-L80) | 57dda285dd245419272376aa82fd0ed7a86be671 | relay identity and iframe state |
| [clients/oc-fit-limits.py:L505–574](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/clients/oc-fit-limits.py#L505-L574) | 164c4260b2e419849735713fdc5c03bc144ab5d2 | per-file mutation/partial rc |
| [clients/pair.py:L646–683](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/clients/pair.py#L646-L683) | 4a2bb0ea269c7685621f80dc24483e0c26bd2e6f | local unpair / remote proof |
| [install.sh:L1–110](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/install.sh#L1-L110) | 392533e641cc49e04a7970b43ee2d03f89946a2a | pin/env/atomic helper |
| [lanes/conformity.py:L585–716](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/lanes/conformity.py#L585-L716) | 73ce683f29a63c0192a5552027a83faf59663ed7 | observation/choice/recommendation |
| [dashboard/tests/test_cockpit_http.py:L1–170](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/tests/test_cockpit_http.py#L1-L170) | 87e81f0ddeee2c97a52779889839831c35a61738 | isolated Handler/fake host setup |
| [dashboard/tests/test_cockpit_signin.py:L1–150](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/tests/test_cockpit_signin.py#L1-L150) | 8aa376fdb11fd52d4be19c14d7dd2ccf64c167ca | session expiry/code fixture |
| [dashboard/static/js/lanes.js:L1–90](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/static/js/lanes.js#L1-L90) | 84ff2e4a4e09159ad5e864cc53f382addbe33249 | lane actions/impact |
| [dashboard/static/js/ops.js:L1–95](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/static/js/ops.js#L1-L95) | 1113cbd96a9bc39c8f20c206a6292009560d8f29 | metrics/missing data |
| [dashboard/tests/test_page_wiring.py:L1–95](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/tests/test_page_wiring.py#L1-L95) | 8fad0fbd00389eb96aeb71ee5e31700102880e37 | fake DOM/action wiring |
| [dashboard/tests/test_a11y_page.py:L1–95](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/tests/test_a11y_page.py#L1-L95) | 1ccb7ef0702dcd3ee9af82a6821c996c6cf010d8 | keyboard/label/focus |
| [clients/oc-permissions.py:L1–27](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/clients/oc-permissions.py#L1-L27) | cb9f794aa848e736847aa393ca2821db36892b6c | matcher only |
| [clients/claude-local.py:L205–235](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/clients/claude-local.py#L205-L235) | 447fb36c0a3b55606c69eae1b6940af304bf3e76 | client flags, no management authority |
| [clients/oc-merge-limits.py:L1–95](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/clients/oc-merge-limits.py#L1-L95) | d6324ee409e58b094dbb62680c2cd193edda6cfa | documented merge/backup/return codes |
| [web/index.html:L1–85](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/web/index.html#L1-L85) | 6ee1bed09d2c2bea2b6c343482fdd0db6b0f93dc | UI presentation mode/local assets |
| [web/app.js:L1–100](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/web/app.js#L1-L100) | e0a2ff651e85b7cede3d3a590d34ffb5b9310211 | API wrapper and confirmation boundary |

전체 파일 응답의 마지막 LF를 제외한 실제 EOF 2건 정정: clients/oc-permissions.py 65→27, lanes/conformity.py 717→716. P7 전용 근거/계획 해당 링크 및 plain-text 범위만 정정. 기존 원문은 입력 SHA에 보존. 요구·원 blob·체크리스트 변경 없음.

## 3. 의미 및 기존 시험 assertion

- CT: [dashboard/cockpit.py:L9155–9232](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L9155-L9232), [dashboard/cockpit.py:L9653–9666](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L9653-L9666), [dashboard/cockpit.py:L9820–9846](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L9820-L9846), [dashboard/cockpit.py:L10218–10374](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/cockpit.py#L10218-L10374) secret/세션 수명 및 인증·CSRF 경계. 기존 SA09-F02의 세션별 revoke/시간 범위 및 소유권 검증 요구 유지. [dashboard/agent_relay.py:L632–665](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/agent_relay.py#L632-L665) 응답 처리 경계. P7 bounded relay/정확한 identity/권한 확인, 오류 포함 redaction, durable receipt 및 P3 실행 권한 유지. 실기 취약점 재현 없음.
- UI: [dashboard/static/js/base.js:L1634–1698](https://github.com/hasso5703/alzeo/blob/d4d82c196e378133670f1c8825537845974c0ce5/dashboard/static/js/base.js#L1634-L1698) client-side sequential journey/wait/retry는 서버 journal/terminal/reconcile 증거를 대체하지 않는다. UI 상태/보이지 않는 engine을 종료 성공으로 취급하지 않음. Studio의 표현 모드 및 API 확인 흐름은 권한이 아니며 guard 우회/직접 재요청 금지. trusted rendering/asset 권리 분리.
- CL: per-file config update와 partial return/remote notify를 별도 receipt로 기록. client matcher/flags ≠ 관리 권한. 승인 없는 설치/재시작/원격 SSH/설정 mutation 금지. profile 후보와 effective configuration, observation/choice/recommendation/installed proof 분리. install.sh의 B 변경은 R01-DELTA-02/03 원 조건 유지.
- 기존 시험 4개 전체 파일 직접 조회: HTTP L171~184 인증 거부, signin L68~84 기억/단기 세션 수명 및 cookie, page wiring L30~62 action sheet/설명, a11y L26~47 label/focus/tab-order assertion. 일부 기존 구간은 fixture/setup이며 새 CT/UI/CL/CA 전체 시험의 증거가 아니다. 기존 테스트 실행 없이 본문 확인만 수행. CT24+UI26+CL26+CA14=90 그룹 및 [20 위험](../P7-cockpit/P7-RISK-TRACE.md), P9 transfer 유지.

## 4. 분석·계약·권리

고유 분석/계약/ADR 25개 본문 확인: [delta](../../audits/P0.8-CONSISTENCY-REVIEW-B.md), [Studio B1](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md), [B3](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md), [C08](../../research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md), [C10](../../research/comparisons/SECURITY-COMPARISON.md), [R03](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md), [SA09](../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [SA06](../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [SA05](../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA02](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP-02-RUNTIME-CALLERS.md), [SA01](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [R01](../../research/repositories/ALZEO-ANALYSIS.md), [R02](../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [F10](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [D03](../../research/decisions/SOURCE-REUSE-CANDIDATES.md), [D04](../../research/decisions/INTEGRATION-STRATEGY.md), [RUNTIME](../../contracts/RUNTIME.md), [RESOURCE](../../contracts/RESOURCE.md), [GATEWAY](../../contracts/GATEWAY.md), [RECIPE](../../contracts/RECIPE.md), [ADR2](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR4](../../adr/ADR-0004-NATIVE-GATEWAY.md), [G1~8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md). 별도 SOURCE-SYNC-BOUNDARIES 및 P7 수용/위험표 본문 확인. F10 R04/I02/D03/D05/B05/B06/B08 및 관련 G1/G2/G4/G5/G6/G8 유지. Studio root MIT와 UI/font/icon/vendor 배포 권리 별개, B05/B06/B08 BLOCKED. R-03 동일 Cockpit/CLI/profile 구현 미확인 INDEPENDENT/N/A, 이번 신규 R-03 조회 없음. 과거 404/G7/R09/B02/복원 UNKNOWN 유지. P2 resource, P3 execution/admission, P5 registry writer, P8 승인된 실제 설치/복구; P7 typed intent/read projection만. 신규 UI/CLI/asset 복사 및 외부 채택 없음.

결론: P7 5/5 계획 근거 VERIFIED_WITH_LIMITATIONS, 누적 38/50. -7 미체크/14/16, 다음 B8 P8 5개. 실제 NOT_RUN/NOT_CERTIFIED. C/D/E/-8 잔여.
