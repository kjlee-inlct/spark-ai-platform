# P1.5 — 기존 Recipe·Engine·Lane 제품 소비 연결

상태 IN_PROGRESS (1/5, 체크 1 source/caller 경계 완료) / SOURCE_ONLY / 신규 정정 leaf. 선행 GOV-05 통합. [GOV-05 정식 판정](../../GOV-05-p1-p2-fusion-review/CHECK-4-FUSION-VERDICT-AND-CORRECTIONS.md)에서 원 due 요구를 유지한다. branch는 Task 예약이며 실제 생성/PR은 선행 통합 및 최신 원격 확인 후. 기존 Alzeo baseline과 Git 이력 보존, 단일 native 권한, 운영/실기 변경 별도 승인. source-only PR의 DONE과 Phase 융합 PASS는 별도.

## 범위
- P1.1 RC-01~11: native reader의 immutable recipe identity/strict 검증·receipt를 안전한 읽기 경계에 연결한다.
- P1.2 EA-01~12: 기존 Lane registry/launcher/health/metrics의 소비자에 typed adapter를 좁게 연결하고 중복 제어자를 만들지 않는다.
- P1.3 LG-01~05: 실제 alias/provider와 관측 producer의 연결, 22/29/8 선언 및 기본값 보존을 확인한다.
- P1.4 harness는 기존 source 수용 자산으로 유지하며 새 제품 관련 시험과 원본 회귀를 추가한다.

## 체크리스트
- [x] 최신 기준선·원본 함수/시험·실제 caller 및 권리 재확인, 최소 diff/비중복 설계. [체크 1](CHECK-1-NATIVE-READER.md), R-03 G7 차단 명시.
- [ ] P1.1 실제 native recipe/identity 연결과 실패·기본값 회귀
- [ ] P1.2 engine/Lane·health·metrics 제품 연결과 기존 family 회귀
- [ ] P1.3 provider/관측 producer 연결, alias BLOCKED 해소 및 제품 시험
- [ ] 원 요구별 실제 제품 수용·관련 필수 시험/CI/리뷰, P2.5 인계

## 반복 중단과 수용 경로 재설정 (2027-01-02 KST)

기준 #22 `df166671e27d6ffb9688a08340ddcfcbc1eab58c`, CI 53213071030 필수 37/37 SUCCESS. 이것은 최근 cache/Hub/입력 정정의 검증일 뿐 P1.5 제품 수용 근거가 아니다. 동일한 부분 패치와 그 CI를 반복해도 1/5가 바뀌지 않는다는 사용자 지적을 반영한다.

- 체크 2: `dashboard/recipes.py::declared_component_sources`는 model/DFLASH의 repo@revision만 반환하며 `artifact_selection_complete=False`; `dashboard/registry.py::observe_declared_bytes`는 명시한 installer pin 일부만 검증한다. `core/contracts/recipe.py`/`identity.py`의 전체 model·auxiliary path/size/SHA256/receipt를 이 자료로 만들어서는 안 된다. 다음 제품 변경은 **실제 native 선택 파일 전부의 출처·고정 revision·pin을 수집하는 경로와 bounded byte reader를 원본 Recipe 소비자까지 한 세트로 연결**할 때만 착수한다. 자료 범위가 확정되지 않으면 체크 2는 BLOCKED로 기록하고 READY를 발행하지 않는다. 실제 대형 파일 읽기·장비 판정은 P8/P9 NOT_RUN으로 유지한다.
- 체크 3/4: `core/contracts/engine.py::ExpectedIdentity`의 health/metrics 관측은 plan/owner/generation이 묶여야 한다. 합성 `LegacyRecipeProvider`를 실제 alias로 승격하거나 native의 unit/start 시각만으로 owner를 합성하지 않는다. 체크 2의 source identity가 갖춰지기 전에는 기존 Cockpit 표시를 유지하고, 독립적으로 검증 가능한 원본 Engine/Lane consumer 연결만 변경 기능 정상·실패 시험과 함께 수행한다.
- 커밋 기준: 위 제품 경로의 소비자와 시험이 함께 바뀌지 않는 cache/Hub 표시의 추가 보정 또는 CI 증거만의 후속 커밋은 하지 않는다. 실제 결함이 발견되면 별도 근거와 수용 조건에 대한 영향을 먼저 평가한다. 체크 2/3/4와 최종 체크는 여전히 [ ], #22 Draft·P2.5 의존 보류다. [첫 repo revision byte 경계](CHECK-2-BYTE-OWNER-OBSERVATION.md).

## 실행 필요 검증의 책임 분리 (2027-01-01 KST)

