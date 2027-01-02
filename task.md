# Master task checklist

P1.5 #22 IN_PROGRESS 1/5: [native Engine·Recipe/provider, alias·호출 입력·현재 health/metrics 표본 연결](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/NATIVE-CONTRACT-BRIDGE.md). 직전 `c59bd1bc` CI 53300571594 필수 37/37 SUCCESS·선택 2 SKIPPED, 현 제품 head CI 별도. 변경 관련 Recipe 73/73·Cockpit 149/149 로컬 PASS. P8/P9 [인계](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/EXECUTION-TRANSFER-P8-P9.md) 등록, 전체 manifest·typed generation identity 미완료로 체크 2/3/4 [ ], P8/P9 NOT_RUN.


2027-01-02 P1.5 체크 2: 원본 Recipe model/DFLASH repo revision의 명시적 byte 조회·관련 51/51 로컬 PASS. [범위](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md). 전체 선택 manifest/alias 미완료, 1/5 Draft·P2.5 보류, 새 head CI 대기, P8/P9 NOT_RUN.

2027-01-02 P1.5 #22는 1/5 Draft 유지. 반복된 cache/Hub 부분 패치의 CI SUCCESS를 체크 2~4 완료로 계수하지 않는다. 실제 native 전체 artifact/Engine generation/alias 제품 수용 경로와 부분 패치 중단 기준은 [P1.5 계획](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/implement_plan.md#반복-중단과-수용-경로-재설정-2027-01-02-kst)에 기록했다. P2.5 선행 게이트 유지, 실행 검증 P8/P9 NOT_RUN.

최신 원격 관측/실행 위치는 [CURRENT](docs/spark-ai-platform/workflow/CURRENT.md) 단일 커서. P1/P2 기존 source DONE(융합 CHANGE_REQUIRED), GOV-03 #19 MERGED, P3.1 #18 Draft 1/5. GOV-04 문서 감사 및 GOV-05 정식 융합 재평가 책임 참조. 기존 P2.2/P2.4 등 이전 상세 요약은 [입력 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/fc073a65dca0e03c231d900e782096a30a7e209e/task.md) 및 [이전 #18 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/1ed8fe57bbc6fa4ee6d6205084402b23911e89ca/task.md) 보존.

