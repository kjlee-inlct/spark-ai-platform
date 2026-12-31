# P1.5 체크 2 부분 — native Recipe와 immutable identity의 입력 경계

2026-12-29 KST / SOURCE_ONLY / P1.5 전체 1/5. 입력 #22 head `d4e42d3d4cf608dbc90fd0cd7789ac8b41717e09`, develop `7392e2b26fab86177f0054b290cc093ee76ecbee`. [체크 1](CHECK-1-NATIVE-READER.md), [원 RC/EA/LG 판정](../../GOV-05-p1-p2-fusion-review/CHECK-2-P1-PRODUCT-CALLERS.md).

| 실제 source-backed 입력 | 현 P1 순수 계약의 요구 | 현재 연결 판정 |
|---|---|---|
| `dashboard/recipes.py::builtin/load_custom`의 `id/lane/engine.image/model.repo+revision/serve/env`; `serve.mem_fraction` 등은 float, optional/default가 native unit/template 의미를 따른다. `cockpit.py::recipes_snapshot` L9557~9597 및 GET L10309의 실제 reader. | `core/contracts/recipe.py::_body`는 schema/canonical version, recipe revision/trust/provenance, artifact list, orchestration/verification plan/extension을 모두 요구한다. `_settings`는 caller allowlist와 integer/boolean/enum/ref option, `_model`은 artifact path/size/SHA256/revision을 요구한다. | **BLOCKED for full identity**. Native reader의 정상 실수를 0/정수로 치환하거나 수집되지 않은 manifest/receipt/capability를 합성하면 기존 사용값·identity를 왜곡한다. Reader의 중복 키/NaN 보호만 제품 연결 확인. |
| `lanes/engine-inputs.py::fingerprint` blob `c3a6c4b6889e4ca5281122efe0bb713f2a6f9ad1` L63~132: unit/drop-in, config/env 참조, 지정 config.json, Docker image ID의 내용 fingerprint. unreadable은 문자열 `unreadable`, image inspection 실패는 `absent`; install의 재기동 판단용. | Immutable model manifest의 모든 구성요소 role/path/size/sha256 및 bytes 검증과 canonical Recipe digest. | fingerprint는 실행 입력 변경 감지이며 artifact manifest/Recipe digest가 아니다. 이를 `ValidatedRecipe.digest`나 READY/보유 메모리 credit으로 사용하지 않는다. |
| `dashboard/registry.py::parse_pins/scan_hf_cache` blob `18aa490595fb779b499d956a4e1372e7853600f7` L125~129/312~430: cache revision·파일 존재 및 partial scan 정보. | immutable provenance, 각 artifact bytes/size/hash 및 세부 format complete proof. | repo/rev/partial 관측은 출처 후보. 불완전 scan을 안정 manifest로 승격 금지. 관련 byte evidence와 단일 owner reader 설계 필요. |
| `core/compatibility/legacy_provider.py::resolve/select` blob `ff951d1872ca77e14ec204f26084515095b1963b` L81~124: fixture alias만 OK, 실제 alias와 synthetic=False는 ACTUAL_RECIPE_UNVERIFIED BLOCKED. | 실제 native alias의 trusted product RecipeProvider, 정확 digest/profile/source proof. | synthetic fixture를 실제 alias에 붙여 우회 금지. 실제 source 읽기·policy/권리/검증을 소유한 read-only composition root가 선행. |

## 다음 구현 경계

1. 현재 native recipe/API/port/installer/기본값을 기준으로 하나의 source of truth를 정한다. Reader/registry/engine-inputs의 서로 다른 의미를 identity로 혼합하지 않는다.
2. 실제 선택된 repo@immutable revision의 artifact inventory 및 verified byte hashes를 **소유자·scope·partial/failure 상태와 함께** 공급하는 기존 R-01 경로가 있는지 좁게 조사한다. 없다면 새 reader를 P1.5 설계·검증으로 추가하되 P2 저장 공간/PLE writer 또는 P5 registry 권한을 만들지 않는다.
3. native float 옵션의 계약 표현(정밀도·단위·기본값)과 기존 family flags를 원본/참고 시험으로 검증한 후, 승인된 계약 확장 또는 정확한 별도 read-only 변환을 선택한다. 값 손실/unknown은 BLOCKED. 그 다음 `LegacyRecipeProvider`의 실제 alias를 안전하게 수용하고 native consumer로 결합한다.
4. R-02 후보는 고정 원문·시험 및 G1/G2/G6, R-03은 G7/정확 소스 복원 후에만 ADAPT 검토. 현재 실제 제품 코드/시험 변경은 체크 1 reader 패치뿐. 이 문서는 체크 2 완료가 아니다.

