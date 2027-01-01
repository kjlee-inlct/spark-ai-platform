2027-01-02 P1.5 #22 Draft 1/5: 원본 `cache_dirs`, `served_snapshot`, `registry_snapshot` 검토 후 설치된 Lane cache의 Recipe 보유 metadata를 분리했다. 실제 `recipes_snapshot`에서 cache A/B와 UNKNOWN, 화면의 `lane model missing`을 시험해 관련 195/195 로컬 PASS. 초기 `f95c28c5`의 손상된 Cockpit blob CI 53166153742 필수 FAIL, 정정 제품 `a9b58d91312a915435e7f673bb42a8e79bff9940` CI 53166319384 필수 37/37 SUCCESS·선택 2 SKIPPED. 원격 byte 일치, 전체 파일 선택·byte identity/actual alias 미완료, 체크 2/3/4 [ ], P8/P9 실행 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-02 P1.5 #22 Draft 1/5: 복수 cache의 동일 repo/revision 존재 관측을 원본 Recipe 및 실제 Cockpit caller에서 순서 독립으로 정정. 첫 국소 실패는 빈 관리 repo 키 누락을 수정하여 재실행, 149/149 로컬 PASS. 제품 `facdeec64ebeff56da9eb5218397fe2bcc84556d` [CI 53158954963](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53158954963) 필수 37/37 SUCCESS·선택 2 SKIPPED. 문서 head CI 별도; 체크 2/3/4 [ ], 실제 모델 실행 P8/P9 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2026-12-31 P1.5 #22: 사용자 지시의 소유자 증명 생략을 체크 2 수용 경계로 기록(경로·byte/전체 source·운영 권한 유지). core의 bounded decimal string policy와 실제 native `mem_fraction` float 변환/조회 연결. Recipe 59/59·원본 50/50·Legacy 22/22 로컬 PASS, CI 대기. 체크 2/3/4 [ ]·1/5. [계획](../plans/P1-core/P1.5-native-fusion/implement_plan.md).

2026-12-31 P1.5 #22: 원본 .refs reader를 1 MiB·no-follow로 제한하고 공유 blob의 sidecar/가시 owner 그래프 일치만 별도 표시. 파일 이동 경합·누락 owner는 UNKNOWN, byte match와 독립. 관련 112/112·삭제 31/31 로컬 PASS, CI 대기. 체크 2/3/4 [ ]·1/5. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-31 P1.5 #22: 기존 선언에서 선택된 파일의 byte 검증을 명시적 streaming 함수로 추가. 자기 repo blob 및 허브 공유 blob 외 링크는 무읽기 UNKNOWN, 크기/해시 불일치는 mismatch. Cockpit caller와 관련 110/110 로컬 PASS, CI 대기. 전체 owner/manifest 및 체크 2/3/4 [ ]·1/5 유지. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-31 P1.5 #22 Draft 1/5: 입력 `91fc55ec8121770e997a0563d13f5a897b2ed7f8` CI 52855180798 SUCCESS. 원본 Hub Delete 비교가 이름·크기만으로 `identical` 처리하던 경계를 관측 hash/이름만 비교로 분리, 범위 밖 링크 무읽기 회귀. 관련 112/112·정책 10/10·경로 8/8 로컬 PASS, 제품 `03850e879fa1ab09c0a2ac63d1b3628113fcc802` [CI 52862147856](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52862147856) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도 확인. 전체 byte/owner/manifest·typed adapter/provider 미완료. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-31 P1.5 #22 Draft: 제품 `77a5ccbdf277bf77b0287041421f690e07f78f31` CI 52854523388 필수 37/37 SUCCESS·선택 2 SKIPPED. Registry reader 정정만으로 실제 Cockpit target이 UNKNOWN이 되지 않는 누락을 `missed/targets`와 실제 caller 회귀로 정정. 관련 100/100·정책 10/10·경로 8/8 로컬 PASS. byte identity/owner·typed adapter/provider 미완료, 체크 2/3/4 [ ]·1/5. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-31 P1.5 #22 Draft: 제품 head `ec6cf02cec0ec5b65c8ad3cdf2003caac9d60d5e` CI 52850742320 필수 37/37 SUCCESS·선택 2 SKIPPED. 선택 GGUF 변수의 무효 재할당 충돌을 원본 Registry reader/부정 회귀로 정정. 관련 로컬 99/99·정책 10/10·경로 8/8 PASS, 전체 CPU·GB10 NOT_RUN. 체크 2/3/4 [ ]·1/5, 전체 byte identity/owner·typed adapter/provider 미완료. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-31 P1.5 #22 Draft: 제품 head `6f3c750daf2e0fe4198c9668239ef1c3d4975790` [CI 52792448828](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52792448828) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