Canonical task IDs and completion checklist. Current pointer: [CURRENT.md](docs/spark-ai-platform/workflow/CURRENT.md). Detailed plans are linked below. P0.8의 P1–P9 상세 계획은 수립 완료; 실제 구현 상태와 별도이며 착수 전 최신 원본/참조/권리·caller·선행 수용을 재평가한다. P0.1 DONE applies only to original foundation documentation and observed baseline, not full history/CI validation.

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [x] | P0.1 | Foundation and Git baseline | DONE | — | [plan](docs/spark-ai-platform/plans/P0.1-foundation/implement_plan.md) | `docs/p0.1-foundation` | Historical direct |
| [x] | GOV-01 | Git governance and task routing | DONE | P0.1 | [plan](docs/spark-ai-platform/plans/GOV-01-git-governance/implement_plan.md) | `docs/git-workflow-policy` | #1 MERGED |
| [x] | P0.2 | Source inventory and history parity | DONE | P0.1,GOV-01 | [plan](docs/spark-ai-platform/plans/P0.2-inventory/implement_plan.md) | `docs/p0.2-source-inventory` | #2 MERGED |
| [x] | GOV-02 | Task closure consistency correction | DONE | P0.2 | [plan](docs/spark-ai-platform/plans/GOV-02-task-closure/implement_plan.md) | `docs/gov-02-task-closure` | #4 MERGED |
| [x] | GOV-03 | 세 프로젝트 융합 목표 및 Phase 수용 보강 | DONE | P2 | [plan](docs/spark-ai-platform/plans/GOV-03-phase-fusion-acceptance/implement_plan.md) | `docs/gov-03-phase-fusion-acceptance` | #19 MERGED |
| [x] | GOV-04 | 전체 영구 문서 정합성 검토 및 정정 | DONE | GOV-03 | [plan](docs/spark-ai-platform/plans/GOV-04-document-audit/implement_plan.md) | `docs/gov-04-document-audit` | 문서 감사 #20 MERGED, PR/push CI 36/36 |
| [x] | GOV-05 | P1/P2 원래 계획 대비 세 프로젝트 융합 정식 재평가 | DONE | GOV-04 | [plan](docs/spark-ai-platform/plans/GOV-05-p1-p2-fusion-review/implement_plan.md) | `docs/gov-05-p1-p2-fusion-review` | 5/5 문서 평가, #21 MERGED·CI SUCCESS; 융합 CHANGE_REQUIRED·부분 BLOCKED, 정정 P1.5/P2.5/P2.6 TODO |
| [x] | P0.3 | CI and CPU baseline | DONE | P0.2,GOV-02 | [plan](docs/spark-ai-platform/plans/P0.3-ci-baseline/implement_plan.md) | `test/p0.3-ci-baseline` | #3 MERGED |
| [x] | P0.4 | Installer, ownership and security audit | DONE | P0.2 | [plan](docs/spark-ai-platform/plans/P0.4-safety-audit/implement_plan.md) | `docs/p0.4-safety-audit` | #5 MERGED |
| [x] | P0.5 | External source and license audit | DONE | P0.2 | [plan](docs/spark-ai-platform/plans/P0.5-provenance/implement_plan.md) | `docs/p0.5-source-provenance` | #6 MERGED |
| [x] | P0.6 | Lane mapping and ADRs | DONE | P0.3,P0.4,P0.5 | [plan](docs/spark-ai-platform/plans/P0.6-lane-mapping/implement_plan.md) | `docs/p0.6-lane-mapping` | #7 MERGED |
| [x] | P0.7 | P1 technical scope and acceptance | DONE | P0.6 | [plan](docs/spark-ai-platform/plans/P0.7-p1-scope/implement_plan.md) | `docs/p0.7-p1-scope` | #8 MERGED; 7/7 |
| [x] | P0.8 | Phase 0 closure and P1–P9 execution planning | DONE | P0.7 | [plan](docs/spark-ai-platform/plans/P0.8-phase-closure/implement_plan.md) | `docs/p0.8-phase-closure` | PR #9 MERGED; DONE 16/16 |
| [x] | P1 | Recipe and engine adapters | DONE | P0.8 | [plan](docs/spark-ai-platform/plans/P1-core/implement_plan.md) | `feat/p1-core` | 4/4 SOURCE_VERIFIED + TEST_DEFERRED; PR #13 MERGED; 융합 CHANGE_REQUIRED |
| [x] | P2 | GB10 resource manager | DONE | P1 | [plan](docs/spark-ai-platform/plans/P2-resources/implement_plan.md) | `feat/p2-resources` | 4/4 child source DONE; #17 MERGED/CI SUCCESS; 융합 CHANGE_REQUIRED, HOLD/BLOCKED/P9 유지 |
| [ ] | P3 | Runtime and orchestration | IN_PROGRESS | P2 | [plan](docs/spark-ai-platform/plans/P3-orchestration/implement_plan.md) | `feat/p3-orchestration` | P3.1 #18 Draft 1/5(원격 관측, 미통합); 의존 제품 구현 READY 보류 |
| [ ] | P4 | Gateway and protocols | TODO | P3 | [plan](docs/spark-ai-platform/plans/P4-gateway/implement_plan.md) | `feat/p4-gateway` | Umbrella; child PRs planned |
| [ ] | P5 | Registry and Forge | TODO | P4 | [plan](docs/spark-ai-platform/plans/P5-registry/implement_plan.md) | `feat/p5-registry` | Umbrella; child PRs planned |
| [ ] | P6 | Benchmark and AI Lab | TODO | P5 | [plan](docs/spark-ai-platform/plans/P6-lab/implement_plan.md) | `feat/p6-lab` | Umbrella; child PRs planned |
| [ ] | P7 | Cockpit and CLI | TODO | P6 | [plan](docs/spark-ai-platform/plans/P7-cockpit/implement_plan.md) | `feat/p7-cockpit` | Umbrella; child PRs planned |
| [ ] | P8 | Installation and release preparation | TODO | P7 | [plan](docs/spark-ai-platform/plans/P8-release/implement_plan.md) | `feat/p8-release` | Umbrella; child PRs planned |
| [ ] | P9 | Integrated validation and stabilization | TODO | P8 | [plan](docs/spark-ai-platform/plans/P9-validation/implement_plan.md) | `feat/p9-validation` | Umbrella; 6 child PRs reserved |

## P1 child (순차 구현)

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [x] | P1.1 | Recipe schema and digest | DONE | P0.8 | [plan](docs/spark-ai-platform/plans/P1-core/P1.1-recipe-schema/implement_plan.md) | `feat/p1.1-recipe-schema` | 6/6 DONE; PR #10 MERGED; 48 tests PASS; SOURCE_VERIFIED/TEST_DEFERRED |
| [x] | P1.2 | Engine contract and fixtures | DONE | P1.1 | [plan](docs/spark-ai-platform/plans/P1-core/P1.2-engine-contract/implement_plan.md) | `feat/p1.2-engine-contract` | 6/6; PR #11 MERGED; SOURCE_VERIFIED/TEST_DEFERRED |
| [x] | P1.3 | Legacy Lane adapters | DONE | P1.2 | [plan](docs/spark-ai-platform/plans/P1-core/P1.3-lane-adapters/implement_plan.md) | `refactor/p1.3-lane-adapters` | 6/6; SOURCE_VERIFIED/TEST_DEFERRED; PR #12 MERGED |
| [x] | P1.4 | Core acceptance | DONE | P1.3 | [plan](docs/spark-ai-platform/plans/P1-core/P1.4-core-acceptance/implement_plan.md) | `test/p1.4-core-acceptance` | 6/6 SOURCE_VERIFIED + TEST_DEFERRED; PR #13 MERGED·push CI SUCCESS |