이번 관측은 정적 소스 검토이며 새 artifact byte scan/운영/GB10 시험 NOT_RUN. 앞선 native reader patch는 [CI 52239135780](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52239135780) 36/36 SUCCESS, 이 문서 head의 CI는 별도 확인.

## 실제 native 숫자 경계 보완

`dashboard/recipes.py::validate`는 JSON `1e309`가 파싱 후 infinity가 되어 범위 비교를 통과할 수 있었고, 정수 flag에도 소수가 통과했다. 기존 `load_custom`은 syntax constant `NaN/Infinity`만 unreadable JSON으로 거부했다. 원본 validator를 EXTEND하여 `serve`의 int flag는 정확한 int, float flag는 유한한 float만 수용하도록 하고 `dashboard/tests/test_recipes.py::Validate/LoadCustom`에서 원본 기본값 및 두 부정 경로를 검사한다. `1e309` 파일은 JSON 구문 오류가 아닌 native validation errors로 남는다. `recipes_snapshot`의 기존 custom error 처리 경로는 보존. 본 변경은 Model artifact byte manifest를 만들지 않으며 체크 2 완료/identity READY가 아니다. R-01 원본 reader를 좁게 보완한 것이고 R-02/R-03 코드를 복사하지 않았다. 새 head CI 확인 필요.

## 원본 artifact reader 조사 및 검증 범위

| 경로 및 현 blob | 실제 기능 | P1.1 identity 입력 판정 |
|---|---|---|
| `lanes/ckpt-fetch.py::complete/whole_here` `6957ed17441f56130f67264ba8b6cf454dffa7aa` | allow subset의 index shard 존재와 single weight를 확인, `--sha256 PATH=...`는 지정한 파일만 해시 확인하고 필요 시 다운로드하는 writer 경로 | subset 존재 판정이며 전체 recipe 구성요소의 byte manifest 아님. Identity 생성 위해 writer 호출 금지. |
| `lanes/gguf-fetch.py::spec/whole` `ddf50023085d5a270d2e76b249ca6f20309dcf83` | GGUF 선택 파일의 PATH=digest:size pin 및 캐시 blob 크기 검사, fetch가 파일을 생성 | 선택된 GGUF의 pin 후보. `whole`의 크기만으로 bytes 재검증 증거가 아님. |
| `lanes/ple-table.py::snapshot_blob/table_files` `16234899fe8008ae3247b7a9b32acab96e0d6111` | PLE 테이블의 저장소·snapshot·blob symlink scope를 검사하고 index가 지명한 n-gram shard만 반환 | 범위가 PLE 부분 집합이며 shared store의 물리 파일명도 다른 경우가 있다. 단일 모델 전체 manifest로 일반화하지 않음. |

사용할 수 있는 원본 경계는 유지하고, 전체 모델·토크나이저·draft·PLE의 byte 검증 상태와 owner/allow subset/해시 출처를 구분하는 read-only 소비 설계가 필요하다. `ckpt-fetch.py`의 다운로드나 `ple-table.py`의 copy 동작을 read-only Recipe 조회에 끌어오지 않는다. R-03 G7 미해소 범위는 계속 BLOCKED. 숫자 경계 head `54047efc87f030a8df7d0e507aca727e7f87881f` CI 52424568824 필수 36/36 SUCCESS, 선택 2 SKIPPED. 이 증거 기록 head CI는 별도 확인한다.

## Cockpit 제품 소비 경계 추가 정정