사용자 지시에 따라 실제 모델/cache·GB10·engine 기동이 필요한 판정은 [P8/P9 인계표](EXECUTION-TRANSFER-P8-P9.md)에 등록한다. P8.3은 exact 후보·승인·한계·중단/복구 절차를 **준비**, P9.3은 별도 승인 후 실제 실행, P9.1/2는 원 RC/EA/LG 전수 및 CPU/Fake 통합 실행이다. 이관 항목은 NOT_RUN으로 남긴다. 위 체크 2/3/4의 실제 제품 코드·native caller 연결과 변경 기능의 정상/핵심 실패 최소 시험·경량 CI는 P1.5에 남는다. 실제 구현 부재·관련 시험 실패·보안/권리 차단을 실행 이관으로 완료 처리하지 않는다. P1.5 1/5 Draft와 P2.5 영향 게이트는 이 문서 변경만으로 해제하지 않는다.

## 체크 2 소유자 증명 생략 결정 (2026-12-31 KST)

사용자 결정에 따라 P1.5의 HF cache blob `.refs`/가시 링크에 대한 **소유자 증명은 수용 필수 조건에서 제외**한다. 기존 관측 코드는 선택 정보로 유지하며 `owner_refs=unknown`만으로 byte match를 실패 처리하지 않는다. 실제 선택 artifact의 완전한 목록·고정 revision·크기/SHA256, 출처·범위·부분/실패 상태, native 값/alias의 정확한 연결은 여전히 필요하다. 로컬 경로의 허용 root·symlink 범위, 삭제·실행 자원 권한과 원본 R-03 G7은 이 생략 대상이 아니다. 선행 문서의 owner 요구는 역사 기록으로 보존하고 이 Task 수용에 한해 본 결정이 우선한다. [체크 2](CHECK-2-IDENTITY-BOUNDARY.md).

뒤쪽 무효 pin으로 앞쪽 byte 관측 행이 부분 반환되던 입력 경계를 정정했다. 전체 선언을 읽기 전에 검사하며 관련 113/113 로컬 PASS, 신규 head CI 대기. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md). 체크 2/3/4 [ ]·1/5 유지.

Hub 출처 파일 목록의 누락·중복·무효 경로/크기를 실제 Cockpit Delete 미리보기에서 오류로 격리했다. 관련 67/67 로컬 PASS, 신규 head CI 대기. 이는 목록의 완전성 보증이 아니며 전체 artifact 출처·identity/alias는 계속 미완료. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

후속 `source_listing`으로 Hub 응답의 모든 파일과 SHA256/Git SHA1 구분·미검증 상태를 표시한다. 원격 전용 파일도 보이지만 native 복수 구성요소의 완전한 선택 목록은 아직 미확정. 관련 68/68 로컬 PASS, 신규 CI 대기. 체크 2/3/4 [ ]·1/5 유지. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

2027-01-01: 실제 snapshot entry와 Hub 응답 이름의 차이를 `local_entry_coverage`로 읽기 전용 조회하고 불완전 순회는 오류로 격리. 관련 123/123 로컬 PASS, 신규 head CI 대기. 이름 비교는 bytes·native 복수 구성요소의 전체 수용이 아니므로 체크 2/3/4 [ ]·1/5 유지. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

유효한 native Recipe의 model 및 DFLASH drafter `repo@revision`을 실제 Cockpit 조회에 읽기 전용 연결했다. Flash NEXTN의 별도 저장소는 합성하지 않는다. 관련 Recipe/Cockpit 91/91 로컬 PASS, 신규 CI 대기. 파일 선택·실제 bytes·identity 및 alias는 미완료, 체크 2/3/4 [ ]·1/5. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

후속 `drafter_relation`으로 DFLASH 별도 revision/NEXTN 모델 내부/none을 구분. 관련 91/91 로컬 PASS·CI 대기. 실제 파일 선택·bytes는 계속 미완료. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

Hub 응답 최상위 `sha`가 요청한 고정 revision과 일치하지 않으면 출처·Delete 일치 판정을 발행하지 않도록 보강했다. 관련 Registry/Cockpit 125/125 로컬 PASS·제품 `c4683aead00724adbe16aa8ca9747dea037272f1` [CI 53110146015](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53110146015) 필수 37/37 SUCCESS·선택 2 SKIPPED; 본 증거 head CI 별도; 응답 자체의 자기 보고이며 전체 artifact/bytes·alias는 미완료. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

Hub 파일 목록 응답을 고정 `repo@revision`에 결합하고 무효 식별자는 네트워크 전에 오류로 격리. 관련 Registry/Cockpit 124/124 로컬 PASS·CI 대기. Recipe source와 파일 선택/bytes의 실제 결합은 아직 미완료. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