## 융합 정정 leaf (GOV-05 결과; 원 P1/P2 due 요구 유지)

P1.5 체크 2(2027-01-02): 설치 unit/launcher의 주석 예시 HF cache를 실제 Lane cache로 오인하던 원본 `cache_dirs` 정정. 초기 국소 2 FAIL 정정 후 관련 200/200·정책/경로 18/18 로컬 PASS, 제품 `826425c7434520d39b82c61ff5649fcdaf69febd` [CI 53212606807](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53212606807) 필수 37/37 SUCCESS·선택 2 SKIPPED. artifact bytes/alias·체크 2/3/4 [ ]·1/5 Draft 유지. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2027-01-02): 원본 Registry cache 행을 설치된 Lane의 unit/launcher cache로 좁혀 Recipe API/화면에 on-box 보유와 구별해 표시. 관련 Registry/Recipe/Cockpit/UI/Legacy 195/195 로컬 PASS, 정정 제품 CI 53166319384 필수 37/37 SUCCESS·선택 2 SKIPPED. 파일 선택·bytes/alias 및 체크 2/3/4 [ ]·1/5 Draft 유지. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 제출 정정(2027-01-02): 초기 `f95c28c5`의 Cockpit 업로드 손상 [CI 53166153742](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53166153742) 필수 FAIL. 정상 소스 복원 `a9b58d91312a915435e7f673bb42a8e79bff9940` [CI 53166319384](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53166319384) 필수 37/37 SUCCESS·선택 2 SKIPPED, 원격 byte 일치. 체크 2/3/4 [ ]·1/5 Draft 유지. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2027-01-02): 동일 repo/revision의 복수 cache 보유 판정이 마지막 행에 종속되던 원본 Recipe/Cockpit 경계 정정. 관련 149/149 로컬 PASS, 제품 `facdeec64ebeff56da9eb5218397fe2bcc84556d` [CI 53158954963](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53158954963) 필수 37/37 SUCCESS·선택 2 SKIPPED. 특정 Lane cache·artifact bytes/alias 및 체크 2/3/4 [ ]·1/5 Draft 유지. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2027-01-01): 원본 Recipe의 repo/revision/id/image/env 식별자를 전체 일치로 검사하고 `owner/..`·끝 줄바꿈 출처를 실제 Cockpit 조회 전에 격리. 관련 Recipe/Cockpit 130/130 로컬 PASS, 제품 `a5351f95` CI 53125551718 Legacy current pin FAIL·정정 `541f403d` CI 53151247933 필수 37/37 SUCCESS·선택 2 SKIPPED. 전체 artifact bytes/alias 및 체크 2/3/4 [ ]·1/5 Draft 유지. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2027-01-01): 무효 LFS SHA/크기에 pointer `blobId`를 artifact digest로 대체하던 Hub/Delete 조회를 정정. 원본 공통 reader·실제 Cockpit 회귀 126/126 로컬 PASS, 제품 `3f993010` CI 53115691053 필수 37/37 SUCCESS·선택 2 SKIPPED. 전체 선택 artifact·bytes/alias 및 체크 2/3/4 [ ]·1/5 Draft 유지. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2027-01-01): Hub 응답의 실제 `sha`가 요청한 revision과 다르거나 없으면 출처 목록·Delete 동일 판정을 발행하지 않음. 제품 `c4683aea` CI 53110146015 필수 37/37 SUCCESS·선택 2 SKIPPED. 응답 자기 보고만 확인하며 구성요소 파일·bytes·alias 및 체크 2/3/4 [ ]·1/5 Draft 유지. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2027-01-01): Hub 응답 파일 목록을 고정 `repo@revision`에 결합하고 무효 식별자는 네트워크 전 오류. 관련 Registry/Cockpit 124/124 로컬 PASS·CI 대기. Recipe 파일 선택·bytes/identity·alias 미완료, 체크 2/3/4 [ ]·1/5 Draft. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2027-01-01): 유효 native Recipe의 model·DFLASH drafter `repo@revision`과 DFLASH/NEXTN/none 관계를 실제 Cockpit 조회에 연결. NEXTN 별도 저장소는 합성하지 않음. Recipe/Cockpit 91/91 로컬 PASS·CI 대기. 파일 선택·bytes/identity·alias 미완료, 체크 2/3/4 [ ]·1/5 Draft. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 실행 검증 분리(2027-01-01): 사용자 지시로 실제 모델/cache·GB10/Engine 검증은 P8.3 준비→P9.3 별도 승인 실행, 전체 RC/EA/LG variant·CPU/Fake 전수는 P9.1/2로 [이관](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/EXECUTION-TRANSFER-P8-P9.md). 모두 NOT_RUN. native Recipe/Engine/alias의 제품 소스 연결과 핵심 정상·실패 최소 시험/CI는 P1.5에 남아 체크 2/3/4 [ ]·1/5 Draft 및 P2.5 영향 게이트 유지.

