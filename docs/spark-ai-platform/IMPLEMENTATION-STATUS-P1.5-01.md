# P1.5 구현 상태 이력 01

입력 `IMPLEMENTATION-STATUS.md` blob `2061778502fa11807f8e42e1ff0a2d6cf1ef99f9` L3–90 연속 구간. 상대 링크는 같은 디렉터리에 유지한다. 상태·CI 판정은 이동 전 원문 그대로다.

## 이동 원문

2027-01-02 P1.5 #22 Draft 1/5: 원본 Recipe/Cockpit의 복수 cache 보유 판정 순서 의존성을 정정. 관련 149/149 로컬 PASS, 제품 `facdeec64ebeff56da9eb5218397fe2bcc84556d` [CI 53158954963](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53158954963) 필수 37/37 SUCCESS·선택 2 SKIPPED. 특정 Lane cache·전체 artifact/bytes/alias 및 typed adapter/provider 미완료, 체크 2/3/4 [ ]. [근거](plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2026-12-31 P1.5 #22 Draft 1/5: owner proof 수용 생략(경로/byte/운영 권한 유지); native float→bounded decimal string 조회 연결. Recipe 59/59·원본 50/50·Legacy 22/22 로컬 PASS, CI 대기. 전체 artifact/alias·typed adapter 및 체크 2/3/4 [ ]. [계획](plans/P1-core/P1.5-native-fusion/implement_plan.md).

2026-12-31 P1.5 #22 Draft 1/5: 무효 선택 GGUF 선언의 첫 유효 경로 사용을 실제 Cockpit target에서 `unknown`으로 정정, 로컬 관련 100/100·정책 10/10·경로 8/8 PASS. 제품 `77a5ccbdf277bf77b0287041421f690e07f78f31` CI 52854523388 필수 37/37 SUCCESS·선택 2 SKIPPED. byte/owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ]. [근거](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-31 P1.5 #22 Draft 1/5: 선택 GGUF installer 선언의 무효 재할당 충돌을 Registry reader에서 격리하고 부정 회귀 추가. 제품 `ec6cf02cec0ec5b65c8ad3cdf2003caac9d60d5e` CI 52850742320 필수 37/37 SUCCESS·선택 2 SKIPPED; byte/owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ]. [근거](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-31 P1.5 #22 Draft: 제품 head `6f3c750daf2e0fe4198c9668239ef1c3d4975790` [CI 52792448828](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52792448828) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

2026-12-31 P1.5 #22 Draft 1/5: 원본 선택 GGUF installer 기대 SHA256/크기 선언을 실제 Registry target에 미검증으로 연결. 관련 120/120·정책/경로 18/18 로컬 PASS, 신규 head CI 별도. 실제 byte/owner/전체 manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ]. 직전 증거 cc27b897bba949b950c6295465888977c2e83bf3 CI 52776638738 필수 37/37 SUCCESS. [근거](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `8d8bb6b568f22f59847dab09505ffbe0ad8f95f3` [CI 52775897456](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52775897456) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

2026-12-30 P1.5 #22 Draft 1/5: 외부 index 링크를 읽기 전에 R-01 Cockpit/Registry에서 범위 밖으로 격리. Registry/Fetch 98/98 및 정책/경로 18/18 로컬 PASS, 신규 head CI 별도. byte owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ]. 직전 증거 a2dc7492c275373571f5378c9606a4b14a5c7081 CI 52769495323 필수 37/37 SUCCESS. [근거](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `501a40cc9b2d8c1c207779b1b4da3e3f3ff71063` [CI 52768805218](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52768805218) 필수 37/37 SUCCESS(Engine 소비 경계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

2026-12-30 P1.5 #22 Draft 1/5: 원본 SGLang 현재 load route의 토큰 용량 손실성 변환 정정, 무효·누락·과대 사용량 UNKNOWN. 관련 187/187·53/53 및 정책/경로 18/18 로컬 PASS, 신규 head CI 별도. 체크 2/3/4 [ ], P2.5/P2.6/#18 보류. 직전 증거 e7bcd5d135d61eee52d736f861f12245347984fb CI 52758033976 필수 37/37 SUCCESS. [근거](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `ffc55a028f6ce28a4ee0a22db7b9f1686dcef826` [CI 52757359326](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52757359326) 필수 37/37 SUCCESS(원본 Engine/Cockpit 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ], P1.5 1/5 유지.

