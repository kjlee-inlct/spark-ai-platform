# P1.5 CURRENT 이력 1/3 — 원문 보존

상태: HISTORICAL / SOURCE_ONLY. P1.5 #22의 과거 관측이며 최신 재개 위치는 [CURRENT](CURRENT.md)이다. 분할 입력 CURRENT blob `6e1771fd4507b71bc4571859fc7464897ee43768`, L7–78. 같은 디렉터리의 상대 링크와 FAIL/NOT_RUN/보류 원문을 보존한다.

## 이동 원문

2026-12-31 P1.5 #22 Draft 1/5: Hub revision 응답의 모든 파일·크기·digest 종류를 `source_listing`으로 읽기 전용 노출. 원격 전용 파일과 Git SHA1은 SHA256 검증과 분리. Cockpit/Registry Delete 68/68 로컬 PASS, 새 CI 대기. native 복수 구성요소 전체 선택·bytes/alias 미완료, 체크 2/3/4 [ ]. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2026-12-31 P1.5 #22 Draft 1/5: Hub 파일 목록의 누락·중복·무효 경로/크기를 원본 Cockpit Delete 출처 조회에서 오류로 격리. 관련 67/67·정책 10/10·경로 8/8 로컬 PASS, 신규 head CI 대기. API 목록 전체성·artifact bytes/alias는 미완료, 체크 2/3/4 [ ]. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2026-12-31 P1.5 #22 Draft 1/5: 선택 pin byte reader의 전체 선언 선검증으로 무효 후속 pin의 부분 관측과 읽기를 차단. 관련 113/113·정책 10/10·경로 8/8 로컬 PASS, 신규 head CI 대기. 직전 제품 head `4d848a97e00e8c4178d9c92c9a1a28862ee3fd03` CI 52903478785 필수 37/37 SUCCESS·선택 2 SKIPPED. 전체 artifact/source·actual alias·typed adapter 미완료, 체크 2/3/4 [ ]. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2026-12-31 P1.5 #22 Draft 1/5: 사용자 결정으로 HF blob owner 증명은 체크 2 필수에서 제외(선택 관측 유지). 원본 float `mem_fraction`의 왕복 십진 문자열을 신뢰된 정책 범위로 검증하는 계약과 Cockpit 읽기 응답을 연결. Recipe 단위 59/59·원본 50/50·Legacy 22/22 로컬 PASS, 신규 CI 대기. 완전한 artifact/source 범위와 actual alias·typed adapter는 미완료, 체크 2/3/4 [ ]·P2.5→P2.6→#18 보류. [계획](../plans/P1-core/P1.5-native-fusion/implement_plan.md).

2026-12-31 P1.5 #22 Draft 1/5: 선택 blob byte 관측에 공유 저장소 `.refs`와 현재 보이는 owner 링크 비교를 추가. 일치하면 `owner_refs=consistent`, 누락·불일치·이동은 UNKNOWN. 관련 112/112·삭제 31/31·정책 10/10·경로 8/8 로컬 PASS, 새 CI 대기. 전체 artifact/신뢰된 owner·float/alias는 미완료, 체크 2/3/4 [ ]·P2.5→P2.6→#18 보류. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-31 P1.5 #22 Draft 1/5: 선택 GGUF installer pin을 명시 호출 때만 읽는 read-only byte 검증과 Cockpit caller를 추가. 일반 Registry 조회·READY는 변경하지 않음. 관련 110/110·정책 10/10·경로 8/8 로컬 PASS, 새 CI 대기. 전체 artifact inventory/권한 있는 owner·native float/alias는 미완료, 체크 2/3/4 [ ]; P2.5→P2.6→#18 보류. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-31 P1.5 #22 Draft 1/5: 입력 `91fc55ec8121770e997a0563d13f5a897b2ed7f8` [CI 52855180798](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52855180798) 필수 37/37 SUCCESS·선택 2 SKIPPED. 원본 Hub/Registry Delete 조회에서 작은 파일의 관측 hash와 큰 링크의 이름만 확인한 판정을 분리하고 외부 symlink byte 읽기를 차단. 관련 112/112·정책 10/10·경로 8/8 로컬 PASS, 제품 `03850e879fa1ab09c0a2ac63d1b3628113fcc802` [CI 52862147856](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52862147856) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도 확인. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). 전체 byte/owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ] 및 P2.5→P2.6→#18 보류. 다음은 검증 가능한 전체 artifact/owner 경계와 native float·alias 연결.