P1.5 체크 2(2027-01-01): Hub 응답·로컬 snapshot 이름 차이를 읽기 전용 조회에 연결, 불완전 순회는 오류. 관련 123/123 로컬 PASS·CI 대기. 실제 bytes/복수 구성요소 선택·alias 미완료, 체크 2/3/4 [ ]·1/5 Draft. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2026-12-31): Hub revision 응답의 파일명·크기·SHA256/Git SHA1 종류를 읽기 전용 `source_listing`에 표시, 원격 전용 tokenizer 포함 회귀 68/68 로컬 PASS·CI 대기. native 전체 구성요소·byte 검증/alias 미완료, 체크 2/3/4 [ ]·1/5 Draft. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2026-12-31): Hub 출처 목록 누락·중복·무효 경로/크기를 Cockpit Delete 조회에서 오류로 격리. 관련 67/67 로컬 PASS·CI 대기. 실제 전체 목록 보증/bytes/alias 미완료, 체크 2/3/4 [ ]·1/5 Draft. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2026-12-31): 선택 byte 조회는 선언 전체를 읽기 전에 검증한다. 뒤쪽 무효 pin의 부분 관측·byte 읽기를 차단, Registry/Fetch 113/113 로컬 PASS·신규 CI 대기. 전체 artifact 출처·alias는 미완료, 체크 2/3/4 [ ]·1/5 Draft. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-BYTE-OWNER-OBSERVATION.md).

P1.5 체크 2(2026-12-31): 사용자 결정에 따라 HF blob 소유자 증명은 필수에서 제외. 경로·byte/전체 artifact 출처·운영 권한은 유지. native float→bounded decimal string 계약·원본 Cockpit 조회 연결, 로컬 Recipe 59/59·원본 50/50·Legacy 22/22 PASS, CI 대기. 전체 목록/alias·체크 2/3/4 [ ]·1/5. [계획](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/implement_plan.md).

P1.5 체크 2 진행(2026-12-31): 공유 blob의 bounded no-follow .refs와 가시 owner 링크 대조. 관련 112/112·삭제 31/31 로컬 PASS, CI 대기. 전체 artifact/권한 있는 owner·체크 2/3/4 [ ]·1/5 유지. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

P1.5 체크 2 진행(2026-12-31): 선택 installer pin의 명시적 no-follow byte 검증과 Cockpit caller 추가, 관련 110/110 로컬 PASS·CI 대기. 일반 Registry 조회와 READY 불변; 전체 artifact owner/manifest·체크 2/3/4 [ ]·1/5 유지. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