원본 Hub/Delete의 LFS 메타데이터가 무효일 때 pointer `blobId`를 artifact digest로 대체하지 않도록 공통 reader를 정정하고 실제 Cockpit 회귀를 추가했다. 관련 126/126 로컬 PASS, 제품 `3f9930101f768e49afd120c5ffc38e3b21518097` [CI 53115691053](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53115691053) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md). 전체 선택 파일·bytes/alias는 미완료, 체크 2/3/4 [ ]·1/5 유지.

Native `model/drafter repo@revision`의 전체 일치·경로 구성요소와 Cockpit 출처 발행 경계를 정정했다. 관련 Recipe/Cockpit 130/130 로컬 PASS, 새 head CI 대기. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md). 전체 선택 파일/bytes·actual alias는 미완료, 체크 2/3/4 [ ]·1/5 유지.

원본 Recipe/Cockpit의 복수 cache `repo@revision` 보유 판정을 순서 독립으로 정정했다. 관련 149/149 로컬 PASS, 제품 `facdeec64ebeff56da9eb5218397fe2bcc84556d` [CI 53158954963](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53158954963) 필수 37/37 SUCCESS·선택 2 SKIPPED. 특정 Lane cache/byte identity·alias는 미완료. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md). 체크 2/3/4 [ ]·1/5 유지.

설치된 Lane의 unit/launcher가 읽는 cache 범위를 기존 Registry 관측에 적용해 on-box 합산 보유와 구별하는 `lane_cache_presence`를 실제 Recipe API/화면에 연결한다. 관련 195/195 로컬 PASS, 신규 head CI 별도. 이는 cache별 repo revision metadata이고 선택 파일 byte identity/alias가 아니므로 체크 2/3/4 [ ]·1/5 유지. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

초기 제출 `f95c28c5`의 손상된 Cockpit blob [CI 53166153742](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53166153742) 필수 FAIL은 보존한다. 정정 제품 head `a9b58d91312a915435e7f673bb42a8e79bff9940` [CI 53166319384](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53166319384) 필수 37/37 SUCCESS·선택 2 SKIPPED; 원격과 로컬 byte 대조 PASS. 이 증거 head CI 별도. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

설치 unit/launcher의 전체 주석 행에서 옛 HF cache를 실제 경로로 추출하던 원본 `cache_dirs`를 정정하고 실제 Cockpit Lane 조회까지 회귀했다. 관련 200/200 로컬 PASS, 제품 `826425c7434520d39b82c61ff5649fcdaf69febd` [CI 53212606807](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53212606807) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도. 파일 identity·alias 및 체크 2/3/4 [ ]·1/5 유지. [상세](CHECK-2-BYTE-OWNER-OBSERVATION.md).

## 수용 및 차단
제품 파일/함수·실제 native caller·diff·원 요구 ID별 증거, R-01/R-02/R-03의 실제 source/시험·권리 및 KEEP/REUSE/ADAPT/EXTEND/NEW 선택을 기록한다. 필수 관련 단위/계약/회귀와 경량 CI 및 코드 검토·Git 통합을 확인한다. 실행하지 않은 시험 PASS 금지. P9 전수/실기/운영 인증은 별개. P2 D1~D5 HOLD와 G7/복원 UNKNOWN은 해당 범위에서 해소되기 전 차단이다.
## 착수·체크 1 부분 (2026-12-28 KST)

[GOV-05의 실제 caller 평가와 native reader 정정](CHECK-1-NATIVE-READER.md). P3.1 #18 Draft가 선행 미달로 제품 구현 보류 중인 예외 상황에서 이 차단을 해소하는 P1.5 branch/PR을 develop에서 독립 착수한다. 중복 제품 권한·동일 파일 충돌은 사전 검토, 통합 전 최신 ref/CI/리뷰 확인. 이번 패치는 custom reader의 중복 키/NaN 거부와 정상 float 보존만; 첫 체크는 원본/참고 코드·제품 연결 전수 판단이 끝날 때까지 [ ] 유지. 정확 head CI 별도.

## 첫 제품 패치 검증 및 다음 범위 (2026-12-28 KST)

#22 Draft의 코드/시험 head `afbf50ad75a45a71f0cfa80e2b597b9af571d719` [경량 CI 52238364335](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52238364335) policy 필수 36/36 SUCCESS, 선택 2 SKIPPED. Native Recipe 회귀 step 21, Legacy 선언 step 12, Provider step 13 SUCCESS. 원본 source pin 기록은 바꾸지 않고 실제 reader 현재 blob pin만 갱신했다. 로컬/GB10 NOT_RUN. 체크 1의 엔진/Lane source·caller·권리 검토가 남아 0/5 유지. 다음은 cockpit.py::recipes_snapshot L9557~9597의 실제 read-only 호출과 native float·신규 schema/manifest 정수/출처 경계를 제품 영향까지 대조한 뒤, 기존 Lane registry/engine health/metrics 소비를 분석한다.

