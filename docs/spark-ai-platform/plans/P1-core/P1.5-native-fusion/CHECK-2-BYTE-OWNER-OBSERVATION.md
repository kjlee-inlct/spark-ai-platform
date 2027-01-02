# P1.5 체크 2 — 선택 blob byte와 저장 링크 관측

## Native Recipe의 model/DFLASH revision 전체 조회 (2027-01-02 KST)

입력 #22 `1f09138d38b1ef8ea9ee4be769d0280dfdf189cd`. 원본 `rp.builtin/declared_component_sources`에서 model과 DFLASH drafter의 정확한 repo@revision을 읽고, 명시적 도구 `tools/observe_native_recipe_bytes.py`가 설치 Lane cache 하나에 대해 각 Hub 응답의 최상위 `sha`·파일명/크기/해시 종류를 확인한다. `rg.verify_hub_revision_bytes`는 snapshot 이름 집합의 완전한 대조 후 기존 no-follow scoped reader로 LFS SHA256 또는 Git blob SHA1의 실제 내용을 streaming 비교하고, Git SHA1 일치 파일의 관측 SHA256도 반환한다. 모든 구성요소의 metadata를 먼저 검사해 뒤쪽 무효 응답으로 앞쪽 byte를 읽지 않는다. 한 구성요소라도 누락·변조·외부 링크·불명 digest이면 전체 결과는 false. 자동 cache scan/READY/실행 경로에는 연결하지 않는다. 원본 R-01 Recipe/Registry/Cockpit 확장이고 R-02/R-03 코드는 복사하지 않았다.

이 결과의 범위는 **Hub 응답이 열거한 두 저장소 revision의 로컬 파일 내용**이다. Hub 응답 목록 자체의 누락 가능성, 설치 후 rewrite, flash NEXTN/PLE 산출물·tokenizer/auxiliary의 실제 선택 관계, TOCTOU 및 전체 v1 Recipe manifest는 아직 증명하지 못한다. 따라서 `artifact_selection_complete=False`, Recipe `bytes_verified=False`, actual alias/provider/Engine generation 권한 없음. 원본 repo 전체 파일이 선택 파일보다 넓거나 다른 실제 경로를 가질 수도 있다. 체크 2/3/4 [ ], P1.5 1/5 Draft·P2.5 보류. 작은 합성 snapshot에서 정상 LFS+Git+빈 파일·DFLASH 양 구성요소와 변조/누락/중복/잘못된 revision을 기존 필수 Registry/Recipe CI selector로 검증; 관련 로컬 51/51 PASS, 실제 대형 파일/Hub/GB10/운영 NOT_RUN, 새 head CI 별도 확인.

상태 ACTIVE / SOURCE_ONLY / P1.5 1/5, 체크 2 [ ]. 입력 PR #22 `25ab2270ddc4d42d5451dddcda6804a98ce485e5`. 원문 이동: `CHECK-2-IDENTITY-BOUNDARY.md` 입력 blob `f6659f4f1b3d482b7c884a291aff3f2690d016bf` L129–끝. 선행 [체크 2 인덱스](CHECK-2-IDENTITY-BOUNDARY.md); 전체 owner/manifest·실제 alias는 미완료.

## 원본 Hub 비교의 관측 byte와 이름 판정 분리 (2026-12-31 KST)

입력 #22 `91fc55ec8121770e997a0563d13f5a897b2ed7f8`, R-01 `dashboard/registry.py::upstream_verdict/_hashes` 현재 blob은 이 입력의 `dashboard/registry.py`(`a06488152549f7f171b0d2dc51c39465ef747394`) L942–1004, 실제 `dashboard/cockpit.py::hub_verdict/repo_delete_plan` blob `4533b2aa73e73e9202b999a454e1cf21f894a753` L8560–8615. 기존 Delete 미리보기의 Hub 비교는 blob 파일명과 크기가 일치하면 실제 bytes를 읽지 않고 `same/identical`로 판정한다. 원본 `gguf-fetch.py::whole`도 캐시 재사용 시 크기 판정이고, 새 Recipe 전체 manifest/owner가 아니다.