P1.5 체크 2 진행(2026-12-31): 선택 GGUF 무효 재할당의 실제 target UNKNOWN 정정은 제품 `77a5ccbdf277bf77b0287041421f690e07f78f31` CI 52854523388 필수 37/37 SUCCESS. 후속 Hub Delete 조회의 작은 파일 관측 hash와 이름만 비교 분리·외부 링크 무읽기 회귀 로컬 112/112 PASS, 제품 `03850e879fa1ab09c0a2ac63d1b3628113fcc802` CI 52862147856 필수 37/37 SUCCESS·선택 2 SKIPPED. 증거 head CI 별도 확인. [근거](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). 전체 byte manifest/owner 및 체크 2/3/4 [ ]·1/5 유지.

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P1.5 | Native Recipe·Engine·Lane 실제 소비 연결 | IN_PROGRESS | GOV-05 | [plan](docs/spark-ai-platform/plans/P1-core/P1.5-native-fusion/implement_plan.md) | `feat/p1.5-native-fusion` | Draft #22 1/5, native reader 부분 정정·입력 경계; 숫자 경계 CI 52424568824 및 직전 문서 CI 52425081193 SUCCESS 36/36, Cockpit caller head 9bac78904d84164bf12e341eeb5a8aef5e41fcff CI 52425859979 SUCCESS 36/36, 최신 문서 head db5ec63e4c39bee152ed1b78e68c2bac602b340a CI 52426289401 SUCCESS; Engine pin 첫 CI 52437529020 FAIL(시험 구문) 정정, head 0cb858218e786af6232429b0957fa547de772246 CI 52437752974 SUCCESS 37/37; 증거 문서 head CI 확인 필요; Cockpit Engine reader UNKNOWN 응답 정정 head 3df35d59326c6e969af2f989d0da08c18e35e1d2 CI 52443532900 SUCCESS 37/37(선택 2 SKIPPED), 로컬 5/5 PASS, native custom 크기·깊이·UTF-8·drafter 정수 보완 로컬 Recipe 48/48 PASS, CI 52503137874 Legacy current blob pin FAIL, 정확 새 blob으로 정정 후 Legacy 44/44·Recipe 48/48 로컬 PASS, 정정 head fe7d2c815b47924f03930b3397ae2e4dd83f9cab CI 52503493745 필수 37/37 SUCCESS·선택 2 SKIPPED; Registry index 외부 shard 경로/과대 입력 보완 로컬 74/74 PASS, head 8f8b09c4c9506259d9a5e035da027cab9f23685b CI 52558235471 필수 37/37 SUCCESS·선택 2 SKIPPED; 체크 2/3/4 미완료; P1.1~1.3 융합 미달; HF weight 링크 범위 관측 Registry 75/75·Recipe 49/49·Cockpit 관련 4/4 로컬 PASS, 제품 head 533d7c846ca93210ca59044dc80833b68b2e382b CI 52615810288 필수 37/37 SUCCESS·선택 2 SKIPPED, byte/owner 미완료; native vLLM metrics 유한성/범위 제품 head ebf020f26b0562f8277c9a80b30514b23c51dce8 CI 52626871768 필수 37/37 SUCCESS·선택 2 SKIPPED; 필수 load gauge 누락 UNKNOWN 후속 head fddcff21685eae9ebf49cf169538b24047ea67ee CI 52627828080 필수 37/37 SUCCESS·선택 2 SKIPPED, 로컬 Engine/Cockpit 8/8·Kolibri/Nemotron 30/30 PASS; 체크 2/3/4 미완료; served_snapshot 선택 링크 scope 정정, Registry/Fetch 94/94 로컬 PASS, 제품 head 4ff57170f3c43f22f939192a568edb043f1e985c CI 52669673395 필수 37/37 SUCCESS·선택 2 SKIPPED, byte/owner 미완료; index 지명 비표준 shard scope 정정, Registry/Fetch 96/96·checkpoint 8/8·Legacy 22/22 로컬 PASS, 제품 head 7c19452d02e179fac6f3d22e6e4a79044856e0cd CI 52671442463 필수 37/37 SUCCESS·선택 2 SKIPPED; Engine 빈 load UNKNOWN 정정, collector 132/132·family 69/69 로컬 PASS, 제품 head fcf0674f1a962c0c6fef6efda1176281f6c5e869 CI 52690390305 필수 37/37 SUCCESS·선택 2 SKIPPED, byte owner/manifest 미완료; llama.cpp·TensorFold 실제 load gauge 누락·무효 UNKNOWN, 관련 53/53(2회)·185/185 로컬 PASS 및 transcribe 시험 fixture 경합 정정, 제품 head 54dd842aa18ad2d9a6293c2d62b3b77d2fd58b29 CI 52723577733 필수 37/37 SUCCESS·선택 2 SKIPPED; 증거 head a91b87a94b097bc5c2df2b3ae5e8999af49121f3 CI 52724246567 필수 37/37 SUCCESS; SGLang 현재 load 요청 수 타입 오판 정정 로컬 186/186·53/53 PASS, 제품 head ffc55a028f6ce28a4ee0a22db7b9f1686dcef826 CI 52757359326 필수 37/37 SUCCESS·선택 2 SKIPPED; 증거 head e7bcd5d135d61eee52d736f861f12245347984fb CI 52758033976 필수 37/37 SUCCESS; SGLang 토큰 용량 무효/누락 UNKNOWN 로컬 collector/metrics 187/187·family 53/53 PASS, 제품 head 501a40cc9b2d8c1c207779b1b4da3e3f3ff71063 CI 52768805218 필수 37/37 SUCCESS·선택 2 SKIPPED; 증거 head a2dc7492c275373571f5378c9606a4b14a5c7081 CI 52769495323 필수 37/37 SUCCESS; 외부 index 사전 읽기 차단 Registry/Fetch 98/98 로컬 PASS, 제품 head 8d8bb6b568f22f59847dab09505ffbe0ad8f95f3 CI 52775897456 필수 37/37 SUCCESS·선택 2 SKIPPED; 증거 head cc27b897bba949b950c6295465888977c2e83bf3 CI 52776638738 필수 37/37 SUCCESS; 선택 GGUF 기대 pin Registry 조회 연결·bytes_verified=False, 관련 120/120 로컬 PASS, 제품 head 6f3c750daf2e0fe4198c9668239ef1c3d4975790 CI 52792448828 필수 37/37 SUCCESS·선택 2 SKIPPED; 증거 head CI 별도; 체크 2/3/4 [ ] |
| [ ] | P2.5 | Native 관측·메모리 정책 융합 정정 | TODO | P1.5 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.5-observation-memory-fusion/implement_plan.md) | `feat/p2.5-observation-memory-fusion` | Reserved; RO/MP·D1~D5 |
| [ ] | P2.6 | Native PLE·ATS·저장공간 및 예약·반환 융합 정정 | TODO | P2.5 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.6-ple-reservation-fusion/implement_plan.md) | `feat/p2.6-ple-reservation-fusion` | Reserved; PS/RL·RA |