2026-12-30 P1.5 #22 Draft 1/5: SGLang 현재 HTTP load의 손실성 요청 수 변환을 제거, 무효 행 UNKNOWN 및 직전 healthy 격리. 관련 186/186·53/53, 정책/경로 18/18 로컬 PASS. 신규 head CI 별도; 체크 2/3/4 [ ], P2.5/P2.6/#18 보류. 직전 증거 head a91b87a94b097bc5c2df2b3ae5e8999af49121f3 CI 52724246567 필수 37/37 SUCCESS. [근거](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `54dd842aa18ad2d9a6293c2d62b3b77d2fd58b29` [CI 52723577733](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52723577733) 필수 37/37 SUCCESS(Engine 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; P1.5 체크 2/3/4 [ ]·1/5 유지.

2026-12-30 P1.5 #22 Draft 1/5: R-01 llama.cpp·TensorFold 실제 HTTP load의 필수 gauge 누락·무효를 UNKNOWN으로 격리, 부분 parser 보존. 관련 53/53(2회)·185/185 로컬 PASS, transcribe 시험 lock 선해제 경합 정정. 신규 head CI 별도; byte owner/manifest·typed adapter/actual provider 미완료, 체크 2/3/4 [ ], P2.5→P2.6→#18 영향 보류. [근거](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft 1/5: Engine 빈 load 제품 head `fcf0674f1a962c0c6fef6efda1176281f6c5e869` [CI 52690390305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52690390305) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도, native byte owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ].

2026-12-30 P1.5 #22 Draft 1/5: 원본 Cockpit Engine 빈·무효 load 응답은 직전 healthy 재사용 대신 UNKNOWN. collector 132/132·Kolibri/Nemotron 69/69·정책/경로 로컬 PASS, 새 CI 대기. 전체 native byte owner/manifest 부재 및 typed adapter/provider 미완료, 체크 2/3/4 [ ]. [체크 3](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft 1/5: index shard 제품 head `7c19452d02e179fac6f3d22e6e4a79044856e0cd` [CI 52671442463](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52671442463) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도, byte owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ].

2026-12-30 P1.5 #22 Draft 1/5: 원본 index의 비표준 shard 외부 symlink를 Registry/Cockpit UNKNOWN 판정에 포함. 국소 FAIL 2건 정정 후 Registry/Fetch 96/96, checkpoint 8/8, Legacy 22/22 및 정책·경로·인벤토리 PASS. 새 CI 대기, byte owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ]. [체크 2](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft 1/5: 제품 head `4ff57170f3c43f22f939192a568edb043f1e985c` [CI 52669673395](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52669673395) 필수 37/37 SUCCESS·선택 2 SKIPPED. Cockpit 선택 snapshot 링크 경계, 본 증거 head CI 별도. byte owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ].

2026-12-30 P1.5 #22 Draft 1/5: Cockpit 선택 snapshot의 외부 weight/index 링크를 UNKNOWN으로 격리, 미선택 비디오 파티션·repo relocation 유지. Registry/Fetch 94/94 로컬 PASS, 새 CI 대기. byte owner/manifest·typed adapter·actual provider 미완료, 체크 2/3/4 [ ]. [체크 2](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft 1/5: 후속 제품 head `fddcff21685eae9ebf49cf169538b24047ea67ee` [CI 52627828080](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52627828080) 필수 37/37 SUCCESS·선택 2 SKIPPED. 실제 vLLM load gauge 누락은 UNKNOWN; typed adapter/byte owner/provider 미완료, 체크 2/3/4 [ ], 증거 head CI 별도.

2026-12-30 P1.5 #22 Draft 1/5: 제품 head `ebf020f26b0562f8277c9a80b30514b23c51dce8` CI 52626871768 필수 37/37 SUCCESS·선택 2 SKIPPED. 실제 vLLM load의 필수 gauge 누락을 UNKNOWN으로 전달하는 후속 원본 호출자 변경, 로컬 Engine/Cockpit 8/8·Kolibri/Nemotron 30/30 PASS, 신규 head CI 별도. [체크 3](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md). 체크 2/3/4 [ ].

2026-12-30 P1.5 #22 Draft 1/5: 원본 vLLM metrics overflow/비유한·범위 오류를 실패로 전달해 가짜 0 요청/KV 여유를 방지. Engine/Cockpit 7/7·Kolibri/Nemotron 29/29 로컬 PASS, 신규 head CI 별도. [체크 3](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md). identity/typed adapter/provider 미완료.

2026-12-30 P1.5 #22 Draft 1/5: 제품 head `533d7c846ca93210ca59044dc80833b68b2e382b` [CI 52615810288](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52615810288) 필수 37/37 SUCCESS, 선택 2 SKIPPED. HF weight 링크 범위 관측은 실제 owner/byte manifest가 아니며 체크 2/3/4 [ ], 본 문서 head CI 별도.