`load_custom`의 syntax 실패는 `recipe=None`이었지만, 유효하지 않은 JSON `1e309`는 구문 성공 후 `errors`와 함께 원본 `recipe`를 돌려주었다. 기존 `recipes_snapshot`의 invalid custom 분기는 그 원본을 응답에 넣어 Python 기본 JSON serializer에서 비표준 `Infinity`를 노출할 수 있었다. 원본 Cockpit caller를 EXTEND하여 invalid custom은 파일명/오류만, invalid builtin은 고정 id/lane/builtin과 오류만 반환하도록 한다. 정상 Recipe 경로와 UI의 invalid 표시(`dashboard/static/js/ops.js::recipeRow`)는 유지한다. 제품 시험은 real `recipes_snapshot`을 호출하고 직렬화 `allow_nan=False`와 정상 float를 확인한다. 본격 RC immutable digest/byte receipt 및 실제 alias 부여와는 별개; 체크 2 [ ] 유지. 변경 head CI 확인 필요.

Caller patch head `9bac78904d84164bf12e341eeb5a8aef5e41fcff`의 [CI 52425859979](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52425859979) 필수 36/36 SUCCESS, 선택 2 SKIPPED. `RecipeSnapshot` 두 methods가 원본 Recipe 필수 step에 포함되었다. 정상 float 및 invalid custom/builtin의 오류 행과 `allow_nan=False` 직렬화 검사. 실제 모델 artifact byte 시험, GB10/운영 NOT_RUN.

## Native custom 파일 경계 보완 (2026-12-29 KST)

R-01 원본 `dashboard/recipes.py::load_custom/validate` (입력 blob `5a331f41b24a5b44489d6e096993d2eeb970b14b`)을 EXTEND한다. 기존 reader는 파일 전체를 제한 없이 읽고 `UnicodeDecodeError`와 과도한 JSON 중첩을 격리하지 못해 `dashboard/cockpit.py::recipes_snapshot`의 조회 전체가 실패할 수 있었다. 한 파일당 1 MiB+1 byte까지만 읽고 초과를 거부하며, 문자열/escaped quote 안을 제외한 컨테이너 깊이를 64로 제한한다. UTF-8 오류·재귀 오류를 해당 파일의 `unreadable JSON` 행으로 반환한다. Drafter `steps/draft_tokens`는 Python `bool`이 `int`로 통과하던 경계를 정확한 정수형으로 제한한다. 기존 float·built-in 기본값과 정상 custom JSON은 유지한다. R-02/R-03 코드를 이식하거나 새 관리자·manifest·실제 alias 권한을 만들지 않는다.

관련 기존 경량 Recipe 단계 48 methods 로컬 PASS(원본 Recipe 선언·27B/Flash 및 실제 Cockpit snapshot 포함). 첫 국소 13건 시험은 깊은 배열이 decoder에서 허용되어 1 FAIL; 파싱 전 깊이 검사 추가 후 13/13 및 단계 전체 48/48 PASS. 정책/CI head는 별도 확인. 전체 artifact byte manifest·trust/provenance/actual provider 미연결이므로 체크 2 [ ], P1.5 1/5. GB10·운영 NOT_RUN.

## 제출 CI current source pin 정정

제출 head `cc889e6790a4bd791338b4a213d033bf512ef7e2` [CI 52503137874](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503137874) 필수 FAIL: Legacy Lane 선언 호환 단계의 `test_reference_blobs`가 변경된 `dashboard/recipes.py`의 이전 current blob `5a331f41b24a5b44489d6e096993d2eeb970b14b`를 기대했다. 원본 역사 blob `8b76892e26c1f36a56c33ddb992df54b184cc5cb`은 보존하고, current exact pin만 실제 새 blob `87b42719d78d93d93dda550a242fdfd7e08d43e2`로 갱신. 정책/fixture를 제거하거나 실패를 PASS로 재분류하지 않는다. 정정 후 Legacy 44/44, Recipe 48/48 로컬 PASS; 새 head CI 별도 확인.

## 정정 제품 head CI 확인