기존 Registry reader를 EXTEND해 **1 MiB 이하의 이름 일치 파일**은 기존 `_hashes`로 Git blob oid/SHA256를 실제 비교하고, 일치 경로를 `observed_hash_matches`로 따로 노출한다. 이름만 확인한 큰 링크는 `name_only`로 남기고 기존 Delete 판정 `same/identical`의 의미는 보존한다. 저장소 자체 blob 또는 기존 허용된 공유 blob을 경유하지 않는 symlink는 내용 읽기 없이 `unverified`, `identical=False`로 격리한다. 작은 파일의 같은 길이 내용 변조와 외부 symlink의 무읽기, 정상 공유 blob·대형 이름만 비교, 실제 `repo_delete_plan` 응답의 두 종류를 기존 시험에 추가했다. 필수 Registry CI 단계에 실제 Cockpit caller 회귀를 하나 더 등록한다. R-02 후보 권리 G1/G2/G6 및 R-03 G7 차단은 그대로이며 외부 코드 이식 없음.

이는 요청 시점의 파일 경로·Hub 파일 목록에 대한 **부분 관측**이다. `name_only` 및 이전 `identical`은 실제 byte proof가 아니고 `observed_hash_matches`도 TOCTOU/권한 있는 owner/전체 snapshot manifest 또는 Recipe digest의 지속 증거가 아니다. `complete`·실제 alias·READY로 승격하지 않는다. P1.5 체크 2/3/4 [ ], 1/5 Draft, P2.5→P2.6→#18 의존 구현 보류 및 전체 CPU/GB10/운영 NOT_RUN. 신규 head CI 확인 필요.

검증(로컬 Python 3.12, SOURCE_ONLY): `python3 -m unittest dashboard.tests.test_registry_delete_repo dashboard.tests.test_cockpit_delete_repo dashboard.tests.test_registry dashboard.tests.test_registry_stale_incomplete -q` 112/112 PASS(exit 0), `python3 tests/test_platform_ci.py` 10/10 PASS, `python3 tests/test_layout.py` 8/8 PASS, `python3 tools/platform_ci.py` 문서/Task/경로 PASS, `python3 tools/platform_ci.py --syntax --base origin/develop` exit 0 및 `git diff --check` PASS. 첫 신규 Cockpit fixture는 해시명 없는 blob이라 `observed_hash_matches`가 정상 반환돼 예상 `name_only=[]`와 달랐고, 실제 해시명 blob으로 고친 뒤 전체 재실행했다. 외부 링크 무읽기 시험은 `_hashes` spy로 확인.

제품 `03850e879fa1ab09c0a2ac63d1b3628113fcc802` [CI 52862147856](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52862147856): PR #22 필수 policy 37/37 SUCCESS(Registry·실제 Cockpit caller 회귀 포함), 선택 history-evidence·p03-runner-probe 2 SKIPPED. 체크 2/3/4 [ ]·P1.5 1/5 Draft 유지; 이 증거 head CI는 별도로 확인한다.

## 선택 선언의 명시적 byte 관측 (2026-12-31 KST)

R-01 `dashboard/registry.py::declared_file_pins`와 Cockpit `_read_once`의 안정 선언을 입력으로 `observe_declared_bytes`를 EXTEND하고 `observe_target_declared_bytes`를 명시적 caller로 추가했다. snapshot의 중첩 디렉터리·repo blob·공유 blob은 no-follow FD로 열고 SHA256를 streaming 비교한다. 외부 1·2차 링크는 읽지 않고 UNKNOWN, 크기/내용 불일치는 mismatch. 자동 Registry/Library 요청에서는 호출하지 않아 대형 GGUF를 매번 해시하지 않는다. 정상/변조/공유/외부 링크와 실제 Cockpit caller 회귀 110/110 로컬 PASS, 정책 10/10·경로 8/8 PASS, 새 head CI 대기.

반환 `scope=declared_only`, `all_declared_match`는 선택 installer 선언 파일의 **호출 시점 byte 일치**만 의미한다. 전체 native Recipe inventory·권한 있는 owner·provenance/receipt·TOCTOU 및 실제 alias/READY는 미검증. 체크 2/3/4 [ ]·1/5 유지; R-03 G7 차단 및 SOURCE_ONLY.

명시 실행: `python3 tools/observe_declared_bytes.py transcribe --cache <Registry의 cache 경로>`; JSON의 `match/mismatch/unknown`과 exit 0/2를 반환한다. 임시 캐시의 실제 CLI 정상·변조 회귀를 필수 Registry 단계에 추가.