2026-12-30 P1.5 #22 Draft 1/5: HF snapshot weight/index symlink의 repo blob 경유 범위 관측을 Registry와 Cockpit 보유 응답에 연결. 외부 링크는 UNKNOWN, 정상 shared blob 구조 보존. Registry 75/75, Recipe 49/49, Cockpit 관련 4/4 로컬 PASS, 신규 head CI 별도. [체크 2](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). byte hash/실제 owner/actual alias 미완료, 체크 2/3/4 [ ].
P2.5→P2.6→#18 영향 구현 보류.

2026-12-30 P1.5 #22 Draft: 제품 head `8f8b09c4c9506259d9a5e035da027cab9f23685b` [CI 52558235471](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52558235471) policy 필수 37/37 SUCCESS(원본 Registry 단계 포함), 선택 2 SKIPPED. byte manifest/owner/actual alias 미완료, P1.5 체크 2/3/4 [ ]·1/5. 본 증거 head CI 별도 확인.
P2.5→P2.6→#18 영향 구현 보류.

2026-12-30 P1.5 #22 Draft 1/5: 원본 Registry index의 외부 shard 경로 오인을 차단하고 bounded UTF-8 index 읽기·오류 격리. Registry 73/73, Cockpit UNKNOWN 국소 11/11 로컬 PASS, 새 head CI 별도. byte identity/owner/provider 미완료. [체크 2](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-29 P1.5 #22 Draft 1/5: 정정 head `fe7d2c815b47924f03930b3397ae2e4dd83f9cab` [CI 52503493745](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503493745) policy 필수 37/37 SUCCESS(원본 Recipe 및 Legacy source pin 단계 포함), 선택 history/probe 2 SKIPPED. 직전 52503137874 FAIL 이력 유지. 전체 CPU/GB10/운영 NOT_RUN; native 파일 오류 격리 부분 검증만, P1.5 체크 2/3/4 [ ] 및 1/5 유지. 이 증거 문서 head CI 별도 확인.
[체크 2](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-29 P1.5 #22: 제출 head `cc889e6790a4bd791338b4a213d033bf512ef7e2` [CI 52503137874](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503137874) 필수 FAIL: Legacy Lane 선언 호환 단계의 `test_reference_blobs`가 변경된 `dashboard/recipes.py`의 이전 current blob `5a331f41b24a5b44489d6e096993d2eeb970b14b`를 기대했다. 원본 역사 blob `8b76892e26c1f36a56c33ddb992df54b184cc5cb`은 보존하고, current exact pin만 실제 새 blob `87b42719d78d93d93dda550a242fdfd7e08d43e2`로 갱신. 정책/fixture를 제거하거나 실패를 PASS로 재분류하지 않는다. 정정 후 Legacy 44/44, Recipe 48/48 로컬 PASS; 새 head CI 별도 확인.
체크 2/3/4 [ ], 전체 1/5 및 P2.5→P2.6→#18 영향 보류.

2026-12-29 P1.5 #22 Draft 1/5: R-01 native custom reader의 크기·깊이·UTF-8 오류 격리 및 drafter 정수 bool 거부, 실제 Cockpit 조회 회귀. 기존 필수 Recipe 48/48 로컬 PASS(첫 깊이 시험 FAIL 정정), 새 head CI 별도. 전체 identity/provider/typed health·metrics 미완료. [체크 2](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-29 P1.5 #22 Engine UNKNOWN 제품 패치 head `3df35d59326c6e969af2f989d0da08c18e35e1d2` [CI 52443532900](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52443532900) 필수 policy 37/37 SUCCESS, 선택 2 SKIPPED. 실제 Cockpit collector 회귀 포함. 체크 2/3/4 [ ] 및 전체 1/5, P2.5/P2.6/#18 영향 READY 보류. 이 검증 기록의 head CI 별도.

2026-12-29 P1.5 #22 Draft 1/5: 원본 Cockpit Engine 입력 reader 로드 실패 시 응답 행의 `pinned/window` 누락을 `None` UNKNOWN으로 정정. 실제 `collect_engine_table` 회귀 포함 로컬 5/5 PASS, 신규 head CI 별도. identity/typed health·metrics/provider 미완료, P2.5/P2.6·P3 영향 READY 보류. [체크 3](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-29 P1.5 #22 Draft 1/5: Engine pin 정정 head 0cb858218e786af6232429b0957fa547de772246 CI 52437752974 필수 37/37 SUCCESS, 선택 2 SKIPPED. 초기 CI 52437529020 시험 구문 FAIL 기록 유지. [원본 Engine/Cockpit 제품 판정](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md) 부분 source 검증, identity/provider/typed health·metrics 미완료, P2.5/P2.6·P3 영향 READY 보류. 증거 문서 head CI 별도.

2026-12-29 P1.5 #22: Engine pin 첫 head d7c2d90fa1214b531be40d8dd2c07bc1e15daf87 CI 52437529020 FAIL(신규 Cockpit 시험 SyntaxError). 괄호 context manager로 수정 후 정확 head CI 필요. 1/5, 체크 2/3 미완료, Merge 차단.

2026-12-29 P1.5 #22 Draft 1/5: [원본 Engine pin 판정](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md) substring 오인 방지와 실제 Cockpit caller 회귀 추가. 직전 문서 head db5ec63e4c39bee152ed1b78e68c2bac602b340a CI 52426289401 36/36 SUCCESS; 신규 head CI 별도. 전체 identity/alias·typed adapter health/metrics 미완료, 체크 2/3 [ ], P2.5/P2.6·P3 의존 READY 보류.

2026-12-29 P1.5 #22 Draft 1/5: Cockpit 제품 caller head 9bac78904d84164bf12e341eeb5a8aef5e41fcff CI 52425859979 필수 36/36 SUCCESS, 선택 2 SKIPPED. [체크 2](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md) native 숫자·invalid 응답 격리까지 제품 연결, 전체 artifact identity/actual alias와 EA/LG 미완료. 새 증거 head CI 별도. P2.5/P2.6 및 P3 의존 READY 보류, 로컬/GB10 NOT_RUN.

2026-12-29 P1.5 #22 Draft 1/5: 실제 `dashboard/cockpit.py::recipes_snapshot`의 invalid custom/builtin 응답에서 `Infinity`와 불완전 객체 재노출을 방지하고 정상 float·오류 행을 보존하는 관련 시험을 기존 경량 CI step에 추가. 직전 문서 head ff7f2be91d511f0d28d0b140918c133439aac5bc CI 52425081193 필수 36/36 SUCCESS, 선택 2 SKIPPED; 신규 head CI 별도. RC immutable identity/actual alias·EA/LG 미완료, P2.5/P2.6·P3 의존 READY 보류.

2026-12-29 P1.5 #22 Draft 1/5: 숫자 경계 head 54047efc87f030a8df7d0e507aca727e7f87881f CI 52424568824 필수 36/36 SUCCESS, 선택 2 SKIPPED. [체크 2](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md)의 ckpt-fetch/GGUF/PLE source scope 조사: subset/부분 해시·writer 경로를 전체 immutable manifest로 승격 금지. 새 문서 head CI 별도. P1.1 identity·P1.3 실제 alias 미연결, P2.5/P2.6·P3 의존 READY 보류, 로컬/GB10 NOT_RUN.

2026-12-29 P1.5 #22 Draft 1/5: native JSON `1e309` infinity 및 정수 flag 소수 입력이 기존 validator 범위를 통과하던 결함을 원본 `dashboard/recipes.py`에서 정정, 기존 `Validate/LoadCustom` 관련 회귀 추가. [체크 2](plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md) 부분 작업으로 manifest/identity/실제 alias 미연결, 새 head CI 별도 확인. 직전 head a629c464a4960ff357e741b7ebb6e741d97a44b2 CI 52423670418 SUCCESS 36/36. P2.5/P2.6·P3 의존 READY 보류, 로컬/GB10 NOT_RUN.

2026-12-29 P1.5 #22 Draft 1/5: [체크 1 caller/권리·비중복 경계](plans/P1-core/P1.5-native-fusion/CHECK-1-NATIVE-READER.md) 완료. native reader 부분 패치 head 834c4dfcb7813c600562f2b7eee6b05b97333348 CI 52239135780 36/36 SUCCESS, 선택 2 SKIPPED. RC/EA/LG 제품 융합 CHANGE_REQUIRED, 다음 체크 2 identity/artifact. 본 문서 head CI 별도, P2.5/P2.6·P3 의존 READY 보류.

2026-12-28 P1.5 #22 Draft 0/5: native custom reader 중복 키/NaN/Infinity 거부·실수 보존 및 원본 회귀, head afbf50ad75a45a71f0cfa80e2b597b9af571d719 CI 52238364335 필수 36/36 SUCCESS. 전체 RC/EA/LG 제품 연결 미달, P2.5/P2.6 및 P3 영향 READY 보류. local/GB10 NOT_RUN.

2026-12-28 P1.5 착수: develop 7392e2b26fab86177f0054b290cc093ee76ecbee 기준 `feat/p1.5-native-fusion` 생성, 0/5. [native reader 부분 정정](plans/P1-core/P1.5-native-fusion/CHECK-1-NATIVE-READER.md): custom JSON 중복 키/NaN/Infinity 거부, 기존 float 보존 및 관련 시험·CI step 추가. 신규 제품 identity/caller는 아직 미완료. 이번 head CI 별도 확인, local/GB10 NOT_RUN. GOV-05 #21 MERGED·push CI SUCCESS, P3.1 #18 Draft 1/5·CI 52236980469 SUCCESS, 영향 READY 보류.

<!-- 이동 원문 종료 -->