2026-12-31 P1.5 #22 Draft 1/5: 제품 `77a5ccbdf277bf77b0287041421f690e07f78f31` [CI 52854523388](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52854523388) 필수 37/37 SUCCESS·선택 2 SKIPPED. 무효 GGUF 선언에서 첫 유효 경로로 target을 판정하던 제품 불일치를 `unknown`으로 정정. 관련 로컬 100/100·정책 10/10·경로 8/8 PASS. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). 전체 byte/owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ] 및 P2.5→P2.6→#18 보류. 다음은 실제 artifact byte inventory/소유자·native float·alias 연결. 본 증거 head CI 별도 확인.

2026-12-31 P1.5 #22 Draft 1/5: 제품 head `ec6cf02cec0ec5b65c8ad3cdf2003caac9d60d5e` [CI 52850742320](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52850742320) 필수 37/37 SUCCESS·선택 2 SKIPPED. 선택 GGUF 선언의 무효 재할당을 기대 pin으로 오인하는 원본 reader 결함 정정; 관련 로컬 99/99·정책 10/10·경로 8/8 PASS. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). 전체 byte/owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ] 및 P2.5→P2.6→#18 의존 구현 보류. 다음은 실제 artifact byte inventory/소유자와 native float 의미·alias 연결. 본 증거 head CI 별도 확인.

2026-12-31 P1.5 #22 Draft: 제품 head `6f3c750daf2e0fe4198c9668239ef1c3d4975790` [CI 52792448828](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52792448828) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

# P1.5 선택 GGUF 기대 pin 조회 연결

2026-12-31 KST #22 Draft 1/5: 원본 installer의 선택 GGUF 3 target SHA256/크기 선언을 실제 Registry target에 `declared_artifacts`·`bytes_verified=False`로 노출. 관련 120/120·정책/경로 18/18 로컬 PASS, 신규 head CI 별도. 실제 byte owner/전체 manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ], P2.5→P2.6→#18 보류. 직전 증거 head cc27b897bba949b950c6295465888977c2e83bf3 [CI 52776638738](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52776638738) 필수 37/37 SUCCESS. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `8d8bb6b568f22f59847dab09505ffbe0ad8f95f3` [CI 52775897456](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52775897456) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

# P1.5 선택 index 링크의 선행 범위 판정

2026-12-30 KST #22 Draft 1/5: R-01 선택 snapshot/Registry에서 외부 index symlink의 내용 읽기 전 UNKNOWN 격리. Registry/Fetch 98/98 및 정책/경로 18/18 로컬 PASS, 신규 head CI 별도. byte owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ], P2.5→P2.6→#18 의존 구현 보류. 직전 증거 head a2dc7492c275373571f5378c9606a4b14a5c7081 [CI 52769495323](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52769495323) 필수 37/37 SUCCESS. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `501a40cc9b2d8c1c207779b1b4da3e3f3ff71063` [CI 52768805218](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52768805218) 필수 37/37 SUCCESS(Engine 소비 경계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

# P1.5 SGLang 토큰 용량 현재 route 경계

2026-12-30 KST #22 Draft 1/5: R-01 실제 `/v1/loads`의 토큰 총량/사용량 누락·무효·used>total을 UNKNOWN으로 격리. Cockpit/metrics 187/187, 기타 family 53/53·정책/경로 18/18 로컬 PASS, 신규 head CI 별도. 체크 2/3/4 [ ], P2.5→P2.6→#18 보류. 직전 증거 head e7bcd5d135d61eee52d736f861f12245347984fb [CI 52758033976](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52758033976) 필수 37/37 SUCCESS. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `ffc55a028f6ce28a4ee0a22db7b9f1686dcef826` [CI 52757359326](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52757359326) 필수 37/37 SUCCESS(원본 Engine/Cockpit 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ], P1.5 1/5 유지.

# P1.5 SGLang 현재 load route 요청 수 경계

2026-12-30 KST #22 Draft 1/5: R-01 `/v1/loads?include=core`의 요청 수 누락·문자열·소수·음수·boolean을 정상 정수로 변환하지 않고 UNKNOWN 처리. Cockpit/metrics 186/186, 기타 family 53/53, 정책/경로 18/18 로컬 PASS. 신규 head CI 별도, 체크 2/3/4 [ ] 및 P2.5→P2.6→#18 의존 구현 보류. 직전 증거 head `a91b87a94b097bc5c2df2b3ae5e8999af49121f3` [CI 52724246567](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52724246567) 필수 37/37 SUCCESS. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