## 체크 1 마감 및 체크 2 재개 (2026-12-29 KST)

Native recipe/Cockpit/engine/Lane 실제 caller와 신규 pure 계약의 분리를 [체크 1](CHECK-1-NATIVE-READER.md)에 고정. reader 부분 패치의 head 834c4dfcb7813c600562f2b7eee6b05b97333348 [CI 52239135780](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52239135780) SUCCESS 36/36, 선택 2 SKIPPED. 기존 float/기본값 보존, RC/EA/LG 융합은 CHANGE_REQUIRED. 다음 체크 2에서 native 원 recipe의 artifact/정수 정책과 실제 input source를 read-only로 연결·검증; 근거 없는 synthetic promotion 금지. 이 문서 head CI 별도 확인.

## 체크 2 진행 중 — identity 입력 경계 (2026-12-29 KST)

[실제 native source 대비 schema/manifest 차이](CHECK-2-IDENTITY-BOUNDARY.md). engine-inputs fingerprint는 restart 입력 증거, registry cache scan은 partial presence, 원 계약은 전체 artifact byte manifest와 정수 option 정책; 이들을 동등 digest로 쓰지 않는다. 현재 1/5, 체크 2 [ ] 유지. 다음 실제 source-backed artifact inventory/owner와 native float 보존 경계 확인 후 제품 연결. R-03 G7 BLOCKED 및 P2/P3 게이트 유지.

## 체크 2 추가 원본 입력 검증 (2026-12-29 KST)

Native `dashboard/recipes.py::validate`에서 정수 serving flag의 소수/boolean과 float flag의 비유한 값을 거부한다. `json.loads`는 표준 상수 외에도 `1e309`를 Python infinity로 파싱하므로 기존 `load_custom`의 `parse_constant`만으로는 거부하지 못했다. 기본 `mem_fraction` 실수와 native/default·Context 모드는 유지하며 기존 `recipes_snapshot` consumer의 사용자 Recipe 오류 행으로 보고한다. 관련 `Validate`/`LoadCustom` 회귀를 기존 platform-ci 단계에서 실행한다. 이번 patch는 별도 immutable manifest/receipt 또는 alias READY를 부여하지 않으며 체크 2 [ ] / 전체 1/5. 새 head CI 별도 확인.

## 숫자 경계 제품 패치 검증

#22 head `54047efc87f030a8df7d0e507aca727e7f87881f`의 [platform-ci 52424568824](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52424568824) 필수 policy 36/36 SUCCESS, 선택 history/probe 2 SKIPPED. 원본 `Validate/LoadCustom` 변경 관련 시험이 필수 Recipe 단계에서 실행됨. 정적 diff 검토에서 원본 float 기본값과 custom error 반환을 유지하고 비유한 수·정수형 flag 분기만 거부함을 확인. 로컬/실기/전체 CPU NOT_RUN. 체크 2의 전체 immutable identity/manifest와 실제 alias 연결은 [ ] 유지, 최종 수용 전 제품 시험·리뷰 지속.

## 체크 2 제품 caller 입력 격리

`dashboard/cockpit.py::recipes_snapshot`에서 유효하지 않은 custom JSON 객체는 `file/errors`만 노출하고 `recipe=None`으로 반환한다. 유효하지 않은 built-in installer/template Recipe도 기존 `rp.validate`로 검사한 뒤 id/lane만 표시하는 invalid 행으로 제한한다. JSON 지수 `1e309` 또는 잘못된 숫자 타입을 UI/응답에서 원본 객체로 재노출하지 않는다. 정상 custom float, built-in 기본값, 기존 `recipeRow` 오류 행을 유지한다. `dashboard/tests/test_cockpit_recipe_snapshot.py::RecipeSnapshot`의 실제 Cockpit 호출 및 `json.dumps(..., allow_nan=False)` 회귀를 기존 필수 원본 Recipe step에 추가. 이번 head CI 별도; 체크 2 identity/manifest/alias 전수 미완료, 전체 1/5 유지.

## Cockpit caller 패치 검증 (2026-12-29 KST)

제품 caller head `9bac78904d84164bf12e341eeb5a8aef5e41fcff` [CI 52425859979](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52425859979) policy 36/36 SUCCESS, 선택 2 SKIPPED. 기존 Recipe 필수 step에서 native validator·실제 Cockpit snapshot 회귀를 실행, diff 검토에서 유효 Recipe와 UI 오류 행 처리 보존 및 무효 자료 격리 확인. 새로운 영구 증거 head CI 별도 확인. 체크 2의 immutable manifest/receipt·actual alias는 미완료, P1.5 1/5.

