2027-01-02 P1.5 #22 Draft 1/5: installed Lane cache 경로에 한정한 Recipe 보유 metadata를 원본 Registry/Cockpit API 및 화면에 연결. 관련 195/195 로컬 PASS. 초기 `f95c28c5` Cockpit blob 업로드 손상으로 CI 53166153742 필수 FAIL, 정정 `a9b58d91312a915435e7f673bb42a8e79bff9940` CI 53166319384 필수 37/37 SUCCESS·선택 2 SKIPPED, 원격 byte 일치. 선택 artifact bytes/alias·typed adapter/provider 미완료, 체크 2/3/4 [ ]. [근거](plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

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

2026-12-28 GOV-05 체크 5: [#18 P3 인계](plans/GOV-05-p1-p2-fusion-review/CHECK-5-P3-HANDOFF.md), 5/5 문서 산출물 완료/PR 통합 전. P1/P2 융합 CHANGE_REQUIRED·부분 BLOCKED, 정정 P1.5/P2.5/P2.6 TODO, P3.1 독립 2-G 가능·영향 구현 READY 보류. 체크 3 CI 52204095596 SUCCESS, 체크 4 CI 최신 확인 필요. 신규 시험/P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

2026-12-28 GOV-05 체크 4: [9축·정정 책임](plans/GOV-05-p1-p2-fusion-review/CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md). P1/P2 8 child 중 source test asset 2 보존, 제품 due 6 CHANGE_REQUIRED·일부 BLOCKED. 신규 P1.5/P2.5/P2.6 TODO 계획·branch 예약 등록, ref/PR 미생성. 기존 P1/P2 source DONE 유지; Phase 융합 미달, P3 영향 READY 보류. 체크 2 CI 52203693645 SUCCESS, 체크 3 CI 최신 확인 필요, 이번 문서 head CI 별도. 신규 시험/P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED.

# Implementation status — 최신 요약

SOURCE_ONLY / [task.md](../../task.md), [CURRENT](workflow/CURRENT.md), [세션 로그](workflow/SESSION-LOG.md).

최신 원격 관측은 [CURRENT](workflow/CURRENT.md). P1/P2 SOURCE_VERIFIED + TEST_DEFERRED 소스 수용, 융합 CHANGE_REQUIRED; P3.1 #18 Draft 1/5(미통합). GOV-03 #19 MERGED 및 [GOV-04 감사](audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md), GOV-05 #21 MERGED; P1.5 #22 Draft 1/5. [입력 상태 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/fc073a65dca0e03c231d900e782096a30a7e209e/docs/spark-ai-platform/IMPLEMENTATION-STATUS.md) 보존.

| 항목 | 최신 상태 | 근거 |
|---|---|---|
| P0.1~P0.7 및 GOV | DONE, 기존 제한·실패 보존 | [선행 수용](audits/P0.8-BASELINE-ACCEPTANCE.md) |
| P0.8 | DONE 16/16 / PR #9 MERGED / develop c2dec65c7f8aafb47badaa0d9eb4407be21effdd, push CI 50051010946 SUCCESS | [최종 평가](plans/P0.8-phase-closure/P0.8-FINAL-EVALUATION.md) |
| P1 | DONE 4/4 SOURCE_VERIFIED + TEST_DEFERRED; PR #13 MERGED; 융합 CHANGE_REQUIRED | [상위](plans/P1-core/implement_plan.md) |
| P1.1 | DONE 6/6, SOURCE_VERIFIED + TEST_DEFERRED; PR #10 MERGED | [착수 근거](plans/P1-core/P1.1-recipe-schema/START-READINESS.md) |
| P1.2 | DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #11 MERGED | [최종 평가](plans/P1-core/P1.2-engine-contract/FINAL-EVALUATION.md) |
| P1.3 | DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED; PR #12 MERGED, push CI SUCCESS | [최종 평가](plans/P1-core/P1.3-lane-adapters/FINAL-EVALUATION.md) |
| P1.4 | DONE 6/6 SOURCE_VERIFIED + TEST_DEFERRED; PR #13 MERGED, push CI SUCCESS | [P1 종료 평가](audits/P1-CLOSURE.md) |
| P1.5 | IN_PROGRESS 1/5, #22 Draft; identity/typed health·metrics/provider 미완료 | [체크 3](plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md) |
| P2 | DONE 4/4 child source-only SOURCE_VERIFIED + TEST_DEFERRED; PR #17 MERGED; 융합 CHANGE_REQUIRED | [상위](plans/P2-resources/implement_plan.md) |
| P2.1 | DONE 5/5 SOURCE_VERIFIED/TEST_DEFERRED, PR #14 MERGED·CI SUCCESS | [착수 입력](plans/P2-resources/P2.1-resource-observation/START-READINESS.md) |
| P2.2 | DONE 5/5 원본 패치 SOURCE_VERIFIED + TEST_DEFERRED; D1~D5 HOLD, MP 30 TEST_DEFERRED/33 BLOCKED, CI 50688076263 SUCCESS; PR #15 MERGED/통합 CI 50688314815 SUCCESS | [최종 평가](plans/P2-resources/P2.2-memory-policy/FINAL-EVALUATION.md) |
| P2.3 | P2.3 DONE 5/5 원본 패치 한정, PR #16 MERGED, develop b902f06b606470790baea89dfb098b1800a8e927 / CI 52050621953 SUCCESS. P2.2 HOLD/PS·RL 48 BLOCKED 유지. | [최종 평가](plans/P2-resources/P2.3-ple-storage/FINAL-EVALUATION.md) |
| P2.4 | DONE 5/5 source-only, PR #17 MERGED/CI SUCCESS; 39/235(147 TEST_DEFERRED/88 BLOCKED), P9 NOT_RUN | [최종 평가](plans/P2-resources/P2.4-resource-acceptance/FINAL-EVALUATION.md) |
| P2.5/P2.6 | TODO, P1.5 의존 READY 보류 | [Task](../../task.md) |
| P3/P3.1 | 원격 #18 Draft 1/5, 미통합; actual durable authority BLOCKED, P1.5/P2.5/P2.6 선행 게이트 | [계획](plans/P3-orchestration/P3.1-runtime-journal/implement_plan.md) |
| GOV-03 | 정책 DONE, #19 MERGED/CI SUCCESS | [융합 수용](workflow/PHASE-FUSION-ACCEPTANCE.md) |
| GOV-04 | 문서 감사 DONE, #20 MERGED (PR/push CI 36/36) | [감사](audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md) |
| GOV-05 | DONE 5/5; #21 MERGED, P1/P2 융합 CHANGE_REQUIRED·부분 BLOCKED | [계획](plans/GOV-05-p1-p2-fusion-review/implement_plan.md) |
| P3.2~P9.6 | TODO | [계획 인덱스](plans/README.md) |
| 실제 운영 | NOT_CERTIFIED | [구현·검증 정책](workflow/IMPLEMENTATION-VALIDATION-POLICY.md) |

## 이전 시점의 관측 기록(역사, 현재 업무 아님)

2026-12-19 최신: P1/P1.4 DONE 4/4·6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #13 MERGED, 최종 head `3dabd44f1915f3802c4427c09845b5f2086f40b9` / [PR CI 50480457305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480457305) SUCCESS; develop `63c20c902e263d1190c127bb3590768b971745fa`, tree `cd740e817e6c65edf1fd340e0e1644928c4f2f43`, [push CI 50480555464](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480555464) SUCCESS, policy job 155761491853. 실제 checkout/tree/base exact; 필수 검사·31 integration methods·HARNESS CLI 2/2 (4 assertions, 12 spy/0 attempts) SUCCESS. P2.1 READY/IN_PROGRESS 0/5, 신규 구현·관측·시험 NOT_RUN; P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [전환 평가](plans/P2-resources/P1-TO-P2-READINESS.md).

[이전 P1 종료 시 전체 원문](IMPLEMENTATION-STATUS-HISTORY-P1-FINAL.md) (입력 63c20c902e263d1190c127bb3590768b971745fa, 같은 디렉터리 exact 보존; 이전 역사 링크 유지).

2026-12-19 PR #14 Draft 실제 생성, 최초 착수 head `8a671cc29f699e11e4637ae30b0aacc9cd346465`, tree `1009956dc085fe975c1ed579eacb3a876d8799ec`, 17/17 Markdown 원격 내용 exact, 선행 원문 5/5 blob exact, ahead 1/behind 0. [최초 착수 CI 50480838151](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480838151) SUCCESS, policy job 155762342250, 실제 checkout/tree exact 및 필수 steps, HARNESS CLI 2/2 PASS. 0/5 준비 상태 유지; 최신 head의 필수 CI 확인 후 체크 1 착수.

2026-12-19 최신: P2.1 체크 1 DONE(정적 입력 검토), 1/5, PR #14 Draft. 입력 head `c44dac25e78e890cfeb86a728b7f71da36aad8eb`, CI 50480912118 SUCCESS; 체크 2 typed fields/bounded parser/synthetic reader 한정 READY(이번 문서 head exact CI 확인 후). 신규 P2 코드/시험 NOT_RUN, P9 NOT_RUN, 운영 NOT_CERTIFIED. [체크 1](plans/P2-resources/P2.1-resource-observation/CHECK-1-INPUT-REVIEW.md).

2026-12-19 최신: 체크 2 부분 A 구현 제출(typed byte fields/meminfo/raw port), 로컬 9/9 PASS; exact PR CI 대기. 공식 1/5 유지. 다음 부분 B SMI/device/ATS/cgroup/storage/PLE 및 scripted fake reader. P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](plans/P2-resources/P2.1-resource-observation/CHECK-2-OBSERVATION-FOUNDATION.md).