공유 blob의 `.refs`는 원본 삭제 계획의 가시 링크 그래프와 대조하고 1 MiB·no-follow로 읽는다. 일치만 `owner_refs=consistent`; 누락·불일치·경합은 UNKNOWN. 이는 관측된 저장 경로 관계이며 권한 있는 소유자/전체 manifest 증명은 아니다. 관련 112/112·삭제 31/31 로컬 PASS, CI 대기.

## 현재 수용 결정 (2026-12-31 KST)

사용자 지시로 이 Task의 소유자 증명 게이트를 생략한다. 위 `owner_refs`는 관측 정보로만 유지하며 UNKNOWN이어도 byte match를 뒤집지 않는다. 전체 artifact 범위·해시·root/링크 안전과 실행·삭제 권한은 여전히 별개다.

## 선언 집합의 원자적 입력 검사 (2026-12-31 KST)

R-01 `dashboard/registry.py::observe_declared_bytes`는 뒤쪽 pin의 경로·SHA256·크기가 무효여도 앞쪽 pin의 byte를 먼저 읽고 관측 행을 부분 반환했다. 선언 전체를 먼저 검사하도록 정정하여 무효 집합은 파일을 읽지 않고 `files=[]`, `all_declared_match=False`로 반환한다. 뒤쪽 경로 이탈·해시 오류·boolean 크기 회귀는 실제 읽기 호출 금지 spy로 검증했다. Registry/Fetch 관련 113/113, 정책 10/10·경로 8/8 로컬 PASS; 신규 head CI 별도 확인. 선택 installer 선언만 다루며 전체 artifact 목록·출처 및 실제 alias는 미완료, 체크 2/3/4 [ ]·P1.5 1/5 Draft 유지.

## Hub 파일 목록의 출처 입력 경계 (2026-12-31 KST)

R-01 `dashboard/cockpit.py::hub_verdict`는 `siblings` 누락·빈 목록을 `[]`로 바꾸고, `registry.upstream_verdict`는 중복 파일명을 마지막 행으로 덮었다. 기존 Delete 미리보기의 출처 비교를 시작하기 전에 목록 형식, 비어 있지 않음, 상대 경로, 중복, 정수 크기를 검사한다. 부정 입력은 기존 `error` 응답으로 격리하며 정상 Hub 파일 목록의 판정은 유지한다. 실제 Cockpit/Registry Delete 67/67·정책 10/10·경로 8/8 로컬 PASS, 신규 head CI 별도 확인. 이것은 응답 모양의 선검사일 뿐 API의 전체 목록 보증이나 native Recipe artifact manifest·SHA256 출처/alias 권한이 아니다. 체크 2/3/4 [ ]·1/5 Draft 유지.

후속 읽기 전용 `source_listing`은 유효한 Hub revision 응답의 파일명·크기·digest 종류를 모두 표시한다. LFS SHA256와 크기가 일치하는 행만 `sha256`, Git blob ID는 `git_blob_sha1`, 나머지는 `unknown`이다. 원격에 있으나 로컬 snapshot에 없는 tokenizer도 목록에 남기고 기존 Delete `identical` 의미는 바꾸지 않는다. 관련 Cockpit/Registry Delete 68/68 로컬 PASS, 필수 Registry CI에 시험 추가·신규 head CI 대기. `scope=hub_revision_response`, `bytes_verified=False`이며 응답의 전체성, native Recipe가 선택하는 모델·tokenizer·draft·PLE의 합집합, 실제 로컬 bytes/identity와 alias는 아직 미검증이다. 체크 2/3/4 [ ]·1/5 Draft 유지.

## 로컬 snapshot 이름 범위의 교차 관측 (2027-01-01 KST)

기존 `hub_verdict`의 `identical`은 캐시에 있는 파일이 Hub에도 있는지 비교하며, Hub 응답에만 있는 파일은 표시하지 않았다. 같은 읽기 전용 조회에 `local_entry_coverage`를 추가해 Hub 응답과 snapshot entry의 이름 차이(`not_listed_locally`, `local_only`)를 구분한다. 파일 링크의 내용은 따라 읽지 않는다. 디렉터리 symlink·순회 오류는 부분 이름 차이를 반환하지 않고 `error`로 격리하며 기존 Delete 비교의 성공으로 취급하지 않는다. 원격 전용 tokenizer와 불완전 순회 회귀를 필수 Registry 단계에 포함, Registry/Cockpit 123/123·정책 10/10·경로 8/8 로컬 PASS, 신규 head CI 대기. 이름의 존재는 byte/크기/hash 일치가 아니며 원본 Recipe가 선택하는 복수 저장소·allow subset의 전체 구성요소도 아니다. 체크 2/3/4 [ ]·P1.5 1/5 Draft 유지.