## 체크 3 독립 원본 Engine pin 결함 정정 (2026-12-29 KST)

[원본 `runs_pin`과 실제 Cockpit caller](CHECK-3-ENGINE-PIN-BOUNDARY.md)의 부분 문자열 false positive를 정확 참조 비교로 수정하고 관련 원본·제품 caller 회귀를 필수 경량 CI에 추가한다. P1.2 health/metrics/typed adapter 연결을 완료한 것이 아니므로 체크 3 [ ], 체크 2 artifact identity [ ], 전체 1/5 유지. 직전 문서 head `db5ec63e4c39bee152ed1b78e68c2bac602b340a` [CI 52426289401](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52426289401) 필수 36/36 SUCCESS; 신규 head CI 별도 확인.

제출 CI 52437529020 FAIL: 신규 `test_cockpit_code.py`의 줄 연장 백슬래시 중복으로 SyntaxError. 제품 판정 결과 아님; 괄호로 묶은 context manager 구문으로 정정하고 정확한 새 head CI를 다시 확인한다. FAIL 이력 보존.

정정 head `0cb858218e786af6232429b0957fa547de772246` [CI 52437752974](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52437752974) 필수 policy 37/37 SUCCESS, 선택 2 SKIPPED. 신규 Engine/Cockpit 단계의 exact image 판정 및 실제 caller 회귀 통과. 기존 FAIL 이력 유지; 체크 3 전체 health/metrics·typed adapter, 체크 2 identity는 미완료. 이 증거 문서 head CI 별도 확인.

## 체크 3 독립 UNKNOWN 응답 정정

[Engine 입력 reader 실패 시 원본 Cockpit 행](CHECK-3-ENGINE-PIN-BOUNDARY.md)을 `pinned/window=None`으로 일관되게 반환하고 실제 `collect_engine_table` 회귀를 필수 경량 단계에 추가했다. 로컬 관련 5/5 PASS, 제출 head CI 별도 확인. Recipe identity 및 health/metrics typed adapter·provider는 미완료; 체크 2/3/4 [ ], 전체 1/5 유지.

제품 패치 head `3df35d59326c6e969af2f989d0da08c18e35e1d2` [CI 52443532900](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52443532900) 필수 policy 37/37 SUCCESS, 선택 2 SKIPPED; 기존 필수 Engine/Cockpit 단계의 신규 collector 시험 통과. 본 기록 head CI 별도. 체크 2/3/4 미완료, 1/5 유지.

## 체크 2 native custom 입력 부분 정정

[원본 custom 파일 경계](CHECK-2-IDENTITY-BOUNDARY.md): UTF-8·크기·깊이 실패는 개별 오류 행, drafter 정수 flag bool 거부. 실제 Cockpit caller 포함 기존 필수 Recipe 48/48 로컬 PASS; 첫 깊이 시험 FAIL 후 정정. 새 head CI 별도. 전체 identity/manifest·alias 미완료로 체크 2 [ ], 전체 1/5.

## 제출 CI current source pin 정정

제출 head `cc889e6790a4bd791338b4a213d033bf512ef7e2` [CI 52503137874](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503137874) 필수 FAIL: Legacy Lane 선언 호환 단계의 `test_reference_blobs`가 변경된 `dashboard/recipes.py`의 이전 current blob `5a331f41b24a5b44489d6e096993d2eeb970b14b`를 기대했다. 원본 역사 blob `8b76892e26c1f36a56c33ddb992df54b184cc5cb`은 보존하고, current exact pin만 실제 새 blob `87b42719d78d93d93dda550a242fdfd7e08d43e2`로 갱신. 정책/fixture를 제거하거나 실패를 PASS로 재분류하지 않는다. 정정 후 Legacy 44/44, Recipe 48/48 로컬 PASS; 새 head CI 별도 확인.

## 정정 제품 head CI 확인

정정 head `fe7d2c815b47924f03930b3397ae2e4dd83f9cab` [CI 52503493745](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503493745) policy 필수 37/37 SUCCESS(원본 Recipe 및 Legacy source pin 단계 포함), 선택 history/probe 2 SKIPPED. 직전 52503137874 FAIL 이력 유지. 전체 CPU/GB10/운영 NOT_RUN; native 파일 오류 격리 부분 검증만, P1.5 체크 2/3/4 [ ] 및 1/5 유지. 이 증거 문서 head CI 별도 확인.

## 체크 2 Registry 부분 정정 (2026-12-30 KST)