2026-12-31 P1.5 #22 Draft: R-01 installer 선택 GGUF 기대 pin을 실제 Registry target 조회에 미검증 상태로 연결. 첫 transcribe fixture 단독 ERROR는 실제 Registry Fetch fixture로 이동 후 3/3 PASS; 관련 120/120, 정책/경로 18/18 로컬 PASS, 신규 head CI 별도. 체크 2/3/4 [ ]·1/5, P2.5→P2.6→#18 보류. 직전 증거 cc27b897bba949b950c6295465888977c2e83bf3 CI 52776638738 필수 37/37 SUCCESS. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `8d8bb6b568f22f59847dab09505ffbe0ad8f95f3` [CI 52775897456](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52775897456) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

2026-12-30 P1.5 #22 Draft: 선택 외부 index symlink의 JSON 사전 읽기 차단, 원본 Registry/실제 Cockpit 소비를 함께 정정. Spy 2/2·Registry/Fetch 98/98·정책/경로 18/18 로컬 PASS, 신규 head CI 별도. 체크 2/3/4 [ ]·1/5, P2.5→P2.6→#18 보류. 직전 증거 a2dc7492c275373571f5378c9606a4b14a5c7081 CI 52769495323 필수 37/37 SUCCESS. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `501a40cc9b2d8c1c207779b1b4da3e3f3ff71063` [CI 52768805218](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52768805218) 필수 37/37 SUCCESS(Engine 소비 경계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

2026-12-30 P1.5 #22 Draft: 실제 SGLang `/v1/loads`의 pool 토큰 총량/사용량 경계 정정. HTTP 7종 부정 경로·정상 route 6/6, collector/metrics 187/187·기타 family 53/53·정책/경로 18/18 로컬 PASS, 신규 head CI 별도. 체크 2/3/4 [ ]·P1.5 1/5, P2.5→P2.6→#18 보류. 직전 증거 e7bcd5d135d61eee52d736f861f12245347984fb CI 52758033976 필수 37/37 SUCCESS. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `ffc55a028f6ce28a4ee0a22db7b9f1686dcef826` [CI 52757359326](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52757359326) 필수 37/37 SUCCESS(원본 Engine/Cockpit 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ], P1.5 1/5 유지.

2026-12-30 P1.5 #22 Draft: R-01 SGLang 실제 `/v1/loads` HTTP 응답의 누락·타입 변환을 UNKNOWN 경계로 전달. Engine route 5/5, Cockpit/metrics 186/186·기타 family 53/53 및 정책/경로 18/18 로컬 PASS; 신규 head CI 별도. 체크 2/3/4 [ ]·1/5 유지, P2.5→P2.6→#18 보류. 직전 증거 head a91b87a94b097bc5c2df2b3ae5e8999af49121f3 CI 52724246567 필수 37/37 SUCCESS. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `54dd842aa18ad2d9a6293c2d62b3b77d2fd58b29` [CI 52723577733](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52723577733) 필수 37/37 SUCCESS(Engine 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; P1.5 체크 2/3/4 [ ]·1/5 유지.

2026-12-30 P1.5 #22 Draft 1/5: 원본 llama.cpp·TensorFold 실제 load 필수 요청 gauge 검증, 빈·무효 HTTP 응답 UNKNOWN. 통합 53/53(2회), metrics/collector 185/185 로컬 PASS. 첫 묶음 53/53 출력의 백그라운드 lock 선해제 예외는 transcribe 시험 fixture 정정 후 재실행에서 사라짐. 신규 head CI 별도, 체크 2/3/4 [ ], P2.5/P2.6/#18 의존 구현 보류. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22: Engine 빈 load 제품 head `fcf0674f1a962c0c6fef6efda1176281f6c5e869` [CI 52690390305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52690390305) policy 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도, 체크 2/3/4 [ ]·1/5. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft 1/5: `collect_engine_fast`의 빈/무효 load로 인한 healthy 잔존을 수정, 실제 collector 132/132·family 69/69 로컬 PASS. R-01 gguf/ckpt-fetch pin은 부분 artifact에만 적용되므로 전체 byte identity 미완료. 새 CI 대기, 체크 2/3/4 [ ], P2.5→P2.6→#18 영향 구현 보류. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22: index 지명 shard 제품 head `7c19452d02e179fac6f3d22e6e4a79044856e0cd` [CI 52671442463](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52671442463) 필수 37/37 SUCCESS·선택 2 SKIPPED. 국소 FAIL 두 번 정정 기록은 [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). 본 증거 head CI 별도; byte owner/manifest/actual alias 미완료, 1/5.

2026-12-30 P1.5 #22 Draft 1/5: index가 지명한 shard.bin 외부 symlink의 Registry/Cockpit 완료 오판을 정정. 첫 target 판정 1 FAIL 및 strict unreadable scan 1 FAIL 후 수정, 관련 96/96·checkpoint 8/8·Legacy 22/22·정책/경로/인벤토리 PASS. 신규 head CI 대기; byte owner/manifest·actual alias/typed adapter 미완료. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22: 선택 링크 제품 head `4ff57170f3c43f22f939192a568edb043f1e985c` [CI 52669673395](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52669673395) policy 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도, byte owner/manifest·typed adapter/actual alias 미완료, 체크 2/3/4 [ ], P1.5 1/5.

