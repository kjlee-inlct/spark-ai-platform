# SA-01 — Switch·Dashboard·Extras·최종 수용

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-01](SA-01-INSTALL-UPDATE.md), 분할 입력 commit daebf153fee8672aeb5c42922d8f9c9b6feb4397, 원본 blob 766fca877749273f1a84583edaeccd4f0082080a, 원래 줄 554–635. 현재 수용 판정은 대표 문서를 따른다. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 문서의 범위이며 전체 순서는 대표 인덱스에서 확인한다.

---

## 2026-12-12 P0.4-1 E4 — root switch-model 주요 분기 지도
입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18, CI 48982407014 SUCCESS. switch-model.sh blob 2bc44c0102b505e117d60dc056b3b7416575848f, 2989행 전체 조회 및 주요 분기별 변경/실패 명령 추적. 세부 표현식의 전수 의미 검증은 별도이며 이 기록은 정적 분석이다.
| 줄 | 대상 | 제어 및 변경 경계 |
|---|---|---|
| 63-192 | 공통 | target allowlist, 두 번째 인자 fetch/clients(5 target 제한), fetched 종료/commit 출력, install.sh assignment grep/eval 및 필수 pin 검사, box memory guard, docker_session, 일반 switch만 text_lane_migrate. |
| 193-394 | Kolibri 2종 | installed unit/image 확인, target fetch, pending base hash/needs/target 검사, checkpoint+memory rewrite, fixed stage sudo install, boot disable/enable, client provider/compaction/pi 및 Agent restart. |
| 407-665 | Nemotron/Super | target+draft 순차 fetch, 64GB memory variant, pending pose 설치 후 checkpoint/draft/memory/seqs 재검사 및 rewrite, boot 변경, client. pending 적용과 후속 rewrite는 별개. |
| 678-817 | Flash-Local | room helper, pinned image fetch, fetched 이후 --stage(별도 installer), pending clear, boot. clients-only는 이 구간 생략하고 unit window 기반 client 갱신 및 Agent restart 가능. |
| 828-948 | Ornith | Flash-Local 공용 image, target fetch, stage, pending clear, boot 및 client. |
| 962-1092 | Unsloth 2종 | installer --fetch 후 image 확인 및 --stage, GGUF variant, boot, clients-only는 현 unit target/window 기반 name/limits 변경. |
| 1102-1309 | Image/Turbo | native runtime, Turbo sampling 호환 guard, refs-main fetch, pending pose 및 model rewrite, boot 변경. |
| 1317-1479 | Video | native runtime, cached refs/main 또는 pin, device별 용량 합산 및 allow filter fetch, pending base/needs, unit install 및 boot. |
| 1487-1599 | H3 Image | native runtime, target+encoder 순차 fetch, pending/boot. |
| 1605-1673 | Transcribe | GGUF fetch helper, image 검사, stage, pending clear, boot. |
| 1682-1812 | LFM2.5 | target+draft refs-main pin, shared image, stage, pending/boot/client. |
| 1820-1945 | LFM3 | nightly image, single target fetch, stage/pending/boot/client. |
| 1954-2078 | Inkling | pinned image, target fetch, stage/pending/boot/client. |
| 2087-2264 | Qwen4 2종 | clients-only에서 installed checkpoint와 요청 target 일치 검사, name-only 및 Agent restart. 일반 경로 target+draft fetch, stage, pending, boot/client. |
| 2274-2409 | TensorFold 2종 | installer fetch/stage 및 pinned shared image, per-unit sudo install, pending clear, boot/client. |
| 2410-2604 | 27B 6종/Flash 3종 | fetch-only MODEL_REV override, nonempty pin/ATS/installed unit, cache override 또는 installed mount, invocation image 파싱 fallback, disk room, host network writable HF mount 및 optional token, refs-main fill. |
| 2614-2721 | patch/rewrite | checkpoint patch 선행, fixed 27B stage/model/KV/memory/revision 검사(기존 revision 존재 시), Flash quant/model/revision/bash -n 검사 및 launch install, pending clear, stale image warning. EXIT trap은 temp/stage 정리. |
| 2725-2836 | boot/proxy | 다른 boot unit 순차 disable 후 target enable/text_lane_note/reload, legacy proxy ceiling validation 및 drop-in install/restart. 새 proxy unit은 자동 lane ceiling이므로 유지. |
| 2841-2989 | clients/end | off marker, limits/compaction/default 변경 실패 안내, active Agent config hash 변화 시 restart, pi/omp regen(외부 분기), 마지막 active unit 안내, conformity choose 실패 무시, switch queued와 실제 serving 구분. |