P1/P2 기존 source DONE 체크는 그대로. [GOV-05 요구별·9축 정식 판정](docs/spark-ai-platform/plans/GOV-05-p1-p2-fusion-review/CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md)의 due 6행 CHANGE_REQUIRED와 일부 BLOCKED 해소 전 Phase 융합 PASS 및 영향 P3 제품 구현 READY 금지. P3.1 독립 source review 가능.

## P2 child — 실제 상태는 각 행 및 CURRENT, 선행 수용 게이트 적용

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [x] | P2.1 | Resource observation | DONE | P1 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.1-resource-observation/implement_plan.md) | `feat/p2.1-resource-observation` | 5/5; SOURCE_VERIFIED/TEST_DEFERRED, PR #14 MERGED·CI SUCCESS |
| [x] | P2.2 | Memory policy and unified accounting | DONE | P2.1 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/implement_plan.md) | `feat/p2.2-memory-policy` | 5/5 원본 패치 SOURCE_VERIFIED + TEST_DEFERRED; [최종 평가](docs/spark-ai-platform/plans/P2-resources/P2.2-memory-policy/FINAL-EVALUATION.md), D1~D5 HOLD, MP 30 TEST_DEFERRED/33 BLOCKED, CI 50688076263 SUCCESS; PR #15 MERGED, develop CI 50688314815 SUCCESS |
| [x] | P2.3 | PLE, ATS, storage and reservation/release | DONE | P2.2 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/implement_plan.md) | `feat/p2.3-ple-storage` | P2.3 DONE 5/5 원본 패치 한정, PR #16 MERGED, develop b902f06b606470790baea89dfb098b1800a8e927 / CI 52050621953 SUCCESS. P2.2 HOLD/PS·RL 48 BLOCKED 유지. [최종 평가](docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/FINAL-EVALUATION.md) |
| [x] | P2.4 | Fake GB10 resource acceptance | DONE | P2.3 | [plan](docs/spark-ai-platform/plans/P2-resources/P2.4-resource-acceptance/implement_plan.md) | `test/p2.4-resource-acceptance` | 5/5 source-only DONE, #17 MERGED/CI SUCCESS; 39/235(147 TEST_DEFERRED/88 BLOCKED), P9 NOT_RUN |

## P3 child — 실제 상태는 각 행 및 CURRENT, 선행 수용 게이트 적용

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P3.1 | Runtime journal and ownership | IN_PROGRESS | P2 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.1-runtime-journal/implement_plan.md) | `feat/p3.1-runtime-journal` | 원격 #18 Draft 1/5, 체크 2-F CI SUCCESS, GOV-05 의존 융합 평가 및 2-G 독립 source review; 실제 authority BLOCKED |
| [ ] | P3.2 | Lifecycle manager and model switching | TODO | P3.1 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.2-lifecycle-manager/implement_plan.md) | `feat/p3.2-lifecycle-manager` | Reserved |
| [ ] | P3.3 | Admission and queue | TODO | P3.2 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.3-admission-queue/implement_plan.md) | `feat/p3.3-admission-queue` | Reserved |
| [ ] | P3.4 | Pin priority and TTL | TODO | P3.3 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.4-pin-ttl/implement_plan.md) | `feat/p3.4-pin-ttl` | Reserved |
| [ ] | P3.5 | Runtime recovery and concurrency acceptance | TODO | P3.4 | [plan](docs/spark-ai-platform/plans/P3-orchestration/P3.5-runtime-acceptance/implement_plan.md) | `test/p3.5-runtime-acceptance` | Reserved |

## P4 child — 실제 상태는 각 행 및 CURRENT, 선행 수용 게이트 적용

| Done | ID | Task | Status | Dependencies | Plan | Branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P4.1 | Native gateway generalization | TODO | P3 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.1-native-gateway/implement_plan.md) | `refactor/p4.1-native-gateway` | Reserved |
| [ ] | P4.2 | OpenAI and Anthropic protocol | TODO | P4.1 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.2-openai-anthropic/implement_plan.md) | `feat/p4.2-openai-anthropic` | Reserved |
| [ ] | P4.3 | Ollama Adapter | TODO | P4.2 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.3-ollama-adapter/implement_plan.md) | `feat/p4.3-ollama-adapter` | Reserved |
| [ ] | P4.4 | Optional LiteLLM integration | TODO | P4.3 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.4-litellm-integration/implement_plan.md) | `feat/p4.4-litellm-integration` | Reserved |
| [ ] | P4.5 | Gateway acceptance | TODO | P4.4 | [plan](docs/spark-ai-platform/plans/P4-gateway/P4.5-gateway-acceptance/implement_plan.md) | `test/p4.5-gateway-acceptance` | Reserved |

