# SA-07 - Registry·Recipe·모델 설정

## 2026-12-31 P1.5 — 원본 Hub 비교의 byte 관측 경계

입력 `91fc55ec8121770e997a0563d13f5a897b2ed7f8`: `dashboard/registry.py` blob `a06488152549f7f171b0d2dc51c39465ef747394` L942–1004 `_hashes/upstream_verdict`, `dashboard/cockpit.py` blob `4533b2aa73e73e9202b999a454e1cf21f894a753` L8560–8615 `hub_verdict/repo_delete_plan` SOURCE_REVIEWED. 원본 Delete 조회는 이름·크기 일치 링크를 내용 hash 없이 `same/identical`로 판정했다. 작은 scoped blob에 한한 관측 해시와 큰 링크의 `name_only`를 구분하고 외부 링크 bytes를 읽지 않도록 보강했다. 요청 시점 조회/네트워크 Hub 메타데이터는 소유자·전체 manifest·안정적 Recipe 증명 아님. [체크 2 근거](../../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). 앞선 분석과 권리/실기 차단 유지.

## 2026-12-31 P1.5 — 선택 GGUF 선언 충돌 (범위 한정 SOURCE_REVIEWED)

후속 입력 #22 `0383480b70326b2851d25d962f6043041516e2d7`: `dashboard/cockpit.py::_read_once` L6015–6038에서 `pinned_paths/pinned_files`의 첫 유효 경로와 `declared_file_pins`의 빈 선언이 불일치해도 target을 UNKNOWN에 넣지 않는 실제 caller 누락을 확인했다. 선택 target만 선언 개수/경로 일치 여부를 검사하여 `missed/why/targets`로 격리하고 실제 `registry_snapshot`에서 `unknown`을 검증한다. 읽기 전용, 원본 fetch·기본 target 불변; 전체 byte/owner identity 미인증. [체크 2 근거](../../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md).

입력 #22 `65f2aae8c42f75ccd78d89439411a457536884de`, `dashboard/registry.py` blob `224501a51c6addeab30a0b71f900001107ea1353` L307–332의 `declared_file_pins`와 `dashboard/cockpit.py` blob `f9b0d69b34b334c221e692152d7256bae643b641` L6000–6065/9840–9880을 재검토했다. `_read_once`가 installer text의 선택 GGUF 선언을 target별로 만들고, `registry_snapshot`이 `declared_artifacts`/`bytes_verified=False`로 조회한다. 기존 정규식은 유효 형식만 세어 같은 변수에 무효 재할당이 있으면 첫 유효 pin을 선언으로 오인할 수 있다. `registry.py`의 기존 순수 reader만 확장해 모든 단순 할당 수를 먼저 확인한다. 입력 충돌은 빈 선언, 정상 단일 할당은 기존 출력. 파일 내용·소유자·alias는 읽거나 인증하지 않는다. [체크 2 상세·시험](../../plans/P1-core/P1.5-native-fusion/CHECK-2-IDENTITY-BOUNDARY.md). 이전 역사적 blob/판정은 아래 그대로 보존한다.

상태: REVIEWED (P0.6-2 Registry·Recipe identity/설정/관측 경계) / SOURCE_ONLY. 관련 Task: P0.2, P0.6, P5.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 1697db7ba218203686830191ecfe8c1795986d15.
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 초기 조사 범위 및 미확인 기록 (이력)
dashboard/registry.py, dashboard/recipes.py, lanes/lane_registry.py

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-14 P0.6-2 — Registry와 범용 Recipe의 계약 차이

입력 `1697db7ba218203686830191ecfe8c1795986d15`, platform-ci 49213244430 SUCCESS. 기존 [SA-03](SA-03-ENGINE-ADAPTERS.md), [SA-01 D5-B](SA-01-INSTALL-UPDATE-04-PLE-RUN-REGISTRY.md), [SA-02 F-B2-B](SA-02-LIFECYCLE-CLEANUP-04-REGISTRY-CLOSURE.md)의 동일 registry/cockpit/lanes 근거를 재사용한다. 실제 조회: dashboard/recipes.py, dashboard/registry.py, lanes/lane_registry.py 및 dashboard/cockpit.py의 관련 호출 범위. [RECIPE v0](../../contracts/RECIPE.md), [ENGINE v0](../../contracts/ENGINE.md), [ADR-0003 입력](../../adr/ADR-0003-UNIVERSAL-RECIPE.md)과 대조. 초기 미확인 문단은 당시 상태 이력으로 보존한다.