### E4 후보 및 계약 연결
- SA01-F25 (OBSERVED_SOURCE): 85-123, 179, 199, 423, 2426. CLI는 첫 두 위치만 검사하는 구조, assignment eval은 신뢰한 checkout 전제, fetch-only revision override와 일반 pinned target 구분. 기존 SA01-F21 provenance 연계. 추가 인자 거부/typed pin 계약은 후속 설계 후보.
- SA01-F17/SA02-F05/SA05-F10 보강: 502-579 pending pose 및 rewrite, 2614-2703 patch 선행/고정 stage/pending clear, 2725-2810 boot 순차 변경. 단계별 성공은 전체 원자성/rollback을 의미하지 않음. fetched 출력은 호출자 취소 경계의 신호이지 transaction commit/실제 readiness 증명 아님.
- SA02-F06/F07: 2933-2950 마지막 active unit 문자열 관측은 복수 active owner 판정/배타 lease 아님. 고정 stage의 동시 변경 경계와 연결.
- SA06-F07/SA09-F05/F09 연결: 2818-2835 proxy restart와 2859-2929 client/Agent/PI 변경은 Engine 재시작과 독립. clients-only에서도 Agent restart 가능(806,1081,2120); off marker 및 name-only 보호 보존. 2955-2956 conformity choose 실패를 무시하므로 installed record와 실제 선택 일치 보증 아님.
- 모드별 부작용: fetch는 cache/ref 다운로드 허용 및 fetched에서 후속 unit/boot/client 분기 종료; clients-only는 5 target의 구성 변경/Agent restart 허용, Engine/boot 변경 분기 생략; 일반 switch는 unit/boot/client 및 일부 proxy 변경을 수행하나 target Engine 직접 stop/start는 안내/별도 caller 책임. 실제 운영, 다운로드, fixture 작성/실행 모두 제외.
E4 주요 분기 지도 기록 완료. 다음 F SA01/02 수용 기준별 누락·호출자 연결·기존 기록 정합성 검토, G SA04/05/06/09, H 최종 검토. P0.4-1 OPEN, 5/8, MERGE_HOLD.