## Native Recipe의 명시적 구성요소 출처 (2027-01-01 KST)

R-01 `dashboard/recipes.py::builtin/validate`와 실제 `cockpit.py::recipes_snapshot`을 연결해 유효한 Recipe에만 `declared_component_sources`를 표시한다. 모든 Recipe는 `model.repo@revision`, `DFLASH`인 27B는 별도 `drafter.repo@revision`도 명시한다. Flash `NEXTN`에는 없는 별도 drafter 저장소를 합성하지 않는다. 무효 custom/builtin은 출처를 반환하지 않는다. 이 값은 `scope=declared_repo_revisions`, `artifact_selection_complete=False`, `bytes_verified=False`; tokenizer/PLE·embedded head의 실제 파일과 Hub 전체 응답/로컬 byte를 결합하지 않는다. 원본 Recipe/Cockpit 91/91 로컬 PASS, 신규 head CI 별도. 실제 실행은 [P8/P9 인계](EXECUTION-TRANSFER-P8-P9.md), 제품 소스 구성요소 선택·identity/alias는 P1.5 체크 2/4 [ ]·1/5 유지.

후속으로 `drafter_relation`을 원본 알고리즘의 세 경우 `separate_revision`(DFLASH), `model_revision`(NEXTN), `none`에 한해 표시한다. 이는 별도 fetch/embedded head의 파일 목록을 증명하지 않으며 정상/오류 Recipe 경계와 기존 필수 회귀를 유지한다. 원본 Recipe/Cockpit 91/91 로컬 PASS, 신규 head CI 별도. 실제 구성요소 파일·byte/identity와 alias는 미완료.

## Hub 응답 출처의 immutable revision 결합 (2027-01-01 KST)

R-01 `dashboard/cockpit.py::hub_verdict`가 파일 목록을 요청하기 전 `repo_id`와 snapshot의 40자리 고정 revision을 검사하고, 유효한 `source_listing`에 두 식별자를 함께 기록한다. 무효 repo/`main`은 Hub를 접촉하지 않고 오류로 반환한다. 이로써 Recipe의 `declared_component_sources`와 이후 정확한 source key로 비교할 수 있지만 현재 두 응답의 artifact 파일을 합성하거나 byte/identity를 검증하지는 않는다. Registry/Cockpit 124/124 로컬 PASS, 신규 head CI 별도. P1.5 체크 2/3/4 [ ]·1/5 Draft, 실제 실행 검증 P8/P9 이관 유지.

## Hub 응답 revision 자체의 확인 (2027-01-01 KST)

기존 `hub_verdict`는 요청 URL과 snapshot 이름이 40자리 revision이어도 응답의 `sha`가 다른 revision이거나 누락된 경우 요청한 revision을 그대로 `source_listing`에 기록했다. 유효한 sibling 목록을 확인한 뒤 응답 최상위 `sha`와 요청한 snapshot revision의 정확한 일치를 요구한다. 누락·다른 SHA·형식 오류는 기존 오류 응답 경로로 격리하여 `identical` 및 출처 목록을 발행하지 않는다. 정상 동일 SHA의 Delete 비교는 유지한다. 실제 Cockpit caller의 관련 125/125 로컬 PASS, 필수 Registry CI에 이 회귀를 포함했다. 이 값은 Hub 응답의 자기 보고 확인이며 응답 서명, 목록 전체성, Recipe의 실제 선택 artifact/bytes 및 alias 권한 증명은 아니다. 체크 2/3/4 [ ]·P1.5 1/5 Draft, 실제 실행 검증은 P8/P9 NOT_RUN 유지. 제품 `c4683aead00724adbe16aa8ca9747dea037272f1` [CI 53110146015](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53110146015) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도 확인.

## LFS pointer와 artifact digest 분리 (2027-01-01 KST)