[실제 index shard 경로](CHECK-2-IDENTITY-BOUNDARY.md)의 외부 경로 오인을 막고 1 MiB/UTF-8/재귀 오류 경계를 추가. 기존 Registry 73/73 및 Cockpit UNKNOWN 국소 11/11 로컬 PASS, 신규 head CI 별도. byte manifest/owner/actual alias 미연결, 체크 2 [ ]·전체 1/5 유지.

## Registry 제품 head CI 확인

제품 head `8f8b09c4c9506259d9a5e035da027cab9f23685b` [CI 52558235471](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52558235471) policy 필수 37/37 SUCCESS(원본 Registry 단계 포함), 선택 2 SKIPPED. byte manifest/owner/actual alias 미완료, P1.5 체크 2/3/4 [ ]·1/5. 본 증거 head CI 별도 확인.

## 체크 2 HF weight 링크 범위의 제품 소비

[경로 관측 근거](CHECK-2-IDENTITY-BOUNDARY.md)에 따라 원본 Registry가 snapshot의 weight/index symlink를 자기 저장소 blob 경유로 읽는지 확인한다. repo blob이 허브 공유 저장소를 가리키는 정상 구조를 보존한다. 범위 밖은 `complete=False`, Cockpit Recipe/target 응답은 `UNKNOWN`; 원본 `snapshot_complete` 자체의 fetch 존재 판정은 유지한다. 기존 삭제/fetch/운영 권한 변경 없음. Registry 75/75, Recipe 49/49, Cockpit 관련 4/4 로컬 PASS; 신규 head CI 확인 전. `weight_link_scope_complete`는 byte hash·소유권 증거가 아니므로 체크 2 [ ], 전체 1/5. 다음은 실제 native artifact inventory와 trusted owner/byte reader, float 의미 보존 및 actual alias의 명시적 BLOCKED 해소.

제품 head `533d7c846ca93210ca59044dc80833b68b2e382b` [CI 52615810288](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52615810288) 필수 37/37 SUCCESS, 선택 2 SKIPPED. 증거 기록 head CI 별도. 체크 2/3/4 [ ], 1/5.

## 체크 3 native vLLM metrics 부분 보완

[원본 Engine/Cockpit 경계](CHECK-3-ENGINE-PIN-BOUNDARY.md): `vllm_metrics_facts`가 숫자 구문 `1e309`를 무한대로 수용하던 결함을 원본 함수와 기존 `collect_engine_fast` UNKNOWN 경계에서 정정한다. 인식한 표본의 finite/nonnegative, 요청 수 정수, KV 사용률 0..1, counter 합계 유한성 검증. 정상 Kolibri/Nemotron 경로 유지. Engine/Cockpit 7/7 및 관련 Kolibri/Nemotron 29/29 로컬 PASS, 신규 head CI 별도. P1.1 byte owner/identity와 P1.2 typed adapter·P1.3 실제 alias/producer 미완료, 체크 2/3/4 [ ]·1/5 유지.

첫 제품 head `ebf020f26b0562f8277c9a80b30514b23c51dce8` [CI 52626871768](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52626871768) 필수 37/37 SUCCESS·선택 2 SKIPPED. 후속 원본 load 경로의 누락 gauge를 `require_load`로 거부하고, 기존 부분 parser 소비·정상 fixture 보존. Engine/Cockpit 8/8·Kolibri/Nemotron 30/30 로컬 PASS, 신규 head CI 별도. 체크 3 [ ]·전체 1/5 유지.

## 체크 2 실제 선택 snapshot 판정 부분 정정

[원본 Registry와 Cockpit 경계](CHECK-2-IDENTITY-BOUNDARY.md): `served_snapshot`의 독립 완료 경로에도 선택된 weight/index symlink의 자기 blob 경유 검사를 적용한다. 선택하지 않은 비디오 파티션과 전체 저장소 relocation은 기존 유효 경로로 보존. Registry/Fetch 관련 94/94 로컬 PASS, 정책·경로·인벤토리 PASS, 신규 head CI 별도. 이 판정은 bytes/owner/manifest 증명이 아니므로 체크 2/3/4 [ ], 전체 1/5 및 P2.5→P2.6→#18 영향 보류.

제품 head `4ff57170f3c43f22f939192a568edb043f1e985c` [CI 52669673395](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52669673395) 필수 policy 37/37 SUCCESS·선택 2 SKIPPED. 제품 코드/시험은 그대로, 본 증거 head의 CI는 별도 확인한다. 체크 2/3/4 [ ], 1/5 유지.

## 체크 2 index 지명 shard 범위 보완