2026-12-30 P1.5 #22 Draft: 제품 head `54dd842aa18ad2d9a6293c2d62b3b77d2fd58b29` [CI 52723577733](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52723577733) 필수 37/37 SUCCESS(Engine 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; P1.5 체크 2/3/4 [ ]·1/5 유지.

# P1.5 llama.cpp·TensorFold 실제 load 경계

2026-12-30 KST #22 Draft 1/5: R-01 두 native family의 실제 load에서 누락·무효 요청 수 gauge를 UNKNOWN으로 격리하고 부분 parser 보존. HTTP fixture 통합 53/53, metrics/collector 185/185 로컬 PASS. 묶음 시험 중 발견된 transcribe teardown lock 선해제를 수정 후 53건 2회 PASS·백그라운드 예외 없음. 신규 head CI 별도, byte owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ]; P2.5→P2.6→#18 영향 구현 보류. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

# P1.5 Engine 빈 load 제품 CI 확인

2026-12-30 KST #22 Draft 1/5: 제품 head `fcf0674f1a962c0c6fef6efda1176281f6c5e869` [CI 52690390305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52690390305) 필수 37/37 SUCCESS·선택 2 SKIPPED. 빈·무효 load의 직전 healthy 잔존 정정, 본 증거 head CI 별도. 전체 native artifact owner/byte manifest·typed adapter/actual provider 미완료, 체크 2/3/4 [ ], P2.5→P2.6→#18 영향 구현 보류. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

# P1.5 빈 Engine load 관측 정정

2026-12-30 KST #22 Draft 1/5: R-01 `collect_engine_fast`의 빈·무효 load 행이 직전 healthy를 유지하지 않도록 UNKNOWN 처리. 실제 Cockpit collector 132/132, Kolibri/Nemotron 69/69 및 정책·경로 로컬 PASS, 신규 head CI 별도. 원본 GGUF/ckpt-fetch pin은 선택 artifact 한정으로 전체 native byte manifest/owner가 없어 체크 2 [ ]; typed adapter/실제 provider·producer 미완료로 체크 3/4 [ ], P2.5→P2.6→#18 영향 구현 보류. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

# P1.5 index shard 제품 CI 확인

2026-12-30 KST #22 Draft 1/5: 제품 head `7c19452d02e179fac6f3d22e6e4a79044856e0cd` [CI 52671442463](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52671442463) 필수 37/37 SUCCESS·선택 2 SKIPPED. 비표준 shard 외부 링크와 unreadable index 회귀 정정. 본 증거 head CI 별도; byte owner/manifest·typed adapter·actual provider 미완료, 체크 2/3/4 [ ], P2.5→P2.6→#18 영향 구현 보류. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

# P1.5 index 지명 shard 범위 보완

2026-12-30 KST #22 Draft 1/5: 원본 safetensors index의 비표준 확장자 shard symlink까지 실제 Registry/Cockpit 판정에 포함. 외부 `shard.bin` 링크의 `complete` 오판과 unreadable index 회귀 실패를 정정했다. Registry/Fetch 96/96, checkpoint 8/8, Legacy 22/22 및 정책·경로·인벤토리 로컬 PASS; 신규 head CI 별도. byte owner/manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ], P2.5→P2.6→#18 영향 구현 보류. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

# P1.5 선택 링크 제품 CI 확인

2026-12-30 KST #22 Draft 1/5: 제품 head `4ff57170f3c43f22f939192a568edb043f1e985c` [CI 52669673395](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52669673395) 필수 37/37 SUCCESS·선택 2 SKIPPED. 선택 snapshot의 외부 weight/index 링크 UNKNOWN 및 정상 비디오·repo relocation 회귀. 본 증거 head CI 별도; byte owner/manifest·typed adapter/actual provider 미완료, 체크 2/3/4 [ ]. P2.5→P2.6→#18 영향 구현 보류. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

# P1.5 실제 snapshot 링크 범위 정정

2026-12-30 KST #22 Draft 1/5: 원본 `served_snapshot`의 독립 `complete` 경로를 선택된 HF weight/index 링크의 자기 blob 범위와 맞췄다. 비디오 미선택 파티션·저장소 relocation 유지. Registry/Fetch 관련 94/94 로컬 PASS, 필수 CI 신규 head 확인 필요. owner/byte manifest/actual alias 및 typed adapter/producer 미완료, 체크 2/3/4 [ ]; P2.5→P2.6→#18 영향 구현 보류. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

<!-- 이동 원문 끝 -->
