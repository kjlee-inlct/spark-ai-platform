# P0.4 Installer audit

상태: IN_PROGRESS / SOURCE_ONLY. 입력 commit 6d21afdf792bc1007697ddb6d61c43c5d21196d8. 단계 2 초기 호출 경로. 기존 상세 근거 [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md), [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md).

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
