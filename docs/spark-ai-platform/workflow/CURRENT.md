# CURRENT — 최신 재개 위치

2027-01-02 P1.5 #22 **IN_PROGRESS 1/5 Draft**: 사용자 동작 가정 아래 [원본 Engine pin·native Recipe/provider, 설치 alias와 invocation 로컬 입력 선언 연결](../plans/P1-core/P1.5-native-fusion/NATIVE-CONTRACT-BRIDGE.md). Cockpit Recipe API/화면에 유일한 alias 일치만 표시하고, API의 `native_invocation_inputs`는 model/DFLASH revision과 template/config·조건부 token map·PLE 산출 위치를 분리한다. 제품 head `48bba21439e667b52a3c5e5ea422fdc5060ed766` [CI 53300087411](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53300087411) 필수 37/37 SUCCESS·선택 2 SKIPPED. 직접 adapter의 비문자열 입력 예외 보완은 후속 head CI 별도. [실행 인계](../plans/P1-core/P1.5-native-fusion/EXECUTION-TRANSFER-P8-P9.md) 등록. 전체 manifest·bytes 및 실행 세대/health/metrics 수용 미완료, 체크 2/3/4 [ ], P8/P9 NOT_RUN, R-03 G7 유지. 이전 증거 BLOCKED는 사용자 결정 이전 이력이며 제품 미완료는 유지.

2027-01-02 P1.5 #22 **BLOCKED, 1/5 Draft**: [실제 선택 파일과 v1 identity 차단](../plans/P1-core/P1.5-native-fusion/CHECK-2-SELECTION-GATE.md). 직전 제품 head `4cd168146e60336e6f7e5882e905a36fd874a2a1` [CI 53220142622](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53220142622) 필수 37/37 SUCCESS는 repo revision byte 조회에 한정한다. 선택 artifact·로컬 template/config·PLE 생성물 및 실행 세대를 합성하지 않는다. 체크 2/3/4 [ ], P2.5/P2.6 영향 구현 보류. 실기 P8.3 준비/P9.3 실행 NOT_RUN. 독립 진행 가능: #18의 2-G 원본 경로 검토, 영향 authority 구현 HOLD. 본 상태 정정 head CI 별도 확인.

2027-01-02 P1.5 #22: 명시적 native Recipe model/DFLASH repo revision byte 조회를 원본 Registry/Cockpit/CLI와 관련 51/51 로컬 시험에 연결. [범위·미완료](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md). repo 전체 파일 대조는 선택 artifact/PLE·v1 manifest·actual alias가 아니다. 체크 2/3/4 [ ], 1/5 Draft, P2.5 보류; 새 head CI 대기, 실기 P8/P9 NOT_RUN.

2027-01-02 P1.5 #22 Draft 1/5 **반복 중단 판정**: head `df166671e27d6ffb9688a08340ddcfcbc1eab58c`, CI 53213071030 필수 37/37 SUCCESS. cache/Hub/입력 부분 정정은 실제 native 전체 artifact identity·generation-bound Engine·actual alias를 연결하지 못했다. 같은 종류의 소규모 패치와 증거만의 후속 커밋을 멈춘다. 다음은 [계획의 수용 경로 재설정](../plans/P1-core/P1.5-native-fusion/implement_plan.md#반복-중단과-수용-경로-재설정-2027-01-02-kst)에 따라 원본 Recipe 소비자의 전체 선택 파일 출처·byte pin→typed Engine/Lane→실제 alias 순으로 제품+시험을 한 세트로 다룬다. source 목록을 확정할 수 없으면 체크 2 BLOCKED로 기록한다. 체크 2/3/4 [ ], P2.5 영향 보류, P8/P9 NOT_RUN. 본 문서 정정 head CI는 별도이며 제품 수용 PASS가 아니다.