2026-12-30 P1.5 #22 Draft 1/5: 실제 served_snapshot의 외부 weight/index symlink 완료 오판을 UNKNOWN으로 정정. 선택 파티션·전체 repo relocation 회귀 및 Registry/Fetch 94/94, 정책/경로/인벤토리 PASS. 새 head CI 확인 필요; byte owner/manifest·typed adapter/actual alias 미완료. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22: 후속 제품 head `fddcff21685eae9ebf49cf169538b24047ea67ee` [CI 52627828080](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52627828080) 필수 37/37 SUCCESS·선택 2 SKIPPED. 증거 head CI 별도, 체크 2/3/4 [ ]·1/5. GPU/운영 NOT_RUN.

2026-12-30 P1.5 #22: 제품 head `ebf020f26b0562f8277c9a80b30514b23c51dce8` [CI 52626871768](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52626871768) 필수 37/37 SUCCESS, 선택 2 SKIPPED. 이후 R-01 vLLM load의 필수 gauge 누락을 UNKNOWN으로 격리, 관련 8/8·30/30 로컬 PASS, 새 head CI 대기. 체크 2/3/4 [ ]·1/5, GPU/운영 NOT_RUN.

2026-12-30 P1.5 #22 Draft 1/5: R-01 vLLM metrics parser의 비유한/음수·분수 count/KV 사용률 오류를 실제 load의 실패 경계로 전달. Engine/Cockpit 7/7, Kolibri/Nemotron 29/29 로컬 PASS, 신규 CI 대기. 체크 2/3/4 [ ], P2.5/P2.6/#18 영향 READY 보류. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22: 제품 head `533d7c846ca93210ca59044dc80833b68b2e382b` [CI 52615810288](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52615810288) 필수 37/37 SUCCESS·선택 2 SKIPPED. 체크 2/3/4 [ ], 전체 1/5. 이 증거 문서 head CI 별도 확인, GB10/전체 CPU NOT_RUN.

2026-12-30 P1.5 #22 Draft 1/5: R-01 HF weight/index 링크의 자기 repo blob 경유 범위를 원본 Registry와 Cockpit UNKNOWN 소비에 연결. 공유 blob 정상 경로 유지. Registry 75/75·Recipe 49/49·Cockpit 4/4 로컬 PASS, 경량 CI 신규 head 확인 필요. byte hash/owner/actual alias 미연결, 체크 2/3/4 [ ], P2.5/P2.6/#18 영향 READY 보류. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-29 P1.5 #22 Draft 1/5: 입력 head 25ce12c97eb33fd388542b133af97bd35092620a CI 52438256091 37/37 SUCCESS. 원본 `dashboard/cockpit.py::engine_table`의 `_engine_inputs()` 예외 시 행 누락을 UNKNOWN 두 필드로 정정, 실제 `collect_engine_table` 관련 5 methods 로컬 PASS. 기존 경량 CI 단계에 회귀 추가. 새 head CI 대기; 전체 CPU/GB10 NOT_RUN, P1.5 체크 2/3/4 [ ], P2.5/P2.6 및 P3.1 영향 READY 보류.

# Durable session log — 인덱스

2026-12-30 P1.5 #22: 제품 head `8f8b09c4c9506259d9a5e035da027cab9f23685b` [CI 52558235471](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52558235471) policy 필수 37/37 SUCCESS(원본 Registry 단계 포함), 선택 2 SKIPPED. byte manifest/owner/actual alias 미완료, P1.5 체크 2/3/4 [ ]·1/5. 본 증거 head CI 별도 확인.

2026-12-30 P1.5 #22: 입력 head 15a54d875b5a636c840624a8edf434333a9abe3f CI 52504174851 필수 37/37 SUCCESS. R-01 Registry index shard relative 경계/입력 1 MiB/오류 격리, Registry 73/73·Cockpit 국소 11/11 로컬 PASS. 새 head CI 대기, 전체 byte manifest/actual alias 미연결, 체크 2/3/4 [ ], 1/5. GB10/전체 CPU NOT_RUN.

2026-12-29 P1.5 #22: 정정 head `fe7d2c815b47924f03930b3397ae2e4dd83f9cab` [CI 52503493745](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503493745) policy 필수 37/37 SUCCESS(원본 Recipe 및 Legacy source pin 단계 포함), 선택 history/probe 2 SKIPPED. 직전 52503137874 FAIL 이력 유지. 전체 CPU/GB10/운영 NOT_RUN; native 파일 오류 격리 부분 검증만, P1.5 체크 2/3/4 [ ] 및 1/5 유지. 이 증거 문서 head CI 별도 확인.

2026-12-29 P1.5 #22: 제출 head `cc889e6790a4bd791338b4a213d033bf512ef7e2` [CI 52503137874](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503137874) 필수 FAIL: Legacy Lane 선언 호환 단계의 `test_reference_blobs`가 변경된 `dashboard/recipes.py`의 이전 current blob `5a331f41b24a5b44489d6e096993d2eeb970b14b`를 기대했다. 원본 역사 blob `8b76892e26c1f36a56c33ddb992df54b184cc5cb`은 보존하고, current exact pin만 실제 새 blob `87b42719d78d93d93dda550a242fdfd7e08d43e2`로 갱신. 정책/fixture를 제거하거나 실패를 PASS로 재분류하지 않는다. 정정 후 Legacy 44/44, Recipe 48/48 로컬 PASS; 새 head CI 별도 확인.
실기/전체 CPU NOT_RUN.