### 1. 기존 Recipe 생성·검증·관측

| 파일 / blob SHA | 실제 줄 / 함수 | 관측된 동작 |
|---|---|---|
| dashboard/recipes.py / 8b76892e26c1f36a56c33ddb992df54b184cc5cb | 18–155 LANES/FAMILIES/FLAGS/SWITCHES/BUILTIN_IDS | 27b, flash 2개 Lane과 SGLang 1종, 9개 내장 ID(27b 6, flash 3), native/1m/64 context template, context/concurrency/throughput tier, DFLASH/NEXTN/none. FLAGS는 context, mem fraction, KV, attention, PLE, draft token map 등 알려진 engine flag 표; SWITCHES에 trust-remote-code 포함. 정적 허용 목록이지 실제 엔진 기능 시험이 아니다. |
| 동일 | 156–241 parse_assignments/profile_from_text/_deref/_subst | Shell assignment 첫 일치 및 default literal 추출, eval 없이 1단계 변수 참조 해석. SGLang 호출 앞 이미지/알려진 flag·draft·env를 regex 추출; full-line comment 제외. 미지원 flag는 관측 profile에서 누락되고 중첩 shell/다중 호출 일반 parser가 아님. |
| 동일 | 242–350 builtin/builtins | install.sh 모델/이미지 pin 및 systemd template 선택→FP8 KV, Flash quant/draft/tier/map/PLE placeholder 치환→알 수 없는 placeholder 거부→profile 생성. host placeholder는 의도적으로 남김. 반환 id/lane/builtin, engine family/image/base/overlay, model repo/revision, drafter/serve/switches/env/validation. digest/schema version/신뢰 분류 및 실제 검증 증거는 없음. validation 값은 canary 4개와 depth 목표이며 결과 아님. |
| 동일 | 351–445 context_mode_of/validate | context_length>262144면 1m, 아니면 native. ID·reserved ID·lane/family·model/revision·draft·serve·switch/env 검사. image tag 허용(:latest만 거부), model/draft commit 형식 검사는 실제 artifact 확인 아님. serve 알려진 키/enum/range, path 문자열 형태 검사; numeric 분기에서 int flag에 float 허용 가능, draft int 검사에서 bool 배제 없음. env는 이름 형태/200자/공백 검사만, 키별 allowlist나 secret ref/승인 root 검증 없음. 상위 및 engine/model/draft의 임의 추가 키를 전부 거부하는 schema는 아님. |
| 동일 | 446–478 drift | image/repo/revision/drafter/serve/switch/env 비교. placeholder가 한쪽에 있으면 skip, 일부 HF/compile/PLE env 제외. 미관측 flag, 실제 실행 digest, lease/owner는 검사하지 않음. no drift는 실제 적용/건강/권리 PASS가 아니다. |
| 동일 | 479–515 presence | registry 이미지 ref 문자열 포함, repo별 revision complete 집계, managed repo 미존재 false / unmanaged 미관측 None. 구버전 complete=None이면 repo busy 여부로 추정; 여러 cache 동일 revision 값은 dict.update로 합쳐진다. model/draft 존재와 실제 파일 hash/권리/엔진 준비·admission을 구분해야 한다. |
| 동일 | 517–537 load_templates/load_custom | template 파일 읽기 및 custom dir *.json 로드, 파싱/검증 오류를 row에 보존, builtin ID 예약, 사용자 recipe builtin=False. 여기서는 작성·실행·활성화 없음. ID 중복/불변 revision/atomic registry commit은 이 함수의 책임이 아님. |

### 2. Registry 및 실제 설정의 연결

