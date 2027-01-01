# P1.5 세션 로그 01

입력 `SESSION-LOG.md` blob `94afb67ba0a2ae99a6308bfd32f1852f0b119eb4` L3–98 연속 구간. 상대 링크는 같은 디렉터리에 유지한다. 상태·CI 판정은 이동 전 원문 그대로다.

## 이동 원문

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


<!-- 이동 원문 종료 -->
