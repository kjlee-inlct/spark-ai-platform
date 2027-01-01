# P1.5 CURRENT 이력 2/3 — 원문 보존

상태: HISTORICAL / SOURCE_ONLY. P1.5 #22의 과거 관측이며 최신 재개 위치는 [CURRENT](CURRENT.md)이다. 분할 입력 CURRENT blob `6e1771fd4507b71bc4571859fc7464897ee43768`, L79–165. 같은 디렉터리의 상대 링크와 FAIL/NOT_RUN/보류 원문을 보존한다.

## 이동 원문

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

<!-- 이동 원문 끝 -->
