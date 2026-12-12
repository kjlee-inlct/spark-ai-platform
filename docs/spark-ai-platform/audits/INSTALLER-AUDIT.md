# P0.4 Installer audit

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4 감사 문서 범위; 미확인 경계 보존). 입력 commit 6d21afdf792bc1007697ddb6d61c43c5d21196d8. 단계 2 초기 호출 경로. 기존 상세 근거 [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md), [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md).

| 진입점 / helper | 실제 호출 및 변경 | 권한/실패 경계 | 소스 근거 |
|---|---|---|---|
| get.sh | fetch/tag 선택 → stash/backup/reset → install.sh | 사용자 Git 작업트리; origin 및 데이터 보존 검토 | SA-01, get.sh 156-202,250-278,292-409,418 |
| install.sh | side_mode → units-only/no-smoke; prepare/switch/prove, boot 변경, dashboard installer | 사용자 + sudo + Docker; 경로/장치 검사 및 복구 시도, 부분 실패 | SA-01/05 |
| switch-model.sh | target allowlist → fetch-only 또는 설정/boot 전환 | Docker 및 사용자 FS; sudo unit 설정, 일부 opencode restart | SA-02; 85-122,226,453,706,853,978,1615,1710,1845,1979 |
| prepare-lane.sh | image pull, flash/27b → switch --fetch, 기타 18 lane → install-LANE.sh --prepare (unit 존재 검사) | 사용자/Docker; disk/호환성 검사, 다운로드 실패 거부 | a788acea32b383f0d2af3d0e6ec357466a3862dd:62-83,157,251-271,281-297 |
| vllm-lane.sh | vlane_fetch → Docker host-network, mapped user, HF cache mount, optional HF_TOKEN, ckpt-fetch.py --offline-first | Docker + cache write; 실패 die, 재실행 resume 안내 | 52c3ba9a792b9bd2194064e2a727e225669dfe6a:339-352 |
| llamacpp-lane.sh / tensorfold-lane.sh | llane_fetch/tlane_fetch → python3 -I gguf-fetch.py; TensorFold model/draft/tokenizer | 사용자 FS/network, optional token env, 실패 die | ba299950062bf26e24872190610983a634eb3315:51-56; 4d1eb15a7150aca97403fdeea413c456ddee2949:78-83,180-183 |
| ckpt-fetch.py | snapshot_download, local-first, room, pinned optional SHA256, refs_main | cache/network; 파일 pin 및 refs 변경 경계 추가 검토 | afb117c839171bc4c57dd5426521ee2191b73fbf:122-147,175-227,255-286 |
| gguf-fetch.py | file spec, redirect handler, incomplete download, digest, blob lock, replace/link | cache/network, blob 단위 lock은 전역 lifecycle lease 아님; 기존 blob/redirect/path 검사 상세 미완료 | ddf50023085d5a270d2e76b249ca6f20309dcf83:59-95,119-176,200-248 |
| install-flash-local.sh | modes → vllm helper → image pull → fetch → prove / uninstall | 사용자/Docker/sudo; PLE 관련 별도 경계 | be99cb7a26c2a3953b51efa677df41952a338731:73-94,173-178,516-551 |
| install-ocr.sh | modes → image pull → service start/restart; cleanup stop, uninstall | 사용자/Docker/sudo; side lane | a43d430eeb737d4f6c5621d5261f6c4d772ebe2f:52-68,229-240,331-366 |
| sglang/llamacpp/tensorfold helpers | source vllm-lane.sh, runtime removal | 이름 기반 제거 및 공유 자원 검토 | 2168737865e247b8d1fe946211b8799081131cc7:22,61-63; ba299950062bf26e24872190610983a634eb3315:21,88-92; 4d1eb15a7150aca97403fdeea413c456ddee2949:24,201-203 |

## 미완료
모든 installer 모드/engine별 실제 호출 및 fetch 내부 실패 처리의 전수 확인은 아님. 이후 단계 2에서 보완하고 단계 3 외부 endpoint/credential inventory, 단계 4 ownership, 단계 5 workflow/업스트림 검토와 연결. 운영 실행, 다운로드, 파일 삭제, sudo, GPU 검증 NOT_RUN.