정정 head `fe7d2c815b47924f03930b3397ae2e4dd83f9cab` [CI 52503493745](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52503493745) policy 필수 37/37 SUCCESS(원본 Recipe 및 Legacy source pin 단계 포함), 선택 history/probe 2 SKIPPED. 직전 52503137874 FAIL 이력 유지. 전체 CPU/GB10/운영 NOT_RUN; native 파일 오류 격리 부분 검증만, P1.5 체크 2/3/4 [ ] 및 1/5 유지. 이 증거 문서 head CI 별도 확인.

## 원본 Registry index 경로 경계 (2026-12-30 KST)

R-01 `dashboard/registry.py::snapshot_complete` 입력 blob `18aa490595fb779b499d956a4e1372e7853600f7`: index `weight_map`의 shard 값을 `idx.parent / s`로 바로 결합해 `../` 또는 절대 경로의 외부 파일도 존재로 인정할 수 있었다. 기존 단일 Registry/실제 `cockpit.py::registry_snapshot` 소비를 유지하며, index 읽기를 1 MiB+1 byte로 제한하고 UTF-8/재귀 오류는 `False`, shard는 비어 있지 않은 상대 POSIX 경로이며 `.`/`..`/빈 요소/역슬래시/NUL이 없을 때만 수용한다. 기존 HF snapshot의 정상 shard와 `strict=True` 읽기 실패 OSError 전파는 유지한다. 관련 Registry 73/73 및 실제 Cockpit UNKNOWN 국소 11/11 로컬 PASS, CI 별도. R-02/R-03 코드 이식 없음.

이 판정은 index가 지명한 파일의 **존재**에 한정한다. HF snapshot 링크의 실제 owner, 전체 구성요소 inventory, byte size/hash, provenance와 trust/receipt는 확인하지 않는다. 따라서 `complete=True`를 P1.1 `ArtifactCheck`나 actual RecipeProvider READY로 승격하지 않는다. 체크 2 [ ], P1.5 1/5. 실기/운영 NOT_RUN.

## Registry 제품 head CI 확인

제품 head `8f8b09c4c9506259d9a5e035da027cab9f23685b` [CI 52558235471](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52558235471) policy 필수 37/37 SUCCESS(원본 Registry 단계 포함), 선택 2 SKIPPED. byte manifest/owner/actual alias 미완료, P1.5 체크 2/3/4 [ ]·1/5. 본 증거 head CI 별도 확인.

## HF weight 링크 범위 관측 (2026-12-30 KST)

R-01 `scan_hf_cache`의 snapshot 파일 존재·크기 관측은 외부로 향하는 정상 파일 symlink도 `complete=True`로 간주했다. 정상 HF 경로는 snapshot → 동일 저장소 `blobs/<name>` → 선택적으로 `hub/blobs/<xx>/<name>` 공유 저장소다. 원본 `snapshot_complete`의 fetch 호환 존재 판정은 그대로 두고, Registry revision에 `weight_link_scope_complete`를 분리했다. `.safetensors`/`.gguf`/safetensors index symlink의 첫 hop이 자기 저장소 blob 항목이고 최종 위치가 자기 저장소 blob 또는 허브 공유 blob 계층인지 메타데이터로 관측한다. 외부 직접 링크와 외부를 가리키는 repo blob 링크는 `False`, Registry의 완료 판정과 Cockpit의 Recipe·target 보유 판정은 `UNKNOWN`으로 낮춘다. 정상 repo blob을 통한 공유 저장소 링크는 허용한다. 실제 Lane 실행·fetch·삭제 권한은 변경하지 않는다.

`weight_link_scope_complete=True`는 **경로 범위 관측**뿐이다. 공유 blob `.refs` 소유권, hardlink provenance, 모델/토크나이저 등 전체 inventory, 파일 bytes/hash, 시간차 변조, 실제 alias 권한은 검증하지 않는다. 그러므로 P1.1 `ArtifactCheck`/READY로 승격하지 않는다. 기존 `served_snapshot`의 독립 caller는 이 신호를 아직 소비하지 않으므로 그 경로의 운영 판정은 후속 원 요구별 재검토가 필요하다. Registry/Recipe/Cockpit 관련 로컬 시험 75/75, 49/49, 4/4 PASS 및 문서 경로 검사 PASS; 신규 head CI 별도, 전체 CPU/GB10/운영 NOT_RUN. 체크 2 [ ], P1.5 1/5 유지.

