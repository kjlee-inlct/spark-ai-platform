2027-01-01 P1.5 #22 Draft 1/5: Hub 응답 `sha`와 요청 revision 불일치·누락은 출처/동일 판정 오류. 제품 `c4683aea` CI 53110146015 필수 37/37 SUCCESS·선택 2 SKIPPED. 체크 2/3/4 [ ], P8/P9 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-01 P1.5 #22 Draft 1/5: Hub source 목록에 고정 `repo@revision`을 결합하고 무효 식별자는 조회 전 오류. Registry/Cockpit 124/124 로컬 PASS, CI 대기. 파일 선택·bytes/alias 및 체크 2/3/4 [ ]; 실행 검증은 P8.3 준비→P9.1~3 NOT_RUN. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-01 P1.5 #22 Draft 1/5: valid Recipe의 model·DFLASH drafter `repo@revision`과 DFLASH/NEXTN/none 관계를 Cockpit에 연결. Recipe/Cockpit 91/91 로컬 PASS, CI 대기. 직전 Hub/로컬 이름 범위 head 6523ecef CI 53096205773 필수 37/37 SUCCESS. 파일 선택·bytes/alias 미완료, 체크 2/3/4 [ ]. [근거](../plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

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

# P1.5 vLLM load 제품 CI 확인

2026-12-30 KST #22 Draft 1/5: 제품 head `fddcff21685eae9ebf49cf169538b24047ea67ee` [CI 52627828080](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52627828080) 필수 37/37 SUCCESS·선택 2 SKIPPED. 실제 load의 필수 gauge 누락/비유한 입력을 UNKNOWN으로 격리; 정상 원본 fixture 유지. 본 증거 head CI 별도, 체크 2/3/4 [ ] 및 P2.5→P2.6→#18 영향 구현 보류. 다음 native artifact owner/byte identity 및 typed health/metrics·실제 alias/producer를 원 요구별 검토. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

# P1.5 vLLM 필수 load gauge 누락 경계

2026-12-30 KST #22 Draft 1/5: 첫 metrics 제품 head `ebf020f26b0562f8277c9a80b30514b23c51dce8` [CI 52626871768](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52626871768) 필수 37/37 SUCCESS, 선택 2 SKIPPED. 성공 HTTP 응답의 필수 load gauge 누락을 Kolibri/Nemotron에서 `UNKNOWN`으로 처리하는 후속 source/시험. Engine/Cockpit 8/8·Kolibri/Nemotron 30/30 로컬 PASS, 신규 head CI 별도. byte owner/identity·typed adapter·실제 provider/producer 미완료, P2.5→P2.6→#18 영향 구현 보류. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md).

# P1.5 vLLM metrics 입력 경계 진행

2026-12-30 KST #22 Draft 1/5: 원본 `vllm_metrics_facts`의 overflow/nonfinite·음수·분수 요청 수 및 KV 사용률 오류를 기존 실패 경계로 전달. 실제 Kolibri HTTP load 포함 Engine/Cockpit 7/7, Kolibri/Nemotron 29/29, 문서 경로/정책 로컬 PASS; 신규 head CI 별도. [체크 3](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md). 체크 2 identity/owner, 체크 3 typed adapter/health/metrics, 체크 4 실제 provider/producer 미완료. P2.5→P2.6→#18 영향 구현 보류.

# P1.5 HF weight 링크 제품 CI 확인

2026-12-30 KST #22 Draft 1/5: 제품 head `533d7c846ca93210ca59044dc80833b68b2e382b` [CI 52615810288](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52615810288) policy 필수 37/37 SUCCESS(Registry/Recipe 포함), 선택 2 SKIPPED. 경로 범위 관측만이며 byte hash/owner/actual alias 미완료, 체크 2/3/4 [ ]. 본 증거 head CI 별도 확인, P2.5→P2.6→#18 영향 구현 보류.

# P1.5 HF weight 링크 범위 제품 관측

2026-12-30 KST #22 Draft 1/5: 원본 Registry의 HF snapshot → 자기 repo blob → 공유 blob 경로를 관측하고, 외부 weight/index 링크는 `complete=False`, Cockpit Recipe/target은 `UNKNOWN`. 기존 fetch 존재 의미와 운영 권한 유지. Registry 75/75, Recipe 49/49, Cockpit 관련 4/4 로컬 PASS; 신규 head CI 별도 확인. byte hash/실제 owner/actual alias 미완료, 체크 2/3/4 [ ], P2.5→P2.6→#18 영향 구현 보류. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

# P1.5 Registry 경로 정정 CI 확인