## 2026-12-12 P0.4-1 F-A — dashboard/agent installer 및 독립 host extras
입력 b3efe51149e6a841962e4e905cd9d4e90090d227, CI 48983489120 SUCCESS. 기존 A~E 근거 보존. 다음 파일의 실제 본문에서 설치/삭제/오류/복구 경계를 추적했다. 실행하지 않았다.
| 경로 / blob SHA | 줄 | 확인한 경계 |
|---|---|---|
| dashboard/install-dashboard.sh / c87926af58eef482f89482a012604d51b41bd19e | 20-70,74-109,123-158 (159행) | root guard, 환경/기존 unit 설정 상속, 숫자 port와 IPv4/agent bind 검증, AST 검사 두 Python 파일, mtime stale 판단, sed template render 및 placeholder 검사, unit 설치→privileged wrapper 설치→visudo 검증/sudoers 설치→enable --now→try-restart→health. 단일 transaction 아님. remove 명령 출력만. |
| dashboard/install-agent.sh / 4c08e61586cdaec9e1051df9c6b8ee5fe2ca013c | 36-135,138-166,176-240,255-305,307-364,367-404 (405행) | installed port/bind/profile 상속, OpenCode executable 및 serve 지원 검사, 0600 credential 생성/기존 비밀번호 보존, v2 username 직접 truncate rewrite, max-output/auto permission 및 PATH 구성, unit render/install/reload/enable, auth health 및 version/mtime/hash 기반 restart, dashboard 재설치 호출 및 relay 401 검사. 일부 주소 성공이면 종료 가능. |
| tools/extras/cake-ingress/setup.sh / 2d5ca328e96bad813a9d0b5c771ba898bdd02b17 | 16-43 (49행) | default interface/대역폭 검증, helper+unit 설치/enable 및 상태 확인, uninstall stop 실패 무시 후 제거. |
| tools/extras/cake-ingress/cake-ingress / 1746c12f3dcd06c907a5708eb96cf65432b51c64 | 28-105 | 기본 IFB, 모듈/링크/qdisc 설정, 기존 qdisc teardown, 실패 시 teardown, stop 및 상태 검사. interface/qdisc 전용 소유권 및 이전 설정 복원 없음. |
| tools/extras/cake-ingress/cake-ingress.service.template / 925a0fa6c20be2e181f64f70aab566f7dce61f9b | 1-16 | network-online 이후 oneshot, RemainAfterExit, start/stop. |
| tools/extras/chromium-sandbox/setup.sh / ec454099123c5fba5d3a416de3baf10ec3697fe3 | 25-46 (49행) | sysctl 존재/현재값 확인, config 설치 및 적용 후 검증, uninstall 고정값 복원 시도 실패 무시. 이전 값/파일 provenance 보존 없음. |
| tools/extras/chromium-sandbox/99-chromium-userns.conf / 940dc9b400effeb44b00572e4acaaf02df4f9496 | 3 | host-wide unprivileged userns restriction 변경. 별도 보안 승인 필요. |
| tools/extras/cve-2026-98432/setup.sh / 692a7ba981acaa29cc5a5076ac632ef6015017c7 | 26-64,66-98,100-129 (130행) | check/dry-run/uninstall/full 분기; check에서 일부 sysctl 조회 실패를 기본값으로 대체, dry-run은 check 실패 무시; sudo/nft syntax 사전 확인, MPTCP 이전값 조건부 저장, 별도 table/unit/drop-in/sysctl 설치, Docker rule line count 비교 및 postcheck. 실패 시 자동 전체 복구 없음. uninstall은 MPTCP만 이전값 또는 default 복원. ROOT override는 파일 경로용이며 live 명령 격리 보증 아님. |
| tools/extras/cve-2026-98432/cve-2026-98432-nft.service / 79a635a513b56ed47435d54072ec1d3099c5854e | 1-20 | boot ordering, oneshot, nft table 적용/reload 및 stop 삭제 실패 허용. |
| tools/extras/cve-2026-98432/99-cve-2026-98432.conf / 16154b13ec210f46d70702e37b27e30ed777006d | 2-3 | 두 sysctl 변경. |
| tools/extras/cve-2026-98432/nftables-cve-2026-98432.conf / 4b9c87b7973fd21b989570054d7271fc66804222 | 4-7 | nftables start/reload/stop 후 별도 table 재적용, 실패 허용. |
| images/flash-sglang/build-image.sh / 1569e2c8dbb3cd916c7ee1d93bee8252b7613db0 | 9-25,26-65,67-68 (69행) | BASE_IMAGE/TAG 필수, local inspect, manifest checksum, temp copy/cleanup, generated Dockerfile overlay, AST/string/import gates, BuildKit build/local tag 변경. digest 형식 자체 강제 및 기존 tag 소유권 확인은 이 파일에서 없음. 실제 build gate 통과를 이번에 관측한 것은 아님. |

### 신규 상세 후보 및 재사용 경계
- SA01-F26 (OBSERVED_SOURCE): dashboard installer 89-109/126-131, agent installer 138-166/299-305/358-393. unit/wrapper/sudoers/credential/relay 순차 변경과 postcheck 실패 후 부분 설치 구분. dashboard health curl -s는 HTTP 상태를 검증하지 않으며 agent health는 일부 응답 문자열 및 relay 401에 의존. 기존 visudo/AST/loopback/credential 보호는 조건부 REUSE, 전체 readiness/rollback 계약은 REFACTOR 후보. SA05/06/09 교차.
- SA01-F27 (OBSERVED_SOURCE): 독립 host extras의 고정 경로/서비스명, qdisc/sysctl/firewall 변경, uninstall 이전 상태 복원 한계. CAKE 기존 qdisc 삭제 및 IFB 공유, Chromium 기존 정책값 미저장, CVE extra MPTCP만 복원/line count 비교 한계. 보안·네트워크 정책 변경은 명시 승인 및 소유권 계약 필요; 기본 installer 자동 실행 여부는 caller 전수에서 별도 확인. 코드의 CVE 명칭은 파일 식별자이며 외부 취약점 사실/패치 유효성 인증 아님.
- SA01-F28 (OBSERVED_SOURCE): build-image.sh 11-25/67 local base 존재 및 checksum 보호와 실제 digest/manifest 신뢰/기존 tag 귀속을 구분. build gate 재사용 후보, provenance/lock은 후속 계약.
F-A 상세 기록 완료. F-B는 dashboard lifecycle/action 및 자동 호출자, extras 나머지 파일/호출자, E1 세부 잔여, 최신 Blob 대조와 제외 근거. SA01/02 IN_PROGRESS 유지. 신규 fixture/실기/제품 변경 제외.