입력 #22 `596a3cb261404a49ce464bbedb6a7a00b18be676`, R-01 `dashboard/registry.py` blob `c9d49fa0d21c9250e469abca29c1af7e1abceca9`의 `upstream_verdict/hub_source_listing`과 `dashboard/cockpit.py::hub_verdict` 제품 caller를 재검토했다. LFS 메타데이터의 SHA256·크기가 무효여도 `source_listing`은 `blobId`를 `git_blob_sha1`으로 표시하고, Delete 비교는 그 ID와 로컬 파일의 해시가 같으면 같은 artifact로 취급했다. LFS 행의 Git blob ID는 artifact content pin으로 사용할 수 없으므로, 공통 `_hub_content_digest`에서 유효한 LFS SHA256+크기 일치만 artifact digest로 수용한다. LFS 메타데이터가 있으나 무효면 `unknown`, 일반 Git 행은 기존 blob SHA1를 유지한다. 기존 작은 파일 byte 비교와 큰 파일 name-only 비교 모두 이 경계만 사용한다. 첫 시험은 문자열 `lfs`에서 기존 Delete 판정이 `AttributeError`로 실패함을 드러냈고, 공통 reader로 정정한 뒤 정상·무효 LFS/일반 Git과 실제 Cockpit Delete 조회 126/126 로컬 PASS. 필수 Registry CI에 신규 시험을 포함한다. 이 변경은 원격 응답 자체의 서명·전체 목록, 실제 모델/토크나이저/draft/PLE 선택, 로컬 전체 byte identity/alias 또는 READY를 증명하지 않는다. 체크 2/3/4 [ ]·P1.5 1/5 Draft, P8/P9 실행 검증 NOT_RUN. 제품 `3f9930101f768e49afd120c5ffc38e3b21518097` [CI 53115691053](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53115691053) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도 확인.

## Native Repo/Revision 식별자 전체 일치 (2027-01-01 KST)

입력 #22 `c2f193dc43a4832c76909169e0f92addb7abc165`, R-01 `dashboard/recipes.py` blob `fc67f3a3695ba05fb1f5c82e4a5c2acf9fc96ff5`의 `validate/REPO_RE/HEX40`, 실제 `cockpit.py::recipes_snapshot/hub_verdict`를 비교했다. 기존 `$`-끝 패턴의 `match`는 마지막 줄바꿈이 붙은 `repo/revision/id/image/env key`를 수용했고, `REPO_RE`의 Unicode `\w`와 둘째 경로 구성요소 `..`도 Recipe 출처로 인정했다. Hub caller의 `fullmatch`는 일부를 거부하여 native `declared_component_sources`와 조회 가능한 immutable source key가 달랐다. 원본 validator를 EXTEND해 ASCII 저장소 두 구성요소와 정확한 fullmatch를 적용하고, model/DFLASH revision 및 나머지 identifier의 끝 줄바꿈도 격리한다. 정상 27B/Flash 내장 Recipe와 유효 custom 의미는 유지한다. 실제 Cockpit 조회의 invalid custom에는 출처를 발행하지 않고 Hub 직접 조회는 네트워크 전에 오류. 관련 Recipe/Cockpit 130/130 로컬 PASS; 기존 필수 Recipe 클래스와 Hub 회귀 클래스에서 신규 사례를 실행한다. 이는 source key 입력 경계이며 전체 선택 파일·SHA256 bytes/receipt·alias 권한을 제공하지 않는다. 체크 2/3/4 [ ]·P1.5 1/5 Draft, 실제 실행 P8/P9 NOT_RUN. 새 head CI 별도 확인.

## Source pin CI 실패와 정정 (2027-01-01 KST)

제품 head `a5351f95a8c20588ba7954d51a01df6718704661`의 [CI 53125551718](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53125551718)는 필수 Legacy 선언 호환 시험에서 FAIL했다. 기존 `tests/unit/test_legacy_catalog.py::test_reference_blobs`의 current `dashboard/recipes.py` blob pin `fc67f3a3695ba05fb1f5c82e4a5c2acf9fc96ff5`가 새 실제 blob `8403406e91d17641cba945d2a3fe2ad5a95826f2`와 달랐다. 역사적 source pin은 보존하고 current pin만 정정한 head `541f403dc4fadd9e6edfb3c8cbb4900f6141e065`의 [CI 53151247933](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53151247933)는 필수 policy 37/37 SUCCESS·선택 history/probe 2 SKIPPED. 이전 실패는 PASS로 바꾸지 않는다. 이 증거 문서 head CI는 별도로 확인한다. 현재 P1.5 1/5 Draft, 체크 2/3/4 [ ], 전체 artifact/alias 미완료 및 P8/P9 실행 NOT_RUN.

