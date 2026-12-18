# 5R-1B3 — 원본 실행 호출 경계 및 29 Target 정합성

2026-12-18 KST / SOURCE_ONLY / 입력 984d45a546c093120d325d23894927a1b4046bf9. [5R](SOURCE-FIRST-REASSESSMENT.md), [B1](SOURCE-FIRST-5R1B1-ENGINE-ARTIFACT.md), [B2](SOURCE-FIRST-5R1B2-SERVICE-BOUNDARIES.md), [SA-03](../../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md). 원본 실제 호출 경계와 대표 분기, 전체 정적 target 집합을 대조. 실제 shell/systemd/docker/UI/API 실행 없음.

## 1. 원본 동작 경계와 신규 계약의 연결
| 책임 | 직접 조회한 원본 경로 / blob / 줄 | 판단 |
|---|---|---|
| 최초 설치/업데이트 | [install.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/984d45a546c093120d325d23894927a1b4046bf9/install.sh) / 392533e641cc49e04a7970b43ee2d03f89946a2a L2035–2073,2182–2193,2280–2321,2356–2379 | REUSE/EXTEND. 기존 lane 선택·units-only·on-demand 및 pending 정책, speech 별도 설치. 업데이트는 필요 runtime/파일이 없을 때 old unit 유지. 새 Installer를 기본안으로 하지 않는다. |
| Runtime 준비 | [lanes/prepare-lane.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/984d45a546c093120d325d23894927a1b4046bf9/lanes/prepare-lane.sh) / a788acea32b383f0d2af3d0e6ec357466a3862dd L38–85,87–157,270–308 | REUSE/REFACTOR 후보. 19 일반/side lane은 개별 installer --prepare, 27b/flash는 별도 target/image/pin 준비와 switch --fetch. HW class 및 unit 확인 전 다운로드 금지. pending의 revision 우선/준비와 실제 patch 분리. trusted shell 전용 pin 추출 eval을 untrusted recipe로 확대 금지. |
| Target fetch/설정 전환 | [switch-model.sh](https://github.com/kjlee-inlct/spark-ai-platform/blob/984d45a546c093120d325d23894927a1b4046bf9/switch-model.sh) / 2bc44c0102b505e117d60dc056b3b7416575848f L85–111,665–727,952–997,2267–2317,2410–2432,2629–2658 | REUSE/EXTEND. --fetch는 다운로드/캐시 쓰기만, --clients는 client 설정 쓰기, 일반 switch는 fetch 이후 staging/unit 설치·boot 선택·client 갱신. 엔진 start/stop은 별도; proxy/client ancillary 변경은 존재하므로 pure plan/read-only로 취급 금지. 기존 installer renderer를 사용하고 변경/실패/pending 및 commit 경계를 보존. |
| 실제 UI Load 순서 | [dashboard/static/js/base.js](https://github.com/kjlee-inlct/spark-ai-platform/blob/984d45a546c093120d325d23894927a1b4046bf9/dashboard/static/js/base.js) / 9cbcfa809d7451f02ce48501f583d14989449cb4 L1325–1364,1367–1464 | REUSE/REFACTOR. laneJourneySteps: 필요 시 prepare→pending 또는 switch→다른 engine/side stop→unit restart/start, window client 반영; besideJourneySteps는 별도 prepare/enable/start, OCR은 자원에 따라 교대. 기존 UI 흐름은 살리되 여러 UI job을 하나의 server-side durable transaction으로 오인하지 않는다. P3에서 정확 generation/lease/rollback과 권한 단일화 필요 검토. |
| 서버 제어 진입점 | [dashboard/cockpit.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/984d45a546c093120d325d23894927a1b4046bf9/dashboard/cockpit.py) / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 L5601–5614,5675–5748,9088–9151 | REUSE/EXTEND. ACTIONS closed enum, 별도 argv/target, lifecycle gate, JOB_LOCK, audit 및 job thread. 기존 진입점에 신규 Recipe/plan/identity 및 권한 검사 연결. JOB_LOCK은 해당 프로세스 action 직렬화이며 모든 CLI·systemd·다른 서비스까지 잠그는 durable ownership 아님. target_lane fallback은 앞단 enum으로 제한되므로 새 공개 API에 unchecked fallback 복제 금지. |
| Pending 활성화 | cockpit.py L4984–5031, switch-model.sh L984–993,2304–2317 | REUSE/EXTEND. stale base 검사, 필요한 파일 재검사, fixed staging·이전 launcher 보존 및 pending clear. 새 별도 pending manager 대신 기존 상태의 exact recipe/engine/plan binding 및 실패/rollback 보강 검토. 실제 파일 교체는 Runtime/Installer 승인 경계. |
| 상태/보호 판단 | [dashboard/lifecycle.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/984d45a546c093120d325d23894927a1b4046bf9/dashboard/lifecycle.py) / 39671d1ecb574593fca4513692d44f77fc282439 L547–585,654–683,888–921; cockpit.py L1106,1277,1536,1680,2201,4512–4577 | REUSE/EXTEND. pure derive_state/blocked_reasons/wedge_plan, orphan/transition/exclusive gate, health vs progress, autoheal/zombie가 기존 start_action 사용. 누락 state를 stopped로 읽는 기존 경계와 실제 관측 실패를 신규 authority에서 구별. 이름/mtime만으로 소유권 승인하지 않음. |
| 관측 및 drift | [lanes/engine-inputs.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/984d45a546c093120d325d23894927a1b4046bf9/lanes/engine-inputs.py) / c3a6c4b6889e4ca5281122efe0bb713f2a6f9ad1 L118–175; cockpit.py L3428–3448,3698–3715 | REUSE/EXTEND. 기존 fingerprint의 정규화 unit/drop-in/file/image id 및 running의 start time/mtime/image 대조 활용. unreadable sentinel, native no-container, 명시 timeout의 한계. P1.1 immutable Recipe digest 및 artifact hash/ownership/monotonic freshness와 다른 증거로 유지. 동일 이름/mtime/health를 exact generation receipt로 승격 금지. |
| Gateway | [servers/keepalive-proxy.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/984d45a546c093120d325d23894927a1b4046bf9/servers/keepalive-proxy.py) / bc2de50ed1c94f623475da4e550037740924ba8d L672–725,786–802,1007–1059,5867–5929,8518,8547 | REUSE/EXTEND. 기존 service별 routing, embed/clipstral/OCR, cache된 unit/port observation, health/answer hold 및 engine별 cancel. 기존 route/key/SSE/error 호환을 보존. engine_answers는 HTTP <500도 응답 존재로 취급, readiness/functional/identity와 분리. stale cache 및 default port는 hint. proxy generation abort와 workload stop은 다른 권한·의미. 신규 Gateway를 병렬 구축하지 않는다. |
| Metrics | dashboard/engine_metrics.py / 99588f0c01c9d3533432c8bdf7dd6688705b9c30 L185–295 | REUSE/EXTEND 후보. 기존 parse/parse_gauges/delta/window 의미를 확인하고 새 공통 MetricSample에 연결 가능성 검토. 실제 source/time/identity 및 metric unknown 구분; raw metric을 고정 token/GMU로 강제 금지. |

기존 흐름: install/units-only → prepare(runtime, 필요 checkpoint) → switch(fetch/stage/config/boot) → 기존 cockpit action으로 stop/start/restart → 기존 health/progress/proxy/metrics. --fetch/--clients/--stage는 각각 실제 쓰기 가능성이 다르며 이름만 보고 side-effect-free로 간주하지 않는다. 신규 EngineAdapter의 pure validation/build와 observe는 이 경계를 보존하고 실제 effect는 기존 권한 경로를 단일하게 보강한다.

## 2. 기존 22 Lane / 29 Target 정적 대조
GitHub 고정 소스 문자열에서 lane_registry.py의 22 선언과 target tuple 29개, switch-model.sh L85 case allowlist 29개, cockpit.py L5604–5608 switch enum 29개를 각각 추출하여 집합 차집합 양방향 검사: 누락 0, 추가 0, 각 count 29. prepare-lane.sh L281–308은 일반/side 19개 + flash/27b 2개, speech는 root install 별도(22개). 이 결과는 실제 코드 정적 선언/dispatch 일치만 의미. 스크립트/모듈은 실행하지 않음.

| Lane (CA) | Target | 실제 switch/prepare 경계 |
|---|---|---|
| 27b (CA01) | stock, uncensored, fp8, uncensored-fp8, arete, daisyrose | switch L2410–2432,2629–2658: pin과 FP8 KV 분기·기존 unit 비교. prepare_27b 별도 target. |
| flash (CA01) | flash, flash-nvda, flash-uncensored | switch L2410–2426, prepare L87–157: 별도 launcher/pending pin. |
| lfm25 (CA01) | lfm25 | switch L1682~,1722 stage; prepare 일반. |
| inkling (CA01) | inkling | switch L1954~; prepare 일반. |
| qwen4-35b (CA01) | qwen4-35b, qwen4-35b-uncensored | switch L2087~,2129,2163 stage; prepare 일반. |
| kolibri (CA02) | kolibri, kolibri-nvfp4 | switch L193–205 분기; prepare 일반. |
| nemotron, nemotron-super (CA02) | 각 동명 | switch L407–408,517,562,599 분기; prepare 일반. |
| flash-local (CA02) | flash-local | switch L678~,716 stage; 별도 clients 선택. |
| ornith-122b (CA02) | ornith-122b | switch L828~,863 stage. |
| lfm3 (CA02) | lfm3 | switch L1820~,1855 stage. |
| flash-unsloth (CA03) | flash-unsloth, flash-unsloth-iq3 | switch L962–993: target 전달 fetch/stage; 별도 clients 선택. |
| transcribe (CA03) | transcribe | switch L1603–1620: audio/전용 port, text client와 분리. |
| qwen4-35b-fp8, cyber-frost-35b (CA04) | 각 동명 | switch L2274–2317: 같은 renderer 경계, 각 installer/pin/staging; view 보존. |
| image (CA05) | image, image-turbo | switch L1102–1130 variant; 기존 pinned runtime/variant/partition 보존. |
| video (CA05) | video | switch L1317~,1322 pending. |
| image-h3 (CA05) | image-h3 | switch L1487~,1492 pending; systemd/qwen38-image-h3.service.template blob 46f84116588c998567ba1e2069d72d93b6392c42 L63–70 native venv/output 제한. |
| embeddings, clipstral (CA06) | 없음 | prepare 일반 L282–293; besideJourneySteps L1325–1364. |
| ocr (CA07) | 없음 | prepare 일반 및 besideJourneySteps OCR turn 자원 분기. |
| speech (CA08) | 없음 | root install speech_step L2368–2379, 별도 speech action L5590–5592 및 B2 native group. |

정적 전수 target 대조 + 대표 실제 호출 분기 근거 확보. 각 variant의 설치/실기/수치·모델 파일 전수 검증은 미실시. 새 ds4는 기존 집합 밖이며 자동 추가하지 않는다.

## 3. 기존 시험 활용
| 기존 회귀 파일 / blob | 확인한 test 위치/보존 범위 |
|---|---|
| tests/test_switch_fetch_only.py / 408dab6e96091f13b79756c50793cd93f038ea75 | L210–426: fetch-only no config/boot changes, draft/variant/unknown option/every lane boundary. |
| tests/test_prepare_load_wait.py / 1f4715bb8fcd584745af92303c4a31963be23c07 | L172–282: pending 27b/flash exact revision, patch deferred, native/Arete semantics. |
| tests/test_switch_native_restore.py / c3cf0884baa9d0547617de4e330481e227ab3d8d | L44–65: native restore, fail before unit, template and flash difference. |
| tests/test_switch_unchanged_unit.py / ac18a0f200884ce181b38aefe5725689c52e1a8b | L48–132: same bytes keep date, changed pending clear. |
| tests/test_image_turbo_switch.py / b44144bc0d24bd0d2ae69604cf7e4861e68d3858 | L194–326: target pin/model path/runtime refusal/room/cache/boot/restart. |
| tests/test_engine_inputs.py / 3b503bb78eecf50b4951e08512fe9c5c6ebb6dfc | L98–287: actual unit/launcher files, image and branch drift, normalized comments, patches. |
| dashboard/tests/test_lifecycle.py / 7e4e2aac846c6e3f840e41a4d4afa75cc58703e7 | L189–358: orphan/transition/start gate, stop and nontext behavior. |
| dashboard/tests/test_cockpit_http.py / 87e81f0ddeee2c97a52779889839831c35a61738 | L452,538,1164–1208: session/token, enum, unknown action, single job, exact argv audit. |

REUSE/EXTEND 후보. 시험 method 존재/의도 및 기존 소스 연결만 확인, 이 세션에 실행하지 않음. 기존 proxy 회귀는 [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md) 및 기존 suite를 P4/P9에서 우선 활용. 각 시험의 실제 격리/환경/명령은 해당 child 착수 시 검토하고 필수 관련 회귀를 보존.

## 4. 구조적 결론 및 재평가 잔여
B1/B2/B3 기존 소스 기준의 구조 대조 완료. 별도 downloader/installer/gateway/runtime manager를 기본 신규 구현으로 삼을 근거 부족. 유지할 공통 계약: strict identity, typed plan/evidence, exact selection, fail-closed/unknown; 구체 부족분: 기존 Lane/target/recipe와 실제 연결, typed service/component/endpoint/artifact 및 ownership, 기존 prepare/switch와 pure/effect 분리. 현재 code는 그대로 유지하고 신규 추상화 도입/축소 결정은 5R-2에서 참고 비교 이후 확정. 5R-1C R-02 runner/recipe/engine_images 및 R-03 existing evidence/rights 대조가 다음. 22 Lane 각 variant의 상세 source/operational acceptance, 실제 API/시험, 신규 ds4 전체 delta·archive/권리/채택, 개별 P1~P9 child 정정은 미완료. 4/6 유지, SOURCE_ONLY, 운영 NOT_CERTIFIED.