2026-12-30 P1.5 #22 Draft: 제품 head `8f8b09c4c9506259d9a5e035da027cab9f23685b` [CI 52558235471](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52558235471) policy 필수 37/37 SUCCESS(원본 Registry 단계 포함), 선택 2 SKIPPED. byte manifest/owner/actual alias 미완료, P1.5 체크 2/3/4 [ ]·1/5. 본 증거 head CI 별도 확인.
P2.5→P2.6→#18 영향 구현 보류.

# P1.5 Registry index 경로 부분 정정

2026-12-30 KST: #22 Draft 1/5, 입력 head `15a54d875b5a636c840624a8edf434333a9abe3f` [CI 52504174851](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52504174851) 필수 37/37 SUCCESS·선택 2 SKIPPED. 원본 Registry의 shard 경로 외부 참조와 과대/무효 index 오류를 완료 판정에서 제외. Registry 73/73, Cockpit UNKNOWN 국소 11/11 로컬 PASS, [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). 새 head CI 별도. 전체 artifact byte proof/owner/actual alias 및 typed health·metrics 미완료; P2.5→P2.6→#18 영향 구현 보류.

# P1.5 custom Recipe 패치 CI 확인

2026-12-29 KST: #22 Draft 1/5. 정정 head `fe7d2c815b47924f03930b3397ae2e4dd83f9cab` [CI 52503493745](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503493745) policy 필수 37/37 SUCCESS(원본 Recipe 및 Legacy source pin 단계 포함), 선택 history/probe 2 SKIPPED. 직전 52503137874 FAIL 이력 유지. 전체 CPU/GB10/운영 NOT_RUN; native 파일 오류 격리 부분 검증만, P1.5 체크 2/3/4 [ ] 및 1/5 유지. 이 증거 문서 head CI 별도 확인.
다음 실제 artifact byte inventory/owner와 native float 정책 및 actual alias 연결 검토; P2.5→P2.6→#18 영향 구현 보류.

# P1.5 native reader current pin CI 정정

2026-12-29 P1.5 #22: 제출 head `cc889e6790a4bd791338b4a213d033bf512ef7e2` [CI 52503137874](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503137874) 필수 FAIL: Legacy Lane 선언 호환 단계의 `test_reference_blobs`가 변경된 `dashboard/recipes.py`의 이전 current blob `5a331f41b24a5b44489d6e096993d2eeb970b14b`를 기대했다. 원본 역사 blob `8b76892e26c1f36a56c33ddb992df54b184cc5cb`은 보존하고, current exact pin만 실제 새 blob `87b42719d78d93d93dda550a242fdfd7e08d43e2`로 갱신. 정책/fixture를 제거하거나 실패를 PASS로 재분류하지 않는다. 정정 후 Legacy 44/44, Recipe 48/48 로컬 PASS; 새 head CI 별도 확인.
체크 2/3/4 [ ], 전체 1/5 및 P2.5→P2.6→#18 영향 보류.

# P1.5 native custom 입력 부분 정정

2026-12-29 KST: #22 Draft 1/5, 입력 head `c8043a237f4c7237def2455d12fcfbe8c479ae00` [CI 52487945996](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52487945996) 필수 37/37 SUCCESS·선택 2 SKIPPED. 원본 `load_custom/validate`의 파일 크기·중첩·UTF-8 오류 격리와 drafter bool 정수 경계, 실제 Cockpit 조회 회귀. 관련 필수 Recipe 48/48 로컬 PASS; 첫 국소 깊이 시험 FAIL을 정정. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). 새 head CI 별도. identity/manifest/alias 및 health·metrics 미완료, P2.5→P2.6→#18 영향 구현 보류.

# P1.5 Engine UNKNOWN 패치 CI 확인

2026-12-29 P1.5 #22 Engine UNKNOWN 제품 패치 head `3df35d59326c6e969af2f989d0da08c18e35e1d2` [CI 52443532900](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52443532900) 필수 policy 37/37 SUCCESS, 선택 2 SKIPPED. 실제 Cockpit collector 회귀 포함. 체크 2/3/4 [ ] 및 전체 1/5, P2.5/P2.6/#18 영향 READY 보류. 이 검증 기록의 head CI 별도.

# P1.5 Engine 입력 UNKNOWN 응답 정정