## P5 child — 실제 상태는 각 행 및 CURRENT, 선행 수용 게이트 적용

| Done | ID | Task | Status | Dependencies | Plan | Branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P5.1 | Immutable Registry | TODO | P4 | [plan](docs/spark-ai-platform/plans/P5-registry/P5.1-registry/implement_plan.md) | `feat/p5.1-registry` | Reserved |
| [ ] | P5.2 | Safe SparkRun import | TODO | P5.1 | [plan](docs/spark-ai-platform/plans/P5-registry/P5.2-sparkrun-import/implement_plan.md) | `feat/p5.2-sparkrun-import` | Reserved |
| [ ] | P5.3 | Recipe Forge and activation | TODO | P5.2 | [plan](docs/spark-ai-platform/plans/P5-registry/P5.3-recipe-forge/implement_plan.md) | `feat/p5.3-recipe-forge` | Reserved |
| [ ] | P5.4 | Registry acceptance | TODO | P5.3 | [plan](docs/spark-ai-platform/plans/P5-registry/P5.4-registry-acceptance/implement_plan.md) | `test/p5.4-registry-acceptance` | Reserved |

## P6 child — 실제 상태는 각 행 및 CURRENT, 선행 수용 게이트 적용
| Done | Task | 내용 | 상태 | 선행 | Plan | Branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P6.1 | Benchmark | TODO | P5 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.1-benchmark/implement_plan.md) | `feat/p6.1-benchmark` | Reserved |
| [ ] | P6.2 | Tool / Agent Eval | TODO | P6.1 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.2-tool-agent-eval/implement_plan.md) | `feat/p6.2-tool-agent-eval` | Reserved |
| [ ] | P6.3 | Proposal-only Auto-Fix | TODO | P6.2 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.3-auto-fix/implement_plan.md) | `feat/p6.3-auto-fix` | Reserved |
| [ ] | P6.4 | Proposal-only Optimizer | TODO | P6.3 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.4-optimizer/implement_plan.md) | `feat/p6.4-optimizer` | Reserved |
| [ ] | P6.5 | AI Lab acceptance | TODO | P6.4 | [plan](docs/spark-ai-platform/plans/P6-lab/P6.5-lab-acceptance/implement_plan.md) | `test/p6.5-lab-acceptance` | Reserved |

## P7 child — 실제 상태는 각 행 및 CURRENT, 선행 수용 게이트 적용
| Done | Task | 내용 | 상태 | 선행 | Plan | Branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P7.1 | Control API and authentication | TODO | P6 | [plan](docs/spark-ai-platform/plans/P7-cockpit/P7.1-control-api/implement_plan.md) | `feat/p7.1-control-api` | Reserved |
| [ ] | P7.2 | Cockpit UI | TODO | P7.1 | [plan](docs/spark-ai-platform/plans/P7-cockpit/P7.2-cockpit/implement_plan.md) | `feat/p7.2-cockpit` | Reserved |
| [ ] | P7.3 | CLI and profiles | TODO | P7.2 | [plan](docs/spark-ai-platform/plans/P7-cockpit/P7.3-cli-profiles/implement_plan.md) | `feat/p7.3-cli-profiles` | Reserved |
| [ ] | P7.4 | UI and CLI acceptance | TODO | P7.3 | [plan](docs/spark-ai-platform/plans/P7-cockpit/P7.4-ui-acceptance/implement_plan.md) | `test/p7.4-ui-acceptance` | Reserved |

[P7 계획 수용 이력](docs/spark-ai-platform/workflow/TASK-HISTORY-05.md) — 계획 완료, 실제 TODO.

## P8 child — 실제 상태는 각 행 및 CURRENT, 선행 수용 게이트 적용

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P8.1 | Installer and migration | TODO | P7 | [plan](docs/spark-ai-platform/plans/P8-release/P8.1-installer/implement_plan.md) | `feat/p8.1-installer` | Reserved |
| [ ] | P8.2 | Backup and recovery | TODO | P8.1 | [plan](docs/spark-ai-platform/plans/P8-release/P8.2-backup-recovery/implement_plan.md) | `feat/p8.2-backup-recovery` | Reserved |
| [ ] | P8.3 | Hardware trial preparation | TODO | P8.2 | [plan](docs/spark-ai-platform/plans/P8-release/P8.3-hardware-acceptance/implement_plan.md) | `test/p8.3-hardware-acceptance` | Reserved |
| [ ] | P8.4 | Release candidate readiness and P9 handoff | TODO | P8.3 | [plan](docs/spark-ai-platform/plans/P8-release/P8.4-release-readiness/implement_plan.md) | `docs/p8.4-release-readiness` | Reserved |