2026-12-19 체크 2 부분 A 검토 보완: 구현 head `478dffbf8df84c79e570dc74d2e37dd865d66696` [CI 50484756265](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50484756265) SUCCESS. 계약 대조 중 실패 조회가 diagnostic OK로 표시되는 경계를 발견하여 NOT_SUPPORTED→UNSUPPORTED, MALFORMED→INVALID, FAILED→FAILED, timeout/denied/cancelled→UNKNOWN 및 value=None으로 정정. 합성 9/9 로컬 재시험 PASS, 정정 head CI 별도 확인. 공식 1/5, 부분 B 미완료.

2026-12-19 최신: 체크 2 부분 B1 GPU/SMI·ATS/compute-process 관측 및 scripted reader 구현 제출. 입력 head `7d0b1b8b38e3031c2535ec172d349bf64f7cdee5`, CI 50484861245 SUCCESS; 격리 로컬 합성 20/20 PASS(신규 11, 기존 9). 공식 1/5 유지, exact PR CI 대기. 다음 B2 swap/cgroup/filesystem/PLE 및 나머지 typed 입력, 체크 3 freshness/identity 후속. 실제 GB10/운영 NOT_CERTIFIED, P9 NOT_RUN. [근거](plans/P2-resources/P2.1-resource-observation/CHECK-2-GPU-AND-READER.md).