2026-12-29 P1.5 #22: 입력 head c8043a237f4c7237def2455d12fcfbe8c479ae00 CI 52487945996 필수 37/37 SUCCESS. 원본 custom Recipe read 제한/깊이·UTF-8 오류 격리와 drafter bool 거부, 실제 Cockpit 48/48 로컬 PASS. 첫 13건 중 깊이 1 FAIL 후 사전 검사로 정정·재실행 PASS. 새 head CI 대기; 체크 2/3/4 [ ], 1/5, GB10/전체 CPU NOT_RUN.

2026-12-29 P1.5 #22 Engine UNKNOWN 제품 패치 head `3df35d59326c6e969af2f989d0da08c18e35e1d2` [CI 52443532900](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52443532900) 필수 policy 37/37 SUCCESS, 선택 2 SKIPPED. 실제 Cockpit collector 회귀 포함. 체크 2/3/4 [ ] 및 전체 1/5, P2.5/P2.6/#18 영향 READY 보류. 이 검증 기록의 head CI 별도.



2026-12-29 P1.5 #22: 초기 Engine 시험 구문 FAIL CI 52437529020 정정, head 0cb858218e786af6232429b0957fa547de772246 [CI 52437752974](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52437752974) 필수 37/37 SUCCESS, 선택 2 SKIPPED. 체크 3 부분 검증, 전체 1/5; 증거 문서 head CI 별도.


2026-12-29 P1.5 #22 CI 52437529020 FAIL: 신규 Cockpit 시험 줄 연장 구문 오류. 코드/시험 정정 후 신규 head 필수 CI를 다시 확인한다. FAIL 이력은 [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md)에 보존.


2026-12-29 P1.5 #22: 원본 `engines.py::runs_pin`의 digest substring 판정을 정확 image ref 비교로 보완, `cockpit.py::engine_table` 제품 caller 관련 회귀 포함. 이전 문서 head db5ec63e4c39bee152ed1b78e68c2bac602b340a CI 52426289401 36/36 SUCCESS, 신규 head CI 별도. P1.5 1/5, 체크 2/3 미완료, P9/GB10 NOT_RUN.


2026-12-29 P1.5 #22: Cockpit 제품 caller head 9bac78904d84164bf12e341eeb5a8aef5e41fcff [CI 52425859979](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52425859979) 필수 36/36 SUCCESS, 선택 2 SKIPPED. 실제 snapshot strict JSON·정상 float 시험 포함. 체크 2와 전체 1/5 유지, manifest/alias/engine health/metrics 미완료. 신규 증거 head CI 별도, P9/GB10 NOT_RUN.


2026-12-29 P1.5 #22 체크 2 부분: `recipes_snapshot`의 invalid custom/builtin 응답 경계 수정과 실제 Cockpit caller의 strict JSON 회귀를 추가. 이전 head ff7f2be91d511f0d28d0b140918c133439aac5bc CI 52425081193 필수 36/36 SUCCESS; 이번 head CI 별도. 1/5 Draft, 전체 manifest/actual alias/Engine-Lane 연결 미완료, P9/GB10 NOT_RUN.


2026-12-29 P1.5 #22: 숫자 경계 head 54047efc87f030a8df7d0e507aca727e7f87881f [CI 52424568824](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52424568824) 필수 36/36 SUCCESS·선택 2 SKIPPED. 원본 ckpt-fetch/GGUF/PLE read/write 및 subset 범위 확인을 체크 2에 축적. manifest/actual alias 미완료, 1/5 Draft 유지, 문서 head CI 별도. P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-29 P1.5 #22 체크 2 부분: 원본 `dashboard/recipes.py`의 숫자 flag 검증을 강화하고 기존 `dashboard/tests/test_recipes.py`의 필수 CI 선택 class에 실패·기본값 회귀를 추가했다. 이전 head a629c464a4960ff357e741b7ebb6e741d97a44b2 CI 52423670418 SUCCESS; 이번 변경 head CI 별도 확인. 체크 2 identity 입력과 manifest·actual alias 미완료, 전체 1/5, #22 Draft 유지. 로컬/P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED.


최신 재개는 [CURRENT](CURRENT.md). GOV-04 [감사](../audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md), GOV-05 [후속 계획](../plans/GOV-05-p1-p2-fusion-review/implement_plan.md). 현재 활성 #18의 제품 로그는 [고정 원격 로그](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ed8fe57bbc6fa4ee6d6205084402b23911e89ca/docs/spark-ai-platform/workflow/SESSION-LOG-P3.1-01.md) (draft 브랜치, 통합 미완료). 아래 입력 develop 관측은 날짜별 역사이며 최신 상태가 아니다.