## P0.4-1 F-B1 교차 근거
입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 UI/자동 lifecycle 실행권한 지도 및 SA02-F08/F09 참조. cockpit.py action→prepare/switch/apply_pending/fit 호출과 fixed stage/patch/reload/backup 실패 경계, browser journey의 단계별 실행 및 retry. 기존 root E1~E4 및 D5 caller 기록 보존. F-B2/F-C 잔여. 문서만.

## P0.4-1 F-B2-A 교차 근거
입력 0b21964fbcced11b00d6d0847c5b08461ef83add. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 registry deletion plan/apply, upstream verdict 및 runtime/image 삭제/자동 abort 경계 참조. SA02-F10~F12 및 SA01-F23/F24, D5 registry 기존 근거 연결. 기존 다운로드/설치 보호와 삭제 재계획/lease 계약 분리. 문서만.

## P0.4-1 F-B2-B 교차 근거
입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 registry/keep/cache/PLE/pending/image/자동 cleanup 내부 근거. SA02-F10~F13, SA04-F05/F10/F12/F13, SA05-F10 및 SA01-F28 연결. install.sh 3573-3585의 auto-continue major migration 직접 호출 확인(기존 E1-B 보존); plugin 내부/독립 도구 전체 caller 및 E1 세부는 F-B2-C. 문서만.

## P0.4-1 F 마감 — 설치·업데이트 분석 산출물
입력 800b98044a611621227a0d4a0a83369172f4a211, CI 48987847346 SUCCESS. 사용자 진행 범위 조정: F-B2-C를 별도 분석 단계로 추가하지 않는다. A~F-B2-B 근거는 보존한다.
| 범위 | 누적 실제 근거 | 후속 설계 판단 |
|---|---|---|
| Root 4개 | E1~E4: bootstrap/update/install/uninstall/switch 주요 분기, 파일 및 권한 변경, 실패/복구 | 기존 옵션/검사 조건부 REUSE; plan/no-service 의미 및 transaction/rollback REFACTOR |
| Lane installer 20개 | C/D5: mode/caller/helper 및 설치·준비·복구 | pin/검사/준비 분리 조건부 REUSE; 통합 authority REFACTOR |
| Fetch/build/patch/helper | D1~D5, E1~E4, F-A: cache/PLE/refs/image 및 patch | hash/manifest/필수 파일 검사 REUSE; identity/경합/원자성 보강 |
| Dashboard/agent 및 host 독립 도구 | F-A, F-B1/B2: 설정/권한/서비스/health/삭제 | allowlist/visudo/credential 보호 REUSE; 부분 실패/복구 계약 보강 |
| 외부 bootstrap/update/mirror | E2 및 기존 SA08 단계5 근거 | 고정 provenance 및 변경 승인 계약 필요 |
판정: **F 산출물 마감, SOURCE_REVIEWED (주요 운영 변경 경계)**. 기존 SA01-F01~F28 근거와 SA02/04/05/08/09 교차 링크 유지. 실제 시험 NOT_RUN.
명시적 미확인: E1 세부 행/일부 간접 helper 분기, 독립 도구의 전체 caller 역추적, OpenCode plugin 내부, 나머지 외부 bootstrap 세부 경로. 이 범위는 검토 완료로 표시하지 않는다. plugin의 일반 기능은 P7, 출처/라이선스는 P0.5, 설치/권한 관련 미확인 안전 경계는 H에서 잔여 상태로 명시한다. 기존 전체 파트 수용 게이트를 충족했다고 단정하지 않는다. F 이후 새로운 하위 분석 단계 생성 금지; G/H만 진행.

## P0.4-1 H 최종 판정
입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 해당 파트 F/G 종합 산출물은 문서 범위에서 마감. 검토된 경계 SOURCE_REVIEWED, 미확인 범위는 위 F/G 절 참조. 전체 파트 수용은 IN_PROGRESS 유지(기존 수용 조건 부분 충족). 추가 하위 분석 단계 없음. [통합 인덱스](README.md)의 H 최종 판정과 동일. 실제 운영 NOT_RUN, 신규 시험 제외. 기존 모든 근거 보존.

## 2026-12-13 P0.4-1 최종 수용 정정
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자 승인에 따라 해당 파트의 합의된 P0.4-1 분석 및 문서 범위 REVIEWED, 단계 1 DONE. 위 H의 IN_PROGRESS 수용 보류 판정은 이력으로 보존하고 본 판정으로 대체한다. F/G/H의 미확인 범위는 그대로 유지; 전체 안전 감사 수용 및 실제 시험과 구분한다. [통합 인덱스](README.md). 신규 분석/시험/제품 변경 없음.