2027-01-02 P1.5 #22 Draft 1/5: 원본 `cache_dirs`의 전체 주석 행을 실제 Lane cache로 읽던 오판 정정. 초기 국소 2 FAIL 후 관련 200/200, 정책/경로 18/18 로컬 PASS, 제품 `826425c7434520d39b82c61ff5649fcdaf69febd` [CI 53212606807](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53212606807) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도. artifact byte identity/alias·체크 2/3/4 [ ], P8/P9 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-02 P1.5 #22 Draft 1/5: 설치된 Lane cache 분리 제품 head `a9b58d91312a915435e7f673bb42a8e79bff9940` [CI 53166319384](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53166319384) 필수 37/37 SUCCESS·선택 2 SKIPPED, 원격 byte 일치. 앞선 `f95c28c5`의 업로드 손상 [CI 53166153742](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53166153742) 필수 FAIL을 보존. 본 증거 head CI 별도, 체크 2/3/4 [ ]·1/5 유지. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-02 P1.5 #22 Draft 1/5: 설치된 Lane의 unit/launcher가 지정한 cache만의 Recipe 보유 metadata를 on-box 합산과 별도 API/화면에 표시. 관련 195/195 로컬 PASS, 정정 제품 CI 53166319384 필수 37/37 SUCCESS·선택 2 SKIPPED. 원본 선택 파일 전체/bytes·actual alias 미완료, 체크 2/3/4 [ ], P8/P9 실행 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-02 P1.5 #22 Draft 1/5: 복수 cache의 동일 repo/revision 보유 판정을 순서 독립으로 정정. Recipe/Cockpit/Registry 149/149 로컬 PASS, 제품 `facdeec64ebeff56da9eb5218397fe2bcc84556d` [CI 53158954963](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53158954963) 필수 37/37 SUCCESS·선택 2 SKIPPED. 이 증거 head CI 별도 확인. 특정 Lane cache·파일 bytes/alias 미완료, 체크 2/3/4 [ ], P8/P9 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-01 P1.5 #22 Draft 1/5: Native Recipe repo/revision 전체 일치와 Cockpit invalid 출처 격리. 제품 `a5351f95` CI 53125551718 Legacy current pin FAIL, 정정 `541f403d` CI 53151247933 필수 37/37 SUCCESS·선택 2 SKIPPED. [근거 CI](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md). 전체 선택 artifact/bytes·alias 및 체크 2/3/4 [ ], P8/P9 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-01 P1.5 #22 Draft 1/5: Hub 응답 `sha`와 요청 revision 불일치·누락은 출처/동일 판정 오류. 제품 `c4683aea` CI 53110146015 필수 37/37 SUCCESS·선택 2 SKIPPED. 체크 2/3/4 [ ], P8/P9 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-01 P1.5 #22 Draft 1/5: Hub source 목록에 고정 `repo@revision`을 결합하고 무효 식별자는 조회 전 오류. Registry/Cockpit 124/124 로컬 PASS, CI 대기. 파일 선택·bytes/alias 및 체크 2/3/4 [ ]; 실행 검증은 P8.3 준비→P9.1~3 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-01 P1.5 #22 Draft 1/5: valid Recipe의 model·DFLASH drafter `repo@revision`과 DFLASH/NEXTN/none 관계를 Cockpit에 연결. Recipe/Cockpit 91/91 로컬 PASS, CI 대기. 직전 Hub/로컬 이름 범위 head 6523ecef CI 53096205773 필수 37/37 SUCCESS. 파일 선택·bytes/alias 미완료, 체크 2/3/4 [ ]. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-01 P1.5 #22 Draft 1/5: 무효 LFS digest의 pointer `blobId` 대체와 문자열 `lfs` 오류를 원본 Hub/Delete 제품 경계에서 정정. 관련 126/126 로컬 PASS, 제품 `3f993010` CI 53115691053 필수 37/37 SUCCESS·선택 2 SKIPPED. 체크 2/3/4 [ ], P8/P9 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

## 현재 판정과 다음 작업

P1.5 `feat/p1.5-native-fusion` [#22 Draft](https://github.com/kjlee-inlct/spark-ai-platform/pull/22), 제품 head `5eb67fa60f0b656adb601ef8c4e076ce86866b2c` [CI 53289276486](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53289276486) 필수 policy 37/37 SUCCESS·선택 2 SKIPPED. 첫 실패 53289034583 이력 유지. 본 상태 기록 head CI 별도. 체크 1만 [x], 체크 2/3/4 및 최종 수용 [ ]; 실제 선택 artifact 전체/identity·typed Engine/Lane·generation-bound health/metrics 및 alias 권한 수용을 이어서 구현한다. P2.5→P2.6→P3.1 의존 구현 READY 보류. 실제 실행 검증은 [P8/P9 인계](../plans/P1-core/P1.5-native-fusion/EXECUTION-TRANSFER-P8-P9.md) NOT_RUN, R-03 G7 BLOCKED, 운영 NOT_CERTIFIED. 상세 체크는 [계획](../plans/P1-core/P1.5-native-fusion/implement_plan.md)과 [Task](../../../task.md).

## 과거 관측 원문

분할 전 CURRENT blob `6e1771fd4507b71bc4571859fc7464897ee43768` 32,752 bytes, L1–180. 위 최신 요약 다음의 L7–180 원문은 [최근 P1.5](CURRENT-HISTORY-P1.5-LATE.md), [초기 P1.5](CURRENT-HISTORY-P1.5-EARLY.md), [착수·GOV 이력](CURRENT-HISTORY-P1.5-START.md)에 연속 구간으로 보존했다. 세 파일의 `## 이동 원문` 뒤부터 종료 표식 직전까지 순서대로 결합하면 입력 L7–180과 byte exact다. 과거의 CI 대기·Task 상태는 현재 커서가 아니다.