상태 ACTIVE. [CURRENT](CURRENT.md), [문서 규약](DOCUMENTATION-STANDARD.md). 기존 기록은 변경하지 않고 Task별 상세 로그에 누적한다.

활성 로그: [P2.4-01](SESSION-LOG-P2.4-01.md) — P2.4 DONE 5/5 SOURCE_VERIFIED + TEST_DEFERRED (source 범위), 이관 exact CI 52053851795 SUCCESS(36/36), 39/235(147 TEST_DEFERRED/88 BLOCKED, P9 NOT_RUN), P3 계획 보강 완료. PR #17 최종 head CI/통합/develop CI 및 P3.1 첫 source review gate 대기. P2.3 DONE 5/5 원본 패치 한정, PR #16 MERGED, develop b902f06b606470790baea89dfb098b1800a8e927 / CI 52050621953 SUCCESS. P2.2 HOLD/PS·RL 48 BLOCKED 유지. 이전 [P2.3-01](SESSION-LOG-P2.3-01.md). 이전 [P2.2-02](SESSION-LOG-P2.2-02.md) — P2.2 5/5 소스 수용 및 PR #15 통합 확인 대기, P1~P2.2 누적 패치 재점검, SR-04-A/B 원본 최소 패치 44/44 및 CI SUCCESS, SR-04-C 38/38·CI SUCCESS, SR-04-D/E 6+361 PASS·CI SUCCESS, 체크 4 원본 범위 DONE, D1~D5 HOLD, 체크 5 A MP 10/63 이관 원장 제출(30 TEST_DEFERRED/33 BLOCKED), 입력 CI 50687673051 SUCCESS, [최종 평가](../plans/P2-resources/P2.2-memory-policy/FINAL-EVALUATION.md), 최종 head CI/통합 잔여. 이전 로그: [P2.2-01](SESSION-LOG-P2.2-01.md), [P2.1-01](SESSION-LOG-P2.1-01.md), [P1.4-01](SESSION-LOG-P1.4-01.md), [P1.3-01](SESSION-LOG-P1.3-01.md), [P1.2-02](SESSION-LOG-P1.2-02.md), [P1.2-01](SESSION-LOG-P1.2-01.md), [P1.1-01](SESSION-LOG-P1.1-01.md), [P0.8-05](SESSION-LOG-P0.8-05.md), [P0.8-04](SESSION-LOG-P0.8-04.md), [P0.8-03](SESSION-LOG-P0.8-03.md), [P0.8-02](SESSION-LOG-P0.8-02.md), [P0.8-01](SESSION-LOG-P0.8-01.md), [P0.7-01](SESSION-LOG-P0.7-01.md).

P1/P1.4 DONE 4/4·6/6 SOURCE_VERIFIED + TEST_DEFERRED, PR #13 MERGED, 최종 head `3dabd44f1915f3802c4427c09845b5f2086f40b9` / [PR CI 50480457305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480457305) SUCCESS; develop `63c20c902e263d1190c127bb3590768b971745fa`, tree `cd740e817e6c65edf1fd340e0e1644928c4f2f43`, [push CI 50480555464](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480555464) SUCCESS, policy job 155761491853. 실제 checkout/tree/base exact; 필수 검사·31 integration methods·HARNESS CLI 2/2 (4 assertions, 12 spy/0 attempts) SUCCESS. P2.1 READY/IN_PROGRESS 0/5, 신규 구현·관측·시험 NOT_RUN; P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [전환](../plans/P2-resources/P1-TO-P2-READINESS.md), [착수](../plans/P2-resources/P2.1-resource-observation/START-READINESS.md).

[이전 P1 종료 시 인덱스 전체 원문](SESSION-LOG-HISTORY-P1-FINAL.md) (입력 63c20c902e263d1190c127bb3590768b971745fa, 동일 디렉터리 exact 보존). 이후 상세 기록은 활성 Task 로그에 추가.

2026-12-19 PR #14 Draft 실제 생성, 최초 착수 head `8a671cc29f699e11e4637ae30b0aacc9cd346465`, tree `1009956dc085fe975c1ed579eacb3a876d8799ec`, 17/17 Markdown 원격 내용 exact, 선행 원문 5/5 blob exact, ahead 1/behind 0. [최초 착수 CI 50480838151](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480838151) SUCCESS, policy job 155762342250, 실제 checkout/tree exact 및 필수 steps, HARNESS CLI 2/2 PASS. 0/5 준비 상태 유지; 최신 head의 필수 CI 확인 후 체크 1 착수.

2026-12-19 최신: P2.1 체크 1 DONE(정적 입력 검토), 1/5, PR #14 Draft. 입력 head `c44dac25e78e890cfeb86a728b7f71da36aad8eb`, CI 50480912118 SUCCESS; 체크 2 typed fields/bounded parser/synthetic reader 한정 READY(이번 문서 head exact CI 확인 후). 신규 P2 코드/시험 NOT_RUN, P9 NOT_RUN, 운영 NOT_CERTIFIED. [활성 상세 로그](SESSION-LOG-P2.1-01.md).