2026-12-19 최신: 체크 2 부분 B2 swap counter/cgroup v2/filesystem/PLE/cache metadata typed parser 구현 제출. B1 head `e9cde91bb515be638cb57131b94eafb6122b9747`, CI 50497282490 SUCCESS. 로컬 29/29 PASS(신규 9 + 기존 20), 최초 1 error(누락 시험 fixture의 빈 줄)를 정정 후 재시험. 공식 1/5 유지, exact PR CI 확인 후 체크 2 수용 검토. 다음 체크 3 collection/freshness/identity join. 실제 GB10 NOT_RUN, 운영 NOT_CERTIFIED, P9 NOT_RUN. [근거](plans/P2-resources/P2.1-resource-observation/CHECK-2-HOST-METADATA.md).

2026-12-19 최신: P2.1 체크 2 DONE(typed source fields/units·bounded parser/scope·scripted synthetic reader 범위), 2/5, PR #14 Draft. 구현 head `2c75dd1d3ac2c77ae7498f812126220821ce61e1`, tree `a350297a81b469c9bc8c9492220719435c95e04c`, [CI 50497628429](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50497628429) SUCCESS; policy job 155813693835 실제 checkout a7fa5b15(merge 2c75dd1d3ac2c77ae7498f812126220821ce61e1 into develop), 필수 steps 3~19 SUCCESS, resource 29 methods PASS, 선택 2 SKIPPED. 로컬 29/29 PASS, 최초 fixture ERROR 및 정정 이력 보존. 다음 체크 3 freshness/collection/swap delta 및 exact identity join·protected external 한정 READY(마감 head exact CI 이후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [체크 2](plans/P2-resources/P2.1-resource-observation/CHECK-2-HOST-METADATA.md).