2026-12-29 KST: #22 Draft 1/5, 입력 head `25ce12c97eb33fd388542b133af97bd35092620a` [CI 52438256091](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52438256091) 필수 37/37 SUCCESS·선택 2 SKIPPED. 원본 `collect_engine_table`에서 reader 로드 실패 시 `pinned/window` 누락을 UNKNOWN `None`으로 정정하고 로컬 관련 5/5 PASS. [체크 3 근거](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md), 새 head CI 별도 확인. P1.5 체크 2/3/4 미완료, P2.5→P2.6→#18 P3.1 영향 구현 보류.

# P1.5 Engine pin 정정 검증, 체크 2/3 진행

2026-12-29 KST: #22 Draft 1/5. Engine pin 정정 head `0cb858218e786af6232429b0957fa547de772246` [CI 52437752974](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52437752974) 필수 37/37 SUCCESS, 선택 2 SKIPPED. 첫 CI 52437529020 시험 구문 FAIL 및 정정 근거는 [체크 3 부분](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md)에 보존. 새 증거 문서 head CI 별도. 체크 2 immutable identity 및 체크 3 typed adapter/health/metrics, 체크 4 provider/관측 producer 미완료. P2.5→P2.6→#18 P3.1 영향 구현 READY 보류.

# P1.5 Engine pin 신규 CI 정정

2026-12-29 KST: #22 Draft 1/5, head `d7c2d90fa1214b531be40d8dd2c07bc1e15daf87` [CI 52437529020](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52437529020) FAIL(신규 Cockpit 시험 SyntaxError). [체크 3 부분](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md)에 원인/정정 기록, 정확한 새 head CI 확인 전 수용하지 않는다. 체크 2 identity 및 체크 3 health/metrics 미완료, P2.5/P2.6/#18 의존 구현 보류.

# P1.5 체크 2 미완료·체크 3 독립 Engine pin 정정

2026-12-29 KST: #22 Draft 1/5, 이전 문서 head `db5ec63e4c39bee152ed1b78e68c2bac602b340a` CI 52426289401 필수 36/36 SUCCESS. [원본 Engine pin 제품 판정](../plans/P1-core/P1.5-native-fusion/CHECK-3-ENGINE-PIN-BOUNDARY.md)의 substring false positive 정정 및 실제 `engine_table` 회귀를 진행, 새 head CI 별도. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md) byte manifest/identity 및 체크 3 health/metrics/adapter 미완료, 체크박스 그대로. P2.5→P2.6→#18 P3.1 의존 구현 READY 보류.

# P1.5 체크 2 — Cockpit 제품 caller 검증

2026-12-29 KST: #22 Draft 1/5. 제품 caller head `9bac78904d84164bf12e341eeb5a8aef5e41fcff` [CI 52425859979](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52425859979) 필수 36/36 SUCCESS, 선택 2 SKIPPED. 원본 Recipe 숫자 경계 및 Cockpit invalid 응답 격리, 정상 float 회귀. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md) 전체 artifact manifest/identity/actual alias 미완료. 본 증거 head CI 별도. P2.5→P2.6→#18 P3.1 의존 구현 READY 보류.

# P1.5 체크 2 — Cockpit 제품 오류 행 정정

2026-12-29 KST: #22 Draft 1/5, 이전 문서 head `ff7f2be91d511f0d28d0b140918c133439aac5bc` [CI 52425081193](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52425081193) 필수 36/36 SUCCESS·선택 2 SKIPPED. `recipes_snapshot`의 invalid custom/builtin 응답에서 비유한 원본 필드를 제거하고 실제 Cockpit 호출·strict JSON 회귀를 추가. 이번 head CI 별도 확인. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md) identity/manifest/alias 미완료; P2.5/P2.6/#18 P3.1 의존 구현 READY 보류.

# P1.5 체크 2 — 원본 artifact 입력 범위

2026-12-29 KST: #22 Draft 1/5. 숫자 validator patch head `54047efc87f030a8df7d0e507aca727e7f87881f` [CI 52424568824](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52424568824) 필수 36/36 SUCCESS, 선택 2 SKIPPED. [체크 2](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md)에 원본 ckpt-fetch/GGUF/PLE의 subset·writer·scope 차이를 기록. 전체 artifact byte manifest·float 정밀도 정책과 실제 alias 제품 연결 미완료, 체크 2 [ ]. 본 문서 head CI 별도. P2.5/P2.6 및 #18 P3.1 의존 구현 READY 보류.

# P1.5 체크 2 — native 숫자 경계 보완