| 파일 / blob SHA | 실제 줄 / 함수 | 관측된 동작 |
|---|---|---|
| dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | 113–174 cache_dirs/parse_pins/parse_docker_images/engine_images/parse_docker_size | unit/launcher에서 HF cache regex 추출, pin variable→40hex map(동일 key 마지막 일치), Docker ref/size/id 분류, tag/digest 및 local qwen38-pinned 참조를 표시. engine name pattern은 inventory 분류이며 소유권 증명 아님. |
| 동일 | 179–306 allowed/snapshot_complete/component_missing/gguf_complete/splits_whole/pinned_paths/files/video_allow/image_h3_allow | index weight_map 및 shard 존재, split safetensors/GGUF 및 diffusion component와 알려진 unindexed 파일, allow 패턴/명시 경로로 completeness 산출. 크기/hash 전체 검증 아님; pinned_paths/files는 pin 목록에서 경로만 추출, 누락 변수/정규식 불일치 구분은 호출자 책임. |
| 동일 | 307–364 scan_hf_cache | models--*의 blob size/inode 중복 및 .incomplete 관측, 최근 600초 mtime으로 active 판단. snapshot별 dev/inode 합계와 complete 산출. 일부 stat 오류 skip, repo disk_bytes는 st_size 합계이지 allocated blocks 또는 장치 전체 유일 용량 보장 아님. |
| 동일 | 368–625 삭제 계획/적용 | 이전 SA-02/SA-04/위험 등록부의 범위와 판단을 유지한다. 이번에는 Recipe identity/관측 경계만 확인하며 삭제 계획을 실행하거나 기존 위험 수용을 변경하지 않는다. |
| 동일 | 626–716 _hashes/upstream_verdict/classify | upstream siblings와 local file 비교: symlink blob basename/size가 맞으면 content 재hash 없이 same, 그 외 64 MiB 초과 unverified, 이하 git SHA1/SHA256. 알려진 config rewrite 별도 표시. identical은 differs/absent/unverified가 없는 local 순회 결과이며 rewritten 존재 또는 upstream 전체 파일 누락을 별도 확인해야 함. classify는 repo별 pin 변수와 전역 rev→첫 변수 매핑으로 pinned/pin-elsewhere/stray/unmanaged. 동일 revision 문자열만으로 canonical repo/rev/file identity를 대체하지 않는다. |
| lanes/lane_registry.py / 2359d5456e19f589bab3fd5ccf46c2060ee0772a | 15–213 LANES/lanes/targets | 22개 Lane의 정적 식별/engine/kind/unit/installer/targets/served/provider/port/fits_64/b12x. 기존 2-Lane Recipe와 범위가 다르며 22개 모두 Recipe 지원으로 승격하지 않음. [SA-03 상세](SA-03-ENGINE-ADAPTERS.md). |
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 4054–4079 on_demand_lanes/unit_path; 8855–8895 registry_view | Lane registry import 후 on-demand unit map 캐시, 읽기 실패 시 빈 map. Library는 registry/storage/keep 표시를 조합한다. |
| 동일 | 9428–9499 recipes_snapshot/lane_caches | RECIPES_LOCK 및 기본 60초 cache. install.sh + template + installed invocation → builtin/custom profile → registry presence/drift enrich. installed는 repo/rev 일치로 표시, engine image/프로세스/lease/health까지 확인하지 않음. 64GB context mode 별도 선택. cache realpath로 dedup, hub 존재 조건. |
| 동일 | 9500–9640 registry_snapshot/ckpt_state/load_plan | 기본 300초 cache, pin partial이면 최대 15초; read_pins의 누락을 unknown으로 분류, 부분 scan은 stray 삭제 거부. cache scan OSError skip, Docker tag+digest 조회(각 timeout 10초). target별 model/draft/allow/files 검사; video의 refs/main 유효 40hex이면 pin 대신 사용. incomplete/absent/unknown/complete 및 설치 unit 존재를 표시; source binding/ownership/운영 준비 증명 아님. |
| 동일 | 10145–10151 /api/recipes | fresh 시 registry 재조회 후 recipe snapshot, 예외 격리 및 제한된 error 반환. 확인한 GET read-only 경계는 recipe activation 경로로 사용하지 않는다. |

### 3. 데이터 흐름 및 호환 계약 입력

기존 Lane registry(정적 지원/대상)와 install/switch pin(모델·revision), template/launcher(실행 설정), HF/Docker cache 관측(artifact presence), cockpit의 built-in/custom view(설정/차이 표시)는 서로 다른 역할이다. 이를 하나의 "설치됨/검증됨" 플래그로 합치지 않는다.

| 계약 차이 ID | 기존 동작 → 신규 설계 입력 | 책임 |
|---|---|---|
| SA07-GAP01 | 2개 Lane/1 engine/9 builtin → 22개 Lane 호환은 Adapter별 확장; Recipe schema version, immutable digest, engine/model/draft/tokenizer/file identity 분리. 기존 ID/alias 및 profile 의미 보존. | P0.6-3/5, P1 |
| SA07-GAP02 | tag 및 문자열·범위 기반 validator → strict typed schema, unknown key 거부, secret reference, 승인 root, structured args/env, 명시 trust class; remote code는 권리/승인 없이 활성화 불가. 현재 발견은 정적 계약 차이이며 실제 취약점 재현 주장 아님. | P1/P5 |
| SA07-GAP03 | 존재/complete/installed/drift 및 TTL cache → timestamp/partial/unknown 상태, exact resolved artifact/source digest, readiness/generation/lease 증거 분리. registry 관측은 admission/cleanup 권한 아님. | P1/P2/P3/P5 |
| SA07-GAP04 | custom JSON read-only view 및 pin parser → immutable revision registry, import provenance, dry-run/승인, atomic activation/rollback; 수정된 local config/refs와 upstream 원본 구분. | P1/P5 |
| SA07-GAP05 | canary/depth 목표, upstream report 및 known flag drift → V0~V8 증거 모델, 실제 test/environment/recipe digest 연결, 미확인/미지원 구분. | P1/P5/P6 |