[실제 원본 reader/caller와 회귀](CHECK-2-IDENTITY-BOUNDARY.md)에 따라 index의 `weight_map`이 지명한 비표준 확장자 shard도 Registry와 Cockpit의 링크 범위 판정에 포함한다. 첫 두 국소 FAIL을 수정·재실행하여 Registry/Fetch 96/96, checkpoint whole 8/8, Legacy 22/22, 정책·경로·인벤토리 PASS. 신규 head CI 별도; byte owner/manifest·actual alias 미완료로 체크 2/3/4 [ ], 전체 1/5 유지. 다음 단계는 신뢰 가능한 source-backed inventory·byte reader와 native float 의미 손실 없는 변환 판정.

제품 head `7c19452d02e179fac6f3d22e6e4a79044856e0cd` [CI 52671442463](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52671442463) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ], P1.5 1/5 유지.

## 체크 2 출처 재평가·체크 3 독립 관측 정정

[실제 byte 출처](CHECK-2-IDENTITY-BOUNDARY.md)는 선택 파일 pin/크기 관측에 한정하며 전체 trusted manifest가 없어 체크 2 [ ] 유지. 독립적으로 [원본 Cockpit load caller](CHECK-3-ENGINE-PIN-BOUNDARY.md)의 빈·무효 행이 직전 healthy 상태를 유지하던 결함을 수정하고 실제 collector 132/132·family 69/69·정책/경로 PASS. 신규 제품 head CI 별도. 체크 3 typed adapter와 체크 4 provider/producer는 미완료, 전체 1/5 및 P2.5→P2.6→#18 영향 보류.

제품 head `fcf0674f1a962c0c6fef6efda1176281f6c5e869` [CI 52690390305](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52690390305) 필수 37/37 SUCCESS·선택 2 SKIPPED. 증거 문서 head CI 별도, 체크 2/3/4 [ ]·1/5 유지.

## 체크 3 native family load 경계 확장

[원본 Engine/Cockpit 실제 caller](CHECK-3-ENGINE-PIN-BOUNDARY.md): llama.cpp/TensorFold의 실제 load에서 두 요청 수 gauge 누락·무효를 UNKNOWN으로 전달, 부분 panel parser 보존. HTTP fixture 통합 53/53 및 metrics/collector 185/185 로컬 PASS. transcribe 시험의 백그라운드 lock 선해제 결함을 수정하고 53건 묶음 2회 재실행 예외 없음. 신규 head CI 별도. typed adapter/전체 owner·byte manifest/actual alias 미완료, 체크 2/3/4 [ ]·1/5 유지.

후속 head `fddcff21685eae9ebf49cf169538b24047ea67ee` [CI 52627828080](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52627828080) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 문서 head CI 별도. actual byte/owner/alias 및 typed adapter/health·metrics 전체 수용 미달, P2.5→P2.6→#18 영향 구현 보류.