2026-12-20 최신: 체크 3 부분 A monotonic freshness/수집 일관성·bounded collection 및 swap delta 구현 제출. 입력 head `d9a4944fd6c11d818acfa2077a9cd19c01358749`, [CI 50497767336](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50497767336) SUCCESS; 로컬 40/40 PASS(신규 11 + 기존 29). 공식 2/5 유지, exact PR CI 대기. 다음 부분 B PROC_IDENTITY/expected authority exact join·GPU workload ownership 및 external 보호. P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](plans/P2-resources/P2.1-resource-observation/CHECK-3-FRESHNESS-COLLECTION.md).

2026-12-20 최신: 체크 3 부분 B PROC_IDENTITY 및 GPU 전후 exact OS/P1 generation authority join 구현 제출. 입력 head `2d87ae550b4e833db80c118fb18a4c8d6387cee0`, [CI 50503851346](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50503851346) SUCCESS. 로컬 49/49 PASS(신규 9 + 기존 40), 최초 1 시험 fixture ERROR 정정 후 재실행. external/unknown 보호, 원 stamp/complete scope 및 실제 authority 미검증 경계 유지. 공식 2/5, exact CI 및 코드 검토 후 체크 3 수용; 체크 4 consumer/contract/no-side-effect 후속. P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](plans/P2-resources/P2.1-resource-observation/CHECK-3-OWNERSHIP.md).

2026-12-20 최신: P2.1 체크 3 DONE(합성 freshness/collection·swap delta·GPU exact identity join 및 external/unknown 보호), 3/5, PR #14 Draft. 구현 head `acf538611ec46e25ade0dad9eafa0c891b76ef9f`, tree `d78a32945b90af203f7be7aa092752bc6a8e0edd`, [CI 50504456830](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50504456830) SUCCESS; policy job 155834770935 실제 checkout 543bdc84(merge acf538611ec46e25ade0dad9eafa0c891b76ef9f into develop 63c20c902e263d1190c127bb3590768b971745fa), 필수 steps 3~19 SUCCESS, Resource 49 methods PASS, 선택 2 SKIPPED. 로컬 49/49 PASS, 최초 시험 입력 ERROR 정정 이력 보존. 다음 체크 4 estimate/observation 분리·P2.2/2.3 consumer contract·side-effect spies 및 변경 관련 회귀(마감 head exact CI 확인 후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED. [근거](plans/P2-resources/P2.1-resource-observation/CHECK-3-OWNERSHIP.md).

2026-12-20 최신: 체크 4 부분 A 소비자가 독립적으로 지정한 exact scope 관측 재검증, P1 estimate 구분, pressure_hint UNKNOWN 및 23 spy 부작용 방지 시험·좁은 CI selector 추가. 입력 head `83420d5704530e74da1e65d172172955cf2940a0`, CI 50504714398 SUCCESS. 로컬 49/49 unit + 7/7 contract PASS; 이번 head의 Linux CI 및 관련 회귀 확인 후 RO-01~08 정식 P9.1/2 이관/체크 4 수용. 공식 3/5, Draft 유지, 실제 GB10/P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](plans/P2-resources/P2.1-resource-observation/CHECK-4-CONSUMER-CONTRACT.md).

2026-12-20 최신: P2.1 체크 4 DONE, 4/5. 구현 head `5e4f134a4c9c4150f58b1756e323415f47803398`, tree `e915d91a5e0a4736b1cc2ca48db8db54f2e2236d`, [CI 50505266877](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505266877) SUCCESS, policy job 155837289238, 실제 checkout 53549117/tree exact. Resource 49 unit + 7 narrow contract PASS, 23 API spies 0 calls, 기존 관련 회귀 및 필수 steps 3~20 SUCCESS. RO-01~08 8 group/80 의미 변형(64/16) TEST_DEFERRED, P9 NOT_RUN. 다음 체크 5 최종 SOURCE_VERIFIED/TEST_DEFERRED·SA/PR review 및 통합 조건; 4/5 Draft, 마감 head CI 확인 후 재개. 전체 CPU SKIPPED_BY_POLICY, 실제 GB10 NOT_RUN, 운영 NOT_CERTIFIED. [이관 근거](plans/P2-resources/P2.1-resource-observation/TRANSFER-AND-CONSUMER-HANDOFF.md).