제품 head `533d7c846ca93210ca59044dc80833b68b2e382b` [CI 52615810288](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52615810288) policy 필수 37/37 SUCCESS(Registry·Recipe/Cockpit 필수 단계 포함), 선택 2 SKIPPED. 위 로컬 증거 및 한계 유지, 이 증거 문서 head CI는 별도 확인한다.

## 실제 Cockpit 선택 경로의 링크 범위 정정 (2026-12-30 KST)

`dashboard/cockpit.py::served_snapshot`은 앞선 Registry revision 검사와 독립적으로 `rg.snapshot_complete`만 호출하여 외부 가중치 symlink의 존재를 `complete`로 표시할 수 있었다. R-01 원본 Registry의 저장소 blob 경유 규칙을 선택된 snapshot에도 읽기 전용으로 적용한다. 선택된 weight/index 링크가 자기 저장소 blob을 거치지 않으면 `unknown`; `FL2VA`가 선택됐을 때 `Ref2VA`의 링크는 해당 선택의 판정을 바꾸지 않는다. 원본 `lanes/ple-table.py::snapshot_blob`처럼 저장소 디렉터리 전체가 다른 디스크로 옮겨져 symlink가 된 경우에는 논리적 자기 blob 첫 hop과 실제 옮겨진 자기 blob을 모두 확인해 허용한다. 기존 `snapshot_complete`의 fetch 존재 의미와 다운로드·삭제·실행 권한은 유지한다.

`dashboard.tests.test_registry` 및 관련 stale/delete, `dashboard.tests.test_cockpit_fetch` 94/94 로컬 PASS; 정책/문서 10/10, 경로 8/8, 인벤토리·diff 검사 PASS. 새 회귀 2건을 원본 Registry 필수 CI 단계에 추가했다. 제출 head CI는 별도 확인한다. 메타데이터 경로 범위만 관측하며 owner/byte manifest·provenance·TOCTOU·실제 alias는 미완료. 체크 2 [ ], P1.5 1/5; R-03 G7과 실제 운영·GB10 별도 차단/NOT_RUN.

제품 head `4ff57170f3c43f22f939192a568edb043f1e985c` [CI 52669673395](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52669673395) policy 필수 37/37 SUCCESS, 선택 2 SKIPPED. 정확 head의 Registry 필수 단계에 선택 링크/비디오 partition 회귀가 포함됐다. 이 증거 문서 head CI는 별도 확인한다.

## Index가 지명한 비표준 확장자 shard의 링크 범위 (2026-12-30 KST)

R-01 원본 `dashboard/registry.py::snapshot_complete/scan_hf_cache`와 실제 `cockpit.py::served_snapshot/registry_snapshot`의 제품 소비를 비교했다. 앞선 `.safetensors`/`.gguf` 확장자 검사만으로는 유효한 safetensors index의 `weight_map`이 지명한 `shard.bin` symlink가 외부를 가리킬 때도 `complete`가 가능했다. 기존 1 MiB·상대 경로 index reader를 `_index_shards`로 공용화하고, 선택 index의 **모든 지명 shard**를 확장자와 관계없이 자기 repo blob 경유 범위로 검사한다. Registry의 독립 revision 판정과 Cockpit의 선택 snapshot 판정 양쪽에 반영한다. 원본 unreadable index의 scan failure/UNKNOWN, 일반 자기 blob symlink·선택 파티션·저장소 relocation, fetch 존재 의미를 보존한다. R-02/R-03 코드 이식 없음, R-03 G7 차단 유지.

첫 Registry/Fetch 95건은 1 FAIL: Cockpit은 UNKNOWN이지만 Registry target이 complete. Registry 경로 정정 후 기존 unreadable index 시험 1 FAIL: scope 결과의 단락 평가로 strict read 오류가 scan failure로 전파되지 않음. `_index_shards(..., strict=True)`로 기존 관측 오류를 복구해 Registry/Fetch 96/96 로컬 PASS. 원본 checkpoint whole 8/8, Legacy 22/22, 정책 10/10, 경로 8/8, 인벤토리·diff PASS. 신규 제품 head CI 별도. 범위 관측이며 실제 bytes/hash, owner/provenance, immutable manifest/receipt/alias는 아직 검증하지 않음. 체크 2 [ ], P1.5 1/5, GPU/운영 NOT_RUN.