## 2026-12-12 단계 2: 20개 lane installer 진입점 대조
입력 6e07ce83959ef7bd4e8fe2aa790041bcb20e8a46. 다음은 각 파일의 모드, helper 호출 및 mutation 관련 행을 선별 조회한 범위이며 전체 분기 전수 검증은 아니다.

| lanes/install-*.sh | blob SHA | 관련 행 범위 |
|---|---|---|
| clipstral | 561f3c13cc5486bb9e998b8f0cf2c20b6a84a5c5 | 57-72,171-176,244-309 |
| cyber-frost-35b | 1ea5bf531b991a6b544932bcbf0fd8f256664dd4 | 53-79,173-264 |
| embeddings | b90e91373066a6b18764596017aa3cafad864c2b | 56-71,171-176,244-312 |
| flash-local | be99cb7a26c2a3953b51efa677df41952a338731 | 67-94,150,173-178,458-551 |
| flash-unsloth | 679fd52e4d775f73f0c9afb18c3fc5a1b885e236 | 68-95,280-283,357-442 |
| image-h3 | 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4 | 55-74,185-246,272-445,482-507 |
| image | d1031bd5b9389fd3beb809d38b54abe897eb2a72 | 47-69,154-249,296-466,506-533 |
| inkling | 440d5ace725a568670c6a8195d0d388bed6e93b1 | 53-78,104-197 |
| kolibri | c9b88f9e8459c88b762b4b386a3d0954041c0cd9 | 59-83,143-233 |
| lfm25 | 68062cf847b6d71e3c7598b944a5dc25a43aa6ca | 51-76,108-199 |
| lfm3 | d8142443b9eb41e8369320ffd72cff5fd8932ab7 | 49-75,106-196 |
| nemotron-super | 72bda7a208e9f338c30ef0fd0d9add8700478fb5 | 52-76,121-191 |
| nemotron | e9f40e5c7109a7ac0ac2e70a550dee18896f2667 | 50-71,130-219 |
| ocr | a43d430eeb737d4f6c5621d5261f6c4d772ebe2f | 50-63,229-234,305-366 |
| ornith-122b | b4b8d91786ab806ee402d184b3032453bd196185 | 49-75,106-228 |
| qwen4-35b-fp8 | 83768b343d0d7f99e26b1356e551259fdd23baf0 | 52-78,173-264 |
| qwen4-35b | 6c3be59143b9e2eb4c67b731ba46ec23bde557be | 60-85,151-249 |
| speech | cc87122b36745055b31595a2e0c8a0994d334783 | 36-46,132-173,243-269,315-354 |
| transcribe | 36f8b7e9c6952558993b0598a4966aae906fb7da | 57-82,137-139,182-274 |
| video | d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a | 53-75,165-242,275-477,508-569 |

vLLM 공통 helper 직접 사용 6개 (flash-local, kolibri, lfm3, nemotron, nemotron-super, ornith), SGLang 3개, llama.cpp 2개, TensorFold 2개, host image/video 3개, embedding/clipstral/OCR 3개, speech 1개. 합계 20. prepare는 공통 의미의 read-only 작업이 아니다. Nemotron-super 165-178은 Nemotron --prepare 위임 및 image 확인 후 종료, 실제 checkpoint fetch는 181-182. Kolibri/Nemotron은 docker build, image/video는 host venv/package/git, speech는 host package/download 및 service 변경. SA01-F03/F08 및 SA02-F03의 보완 근거. 실제 실행 NOT_RUN.

## 2026-12-12 단계 2 수용 범위
입력 581983a35d8638d72dc6ded14ac1a218647821bc. 인벤토리 20개 lane installer와 위 표의 blob SHA 대조 20/20 일치(누락 0). 전체 진입점/주요 호출 분기 수준의 근거이며 전체 내부 분기 시험은 아님. 독립 extras 및 image build는 [Runtime audit](RUNTIME-OWNERSHIP-AUDIT.md)에 추가했다. 다음 단계 3 권한/경로/외부 요청 인벤토리. 운영 실행 NOT_RUN.

