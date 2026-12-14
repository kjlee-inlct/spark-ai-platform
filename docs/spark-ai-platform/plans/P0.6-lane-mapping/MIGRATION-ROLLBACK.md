# P0.6-6 — 호환 계승 Migration 및 Rollback 설계

상태: ACCEPTED_DESIGN / SOURCE_ONLY. 입력 `9da9c9d84c388b3c233ddb570977b7a0af63e567`, platform-ci 49244848672 SUCCESS. 목적은 기존 Alzeo 기능을 유지하면서 신규 계약과 단일 Runtime 권한으로 점진 이전하는 순서, 위험·승인·검증·복귀 경계를 정의하는 것이다. 실제 서비스 전환 절차 실행, 운영 장비 관측, 코드/fixture 작성, release 승인 아님.

## 1. 기준 및 선행 조건

[ADR-0001](../../adr/ADR-0001-ALZEO-BASE.md), [ADR-0002](../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md), [ADR-0003](../../adr/ADR-0003-UNIVERSAL-RECIPE.md), [ADR-0004](../../adr/ADR-0004-NATIVE-GATEWAY.md)는 ACCEPTED_DESIGN. [Lane 지도](../../audits/LANE-CONTRACT-MAP.md) 22개/29 target, [실행·자원](../../audits/LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md), [CA01~08/CD01~12](../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [SA-03](../../audits/source-analysis/SA-03-ENGINE-ADAPTERS.md)/[SA-07](../../audits/source-analysis/SA-07-REGISTRY-RECIPES.md)/[SA-11](../../audits/source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md) 및 [위험 등록부](../../audits/RISK-REGISTER.md)를 재사용한다. P0.4 88개 위험 판정과 P0.5 [G1~G8 권리 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md) 및 차단 후보를 보존한다.

개발 순서(P1~P8, P0.7/P0.8에서 세부화)는 운영 migration 순서와 동일하지 않다. P1~P7의 계약/isolated 구현·시험이 완료되어도 기존 운영 서비스의 control path를 자동으로 전환하지 않는다. 모든 신규 관리 실행 경로는 기존 authority와 동시 활성화 금지. P8 실제 전환은 별도 승인, 환경별 수용, 복귀 준비 및 해당 게이트 충족 이후에만 가능하다. 기존 Git 기준선, 원본 이력과 실패·라이선스 기록은 유지한다. 본 문서의 MG/RC 식별자는 기존 Phase 내부의 설계 추적용이며 신규 Task/PR이나 일반 merge 차단 조건을 추가하지 않는다.

## 2. 개발·검증 순서 (실제 전환 미승인)

| ID | 책임 Phase 및 선행 | 수행 범위 | 다음 단계 수용 근거 / 이전 상태 유지 |
|---|---|---|---|
| MG00 기준 고정 | P0.6~P0.8 | ADR·Lane/target·기존 위험/권리·회귀 목록 고정. P0.7 최소 P1 slice, P0.8 전체 계획 확정 | P0.8 계획 수용 및 통합 검증 전 P1 시작 금지. 기존 제품 변경 없음 |
| MG01 계약/호환 Adapter | P1 after MG00 | canonical recipe/digest, typed engine extensions, CA01~08 호환 모델·port·target 지도. 첫 slice의 서로 다른 2개 engine fixture. 순수 plan/observe, 기존 shell의 side effect 분리 | invalid/unknown/unsupported 거부 및 legacy regression. 기존 installer/unit/client는 그대로, 관리 start/stop 비활성 |
| MG02 Resource 관측 | P2 after MG01 | GB10 observed/estimated/unavailable, ATS/PLE·HF/cache·disk/host reserve, 외부 workload, resource class 및 stale 정책. 읽기 전용 또는 격리 fake | stale/unknown/pressure/release timeout 및 external protection 검증. CPU side-service와 GPU OCR 예외 후보 분리. 관측만으로 실제 소유권·정리 금지 |
| MG03 Runtime/Orchestration | P3 after MG02 | journal/lease/reconcile 및 bounded transition, manual/exclusive 기본, 단일 manager. 기존 CD01~12의 호출을 API request로 연결할 호환 facade와 backend 실행 경계 | Fake backend의 경쟁·stale owner·duplicate/cancel·crash·rollback 실패 검증. 실제 legacy daemon/systemd 권한은 그대로. 운영 신규 실행 비활성 |
| MG04 Gateway | P4 after MG03 | Native keepalive 기반 OpenAI/Anthropic/Ollama protocol, ready generation/request lease 및 auth/limits, scoped cancel. 기존 alias/API/비텍스트 route 호환 및 외부 gateway 선택성 | isolated protocol/stream/disconnect/drain/bypass negative tests. 실제 endpoint, bind, key, firewall 변경 없음; LiteLLM 선택 후보 권리·검증 전 비활성 |
| MG05 Registry/Forge | P5 after MG04 | immutable revision, strict import/dry-run, stage/activate transaction, provenance와 V0~V8 evidence. P1 최소 resolver를 확장하며 기존 pin/profile 의미 보존 | invalid/duplicate/untrusted/pending mismatch/partial write 및 rollback fixture. registry activation은 serving readiness와 별개; 실제 model/recipe 채택 금지 |
| MG06 Lab/Eval | P6 after MG05 | 기존 bench/평가 회귀, workload/환경 identity 및 proposal-only Auto-Fix/Optimizer | 동일 조건 품질/성능·격리/승인/rollback·redaction 검증. 실제 GPU 부하·외부 data 전송은 미승인 |
| MG07 Cockpit/CLI 호환 | P7 after MG06 | 기존 Load·pending·boot·Library·Agent 의미를 관리 API에 연결, 개별 UI job의 조합을 server transaction으로, CLI facade·역할/CSRF | 모든 CD 제어 경로 소유권/우회·권한·UX 회귀 검증. 기존 직접 실행을 실제 운영에서 끄지 않음; 관리 endpoint 미활성 |
| MG08 운영 준비·전환 | P8 after MG07 + 별도 승인 | 설치/업데이트/제거 dry-run, backup/restore 검증, 운영 전환 계획 및 환경 증거. 아래 RC gate를 모두 충족한 승인 범위만 실제 진행 | 전체 관련 Phase/장비 수용, 복귀 시험, 기능/권한 회귀 확인. 실패는 BLOCKED/NOT_CERTIFIED; 릴리스 및 main 변경 별도 승인 |

P1~P7에서 도입하는 wrapper 또는 feature flag는 초기 비활성, 기본값 legacy 호환, 테스트는 격리 fake/fixture에 한정한다. 기존 Alzeo 동작을 없애거나 운영상 두 관리자에 동일 권한을 부여하는 중간 단계가 없다. 관리 모드를 제품에 연결하기 전 모든 직접 경로의 도달 가능성과 효과를 검증한다. 상기 시험은 후속 책임 Task 계획 입력으로 NOT_RUN이며 이번 문서 작성의 실제 시험 결과가 아니다.

## 3. 운영 전환 설계 (P8에서 구현·별도 승인할 후보 절차)

RC00~RC06은 순서가 있는 계획이지 실행 명령이나 운영 승인서가 아니다. 각 시점에서 멈출 수 있어야 하며, 진행에 필요한 evidence는 실제 운영 환경에서 별도로 생성한다. 데이터 보존·backup 대상과 보존 기간은 운영자가 승인하며 필요한 복귀 자료가 확보되지 않으면 전환 금지.

| Gate | 전환 조건 및 동작 설계 | 실패 시 처리 / rollback 경계 |
|---|---|---|
| RC00 준비·승인 | 대상 장비/유지보수 창/변경 범위 및 복귀 책임자, exact Git/ref·recipe/model/draft/tokenizer/image/runtime identities, rendered unit/drop-in, boot/desired/serving/installed/pending, ports/bind, config/권한·client·gateway, PLE/cache references, 외부 workloads를 비민감 manifest로 확정. 필요한 복귀 artifact와 설정 백업 및 검증된 restore 경로, secret 원문 외부 기록 금지 | 소유권 불명/복귀 artifact 또는 권리 미확인, 저장 공간 부족, 승인 부재이면 BLOCKED. legacy 상태 유지. 무단 다운로드/backup/삭제 없음 |
| RC01 비활성 준비 | 신규 구성요소를 분리된 staging에 준비, schema/권리/경로/digest/호환 검증. 기존 unit/launcher/alias/secret/boot 포인터에 영향 없는 dry-run, target preflight, 실제 이전 snapshot 기준 비교 | mismatch/partial stage 실패면 새 staging만 승인 범위 내 복구; 기존 구동 유지. 외부 artifact 또는 공유 cache 삭제 금지 |
| RC02 요청 정지 및 drain | 새 lifecycle/admin 작업 동결, 기존 autoheal/update/installer/pending/foreground 경합 확인. 기존 active request의 generation 및 요청 종료를 확인; 신규 요청은 명시된 일시적 error/hold 정책. 승인된 bounded drain 및 취소, source stop 전에 target·복귀 preflight 재확인 | busy/pin/external/UNKNOWN 또는 drain deadline이면 전환 중지, source 실행 중이면 그대로 유지하며 기존 admission 정책 복원. 무단 전역 abort/kill 금지 |
| RC03 단일 authority 인계 | 이전 권한의 start/restart/boot/autoheal/직접 broker 활성 상태를 승인된 방식으로 차단하고 중복 writer 부재 검증. source 종료 및 안정적 resource release, ownership reconciliation 후 새로운 lease generation을 부여. legacy 실행권과 managed 실행권 동시 활성 금지; 실제 systemd 감독은 승인된 generation에 귀속 | 권한 차단 실패/unknown/release timeout이면 새 launch 금지, journal에 BLOCKED. rollback도 current owner·자원 확인 후만. 단순 active/name/port로 판단 금지 |
| RC04 target 검증 | staged immutable recipe로 승인 backend 실행. PID/start/container/service/port identity 및 readiness(health + bounded generation 또는 해당 비텍스트 기능 probe) 확인. CPU/side-service는 개별 승인 자원 및 격리 증거. 이전과 다른 generation으로 기록 | startup/probe/ownership/ATS/PLE/pressure 실패 시 신규 요청 route 금지. 새 workload가 owned임을 검증한 범위만 stop, stable release 이후 조건부 복귀 |
| RC05 Gateway·클라이언트 인계 | 승인 ready generation에만 route. 기존 30001/30090 및 각 특수 route/alias의 호환 의미, protocol semantics와 auth/role, no-backend-bypass 확인. gateway는 이전 요청 lease 소진 및 새 lease binding; optional outer 미설치 상태에서도 native 동작 | route/auth/client regression이면 신규 dispatch 동결, 요청 drain/cancel 확인. 이전 gateway 설정만 복구하더라도 해당 backend의 owner/ready 검증 전 route 금지. 이전 서비스 자동 재시작 금지 |
| RC06 사후 수용 | boot/desired/installed/serving/pending, 관측·audit/journal, 실제 요청/리소스 및 기존 UI/CLI/side-service 회귀 확인. 필요한 환경별 안정성 시험 및 운영자 수용, rollback 자료/원본 보존 | 후속 장애도 같은 rollback 계약 적용. 삭제/cleanup 및 release는 별도 승인된 Task, 전환 성공을 이유로 기존 cache/복귀 artifact 자동 제거 금지 |

설치된 text engine의 기존 loopback 30000, native gateway 30001, cockpit 30090 및 각 side-service 포트는 [22 Lane 지도](../../audits/LANE-CONTRACT-MAP.md)의 선언을 기준으로 실제 rendered 환경과 대조한다. 환경별 port/bind/auth 차이는 RC00에 기록하며 문서상의 default를 운영값으로 가정하지 않는다. 기존 OpenAI/Anthropic/Ollama client 의미, 이미지/영상/음성/OCR/typed decisions 및 optional pair/agent 경계도 영향 범위에 포함한다. 기존 restart hold는 동일한 모델/recipe/lease가 확인된 경우에만 새로운 managed 세대로 연결할 수 있으며 다른 target을 조용히 대체하는 근거가 아니다.

## 4. Rollback 공통 계약과 수용 판정

코드 rollback(Git의 승인된 owned change를 non-force revert)과 운영 rollback(config/artifact/authority/실행 상태 복구)은 별개이다. Git revert만으로 운영 복구되었다고 판정하지 않는다. 기존 운영으로 돌아가는 경우에도 이전 실행권과 신규 실행권이 동시에 활성화되지 않아야 한다.

- rollback 계획에는 이전 승인 revision 및 exact artifact 참조, 호환 unit/launcher/client 설정, 권한·boot intent·pending generation, 변경된 경로 및 전이 기록이 필요하다. 비밀 원문은 보호된 실제 백업에만 존재하며 공개 문서/로그에는 기록하지 않는다.
- 부분 실패 시 신규 요청을 차단하고 현재 journal과 실제 상태를 reconcile한다. identity/owner 불확실 또는 외부 프로세스/공유 데이터에 영향이 있으면 stop/delete/restore 실행을 금지하고 BLOCKED로 남긴다.
- 새 managed workload가 owned임을 검증한 경우에만 승인된 stop; request lease 정리, stable release, 이전 artifact/환경/권리 및 rollback 승인·자원 사전검사 후 원래 generation에 해당하는 recipe로 새 lease generation에서 복귀한다. stale lease/nonce 재사용 금지.
- 이전 설정/권한 및 supervisor 복구는 manager handback에서 원자적 또는 journaled 경계로 수행한다. 이전 모델의 재시작을 먼저 실행하고 이후 권한을 정리하는 방식 금지. 이전 boot lane이 없거나 수동으로 중지되어 있었으면 그 의도를 보존한다.
- 이전 서비스가 원래 ready였으면 새로운 health 및 기능 generation/readiness와 gateway/port/auth 검증을 모두 만족할 때만 ROLLED_BACK_READY. 원래 중지 상태였다면 STOPPED 상태와 boot 의도의 복원 증거로 ROLLED_BACK_STOPPED; ready로 표시하지 않는다. 복귀가 불가능하면 FAILED/BLOCKED 및 운영자 조치 요구. 자동 무한 retry, 외부 workload 종료, 자동 cache 삭제, 미승인 reboot 금지.
- 이 결과 이름은 설계상 evidence 판정이며 신규 Runtime state enum이나 journal schema의 확정이 아니다. P3/P8에서 기존 상태 머신 및 실제 검증 기준에 매핑한다.

## 5. 위험 및 호환 요구 추적

기존 [위험 등록부](../../audits/RISK-REGISTER.md)의 ID를 유지한다. 아래는 이관 위험을 대표 기존 위험으로 연결하는 검토표이며 모든 88개 위험을 해결하거나 재수용하는 판정은 아니다.

| 이관 경계 | 기존 CD·위험 ID | 보존·검증 조건 / 책임 |
|---|---|---|
| 설치·staging·pending | CD01/03/10; SA01-F03/F12/F14/F15/F17/F19/F20, SA05-F02/F05/F08/F10 | MG01/05/08, RC00/01/03. plan과 mutate 분리, base/digest 검증, partial 실패 및 restore; P1/P3/P5/P8 |
| 직접 제어·재시작·ownership | CD02/04/05/06/08/09; SA02-F01/F02/F05/F06/F07/F08, SA05-F03/F04/F07, SA09-F03/F04 | MG02/03/07/08, RC02~04. 독립 경로 경쟁·unknown·owner·복구 실패 차단. P2/P3/P7/P8 |
| GB10·PLE·외부·공유 자원 | CD03/04/05/06/11; SA04-F02/F03/F04/F05/F07/F09/F10/F11/F12/F13/F14/F15, SA02-F04/F10/F11 | MG02/03/05/08, RC00~04/06. 실제 free/mem/ATS, exact reference/ownership, stable release, external 보호, OCR 예외 별도. P2/P3/P5/P8 |
| UI 전환·취소 | CD07/08/09; SA02-F09/F12, SA09-F01/F02/F03/F06/F07/F09 | MG03/04/07/08, RC02/05/06. browser 중단·취소·부분 적용, 관리 인증 및 권한, job와 ready 분리. P3/P4/P7/P8 |
| Gateway·client | CD12; SA06-F01~F07, SA09-F05/F07/F08 | MG04/06/07/08, RC04~06. protocol/alias/stream/lease/cancel/auth, no backend bypass, optional 부재/복귀, 민감정보. P3/P4/P6/P7/P8 |
| 삭제·릴리스·출처 | CD01/11/12; SA01-F01/F02/F04/F05/F06/F23/F24/F27/F28, SA08-F02/F03/F05 및 G1~G8 | MG00/05/08, RC00/06. exact origin/version, ownership/keep, 실패/skip 판정 유지, 별도 삭제·외부 채택·release 승인. P5/P8 |

### 호환성 확인 항목

22개 Lane 및 29개 target, 8 CA 그룹/12 CD 그룹과 기존 install/switch/prepare/update/boot/stop/probe/cleanup 의미를 유지한다. 64GB 선언의 3개 허용 Lane 및 2개 heavy target 제외, 18개 교대 GPU Lane, OCR GPU beside/turn, CPU embedding 2개·speech 1개 분리. 실제 capability/자원 값 및 기존 측정은 upstream/source-reported로 보존하고 검증 후에만 승인한다. 기존 API와 client feature/권한의 호환성은 승인된 fixture와 실제 운영 검증을 별도로 수행한다. legacy API에서 부작용 있는 명령의 결과 의미 변경은 호환 adapter와 사용자 문서에 명시한다.

## 6. 단계 수용 및 다음

P0.6-6 DONE (migration/rollback 설계 범위): MG00~08 순차 개발·격리 검증 계획, RC00~06 운영 전환의 승인/권한/실패 경계, rollback 조건 및 기존 CA/CD/위험 연결을 기록한다. 실제 전환·운영 rollback·시험 NOT_RUN, 운영 NOT_CERTIFIED. [검증 게이트](../../workflow/VERIFICATION-GATES.md) 및 일반 문서 PR 정책 유지. P0.7/P0.8의 계획 확정 책임을 선점하지 않는다. 다음 P0.6-7은 현재 Task diff·정적 근거·인덱스·기존 판정 보존·문서 검증을 마감한 후 최종 head의 platform-ci/PR 조건을 확인한다.