제품 head `7c19452d02e179fac6f3d22e6e4a79044856e0cd` [CI 52671442463](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52671442463) policy 필수 37/37 SUCCESS·선택 2 SKIPPED. 원본 Registry 필수 단계의 신규 `.bin` index 참조 시험 포함. 이 증거 head CI 별도 확인.

## 실제 byte 출처 재확인

R-01 `lanes/gguf-fetch.py::spec/fetch_one`은 선택 GGUF의 SHA256:크기 pin을 갖지만 `whole()`은 저장된 blob의 크기만 관측한다. `lanes/ckpt-fetch.py::check_sha256`도 호출자가 지정한 PATH별 pin에 한정한다. `lanes/ple-table.py::snapshot_blob/table_files`는 PLE 부분 집합의 경로·blob 범위이며 전체 모델/토크나이저/draft의 byte manifest가 아니다. 따라서 현재 native 27B/Flash Recipe 전체에 대한 신뢰된 owner·inventory·hash 출처와 실제 alias 증거가 아직 없다. 부분 pin/캐시 존재를 `ArtifactCheck` 또는 READY로 승격하지 않는다. 다음 구현은 선택 구성요소 전체의 source-backed manifest, bounded no-follow reader, owner·변조/재검사 경계를 확인한 후 실제 consumer에 연결한다. 코드/시험을 이 근거만으로 완료 처리하지 않으며 체크 2 [ ] 유지.

## 선택 index 외부 링크의 선행 내용 조회 차단 (2026-12-30 KST)

R-01 `dashboard/cockpit.py::served_snapshot`은 `rg.snapshot_complete`로 index JSON을 읽은 뒤에야 `rg.weight_links_scoped`로 외부 링크를 UNKNOWN 처리했다. `dashboard/registry.py::scan_hf_cache`도 범위 밖 index symlink를 확인하고서 `_index_shards`를 호출했다. 기존 R-01 `_weight_link_scoped` 판정을 재사용해 선택된 외부 index 링크는 Cockpit에서 JSON 조회 전에 UNKNOWN으로, Registry에서는 scope 실패로 표시한 뒤 shard 파싱을 건너뛴다. 정상 자기 repo blob 링크와 선택 파티션·index 없는 경로, 원본 fetch의 `snapshot_complete` 존재 의미 및 실행/다운로드 권한은 유지한다. R-02/R-03 코드 이식 없음, G7 차단 유지.

실제 외부 index를 가리키는 symlink와 JSON parser 호출 금지 spy 2/2, Registry/Fetch 98/98, 정책/경로 18/18·인벤토리·diff 로컬 PASS. 관련 Cockpit 부정 시험을 기존 필수 Registry CI 단계에 추가했다. byte hash/owner·TOCTOU 및 전체 artifact manifest를 검증한 것은 아니며 체크 2 [ ], P1.5 1/5. 신규 head CI 별도, 전체 CPU·GB10·운영 NOT_RUN. 직전 증거 head `a2dc7492c275373571f5378c9606a4b14a5c7081` [CI 52769495323](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52769495323) 필수 37/37 SUCCESS·선택 2 SKIPPED.

제품 head `8d8bb6b568f22f59847dab09505ffbe0ad8f95f3` [CI 52775897456](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52775897456) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

## 선택 GGUF 파일의 installer 선언을 제품 조회에 연결 (2026-12-31 KST)

R-01 `dashboard/registry.py::pinned_paths/pinned_files`와 `dashboard/cockpit.py::_read_once/registry_snapshot`는 실제 installer의 `PATH=SHA256:SIZE`에서 경로만 사용했다. 기존 동일 script의 안정적인 두 번 읽기 및 선택 TARGET_FILES(`flash-unsloth`, `flash-unsloth-iq3`, `transcribe`)에 한해 변수명별 SHA256·양의 byte 크기를 `declared_artifacts`로 노출한다. 누락·중복·잘못된 경로/크기/핀은 부분 선언을 버리고 기존 target UNKNOWN 판정을 유지한다. 각 target 행은 명시적으로 `bytes_verified=False`이며 기존 `state=complete`도 bytes 검증/owner/READY를 뜻하지 않는다. R-01 원본 파서와 caller EXTEND, R-02/R-03 코드 이식 없음, G7 차단 유지.