## 복수 cache revision의 순서 독립 보유 판정 (2027-01-02 KST)

입력 #22 `02e6bbff3e66ec4b5b2c9625f29c1f7e545dbf8b`, R-01 `dashboard/recipes.py::presence` blob `8403406e91d17641cba945d2a3fe2ad5a95826f2`와 실제 `cockpit.py::recipe_presence/recipes_snapshot`을 비교했다. 원본 Registry는 cache별 repo revision 행을 내지만 Recipe pure reader의 `dict.update`는 같은 `repo@revision`의 이전 cache verdict를 마지막 행으로 덮어, 한 캐시가 complete이고 다른 캐시가 incomplete인 경우 입력 행 순서에 따라 `model` 보유 표시가 바뀌었다. repo별 revision의 관측 목록을 보존하고 한 캐시의 명시적 complete가 있으면 on-box `True`, 명시적 incomplete만 있으면 `False`, 과거 scan의 verdict 없는 행만 있을 때는 기존 busy fallback을 사용한다. 실제 Cockpit의 scan incomplete/weight link scope UNKNOWN 격리 및 `downloading`은 그대로 유지한다. 첫 국소 시험 1 FAIL: revision 목록이 빈 관리 repo를 누락해 기존 drafter missing이 UNKNOWN이 됐으며, 빈 repo 키 보존 후 재실행했다. 순서 역전·명시적 False/구형 None·실제 Cockpit caller 및 원본 Recipe/Registry 149/149 로컬 PASS. 이는 여러 캐시에서의 **존재 관측**이며 특정 Lane이 선택한 cache의 사용 가능성, 파일 선택·byte 검증/identity, READY를 뜻하지 않는다. 체크 2/3/4 [ ]·P1.5 1/5 Draft, P8/P9 실행 NOT_RUN. Legacy current source blob pin을 실제 새 `dashboard/recipes.py` blob `b833f103a49f64550c8ae4f8f5e8f20121971d98`로 갱신하고 역사적 pin은 보존한다. 제품 head `facdeec64ebeff56da9eb5218397fe2bcc84556d` [CI 53158954963](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53158954963) 필수 37/37 SUCCESS·선택 history/probe 2 SKIPPED. 본 증거 head CI 별도 확인.

## 설치된 Lane cache의 Recipe 관측 분리 (2027-01-02 KST)

입력 #22 `48da19749d46241eb1639971d97ec7ed64c95848`, R-01 `dashboard/cockpit.py::served_snapshot/recipes_snapshot` blob `5f04e5cc83b83d6754050be4cd9d83a17487f8ed`와 `dashboard/registry.py::cache_dirs/scan_hf_cache` blob `49a0e3055a1852dd8201aa83610abd6917a41ded`를 재검토했다. 앞선 `presence`는 여러 cache 중 하나의 완전한 revision을 on-box 참으로 표시하지만, 원본 `served_snapshot`은 **설치된 Lane의 unit/launcher가 지정한 cache만** 읽는다. 따라서 다른 cache에만 있는 완전한 복사본으로 해당 Lane의 파일 보유를 주장할 수 없다.

기존 `cache_dirs`와 Registry scan을 재사용해 `recipes_snapshot`에서 설치된 invocation의 cache 경로로 `models` 행을 한정한 `lane_cache_presence`를 별도로 발행한다. unit/launcher 미설치·선택 cache가 Registry에 관측되지 않음·전체 cache scan 실패는 `model/drafter=None`, 관측된 빈 관리 cache는 `False`로 둔다. 설치된 text에 cache가 명시되지 않으면 원본 `served_snapshot`의 기본 HF cache 경로를 사용한다. 기존 on-box `presence`와 호출자의 `recipe_presence` 불완전 scan/weight scope UNKNOWN 경계는 유지한다. Recipe 화면의 On disk 열은 `lane model`을 별도 표시하고 DFLASH에서만 `lane drafter`를 표시한다. 정상 두 cache를 번갈아 설치된 Lane에 연결한 실제 `recipes_snapshot` 및 UI 회귀를 필수 Recipe CI 단계에 포함했다.

