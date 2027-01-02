# P1.5 체크 2 — 실제 선택 파일과 v1 Recipe identity 차단

상태 BLOCKED / SOURCE_REVIEWED / 2027-01-02 KST. 입력 #22 `4cd168146e60336e6f7e5882e905a36fd874a2a1`, [체크 2 byte 관측](CHECK-2-BYTE-OWNER-OBSERVATION.md), [P8/P9 실행 인계](EXECUTION-TRANSFER-P8-P9.md). 이번 판정은 원본 소스 비교이며 실제 Hub/GB10 모델 실행·파일 읽기는 NOT_RUN이다.

## 실제 caller와 계약 차이

| 원본 입력/소비 | 확인된 의미 | v1 계약에 남는 차이 |
|---|---|---|
| `switch-model.sh`의 27B/Flash fetch → `lanes/ckpt-fetch.py::main/download` | `--allow`를 지정하지 않은 `snapshot_download(repo, revision)`은 저장소 전체를 가져온다. `complete()`는 index shard 및 일부 파일의 존재를 확인한다. | 다운로드한 전체 파일과 SGLang이 실제 읽는 weight/tokenizer/config/chat-template의 **선택 집합**은 다르다. 전체 저장소 byte 조회를 선택 manifest로 승격할 수 없다. |
| `dashboard/recipes.py::builtin/declared_component_sources`와 `dashboard/cockpit.py::observe_native_recipe_revisions` | model 및 DFLASH drafter의 고정 repo@revision과 응답 목록·로컬 내용만 관측한다. | 설치 후 rewrite, `/out` chat template와 engine 설정, 다른 local 입력은 Hub 목록 밖이다. 응답의 자기 SHA 확인도 파일 목록의 외부 완전성을 증명하지 않는다. |
| `systemd/qwen38-flash-launch.sh.template` 및 PLE offload | Flash의 `/ple` 출력은 실행 시 준비하는 파일이고 모델 저장소의 별도 고정 artifact 선언이 아니다. | source revision의 SHA를 런타임 PLE 산출물의 SHA나 준비 상태로 대체할 수 없다. |
| `core/contracts/recipe.py::_model/_settings`, `core/contracts/identity.py::_manifest`, `core/contracts/engine.py::ExpectedIdentity` | v1은 role별 비어 있지 않은 artifact path/size/SHA256, 옵션 정책 및 세대 결합 identity를 요구한다. | 원본 Repo 전체 목록·일부 installer pin에서 role, 실제 선택, 로컬 파생 입력 및 실행 세대를 합성하면 계약 위반이다. |

## 처분과 재개 조건

- 체크 2는 **BLOCKED**, P1.5 전체는 1/5 Draft로 보류한다. 체크 3/4의 generation-bound typed health/metrics 및 actual alias/provider는 선행 identity 없이 READY로 승격하지 않는다. `task.md`의 P1.5 상태도 BLOCKED로 표시한다. 직전 CI SUCCESS는 작성된 기능의 회귀 근거이지 이 차단을 해소하지 않는다.
- SOURCE_ONLY 재개 조건: 원본 27B/Flash별 실제 선택 규칙(모델/index shard, tokenizer, 로컬 template/config, DFLASH/NEXTN 관계)을 소스 경로에서 명시하고, 선택된 모든 파일의 고정 출처·크기/SHA256 및 실패/부분 상태를 native Recipe 소비자와 v1 계약에 **왜곡 없이** 연결한다. PLE 런타임 산출물은 P2.6 경계와 분리한다. 원본 실행 경로·기본값 및 합성/실제 alias 구분을 보존한 관련 최소 정상·부정 시험과 CI가 필요하다.
- 실제 모델/cache 대용량 byte 확인, Hub 목록의 실제 범위 및 GB10·PLE 결과는 P8.3에서 후보·명령·한계를 준비하고 별도 승인 후 P9.3에서 검증한다. 미실행은 NOT_RUN. 사용자 결정대로 HF blob `.refs` 소유자 증명은 P1.5 필수에서 제외하되 경로 범위·byte 및 R-03 G7 권리 차단은 유지한다.
- 의존 제품 구현 P2.5→P2.6→P3.1은 보류한다. 기존 #18의 **독립 2-G 원본 경로 검토**처럼 identity/권한 승격을 하지 않는 SOURCE_ONLY 작업만 별도 branch/PR에서 계속할 수 있다.