2026-12-19 최신: P2.1 체크 2 DONE(typed source fields/units·bounded parser/scope·scripted synthetic reader 범위), 2/5, PR #14 Draft. 구현 head `2c75dd1d3ac2c77ae7498f812126220821ce61e1`, tree `a350297a81b469c9bc8c9492220719435c95e04c`, [CI 50497628429](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50497628429) SUCCESS; policy job 155813693835 실제 checkout a7fa5b15(merge 2c75dd1d3ac2c77ae7498f812126220821ce61e1 into develop), 필수 steps 3~19 SUCCESS, resource 29 methods PASS, 선택 2 SKIPPED. 로컬 29/29 PASS, 최초 fixture ERROR 및 정정 이력 보존. 다음 체크 3 freshness/collection/swap delta 및 exact identity join·protected external 한정 READY(마감 head exact CI 이후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. [활성 상세 로그](SESSION-LOG-P2.1-01.md).

2026-12-20 최신: P2.1 체크 3 DONE(합성 freshness/collection·swap delta·GPU exact identity join 및 external/unknown 보호), 3/5, PR #14 Draft. 구현 head `acf538611ec46e25ade0dad9eafa0c891b76ef9f`, tree `d78a32945b90af203f7be7aa092752bc6a8e0edd`, [CI 50504456830](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50504456830) SUCCESS; policy job 155834770935 실제 checkout 543bdc84(merge acf538611ec46e25ade0dad9eafa0c891b76ef9f into develop 63c20c902e263d1190c127bb3590768b971745fa), 필수 steps 3~19 SUCCESS, Resource 49 methods PASS, 선택 2 SKIPPED. 로컬 49/49 PASS, 최초 시험 입력 ERROR 정정 이력 보존. 다음 체크 4 estimate/observation 분리·P2.2/2.3 consumer contract·side-effect spies 및 변경 관련 회귀(마감 head exact CI 확인 후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED. [근거](../plans/P2-resources/P2.1-resource-observation/CHECK-3-OWNERSHIP.md).

2026-12-20 최신: P2.1 체크 4 DONE, 4/5. 구현 head `5e4f134a4c9c4150f58b1756e323415f47803398`, tree `e915d91a5e0a4736b1cc2ca48db8db54f2e2236d`, [CI 50505266877](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505266877) SUCCESS, policy job 155837289238, 실제 checkout 53549117/tree exact. Resource 49 unit + 7 narrow contract PASS, 23 API spies 0 calls, 기존 관련 회귀 및 필수 steps 3~20 SUCCESS. RO-01~08 8 group/80 의미 변형(64/16) TEST_DEFERRED, P9 NOT_RUN. 다음 체크 5 최종 SOURCE_VERIFIED/TEST_DEFERRED·SA/PR review 및 통합 조건; 4/5 Draft, 마감 head CI 확인 후 재개. 전체 CPU SKIPPED_BY_POLICY, 실제 GB10 NOT_RUN, 운영 NOT_CERTIFIED. [이관 근거](../plans/P2-resources/P2.1-resource-observation/TRANSFER-AND-CONSUMER-HANDOFF.md).