이 값은 `scope=installed_lane_caches`, `artifact_selection_complete=False`, `bytes_verified=False`이며 Registry metadata 시점의 repo revision 존재 관측이다. 단일 파일 목록/선택 subset·크기/SHA256, native Recipe digest/receipt, 실제 기동 시 cache 선택·TOCTOU 및 alias 권한 증명이 아니다. 다른 원본 family나 실행 경로를 변경하지 않았고 R-02/R-03 코드를 이식하지 않았다. R-03 G7 BLOCKED, P1.5 체크 2/3/4 [ ]·전체 1/5 Draft, P8/P9 실행 NOT_RUN. 관련 Registry/Fetch/Recipe/Cockpit/UI/Legacy 195/195 로컬 PASS; 정책·문법·정확 head CI는 별도 확인한다.

## Lane cache 관측 제출 CI와 소스 복원 (2027-01-02 KST)

초기 제출 `f95c28c594ab724a3f1ecdb22b765cb1691d995b`에서 큰 `dashboard/cockpit.py`의 GitHub blob 업로드가 잘려 원격 파일은 540,060 byte로 손상됐다. [CI 53166153742](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53166153742)의 필수 저장소 구조 및 링크 회귀시험 FAIL을 보존한다. 원본 변경 파일 616,822 byte·blob `4fb300be01f591f4bdd1ddd211f4aca4a5817209`를 다시 올린 정정 commit `a9b58d91312a915435e7f673bb42a8e79bff9940`은 강제 Push 없이 선형으로 추가했다. 원격 전체 작업 트리를 로컬과 byte 단위 대조한 뒤 [CI 53166319384](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53166319384) 필수 policy 37/37 SUCCESS·선택 history/probe 2 SKIPPED를 확인했다. 이전 FAIL은 PASS로 덮지 않는다. 이 증거 문서 head의 CI는 별도 확인한다. P1.5 체크 2/3/4 [ ]·1/5 Draft, byte identity/alias 미완료 및 P8/P9 실행 NOT_RUN은 그대로다.

## 설치 cache 파서의 주석 행 격리 (2027-01-02 KST)

입력 #22 `59df26841d0a03b6ab83aa477801a3808535aca8`, R-01 `dashboard/registry.py::cache_dirs` blob `49a0e3055a1852dd8201aa83610abd6917a41ded`와 실제 `cockpit.py::served_snapshot/lane_caches/recipe_lane_cache_presence`를 재검토했다. 원본 정규식은 unit/launcher의 전체 주석 행에서 `-v ...:/root/.cache/huggingface` 및 `HF_HOME=`도 추출했다. 따라서 주석의 옛 cache에만 모델이 완전하면 최근 추가한 Lane 보유 관측에서 그 cache까지 포함해 `model=True`가 가능했다. 공통 parser에서 줄 시작 공백 뒤의 shell `#` 또는 systemd `;` 주석 행을 건너뛴다. 실제 실행 행의 순서·중복 제거는 유지하고 원본 Registry/Lane 호출자도 같은 정정을 사용한다. 다른 shell syntax나 inline comment 전체를 파싱·인증한다고 주장하지 않는다.

첫 신규 국소 시험 2 FAIL: Registry가 `/old/hf`·`/stale/hf`까지 반환하고 Cockpit이 주석 cache를 Lane 목록에 포함했다. 정정 후 같은 시험 3/3 PASS, Registry/불완전 cache/Fetch/Recipe/Cockpit/Legacy 관련 200/200 로컬 PASS 및 정책·경로 18/18, 문서/문법/차이 검사 PASS. 기존 필수 Registry/Recipe CI 단계에서 두 회귀를 실행한다. 이는 cache 경로 입력의 정정일 뿐 실제 선택 artifact 목록·byte/hash·alias/READY가 아니다. 체크 2/3/4 [ ]·P1.5 1/5 Draft, P8/P9 실행 NOT_RUN. 제품 `826425c7434520d39b82c61ff5649fcdaf69febd` [CI 53212606807](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53212606807) 필수 37/37 SUCCESS·선택 2 SKIPPED. 본 증거 head CI 별도 확인.