[P8 계획 완료 이력](docs/spark-ai-platform/workflow/TASK-HISTORY-06.md) — 기존 기록 원문 보존.

## P9 child — 실제 상태는 각 행 및 CURRENT, 선행 수용 게이트 적용

| Done | ID | Task | State | Dependencies | Implementation plan | Reserved branch | PR |
|---|---|---|---|---|---|---|---|
| [ ] | P9.1 | Full unit and contract validation | TODO | P8 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.1-unit-contract/implement_plan.md) | `test/p9.1-unit-contract` | Reserved |
| [ ] | P9.2 | Full CPU and Fake GB10 integration | TODO | P9.1 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.2-cpu-integration/implement_plan.md) | `test/p9.2-cpu-integration` | Reserved |
| [ ] | P9.3 | Approved GB10 and engine validation | TODO | P9.2 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.3-gb10-engine/implement_plan.md) | `test/p9.3-gb10-engine` | Reserved |
| [ ] | P9.4 | Approved performance and stability validation | TODO | P9.3 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.4-performance-stability/implement_plan.md) | `test/p9.4-performance-stability` | Reserved |
| [ ] | P9.5 | Approved install and recovery validation | TODO | P9.4 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.5-install-recovery/implement_plan.md) | `test/p9.5-install-recovery` | Reserved |
| [ ] | P9.6 | Final validation and release acceptance | TODO | P9.5 | [plan](docs/spark-ai-platform/plans/P9-validation/P9.6-release-acceptance/implement_plan.md) | `docs/p9.6-release-acceptance` | Reserved |

## P9 예약 및 시험 정책 (2026-12-16)
[구현·검증 정책](docs/spark-ai-platform/workflow/IMPLEMENTATION-VALIDATION-POLICY.md) 및 [P9 상위 계획](docs/spark-ai-platform/plans/P9-validation/implement_plan.md). P1~P8 SOURCE_VERIFIED/TEST_DEFERRED 후 P9 집중 검증. P8.3/4 실기 및 릴리스 준비·인계, 원 시험 실행/승인 P9.3~6. P9.1~6 상세 계획/Task 등록, [P9 수용](docs/spark-ai-platform/plans/P9-validation/P9-PLAN-ACCEPTANCE.md). [이관 등록부](docs/spark-ai-platform/plans/P9-validation/TRANSFER-GROUP-INDEX.md) 572개 그룹/35 child, RA 원 ID 중복은 소유 Task와 복합 키로 구분. 기존 35 child 보존 + 6 = 41, parent 9개, 계획 50개. P0.8 기존 15개 + -5.9 = 16개, 13/16. 실제 P1~P9 TODO.

## Completion rules
[Task 완료 및 브랜치·분석 규칙](docs/spark-ai-platform/workflow/TASK-COMPLETION-RULES.md) — 기존 원문 및 동일 효력 보존. 체크리스트·실제 수용·운영 승인 분리 유지.

## Task별 소스 분석 체크포인트
[상세 체크포인트](docs/spark-ai-platform/workflow/TASK-SOURCE-ANALYSIS-CHECKPOINTS.md) — 기존 전수 표 및 분석 시점·누적 규칙의 원문을 분리 보존한다. 기존 Task 순서, 수용 조건 및 구현 전·후 분석 의무는 동일하다.

종료 규칙: 해당 Task PR의 최종 head에서 DONE/8개(또는 해당 계획의 전체) 체크 및 상태 문서를 일치시킨다. DONE은 수용된 작업 산출물 상태이며 PR 통합 여부는 별도 필드와 원격 PR 기록으로 구분한다. 미발생 merge SHA 또는 MERGED 상태는 예측 기록하지 않는다. GOV-02의 완료 표시는 이 정정 PR의 수용 대상이며 통합 결과는 원격 확인한다.


## 이전 Task 상세 이력 (원문 보존)
[TASK-HISTORY-03](docs/spark-ai-platform/workflow/TASK-HISTORY-03.md) — 기존 P0.4 종료 및 분할 이력 원문 보존, 이전 01/02 연결 유지. [TASK-HISTORY-04](docs/spark-ai-platform/workflow/TASK-HISTORY-04.md) — P1~P6 계획 수용 요약 원문 보존; 실제 TODO 및 선행 게이트 유지.

GOV-03: [필수 융합 수용](docs/spark-ai-platform/workflow/PHASE-FUSION-ACCEPTANCE.md), [P1/P2 초기 재점검](docs/spark-ai-platform/audits/P1-P2-FUSION-ACCEPTANCE-REVIEW.md) — P1/P2 기존 소스 DONE 보존, 신규 Phase 융합 CHANGE_REQUIRED. 정식 요구별 재평가/필요 정정 등록 후 영향받는 P3 실제 구현 READY 판정; 독립 검토 가능. 기존 HOLD/BLOCKED/권리/P9 유지.