2026-12-29 KST: #22 Draft 1/5, 직전 head `a629c464a4960ff357e741b7ebb6e741d97a44b2` [CI 52423670418](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52423670418) 필수 SUCCESS 36/36. 원본 `dashboard/recipes.py::validate`의 정수 flag/비유한 float 누락을 원본 caller에서 보완하고 관련 시험 추가; 이번 새 head CI 별도 확인. [체크 2 입력 경계](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md)의 artifact manifest/float 정밀도/alias 연결 미완료, 체크 2 [ ]. P2.5→P2.6→P3.1 의존 구현 READY 보류.

# P1.5 체크 2 입력 재개

2026-12-29 KST: [identity 입력 경계](../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md) 부분 분석. 현재 #22 Draft 1/5; 체크 1 head d4e42d3d4cf608dbc90fd0cd7789ac8b41717e09 CI 52239135780 36/36 SUCCESS. native Recipe/engine-inputs fingerprint/registry partial cache를 canonical artifact manifest로 오인하지 않는다. 다음 실제 artifact byte inventory/권한 소유 경로와 native float 정책 검토. 이 문서 head CI 별도 확인. P2.5/P2.6/P3 의존 구현 READY 보류.

# P1.5 체크 2 재개

2026-12-29 KST: [체크 1 source/caller 경계](../plans/P1-core/P1.5-native-fusion/CHECK-1-NATIVE-READER.md) 완료, 1/5. #22 Draft head 834c4dfcb7813c600562f2b7eee6b05b97333348, [CI 52239135780](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52239135780) 필수 36/36 SUCCESS(선택 2 SKIPPED). 다음 체크 2: native Recipe의 모델 artifact/원본 pin과 계약/정수 정책을 실제 reader에 안전하게 연결·검증. P2.5/P2.6 및 #18 의존 구현 READY 보류. 신규 문서 head CI 별도.

# P1.5 착수 — P1/P2 융합 보완

2026-12-28 KST: GOV-05 #21 MERGED, develop `7392e2b26fab86177f0054b290cc093ee76ecbee` / PR CI 52235490316 SUCCESS 36/36 / push CI 52235839164 SUCCESS. 현재 `feat/p1.5-native-fusion` [#22 Draft](https://github.com/kjlee-inlct/spark-ai-platform/pull/22), P1.5 1/5. [native reader 정정](../plans/P1-core/P1.5-native-fusion/CHECK-1-NATIVE-READER.md)은 custom JSON 모호성만 해소하는 첫 제품 패치이며 RC/EA/LG 제품 연결은 미완료, CI 52237984386 Task 상태 형식 FAIL 정정, CI 52238107203 현재 reader blob pin 불일치 정정 후, 코드 head afbf50ad75a45a71f0cfa80e2b597b9af571d719 CI 52238364335 필수 36/36 SUCCESS. 본 문서 head CI 별도 확인. 다음 native 레시피 형식/identity·manifest 경계와 실제 caller 비교. #18 P3.1 Draft head `2b26b2fcfeef1ad6c701792f725d0aeb08b33587` / CI 52236980469 SUCCESS 37/37, 1/5; 영향 제품 구현 READY 보류, 독립 검토 가능. P1.5→P2.5→P2.6 수용 뒤 P3.1 의존 구현 재판정. R-03 G7, P2 D1~D5 HOLD, 39/235·P9 NOT_RUN/운영 NOT_CERTIFIED 유지.

# 현재 작업 재개 위치

GOV-05 5/5 문서 완료·#21 통합 게이트(2026-12-28 KST): #21 Draft, base develop `d0b1391aabd830c91482d37587d340a46cd484ad`, 제출 전 head `8004696c0010eeddbcea52ac4ec8aa592e49d2c9`, [CI 52197944080](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52197944080) SUCCESS 36/36. 체크 1 CI 52203281236 SUCCESS. [원 요구 원장](../plans/GOV-05-p1-p2-fusion-review/CHECK-1-ORIGINAL-REQUIREMENTS.md), [P1 평가](../plans/GOV-05-p1-p2-fusion-review/CHECK-2-P1-PRODUCT-CALLERS.md), [P2 평가](../plans/GOV-05-p1-p2-fusion-review/CHECK-3-P2-PRODUCT-CALLERS.md)를 확인한다. 체크 2 head `5a27370d102d243bdf5b76728af2253240c24b4d` CI 52203693645 SUCCESS; 체크 3 head `655f1a414af1ae59f4b85110ea9668c714cfd7e9` CI 52204095596 최신 확인 필요. [9축·정정 책임](../plans/GOV-05-p1-p2-fusion-review/CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md): 제품 due 6행 CHANGE_REQUIRED/일부 BLOCKED, source test asset 2행 보존. P1.5/P2.5/P2.6 등록. [P3.1 #18 인계](../plans/GOV-05-p1-p2-fusion-review/CHECK-5-P3-HANDOFF.md): 영향 구현 READY 보류, 독립 2-G 가능. **#21 필수 CI가 Task 의존성 표기 오류로 FAIL. task.md P1.5 의존성을 GOV-05로 정정한 뒤 새 head CI 확인, 리뷰/통합·develop push CI·#18 동기화.** 체크 5 P3 인계. 신규 head·CI 원격 재확인. P3.1 #18 Draft 독립 검토 가능, 영향 제품 구현 READY 보류.

