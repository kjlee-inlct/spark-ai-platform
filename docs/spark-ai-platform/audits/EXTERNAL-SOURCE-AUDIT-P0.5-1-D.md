# P0.5-1 부분 대조 D 및 수용

상태: HISTORICAL_RECORD / 원문 보존. 원본 문서 [EXTERNAL-SOURCE-AUDIT.md](EXTERNAL-SOURCE-AUDIT.md), 분할 입력 commit 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob 59fe27c5d18490e9216ee551a53d04e33a13cbf6, 원래 줄 90–132. 아래 본문은 해당 범위 원문이며 현재 지시/최신 판정은 상위 문서를 따른다.

---

## 2026-12-13 P0.5-1 부분 대조 D — 계승 출처 및 기존 SA 근거 재사용
입력 프로젝트 SHA b9677a1ac523ffe594f70d2769519603d4dfb104, PR #6 Draft, platform-ci 49003978283 SUCCESS. Alzeo 원본 계승 d4d82c196e378133670f1c8825537845974c0ce5, 외부 비교 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 및 프로젝트 입력 SHA의 recursive tree 3개를 직접 조회(truncated=false 확인), blob path/SHA 대조. 이전 상세 SA 분석을 다시 수행하지 않고 실제 동일성 및 대표 줄 근거를 연결한다. 비교 revision의 변경 파일은 신규 채택/port 승인이 아니다.

| 기준선 경로 그룹 | 기준 파일 수 | 프로젝트 동일 blob | 외부 비교 동일 blob | 기준 blob 문자열 SA 발견 | 프로젝트 blob 문자열 SA 발견 |
|---|---:|---:|---:|---:|---:|
| root 4 shell | 4 | 4 | 0 | 4 | 4 |
| lanes/ shell·Python (recursive) | 48 | 47 | 25 | 48 | 48 |
| systemd/ | 27 | 27 | 27 | 27 | 27 |
| dashboard/ shell·Python·template (recursive) | 112 | 112 | 109 | 12 | 12 |
| tools/ | 22 | 22 | 18 | 10 | 10 |
| bench/ | 11 | 11 | 11 | 1 | 1 |
| tests/ | 310 | 308 | 303 | 27 | 28 |
| servers/ shell·Python | 12 | 12 | 12 | 3 | 3 |

집계는 기준선 blob 경로만 대상으로 한다. SHA 문자열 발견은 근거 탐색 지표이지 함수 전수 분석율이 아니다. 프로젝트 변경 3개는 lanes/patch-yarn.py, tests/test_layout.py, tests/test_patch_yarn.py; 기존 P0.3/P0.4의 검증/수정 이력을 보존. 외부 비교의 root 4개, lane 23개(20 installer 및 prepare-lane/run/vllm-lane), dashboard 3개, tools 4개, tests 7개는 기준선과 상이; tests/ 신규 1개는 별도. 이 외부 변경의 소스 도입은 이번 범위 아님.

### R-01 명시 경로와 기존 상세 근거
R-01 명시 소스/시험 경로 22개(디렉터리 및 참고 문서 제외)의 기준선과 프로젝트 blob 22/22 동일, 외부 비교는 15/22 동일(변경: root 4개 및 prepare-lane.sh/run.sh/vllm-lane.sh). 기준 blob 문자열 SA 21/22 발견. 누락 1개 tests/test_sudoers_no_free_args.py를 계승 ref에서 직접 조회: blob f7321680f9652440dfee46de1d0fc73497d89546, L8–10 pathlib/re/unittest, L17 EveryCommandIsExact, L18/24/35 고정 인자·unit·wrapper 검사 선언. 실제 시험 NOT_RUN. 37개 초기 명시 후보 중 Alzeo 6개는 계승/비교/프로젝트 모두 blob 동일. 나머지 기존 근거는 아래 링크 및 대표 줄에서 재사용한다.