2026-12-20 최신: P2.1 5/5 DONE (SOURCE_VERIFIED + TEST_DEFERRED; PR #14 통합 확인 대기). 입력 `cdf24cd0d6a8466b87b42c7a87b015487e1e41ea`, [CI 50505591647](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505591647) SUCCESS, policy job 155838294277 실제 checkout f4272842/tree exact, 49 unit+7 contract PASS, 필수 steps 3~20 성공. 원본 blob/SA/권리/80 variant 이관 검토 완료. 최종 head exact CI 및 Git 통합 조건 충족 후 한국어 merge, develop CI 확인 후 P2.2 조건부 READY. P9 NOT_RUN/GB10 NOT_RUN/운영 NOT_CERTIFIED. [평가](../plans/P2-resources/P2.1-resource-observation/FINAL-EVALUATION.md).

2026-12-20 실제 통합 및 다음 착수: P2.1 DONE 5/5 SOURCE_VERIFIED + TEST_DEFERRED, PR #14 MERGED, 최종 head `11103fbde4cdd0d4679eb43e19de8749244b03e1` / [PR CI 50505882244](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505882244) SUCCESS; develop `3037677434886a569dd64232cde22311cc80db23`, tree `f7ed02b42fe7fb5a11c5f05f3293d5254015d620`, [push CI 50505974144](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50505974144) SUCCESS, policy job 155839490539 checkout exact, 필수 steps 3~20 및 Resource 49+7 methods PASS. Merge 부모 63c20c902e263d1190c127bb3590768b971745fa 및 11103fbde4cdd0d4679eb43e19de8749244b03e1. P9 NOT_RUN, 운영 NOT_CERTIFIED. P2.2 0/5 착수 준비, PR #15 Draft 확인, 첫 체크 1 미착수.

2026-12-20 체크 1 DONE(정적 입력·계승·권리·계약 대조), 1/5, PR #15 Draft. 입력 head `013acf94ea75217e4cc47fa4a7a6e773bf6f45ab`, [CI 50506212284](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50506212284) SUCCESS. 신규 코드/시험 NOT_RUN; 다음 체크 2 typed policy/profile/demand 및 checked arithmetic/lifetime/overlap 구현(본 문서 head exact CI 확인 후). P9 NOT_RUN, 운영 NOT_CERTIFIED. [근거](../plans/P2-resources/P2.2-memory-policy/CHECK-1-INPUT-REVIEW.md).

2026-12-20 체크 2 부분 A 제출: 체크 1 head `e0d9aa433ed4e0bc41ec71d64839bd916a7e9902`, [CI 50507916535](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50507916535) SUCCESS. 새 immutable synthetic MemoryPolicy/ProfileKey 및 checked integer arithmetic, MP-01/02/08 일부 7/7 로컬 PASS, P2.1 관련 unit 49/49 + contract 7/7 PASS. 공식 1/5 유지, 부분 A exact CI 확인 후 component lifetime/overlap·demand bounds 구현. P9/GB10 NOT_RUN, 운영 NOT_CERTIFIED. [근거](../plans/P2-resources/P2.2-memory-policy/CHECK-2-ARITHMETIC-IDENTITY.md).

2026-12-28 GOV-03: 사용자 지시로 [정책 및 수용 기준](PHASE-FUSION-ACCEPTANCE.md)과 [P1/P2 초기 재점검](../audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md)을 기존 비전/게이트/Task·계획에 연결. [정정 계획](../plans/GOV-03-phase-fusion-acceptance/implement_plan.md). develop 4fb10dc7a777b7f33892d9266e8a72e372459cd5 및 #18 Draft b5bfe23836cee8c68bff5e0b6b0a07d1c522f7ac / CI 52183284187 SUCCESS 확인. GOV-03은 정책 정정 전용, P1/P2 정식 요구별 재평가 미완료·융합 CHANGE_REQUIRED. 원격 정정 PR CI/통합 및 #18 동기화 별도. SOURCE_ONLY.

2026-12-28 GOV-04 #20 실제 통합 및 GOV-05 착수 준비: [입력 근거](../plans/GOV-05-p1-p2-fusion-review/implement_plan.md). PR CI 52196901606 및 develop d0b1391aabd830c91482d37587d340a46cd484ad push CI 52197308187 SUCCESS(각 36/36). #18 동기화 head 7014ca380554204f58bda04f7de2fe9f996a36a3, Draft/base 일치, CI 52197492978 SUCCESS(36/36). 기존 P1/P2 source DONE / 융합 CHANGE_REQUIRED, P3.1 1/5 유지. GOV-05 0/5 계획 준비, 원래 P0.8 #9 merge 및 원 계획 고정; 실제 요구별 평가 미착수.

2026-12-28 GOV-05 체크 1: P0.8 #9 merge의 P1/P2 원 상위·8 child, RC/EA/LG 29·RO/MP/PS/RL/RA 39 시험 그룹과 F 기능 due/NOT_DUE, R-01/02/03 고정 pin·blob/권리 및 후속 변경 이력을 [원장](../plans/GOV-05-p1-p2-fusion-review/CHECK-1-ORIGINAL-REQUIREMENTS.md)에 기록. #21 입력 head 8004696c0010eeddbcea52ac4ec8aa592e49d2c9, CI 52197944080 SUCCESS 36/36. 제품 caller/기능 판정은 체크 2·3 미완료, 융합 CHANGE_REQUIRED. 신규 head CI 별도 확인, 다음 P1 요구별 실제 코드·시험·caller 평가. SOURCE_ONLY, 실제 GB10/P9 NOT_RUN, 운영 NOT_CERTIFIED.

2026-12-28 GOV-05 체크 2: [P1 due 평가](../plans/GOV-05-p1-p2-fusion-review/CHECK-2-P1-PRODUCT-CALLERS.md). 체크 1 head 1191414107a7d2a0884511d2a3077c2d4678e0c3, CI 52203281236 SUCCESS(policy, 선택 2 SKIPPED). Develop의 native 진입 7개 파일과 신규 contract/provider/fixture 및 R-02 고정 함수·시험을 조회; R-03 공개 고정 원문 404, G7 유지. P1.1~1.3 실제 제품 연결 CHANGE_REQUIRED, P1.4 기존 test-only source asset 수용 유지. 신규 시험 NOT_RUN; 이번 문서 head CI 별도. 다음 P2 네 행 및 39/235 원장, D1~D5/PS·RL 재평가.

2026-12-28 GOV-05 체크 3: [P2 due 평가](../plans/GOV-05-p1-p2-fusion-review/CHECK-3-P2-PRODUCT-CALLERS.md). R-01 실제 boxmem/preflight/ATS/PLE/registry, 신규 합성 RO/MP 및 R-02 고정 hostinfo/vitals/oomguard를 직접 읽고 기존 P2 source/이관 평가와 대조. P2.1~2.3 due 기능 CHANGE_REQUIRED·일부 BLOCKED, P2.4 시험 자산 source 수용 유지, 39/235(147 TEST_DEFERRED/88 BLOCKED), D1~D5 HOLD/G7 유지. 체크 2 head 5a27370d102d243bdf5b76728af2253240c24b4d CI 52203693645 관측 시 IN_PROGRESS; 정확 상태 재확인. 이번 문서 head CI 별도. 다음 9축·정정 책임, SOURCE_ONLY/P9 NOT_RUN.

2026-12-28 GOV-05 체크 4: [8 child·9축 정식 판정](../plans/GOV-05-p1-p2-fusion-review/CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md): 6 제품 due CHANGE_REQUIRED·부분 BLOCKED, 2 test asset source 수용만. P1/P2 융합 CHANGE_REQUIRED. P1.5/P2.5/P2.6 TODO 계획/branch 예약을 task/map에 등록, branch/PR 미생성. 체크 2 CI 52203693645 SUCCESS, 체크 3 CI 최신 확인 필요. 다음 #18 P3.1 선행 게이트/2-G 독립 검토와 본 PR 완결, 새 head CI. 신규 제품·GB10 시험 NOT_RUN, SOURCE_ONLY.

2026-12-28 GOV-05 체크 5: [P3 인계](../plans/GOV-05-p1-p2-fusion-review/CHECK-5-P3-HANDOFF.md), #18 head/base/CI 재조회, 독립 2-G 가능/영향 제품 READY 보류. 5/5 문서 산출물, #21 최종 CI/통합 별도 확인. 체크 3 CI 52204095596 SUCCESS, 체크 4 CI 최신 확인 필요. P1.5/P2.5/P2.6 예약, 신규 시험 NOT_RUN.

2026-12-28 GOV-05 CI 결함 정정: 체크 4 head efb102494016783f293349429e00e037f0de4b29 CI 52235128689 및 체크 5 head 10f3ebe6b55a2a59cc201aae0f49a9ebd126dfd9 CI 52235360086의 필수 '문서 및 경로 일관성' FAIL. 원인은 task.md 신규 P1.5 의존성을 Task ID가 아닌 `GOV-05 통합`으로 기록한 것. `GOV-05`로 바로잡음. 최종 head CI 재검증 전 PASS 금지.

2026-12-28 P1.5 착수: GOV-05 #21 MERGED(develop 7392e2b26fab86177f0054b290cc093ee76ecbee, PR CI 52235490316/push 52235839164 SUCCESS). #18 Draft 독립 source review만 계속 허용, P1.5→P2.5→P2.6이 P3 의존 구현의 선행. 예외적으로 차단 해소용 P1.5 branch를 병행 생성, 동일 파일/권한 충돌 사전 검토. [첫 native reader 패치](../plans/P1-core/P1.5-native-fusion/CHECK-1-NATIVE-READER.md)와 회귀/CI step 제출, 0/5 유지. 이번 head CI/local 시험 별도, 실제 GB10 NOT_RUN.

2026-12-28 P1.5 첫 head 93c2793b741f84b716ca8114e43708c4d92bab5c CI 52237984386 policy FAIL: `task.md`의 상태 칸 `IN_PROGRESS 0/5`가 정확한 Task 상태 토큰이 아님. 상태를 `IN_PROGRESS`로 정정하고 0/5는 설명으로 이동. 새 head CI 확인 전 변경 관련 시험 PASS 금지.

2026-12-28 P1.5 head afb2cc20a1815a0f3c732ee323c3f176fe89063a CI 52238107203 필수 Legacy 선언 시험 FAIL: 현재 native reader blob이 변경되었는데 예상값이 이전 것. 원본 pin 이력 유지, 현재 소스 기대값만 9648bbbd4df1e2070b6a5506820b2f0a74b58167로 정정. 새 head CI 확인.

2026-12-28 P1.5 첫 제품 패치 검증: head afbf50ad75a45a71f0cfa80e2b597b9af571d719 CI 52238364335 policy 필수 36/36 SUCCESS, 선택 2 SKIPPED. Native Recipe/Legacy 선언/Provider 관련 step 성공. #22 Draft, 전체 0/5; RC/EA/LG 실제 제품 연결은 미완료. 새 문서 head CI 별도. 로컬/GB10 NOT_RUN.

2026-12-29 P1.5 체크 1 완료: native recipe, cockpit 실제 caller 및 engines/Lane native 경계와 신규 pure 계약의 형식·권리 차이를 기록. head 834c4dfcb7813c600562f2b7eee6b05b97333348 CI 52239135780 필수 36/36 SUCCESS. 1/5, 다음 체크 2 실제 recipe/manifest/identity read-only 연결; P2.5/P2.6/P3 READY 보류. 본 문서 head CI 별도.

2026-12-29 P1.5 체크 2 부분: [native identity 입력 경계](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md) 기록. 실제 Reader/engine-inputs fingerprint/registry cache presence와 계약 manifest/float 차이를 분리, synthetic fixture의 실제 alias 승격 금지. 1/5 유지, 제품 identity 아직 BLOCKED. 신규 코드/시험 없음, 문서 head CI 별도.