2026-12-20 최신: P2.1 5/5 DONE (SOURCE_VERIFIED + TEST_DEFERRED; PR #14 통합 확인 대기). 입력 `cdf24cd0d6a8466b87b42c7a87b015487e1e41ea`, [CI 50505591647](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505591647) SUCCESS, policy job 155838294277 실제 checkout f4272842/tree exact, 49 unit+7 contract PASS, 필수 steps 3~20 성공. 원본 blob/SA/권리/80 variant 이관 검토 완료. 최종 head exact CI 및 Git 통합 조건 충족 후 한국어 merge, develop CI 확인 후 P2.2 조건부 READY. P9 NOT_RUN/GB10 NOT_RUN/운영 NOT_CERTIFIED. [평가](plans/P2-resources/P2.1-resource-observation/FINAL-EVALUATION.md).

2026-12-20 실제 통합 및 다음 착수: P2.1 DONE 5/5 SOURCE_VERIFIED + TEST_DEFERRED, PR #14 MERGED, 최종 head `11103fbde4cdd0d4679eb43e19de8749244b03e1` / [PR CI 50505882244](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505882244) SUCCESS; develop `3037677434886a569dd64232cde22311cc80db23`, tree `f7ed02b42fe7fb5a11c5f05f3293d5254015d620`, [push CI 50505974144](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505974144) SUCCESS, policy job 155839490539 checkout exact, 필수 steps 3~20 및 Resource 49+7 methods PASS. Merge 부모 63c20c902e263d1190c127bb3590768b971745fa 및 11103fbde4cdd0d4679eb43e19de8749244b03e1. P9 NOT_RUN, 운영 NOT_CERTIFIED. P2.2 0/5 착수 준비, PR #15 Draft 확인, 첫 체크 1 미착수.

2026-12-20 체크 1 DONE(정적 입력·계승·권리·계약 대조), 1/5, PR #15 Draft. 입력 head `013acf94ea75217e4cc47fa4a7a6e773bf6f45ab`, [CI 50506212284](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50506212284) SUCCESS. 신규 코드/시험 NOT_RUN; 다음 체크 2 typed policy/profile/demand 및 checked arithmetic/lifetime/overlap 구현(본 문서 head exact CI 확인 후). P9 NOT_RUN, 운영 NOT_CERTIFIED.

2026-12-20 체크 2 부분 A 제출: 체크 1 head `e0d9aa433ed4e0bc41ec71d64839bd916a7e9902`, [CI 50507916535](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50507916535) SUCCESS. 새 immutable synthetic MemoryPolicy/ProfileKey 및 checked integer arithmetic, MP-01/02/08 일부 7/7 로컬 PASS, P2.1 관련 unit 49/49 + contract 7/7 PASS. 공식 1/5 유지, 부분 A exact CI 확인 후 component lifetime/overlap·demand bounds 구현. P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED. [근거](plans/P2-resources/P2.2-memory-policy/CHECK-2-ARITHMETIC-IDENTITY.md).

2026-12-28 GOV-03: [융합 수용 규약](workflow/PHASE-FUSION-ACCEPTANCE.md), [P1/P2 초기 재점검](audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md). 기존 P1/P2 소스 수용 DONE 및 PR 이력 보존; 융합 수용은 CHANGE_REQUIRED(정식 요구별 재평가 미완료). P3.1 #18 Draft / head b5bfe23836cee8c68bff5e0b6b0a07d1c522f7ac, CI 52183284187 SUCCESS, 선행 #17 통합. GOV-03 정책 산출물 DONE, PR 통합 별도. 영향을 받는 P3 구현 READY는 보완 책임·해소 조건 확인 이후; 실제 운영 NOT_CERTIFIED.