## 2026-12-12 단계 5: upstream 업데이트 및 안전 이전
입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f, CI 48925708592 SUCCESS. 소스에서 실제 조회한 경로:
| 파일 / blob | 줄 | 관측 / 이전 요구 |
|---|---|---|
| get.sh / 024f799800a9d86d655a97a8b6ac6606447253a5 | 3-13,48-63,186,262-267,345-409 | 기존 bootstrap 도메인, Alzeo repo identity/구 이름 허용, release API, stash 및 reset. 신규 플랫폼 repo와 namespace를 분리해야 한다. |
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 3609,5474-5484,9385-9389 | Alzeo release/tag 조회 및 upstream main의 get.sh를 shell로 실행하도록 안내. 단순 표시 변경만으로 update authority가 바뀌지 않는다. |
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 68,4808 | upstream bootstrap 안내 및 attribution. 실행 안내와 역사적 attribution을 구분. |
| tools/mirror-pins.sh / 940fd1294cc26225566c2f4aca71f19a743f80f0 | 39-41,78-99,124-127,139-161,172-192 | 목적지 설정, dated license conclusion 조건, model upload/tag 및 image index copy. 실제 외부 쓰기 미승인. |

### 안전 이전 제안 (미구현)
1. 독립 플랫폼 origin과 immutable upstream baseline을 유지하고 upstream은 비교/선별 port 전용. upstream push 비활성화는 권장 설정이며 실측되지 않음. 기존 이력/태그/저작권 표시는 보존한다.
2. 배포 대상 identity/release namespace를 명시하고 release metadata, 설치 안내, bootstrap 및 updater를 하나의 계약으로 전환. 신규 플랫폼 release artifact가 검증되기 전 upstream shell 안내를 신규 플랫폼 자동 업데이트로 해석하지 않는다. branch main의 가변 raw script 대신 승인된 immutable commit/artifact hash 및 서명 검증 정책을 설계한다.
3. 기존 upstream clone/dirty worktree/설정/서비스를 자동 전환하지 않는다. read-only discovery → plan → 사용자 승인 → 독립 staging 및 검증 → 별도 운영 적용/복구 절차. 원본 origin 불일치, provenance 미확인, dirty/conflict 및 rollback 불가이면 차단.
4. model repo/revision/file hash, OCI digest/platform manifest, wheel/source pin은 별도 provenance 레코드. mirror 목적지와 원본의 대응, 재배포 허용 및 실제 digest 확인 후에만 pin 변경. P0.5 license gate 선행, 외부 쓰기는 별도 승인. URL 문자열 일괄 치환 금지.
5. 안전 회귀 제안: upstream/신규 origin 혼동, 가변 tag/잘못된 SHA, artifact hash 불일치, dirty worktree, network error, 중복 mirror, 권한 부족, rollback 검증. 운영 및 release 실행 NOT_RUN.

기존 SA01-F01/F02/F09/F10과 연결. 세부 외부 license 및 파일별 provenance는 P0.5, 실제 updater 구현/전환은 P8. 단계 5의 workflow 근거는 [Security audit](SECURITY-AUDIT.md)에 추가. 새 제품 변경 없음.

## 단계 1 보완 B 연계
[SA-01](source-analysis/SA-01-INSTALL-UPDATE.md)의 20개 installer parser/render/install/remove 및 27 template 생성자, side_install/pending helper 근거. 전체 mode별 mutation/실패/복구는 미완료. 운영 NOT_RUN.

## P0.4 최종 문서 수용
기존 부분 분석 기록은 역사적 근거로 보존한다. [위험 등록부](RISK-REGISTER.md) 및 [상세 분석 인덱스](source-analysis/README.md)의 최신 범위와 잔여 경계를 적용한다. 실제 실행/위험 재현 NOT_RUN, 운영 NOT_CERTIFIED. 후속 완화 및 검증은 등록부의 책임 Task에 연결한다.