| 기존 SA 문서 | 입력 문서 blob | 대표 실제 소스 근거 및 범위 |
|---|---|---|
| [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md) | 766fca877749273f1a84583edaeccd4f0082080a | install.sh 1099–1371/5012–5084/5140–5172; prepare-lane.sh 30–85/251–255; ckpt-fetch.py 227–246 |
| [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md) | 052bc305f877504cec6d07d4aa4718e6420e633f | switch-model.sh 85–122/199–226/289–346; run.sh 120–150; lifecycle.py 654–721 |
| [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md) | 87d48b41b82a58d80fd9f82194a686c715fb9dfb | engine-preflight.sh 41–48/56–97/109–147/152–220; flash-ats-check.sh 19–32 |
| [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md) | eef155e6bdd7d94be363218774ea71ecf4b1b829 | systemd 27개 기존 근거, sudoers-cockpit.template 16–164 (144 명령 행) |
| [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md) | 4932725b4c3b31e10989ef3d4bfbc2aeba13b1b3 | keepalive-proxy.py 988–989/1496–1680/6524–6525/6680–6690 및 10585–10673 |
| [SA-08](source-analysis/SA-08-BENCH-TEST-CI.md) | 7d4460e9237f6139ede414fa21e687b2b879ac78 | tools/ci-local.sh 64–96/122–186/233–285; tests/run_suite.py 49–156; P6 benchmark 상세 미검토 |
| [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md) | 45b56cdb59208c73da45c57ccfccc5b3963f1f9d | dashboard/cockpit.py 3180–3204/9155–9232/9653–9666; lifecycle.py 654–690 |

### R-02 지도 추가 명시 후보 4개
고정 Studio revision 6062680394b43e487a175c55c877350929fad2b6에서 R-02의 D-03 명시 목록 밖 4개 직접 조회. 선언/선별 import 근거.

| 경로 | Blob SHA | 선언 시작 행 | 직접 의존성 후보 |
|---|---|---|---|
| hostinfo.py | 25597ffc87aa8ea5b8a352f4e248d8efd6577c2a | 42 _nvidia_smi_query, 89 _read_cluster_nodes, 108 probe_host, 163 fit_for_recipe | subprocess/psutil/pathlib |
| vitals.py | c45328b8bfada16e54db0249f006029f3b9485ff | 21 _read_smi, 50 _read_system, 61 snapshot, 67 stream_vitals | asyncio/subprocess/psutil |
| db.py | ef8d5936ef28922f2c0fb187d80afc5d59ef6a7b | 12 _connect, 29 init, 226 recipe_snapshot_take, 272 recipe_snapshot_restore, 289 recipes_upsert | sqlite3/json/pathlib |
| sparkrun_service.py | 9fb19dc4dd6baefa325e48bcc5cede2dd9bfd951 | 46 sparkrun_bin, 93 start_update, 185 resolve_recipe_target, 201 canonical_recipe_ref, 222 list_recipes, 463 export_running_recipe | yaml/subprocess/threading/shutil |

### 단계 1 범위 수용 및 잔여
R-01~03 및 D-03 초기 후보 대조 문서 범위: A–C 37개 직접 조회에 D 추가 5개(Studio 4 및 Alzeo 시험 1), 누적 고유 직접 조회 42개. R-01의 22개 경로는 기존 SA/기준 blob과 연결하였고 systemd 및 범주별 tree 대조도 기록하였다. R-02 지도 및 R-03 선별 기존 근거 재조회 기록을 유지한다. 세 원본의 고정 revision, MIT 원문 3건 및 사용자 보고 MIT 허가와 공개 LICENSE 부재 구분, 후보 선언/줄/직접 의존성·권리 조건 및 미확인 사항을 누적하였으므로 단계 1의 비교 근거 수용 DONE. 최초 조사 SHA 미확인, 비교 revision에서 변경된 파일의 도입 감사, 전체 함수/전이 의존성 및 개별 권리/자산/모델, Studio tests/ 범주, Orchestration lib-wait-mem-stable.sh 등 추가 의존성, 실제 허가 원문/권리자 고지는 해결된 것으로 보지 않는다. 단계 2–5의 별도 수용 조건 유지. 제품 소스 복사·수정 및 신규 시험 없음, 운영 NOT_CERTIFIED.
다음 정확한 재개 위치: P0.5-2 SA-10. audits/source-analysis/SA-10-PROVENANCE-LICENSE.md, README.md, SOURCE-PROVENANCE.md, THIRD-PARTY-LICENSES.md, source-inventory.json 및 기준 ref LICENSE/docs/credits.md/docs/licenses.md/images/·pin·의존성 경로를 확인하여 SA-10의 실제 근거, 출처 경계 및 미확인 항목을 누적한다. 추가 부분마다 커밋; 단계 3 이후 별도 체크. 