선언 parser 부정/정상, 실제 transcribe `_read_once` 및 Registry target 조회와 다른 선택/기본값을 시험했다. Registry/Fetch/transcribe 120/120, 정책/경로 18/18·인벤토리·diff 로컬 PASS. 신규 Registry 필수 CI 단계에 실제 target 시험 포함. 첫 국소 시험은 transcribe의 가짜 `run` fixture로 Registry 전체 호출 시 ERROR였으나, 실제 Registry 조회를 Fetch fixture로 옮겨 3/3 및 120/120 PASS. 파일 내용은 읽거나 SHA256 검증하지 않았으므로 이것은 **기대 선언**만이다. 전체 native 모델/토크나이저/draft/PLE manifest·권리 있는 owner/receipt가 없어 체크 2 [ ], P1.5 1/5 및 체크 3/4 [ ] 유지. 전체 CPU·GB10·운영 NOT_RUN, 신규 head CI 별도. 직전 증거 head `cc27b897bba949b950c6295465888977c2e83bf3` [CI 52776638738](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52776638738) 필수 37/37 SUCCESS·선택 2 SKIPPED.

제품 head `6f3c750daf2e0fe4198c9668239ef1c3d4975790` [CI 52792448828](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52792448828) 필수 37/37 SUCCESS(Registry 단계 포함)·선택 2 SKIPPED. 본 증거 head CI 별도; 체크 2/3/4 [ ]·P1.5 1/5 유지.

## 선택 GGUF 선언의 재할당 충돌 격리 (2026-12-31 KST)

입력 #22 `65f2aae8c42f75ccd78d89439411a457536884de`, R-01 제품 `dashboard/registry.py` blob `224501a51c6addeab30a0b71f900001107ea1353` L307–332, 실제 `dashboard/cockpit.py::_read_once/registry_snapshot` blob `f9b0d69b34b334c221e692152d7256bae643b641` L6000–6065/9840–9880. 원본 parser는 **유효한 형식만** 세므로 같은 shell 변수의 무효 재할당이 뒤에 있어도 첫 선언을 `declared_artifacts`로 보고할 수 있었다. R-01 reader EXTEND: 같은 변수의 모든 단순 할당을 먼저 세어 정확히 하나일 때에만 기존 엄격한 `PATH=SHA256:SIZE` 형식을 해석한다. 앞·뒤의 무효 할당 및 들여쓴 무효 할당은 빈 선언으로 격리한다. 정상 pin/default, 기존 조회·fetch 및 `bytes_verified=False`는 유지한다. R-02 후보는 [체크 1](CHECK-1-NATIVE-READER.md)의 G1/G2/G6 전이 미완료, R-03 G7 BLOCKED이므로 외부 코드 이식 없음.

`dashboard/tests/test_registry.py::DockerImages.test_installer_file_pins_are_declarations_not_byte_evidence`에 충돌 순서/들여쓰기 부정 회귀 추가. 이 정정은 선언 파서의 불명확한 출처만 해결한다. 원본 `pinned_paths/pinned_files`의 선택 경로와 전체 모델 byte/owner/manifest·실제 alias 검증은 별도이며 체크 2/3/4 [ ], P1.5 1/5 및 P2.5→P2.6→#18 영향 구현 보류. 전체 CPU·GB10·운영 NOT_RUN. 신규 head CI 확인 후 결과를 CURRENT에 기록한다.