위 ID는 신규 독립 감사 Task/위험 수용 요구가 아니라 P0.6의 계약 입력 추적용이다. 기존 위험 및 R/I/D/B·G1~G8 판단과 [P0.5-7](../EXTERNAL-SOURCE-AUDIT-P0.5-7.md)을 유지한다. 실제 구현 시 각 책임 Task의 관련 시험에서 검증한다.

### 4. 수용 범위

SA-07 REVIEWED (P0.6-2 Registry/Recipe identity 및 read-only 설정 관측의 선별 범위). 주요 4개 실제 파일과 줄 범위 기록. 기존 삭제/권한 분석은 SA-02/04/05 근거 참조, 미검토 간접 호출자나 엔진별 모든 parameter 검증을 완료했다고 주장하지 않는다. 정확한 Lane별 실행/자원 매핑은 P0.6-3, 최종 ADR은 P0.6-5, Task/시험 상세는 P0.7/P0.8 및 후속 책임 Task에서 처리한다. 신규 fixture·제품 변경·실기 실행 없음. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 다음 SA-11 문서/계약 정합성 검토.

## 2026-12-14 P0.6-7 종료 연결
[종료 검토](../P0.6-CLOSURE.md): 입력 c71db21b924d9d06ac6ae50e4be882c9bc9a432c 기준 기존 명시 원본 blob 일치 및 정적 설계 영향 확인. 기존 초기 미확인 기록과 단계별 실제 검토 SHA를 보존한다. 현재 REVIEWED는 명시된 범위만이며 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED. [Lane 지도](../LANE-CONTRACT-MAP.md), [제어권 지도](../LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [Migration/rollback](../../plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md). 후속 Task에서 변경된 관련 부분만 재검토.

## 2026-12-15 P0.7-2 — P1 최소 범위 입력

입력 `718212908c458bf3d8971e772689093e31bb1423`, platform-ci 49357545106 SUCCESS. 기존 4개 명시 blob 일치(위 표의 SHA 그대로, SA-03과 lane_registry.py 중복). dashboard/recipes.py L351–445, dashboard/registry.py L626–674, dashboard/cockpit.py L9428–9485 및 lane_registry.py L15–47 재조회. [RECIPE](../../contracts/RECIPE.md) 2af5c5dc347e84b7877a006097eb44e5e5d3d1d5 및 ADR-0003 ACCEPTED_DESIGN 대조.

| 기존 GAP | P1 구현/수용 입력 (NOT_RUN) | 후속 경계 |
|---|---|---|
| SA07-GAP01 | schema version·canonical digest·repo/revision/format/quant·engine/image/draft/tokenizer 분리. 2 Lane/1 engine/9 builtin의 ID 및 context native(생략)/1m 의미 보존. alias/target과 immutable identity 분리. P1.1/P1.3 | P5 registry |
| SA07-GAP02 | tag-only/unknown key/정수 float·bool/secret literal/임의 path/unsupported extension 거부의 신규 strict schema 시험. 기존 validate는 serve 수치에서 typ별 정수 확인 누락, drafter int에 bool 포함, env 이름·공백 형태만 검증. 레거시를 그대로 신뢰 입력으로 사용 금지. P1.1/P1.2/P1.4 | P5 import/trust/승인 |
| SA07-GAP03 | presence/installed/drift/partial/unknown와 generation readiness 분리. cockpit installed는 repo/rev 비교만 수행; registry hash 상한 64 MiB와 local scan 한계 보존. typed observation의 missing/stale 사례. P1.2/P1.4 | P2/P3/P5 실제 자원·lease |
| SA07-GAP04 | canonical immutable revision 자료구조와 validate/dry-run plan 입력만 P1.1/P1.2; registry write/activate/rollback 실제 구현 아님 | P5/P3 |
| SA07-GAP05 | V0~V8 의미 유지; schema fixture 결과는 해당 시험 범위만, upstream/canary 목표를 로컬 PASS로 변환 금지. P1.4 | P5/P6 실제 검증 |

위는 기존 GAP의 수용 책임 구체화이며 신규 취약점 재현 또는 기존 위험 해결 주장이 아니다. 권리/운영 승인 불변. 실제 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## P0.7-7 마감 (2026-12-15)
입력 019b07134e18ffa035f156e8230775a97fe9053d, CI 49380889890 SUCCESS. 이전 P0.7-2 원본 대조 및 기존 GAP을 유지한다. 후속 수용 명세 연결: strict schema/digest/trust 및 RC-01~11, manifest/unknown/alias·receipt 분리. 실제 Registry import/activation은 P5. [종료 보고서](../P0.7-CLOSURE.md), [P1 기술 인계](../../plans/P0.7-p1-scope/P1-DESIGN-HANDOFF.md). 새 소스 결함/위험 해소/실행 검증을 주장하지 않는다. 실제 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 2026-12-18 P1.1 체크 5 — 구현 범위 검토

dashboard/recipes.py L351–445 고정 blob 직접 재조회 일치. GAP01/02의 strict schema/immutable digest/manifest 및 GAP04의 pure revision guard, GAP05의 exact receipt binding을 합성 시험으로 검증. 기존 legacy validate와 registry/activation/alias 조회 변경 없음. GAP03 actual presence/readiness, GAP01 alias·native profile 및 GAP04 durable registry, GAP05 actual evidence는 P1.2/1.3/1.4/P3/P5/P6에 남음. 입력 8ea0fea6eb925451bcfa0beafa83a7d53384e795, CI 50089669007 SUCCESS / 48 tests OK. [소스 검토·원본·계약 근거](../../evidence/P1.1/2026-12-18-SOURCE-REVIEW.md), [P1.1 계획](../../plans/P1-core/P1.1-recipe-schema/implement_plan.md). 기존 정적 분석/권리/위험/실패 상태 유지, 운영 NOT_CERTIFIED. 상세 결과는 별도 근거에서 관리한다.

## 2026-12-18 5R-2A 계약 검토
[현재 source·gap 및 기존 데이터 경계](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md) 및 [legacy projection](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md). 원본 registry/recipes 조회 재사용, strict v1 별개. 중복 builtin/target 원장 금지, P1.3/P5 소비/정정 조건 명시. 기존 위험/실패/권리 유지.

2026-12-19 P1.2 [최종 소스 검토](../../evidence/P1.2/2026-12-19-SOURCE-REVIEW.md): SOURCE_VERIFIED/TEST_DEFERRED, 기존 원본/위험·권리 유지.

2026-12-19 P1.3 [최종 소스 검토](../../evidence/P1.3/2026-12-19-SOURCE-REVIEW.md): 고정 원본 lane_registry/프로필 provenance read-only projection, 22/29/8/9 보존, 5 synthetic Recipe만 명시 조회, alias/target/digest/default 및 actual pin 구분. 등록/활성화/쓰기 없음. SOURCE_VERIFIED + TEST_DEFERRED, CI 50451501706 SUCCESS(234 주요 methods). 원 위험/권리/FAIL 및 실제 운영 NOT_CERTIFIED 유지.

## 2026-12-19 P1.4 체크 5 — Phase 1 소스 종료 범위
고정 head `6a70f8fc60e196709b7c468fb45c1ca6e2b18c4a`, [CI 50474900028](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50474900028) SUCCESS, 체크 1 source 19/19 pin exact. parse_strict_json L130(a0de8c3830f0fee984a8b154c1ff9b84dbaca785), parse_recipe L254/verify_artifacts L392(d735bad8f21288e170cb837460150648b2d8d7d1), load_catalog L288(09497142ea698ca875b5bcb3757e5c20bf42d66c), provider L126(ff951d1872ca77e14ec204f26084515095b1963b), 22/29/8/9 및 5 synthetic bindings. Read-only strict pin/alias/digest, missing/unknown/invalid fail closed. Actual Forge/registry activation P5, actual runtime P3. [종료 평가](../P1-CLOSURE.md), [Core E2E 및 LG-06](../../evidence/P1.4/2026-12-19-CORE-E2E.md), [정적 추적](../../evidence/P1.4/2026-12-19-MANIFEST-TRANSFER.md). REVIEWED(명시 범위), SOURCE_VERIFIED + TEST_DEFERRED 후보; 원 위험/권리/FAIL 및 P9 NOT_RUN, 운영 NOT_CERTIFIED. 최종 P1.4 통합 게이트 별도.