제품 head `54dd842aa18ad2d9a6293c2d62b3b77d2fd58b29` [CI 52723577733](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52723577733) 필수 37/37 SUCCESS(Engine 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; P1.5 체크 2/3/4 [ ]·1/5 유지.

## 체크 3 SGLang 요청 수 현재 route 소비 경계

[실제 R-01 caller와 시험](CHECK-3-ENGINE-PIN-BOUNDARY.md): `/v1/loads?include=core` 요청 수의 손실성 정수 변환을 제거해 무효·누락 행을 UNKNOWN으로 전달. `/get_load` fallback 및 정상 route 보존. Cockpit/metrics 186/186, 기타 family 53/53, 정책/경로 18/18 로컬 PASS, 신규 head CI 별도. byte identity·typed adapter·실제 provider/producer 미완료로 체크 2/3/4 [ ]·1/5 유지; P2.5→P2.6→#18 의존 구현 보류.

제품 head `ffc55a028f6ce28a4ee0a22db7b9f1686dcef826` [CI 52757359326](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52757359326) 필수 37/37 SUCCESS(원본 Engine/Cockpit 소비 경계 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ], P1.5 1/5 유지.

## 체크 3 SGLang 토큰 용량 소비 경계

[원본 현재 load route와 실제 Cockpit 소비](CHECK-3-ENGINE-PIN-BOUNDARY.md): 손실성 정수 변환으로 누락·무효 토큰 총량/사용량을 정상 pool로 오인하지 않도록 정정. 기존 정상/404 fallback 보존. Cockpit/metrics 187/187·기타 family 53/53 및 정책/경로 18/18 로컬 PASS; 신규 head CI 별도. 전체 owner/byte manifest·typed adapter·실제 provider/producer 미완료, 체크 2/3/4 [ ]·P1.5 1/5 및 P2.5→P2.6→#18 의존 구현 보류.

제품 head `501a40cc9b2d8c1c207779b1b4da3e3f3ff71063` [CI 52768805218](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52768805218) 필수 37/37 SUCCESS(Engine 소비 경계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

## 체크 2 선택 index 사전 범위 판정

[원본 Registry 및 실제 Cockpit caller](CHECK-2-IDENTITY-BOUNDARY.md): 외부 index symlink는 JSON 파싱 전에 범위 밖으로 격리. Registry/Fetch 98/98, 정책/경로 18/18 로컬 PASS, 신규 head CI 별도. byte owner/manifest·typed adapter·실제 provider/producer 미완료이므로 체크 2/3/4 [ ]·1/5 유지.

제품 head `8d8bb6b568f22f59847dab09505ffbe0ad8f95f3` [CI 52775897456](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52775897456) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

## 체크 2 원본 GGUF pin 선언의 조회 연결

[선택 installer 선언 및 실제 Registry caller](CHECK-2-IDENTITY-BOUNDARY.md): 세 GGUF target의 SHA256/크기 기대값만 `declared_artifacts`, `bytes_verified=False`로 노출. Registry/Fetch/transcribe 120/120, 정책/경로 18/18 로컬 PASS, 신규 head CI 별도. byte owner/실제 검증·전체 manifest·typed adapter/provider 미완료, 체크 2/3/4 [ ]·P1.5 1/5 유지.

제품 head `6f3c750daf2e0fe4198c9668239ef1c3d4975790` [CI 52792448828](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52792448828) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

## 체크 2 진행 — GGUF 선언 재할당 충돌

기존 `declared_file_pins`는 무효 재할당을 세지 않아 이전 유효 SHA/크기를 기대 선언으로 노출할 수 있었다. 원본 Registry reader의 단순 할당 개수를 먼저 확인하는 작은 정정과 앞·뒤/들여쓴 무효 재할당 회귀를 [체크 2](CHECK-2-IDENTITY-BOUNDARY.md)에 기록했다. 선택 선언만의 정정이며 전체 byte manifest/owner와 실제 alias·typed adapter는 미완료. 체크 2/3/4 [ ], P1.5 1/5 Draft 및 P2.5→P2.6→#18 영향 보류. 제품 head `ec6cf02cec0ec5b65c8ad3cdf2003caac9d60d5e` CI 52850742320 필수 37/37 SUCCESS·선택 2 SKIPPED; 본 근거 head CI 별도 확인.

후속 제품 caller 검토에서 `declared=[]`이어도 `pinned_files`의 첫 유효 경로로 target 상태가 진행함을 확인했다. 선택 선언·경로 불일치를 기존 `_read_once`의 `missed/why/targets`에 전파하고 실제 Registry 응답 UNKNOWN을 기존 필수 시험에 추가했다. [체크 2 후속](CHECK-2-IDENTITY-BOUNDARY.md); 관련 로컬 100/100·정책 10/10·경로 8/8 PASS, 제품 head `77a5ccbdf277bf77b0287041421f690e07f78f31` CI 52854523388 필수 37/37 SUCCESS·선택 2 SKIPPED. 체크 2/3/4 [ ]·1/5 및 의존 보류 유지.

다음 원본 제품 경계: [체크 2 Hub 비교](CHECK-2-IDENTITY-BOUNDARY.md)에서 기존 `registry.upstream_verdict`의 이름/크기 판정과 실제 bytes 관측을 분리한다. 작은 scoped 파일의 hash가 기대와 다르면 `differs`, 큰 이름 일치 blob은 기존 Delete `identical` 의미를 보존하되 `name_only`로 표시한다. 외부 링크 내용은 읽지 않는다. 실제 Cockpit 미리보기/원본 Registry 회귀를 필수 단계에 포함, 관련 112/112·정책 10/10·경로 8/8 로컬 PASS. 제품 `03850e879fa1ab09c0a2ac63d1b3628113fcc802` [CI 52862147856](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52862147856) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도 확인. 전체 소유자/byte manifest 및 체크 2/3/4 [ ], 1/5 Draft·의존 보류 유지.

명시적 선택 pin byte 조회를 기존 Registry·Cockpit 제품 경로에 추가했다. 자동 조회에서 대형 모델 해시를 수행하지 않으며 전체 inventory/owner·float/alias는 미완료. [체크 2](CHECK-2-IDENTITY-BOUNDARY.md), 관련 110/110 로컬 PASS·CI 대기. 체크 2/3/4 [ ]·1/5 유지.

후속 owner 경계: 기존 공유 blob .refs와 가시 링크를 대조하고 sidecar를 bounded no-follow로 읽는다. byte match와 owner_refs는 독립이며 전체 권한/manifest·체크 2/3/4 [ ]·1/5 유지. [체크 2](CHECK-2-IDENTITY-BOUNDARY.md).