검증(로컬 Python 3.12, SOURCE_ONLY): `python3 -m unittest dashboard.tests.test_registry dashboard.tests.test_cockpit_fetch dashboard.tests.test_transcribe_cockpit tests.test_ckpt_whole` 99/99 PASS(exit 0); `python3 tests/test_platform_ci.py` 10/10 PASS, `python3 tests/test_layout.py` 8/8 PASS, `python3 tools/platform_ci.py --syntax --base origin/develop` exit 0. 첫 묶음의 존재하지 않는 `tests.test_transcribe` 이름은 79건 실행 뒤 로더 ERROR였으며 올바른 `dashboard.tests.test_transcribe_cockpit`으로 전체 재실행했다. 최초 정책 시험은 shallow clone에 과거 `2bc0e55` object가 없어 ERROR; 원본 이력을 fetch한 뒤 위 10/10 PASS. 변경된 제품 코드의 `git diff --check` PASS. 전체 CPU/GB10/운영 NOT_RUN.

제품 head `ec6cf02cec0ec5b65c8ad3cdf2003caac9d60d5e` [CI 52850742320](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52850742320) 필수 policy 37/37 SUCCESS, 선택 history-evidence/p03-runner-probe 2 SKIPPED. diff/원본 기본값·실제 Cockpit 선언 소비의 부정 경계 검토 완료, 차단 리뷰/충돌 없음. 전체 identity와 P1.5 수용은 미완료; 본 증거 head CI는 별도 확인한다.

## 무효 선언의 실제 target 상태 전파 정정 (2026-12-31 KST)

입력 #22 `0383480b70326b2851d25d962f6043041516e2d7`, `dashboard/registry.py::declared_file_pins`의 결과는 무효 재할당 때 빈 목록이지만, 기존 `dashboard/cockpit.py::_read_once` L6015–6038은 별도 `pinned_paths/pinned_files`에서 첫 유효 경로를 계속 찾아 target이 `complete` 또는 `absent`로 진행할 수 있었다. 이전 절의 “기존 target UNKNOWN 판정 유지”는 이 충돌 사례에 적용되지 않았다. 실제 제품 caller를 정정하여 선택 GGUF target의 선언 개수와 선택 경로가 모두 일치하지 않으면 `missed/why/targets`로 전파하고 `declared=[]`, Registry target `state=unknown`, `bytes_verified=False`를 유지한다. 정상 세 target 및 다른 모델의 기존 판정은 보존한다. `dashboard/tests/test_cockpit_fetch.py::Fetch.test_ambiguous_installer_pin_keeps_the_actual_target_unknown`은 실제 installer read를 무효 재할당으로 바꾸고 `_read_once` 및 `registry_snapshot` 응답을 함께 검사한다. 기존 Registry 필수 CI 단계에 해당 시험을 등록한다.

이것은 R-01 reader와 실제 caller의 최소 EXTEND이며 새 권한/다운로드/byte scan이 없다. R-02/R-03 채택은 기존 체크 1 권리 게이트를 유지한다. 전체 artifact byte/owner/manifest·typed adapter/provider는 여전히 미완료, 체크 2/3/4 [ ], P1.5 1/5 Draft 및 P2.5→P2.6→#18 영향 구현 보류. 전체 CPU/GB10/운영 NOT_RUN. 신규 제품 head CI 별도 확인.

검증(로컬 Python 3.12): Registry·실제 Cockpit Fetch·transcribe·checkpoint `python3 -m unittest dashboard.tests.test_registry dashboard.tests.test_cockpit_fetch dashboard.tests.test_transcribe_cockpit tests.test_ckpt_whole` 100/100 PASS(exit 0), `python3 tests/test_platform_ci.py` 10/10 PASS, `python3 tests/test_layout.py` 8/8 PASS, `python3 tools/platform_ci.py` 문서/Task/경로 PASS, `python3 tools/platform_ci.py --syntax --base origin/develop` exit 0, `git diff --check` PASS. Workflow의 기존 필수 Registry 단계만 관련 시험 하나 추가했고, trigger/선택 CI·기존 검사 제거 없음.

제품 head `77a5ccbdf277bf77b0287041421f690e07f78f31` [CI 52854523388](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/52854523388) 필수 policy 37/37 SUCCESS(신규 실제 target 회귀 포함), 선택 2 SKIPPED. PR #22 Draft/mergeable, 차단 리뷰 없음. 체크 2/3/4와 전체 융합 수용은 미완료이므로 Merge 보류; 본 증거 문서 head CI 별도 확인.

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