이전 확정 입력(2026-12-28 KST, GOV-04 감사 시작): develop `fc073a65dca0e03c231d900e782096a30a7e209e` / #19 MERGED / [push CI 52187026457](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52187026457) SUCCESS(36/36); 활성 제품 Task P3.1 `feat/p3.1-runtime-journal` / [#18 Draft](https://github.com/kjlee-inlct/spark-ai-platform/pull/18) head `1ed8fe57bbc6fa4ee6d6205084402b23911e89ca` / [PR CI 52187210532](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52187210532) SUCCESS(36/36), base 일치. 위 SHA는 관측 입력이며 신규 문서 commit/향후 최신 SHA가 아님. 실제 원격 재확인 필수.

- **P3.1 IN_PROGRESS 1/5**: 체크 2-F D-P31-06 exact [CI 52183284187](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52183284187) SUCCESS. 기존 source-only 국소 패치 유지. 다음 독립 검토 후보 체크 2-G 기존 preflight 관측 실패/UNKNOWN·actual caller. 실제 durable authority CHANGE_REQUIRED/BLOCKED; #18은 미통합. 활성 브랜치의 [상세 계획](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ed8fe57bbc6fa4ee6d6205084402b23911e89ca/docs/spark-ai-platform/plans/P3-orchestration/P3.1-runtime-journal/implement_plan.md), [체크 2-F](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ed8fe57bbc6fa4ee6d6205084402b23911e89ca/docs/spark-ai-platform/plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-F-MARKER-IDENTITY.md)을 먼저 읽는다(develop의 계획은 통합 기준/역사와 구분).
- **GOV-04 #20 MERGED** [문서 감사](../audits/PERMANENT-DOCUMENT-REVIEW-GOV-04.md) 및 [계획](../plans/GOV-04-document-audit/implement_plan.md) 통합 develop `d0b1391aabd830c91482d37587d340a46cd484ad`, [PR CI 52196901606](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52196901606) 및 [push CI 52197308187](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52197308187) SUCCESS 36/36. #18 동기화 head `7014ca380554204f58bda04f7de2fe9f996a36a3`, base 일치, Draft 유지; [CI 52197492978](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52197492978) SUCCESS 36/36.
- **선행 융합 재평가 GOV-05 IN_PROGRESS (체크 5/5)**: [정식 재평가 계획](../plans/GOV-05-p1-p2-fusion-review/implement_plan.md), [P1/P2 초기 재점검](../audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md). 기존 P1/P2 source DONE 유지, 융합 CHANGE_REQUIRED. GOV-04 통합 후 원래 due 요구·실제 제품 연결·참고 코드와 권리/검증 재평가, 관련 미달 해소 또는 승인된 책임 정정 전 영향받는 P3 제품 구현 READY 금지. 독립적인 안전 검토는 가능.
- P2.4 PR #17 MERGED, 39/235(147 TEST_DEFERRED/88 BLOCKED), P2.2 D1~D5 HOLD 및 PS/RL 실제 차단. R01/R02 원본 pin 기록 유지; R03 공개/권리 G7/복원 UNKNOWN. P9 NOT_RUN / 운영 NOT_CERTIFIED. Alzeo baseline `d4d82c196e378133670f1c8825537845974c0ce5` 및 SOURCE_ONLY·별도 장비/운영/삭제/배포 승인 유지.
- [Task](../../../task.md), [상태](../IMPLEMENTATION-STATUS.md), [세션 로그](SESSION-LOG.md), [융합 수용](PHASE-FUSION-ACCEPTANCE.md), [참고 코드 규약](REFERENCE-REUSE-STANDARD.md). 이전 develop CURRENT 원문 [GOV-03 이력](CURRENT-HISTORY-GOV-03.md) byte exact, 이전 #18 CURRENT는 [고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ed8fe57bbc6fa4ee6d6205084402b23911e89ca/docs/spark-ai-platform/workflow/CURRENT.md) 보존. 과거 관측은 현재 업무를 재개하라는 지시가 아니다.
