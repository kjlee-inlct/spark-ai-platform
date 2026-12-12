# P0.4 Security audit

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4 감사 문서 범위; 미확인 경계 보존). 입력 commit 599b4d00ea2e3fbf992685127c125d677236095d. 단계 3 초기 인벤토리. 소스 기본값과 실제 렌더/설치/실행 상태를 구분한다. 실제 환경, key 값, 네트워크 접근, sudo 실행은 NOT_RUN. 기존 [파트별 분석](source-analysis/README.md) 및 [Runtime audit](RUNTIME-OWNERSHIP-AUDIT.md) 참조.

## 1. 시스템 경로 및 자원 (초기 목록)
| 경로 | 용도 및 권한 경계 | 소스 근거 |
|---|---|---|
| /etc/systemd/system/ | unit 및 drop-in, sudo 설치/제거 | install.sh 1028-1045,4990-4997,5137-5156 |
| /etc/sudoers.d/qwen38-cockpit | sudoers 렌더/설치, mode 0440 | dashboard/install-dashboard.sh 103-106 |
| /usr/local/bin/qwen38-pyspy-scheduler | 진단 wrapper, sudo 설치 | dashboard/install-dashboard.sh 103 |
| /run/docker.sock | Docker 접근, docker 그룹 검사 및 선택 부여 | lanes/lanes.sh 1183-1217 |
| /var/lib/docker | docker info 실패 시 용량 검사 대체 경로, 실제 root 미관측 | install.sh 2838 |
| /etc/fstab | mount 관측 및 설치 차단 | lanes/lanes.sh 1413; install.sh 2628-2631 |
| ~/.config/qwen38/ | 사용자 설정/실행 파일, cockpit history/events, pending | install.sh 568; cockpit.py 61,305,313,4884 |
| ~/.config/qwen38/api-key | API 자격증명, 생성 권한 0600 | install.sh 3151-3156 |
| ~/.config/qwen38/cockpit-secret | HMAC secret, 생성 0600, 기존 파일 권한 미실측 | cockpit.py 9155-9177 |
| ~/.config/qwen38/cockpit-revoked, cockpit-codes | session revocation 및 로그인 code | cockpit.py 9238,9287-9344,9667 |
| ~/.config/qwen38/opencode-web.env | Agent 환경 파일 | dashboard/install-agent.sh 46; opencode-web.service.template 17 |
| ~/.config/qwen38/pair.json 및 pair/ | peer 설정 및 인증서 저장 경계 | servers/keepalive-proxy.py 4476-4477; clients/pair.py 123-144 |
| ~/.config/opencode/ | 사용자 client 및 plugin 설정 | install.sh 3555; clients/oc-fit-limits.py 505-574 |
| ~/.cache/huggingface/ | 모델 cache 기본값, 선택적 외부 디스크 | install.sh 567,1630; lanes/vllm-lane.sh 41 |
| ~/flashnext-ple/ | Flash PLE 기본값 | install.sh 306,1538 |
| ~/.local/share/qwen38-image/, qwen38-image-h3/, qwen38-video/, qwen38-speech/ | host runtime, venv/source | lanes/install-image.sh 77-79; install-image-h3.sh 82-84; install-video.sh 83; install-speech.sh 60-62 |

## 2. 포트 / Bind 인벤토리 (소스 기본값)
| 서비스 | 기본 포트 | 기본 Bind 또는 경계 | 근거 |
|---|---:|---|---|
| main engine | 30000 | 127.0.0.1, override/기존 unit 반영 | install.sh 566,1071,1626-1656; lanes/vllm-lane.sh 39-45 |
| keepalive | 30001 | PORT+1, 0.0.0.0, override | install.sh 1072,1662-1710; servers/keepalive-proxy.py 988-989 |
| pair | 30002 | 별도 TLS, bind 상세 미확인 | servers/keepalive-proxy.py 4480,6783-6800 |
| image | 30020 | 127.0.0.1 | lanes/install-image.sh 83,126 |
| video | 30022 | 127.0.0.1, wildcard 거부, 특정 주소 경고 | lanes/install-video.sh 89,131-148 |
| speech | 30024 | 127.0.0.1 | lanes/install-speech.sh 64,100 |
| ASR | 30025 | speech+1, launcher bind 확인 필요 | lanes/install-speech.sh 65 |
| image-h3 | 30026 | 127.0.0.1 | lanes/install-image-h3.sh 88,160 |
| embeddings | 30028 | 127.0.0.1, keyless backend | lanes/install-embeddings.sh 119; systemd/qwen38-embed.service.template 60 |
| clipstral | 30030 | 127.0.0.1, keyless backend | lanes/install-clipstral.sh 119; systemd/qwen38-clipstral.service.template 64 |
| OCR frontend | 30032 | 127.0.0.1 | lanes/install-ocr.sh 144; systemd/qwen38-ocr.service.template 78 |
| OCR engine | 30034 | 127.0.0.1 | lanes/install-ocr.sh 145; systemd/qwen38-ocr.service.template 94 |
| transcribe | 30036 | 127.0.0.1, override | lanes/install-transcribe.sh 112-120 |
| cockpit | 30090 | 127.0.0.1, override | dashboard/install-dashboard.sh 40-41 |
| agent relay | 30091 | dashboard 기본 비활성(port 0), agent 설치 시 기본 30091, bind 연계 | dashboard/install-dashboard.sh 42-43; dashboard/install-agent.sh 60-64,114-128 |
| opencode web | 4096 | 127.0.0.1 | dashboard/install-agent.sh 63; dashboard/opencode-web.service.template 37 |

실제 포트 점유, TLS 적용, firewall, PID/owner, container namespace 및 실제 configured port는 미관측. 동일 text engine port 공유는 독점 실행 계약과 별개. 내부 scheduler/추가 socket 및 모든 bind 분기는 추가 조사 필요.

## 3. 권한 인벤토리
sudoers template blob 2aa858a7c2c33ed445b9aa6fdf3ae05f7907756e. 기존 SA-05 집계: start/stop/restart 각 24, enable/disable 각 22, daemon-reload 1, install 21, 진단 wrapper 1, journalctl 1, GPU clock 4; 총 144 명령 행. 16-164. 렌더 사용자와 실제 effective 권한 미관측. 고정 argv와 staging 내용 신뢰는 별개(SA05-F02). Docker socket 및 group grant는 lanes/lanes.sh 1183-1217, SA05-F07. 실제 sudoers, Docker context, 사용자 그룹, rootless 여부는 미관측.

## 4. 인증 / CSRF 초기 인벤토리
| 경계 | 소스 관측 | 근거 |
|---|---|---|
| session secret | 32 byte HMAC secret, 파일 생성 0600, 쓰기 실패 ephemeral | cockpit.py 9155-9180 |
| session | HMAC SHA256, 기본 검사 12h, 기억 30일, 기억 token nonce | cockpit.py 9653-9666,9820-9834 |
| cookie | HttpOnly, SameSite=Strict, Path=/, Secure 미지정 | cockpit.py 9837-9846 |
| login code | 600s, rate limit 기존 SA-09 기록 | cockpit.py 9667-9675,10280-10338 |
| CSRF | kind/time/HMAC, 3600s 검사, 개별 session 식별자 없음 | cockpit.py 9653-9658,10341-10351 |
| gateway | shared key, optional client map, upstream key, optional TLS | servers/keepalive-proxy.py 1492-1680,10808-10822; SA-06 |
| pair | 별도 TLS trust realm | servers/keepalive-proxy.py 4480,4599-4637,6783-6800; SA-06 |
| agent relay | cookie callback, origin/host 및 upstream credential | dashboard/agent_relay.py 179-219,520-556,632-665; SA-06/09 |

기존 SA09-F01/F02, SA05-F02/F07, SA06-F01~F06과 연결; 신규 확정 결함 주장 없음.

## 5. 미완료
외부 endpoint/credential/request inventory, 내부 포트/추가 경로, sudoers 정확한 재집계 및 단계 3 수용 검토가 남아 있다. 단계 4 ownership/bypass, 단계 5 workflow/upstream, 단계 6 risk register는 별도 원래 수용 조건 유지. 신규 실행 시험 NOT_RUN.

## 6. 2026-12-12 외부 요청 및 자격증명 인벤토리 (추가)
입력 296b97cde17e6601f7b360f0fa57fb26face5a81. 아래는 소스에서 관측한 호출이며 실제 외부 접속, 자격증명 값 읽기 및 업로드는 수행하지 않았다.

| 요청 대상 | 호출 및 권한 | 소스 근거 |
|---|---|---|
| github.com/hasso5703/alzeo, api.github.com | Git 업데이트 및 release/tag 조회; upstream 고정 | get.sh 48,186; dashboard/cockpit.py 3609,9385-9389 |
| GitHub OpenCode release | ARM64 binary 획득 경로 | install.sh 3385 |
| GitHub SGLang, llama.cpp, Kokoro, FlashInfer | source clone/fetch 및 release asset 다운로드 | lanes/install-image.sh 351; install-video.sh 342; install-image-h3.sh 146,338; install-speech.sh 92,198 |
| Hugging Face Hub | 모델 snapshot 및 revision 조회, 선택 HF_TOKEN | lanes/ckpt-fetch.py 122-147; lanes/vllm-lane.sh 339-351; install.sh 3069; dashboard/cockpit.py 8364,9374 |
| Hugging Face 파일 다운로드 | HF_ENDPOINT override, HF_TOKEN 환경에서 Authorization, redirect handler | lanes/gguf-fetch.py 114-160; lanes/install-speech.sh 266-276 |
| HF metadata / GitHub metadata | curl config stdin을 통한 HF_TOKEN/GITHUB_TOKEN 전달; redirect 및 rate limit 상세는 SA-08/01과 연결 | tools/check-pins.sh 141-187,322,448 |
| Docker Hub / GHCR | registry pull token 요청, manifest/blob 조회, image pull | tools/check-pins.sh 251-289; install.sh 2998-3002 |
| PyPI / NVIDIA PyPI | package metadata 및 wheel URL 조회 | tools/check-pins.sh 335,382,407-431 |
| HF mirror / registry mirror | HF_TOKEN 필요, create_repo/upload_folder/create_tag 및 registry imagetools create; 외부 쓰기 별도 승인 | tools/mirror-pins.sh 98-135,152-161; SA01-F09 |
| Peer Spark | SSH BatchMode 및 strict host key, peer HTTPS/TLS, config 변경 | clients/pair.py 408,466-479,587-637; SA-06/09 |
| 내부 Agent 및 Engine | API key / Basic credential, override 가능한 upstream 주소 | dashboard/cockpit.py 86,103,522,1843,6512-6514,7127; dashboard/install-agent.sh 315,368; SA-06/09 |

자격증명 분류: HF_TOKEN, GITHUB_TOKEN, registry pull token, Docker credential store(실제 위치/내용 미확인), box API key, gateway client/upstream key, session secret/cookie/CSRF, Agent Basic, SSH key 및 peer TLS certificate. 환경 상속, override endpoint, redirect 및 외부 쓰기는 단계 4/5의 검토 대상. Secret 값은 문서에 기록하지 않는다.

## 7. 추가 포트 및 sudoers 대조
PairServer는 servers/keepalive-proxy.py 6827에서 (BIND, PAIR_PORT)로 bind한다. 따라서 pair는 gateway BIND를 공유하고 별도 TLS trust realm을 사용한다(6783-6800). 초기 표의 bind 미확인은 이 근거로 보완. Image/Video scheduler 내부 채널은 installer의 patch 관련 381/363행에서 loopback 의도를 확인했으나 실제 내부 socket 번호/launcher 적용값은 미확인. Speech ASR launcher bind는 추가 확인 대상.

sudoers blob 2aa858a7c2c33ed445b9aa6fdf3ae05f7907756e의 실제 행을 JS로 NOPASSWD 시작 행 필터 후 systemctl verb 또는 executable별 집계: start 24, stop 24, restart 24, enable 22, disable 22, daemon-reload 1, install 21, wrapper 1, journalctl 1, nvidia-smi 4. 총 144, 기존 집계 일치. 유효 권한 실측 아님.

단계 3 미완료: 내부 launcher/socket, 추가 시스템 경로 및 외부 endpoint 누락 점검, 인벤토리 수용 검토. 입력 platform-ci 48918571086 SUCCESS. 신규 실행 시험 NOT_RUN.

## 8. 단계 3 내부 socket 및 누락 경로 보완 / 수용
입력 9a0cacd0ee293106db8f7eef8170fc7d423581d5. 실제 소스의 다음 범위를 확인했다.

| 파일 / blob | 줄 | 관측 |
|---|---|---|
| systemd/qwen38-speech-launch.sh.template / bb04877f6dfe5911b09cd668c490d1d544c54b81 | 15,20-21 | ASR 127.0.0.1:ASR_PORT, front configurable, ASR URL loopback. 기본 30025. |
| servers/speech-server.py / e5290afd7a4ecf3ddf30eeb3d7f384af54367af1 | 482-500 | host/port/asr-url defaults 127.0.0.1:30024 / 127.0.0.1:30025. |
| images/image-sglang/scheduler-loopback.patch / 2f4c8235fe403f7ec4a367000580edf78c78b6ac | 9-16 | scheduler host loopback으로 변경, scheduler_ports[replica] 사용 분기. 고정 내부 포트는 이 근거에서 확인되지 않음. |
| lanes/install-image.sh / d1031bd5b9389fd3beb809d38b54abe897eb2a72; lanes/install-video.sh / d92ef7a70377cdb6c07aa5a0ed410eaac7fe070a | 377,381; 360,363 | 위 patch 목록에 포함. 실제 적용 및 socket 관측 NOT_RUN. |
| lanes/install-image-h3.sh / 97ef3e1ac8f83a5392e13871a66f6da1ffa7caf4; systemd/qwen38-image-h3.service.template / 46f84116588c998567ba1e2069d72d93b6392c42 | 160-169; 42-43 | H3는 별도 loopback bind 검증/거부 및 IPAddressAllow=localhost, IPAddressDeny=any. |
| dashboard/qwen38-dashboard.service.template / 1fd6b33e8e30172f5a551b8a606c5875c3e00c6e | 53,57-58 | ProtectSystem=full 및 사용자 설정/systemd 경로 쓰기 예외. |
| lanes/engine-secrets.sh / 4e25f3b2afcd10fae1037b08633761e22f3303be | 12-27 | engine-secrets.yaml, chmod 600/umask 077. |
| tools/extras/cake-ingress/setup.sh / 2d5ca328e96bad813a9d0b5c771ba898bdd02b17 | 18,27,36-40 | /usr/local/sbin/cake-ingress, /etc/systemd/system/cake-ingress.service, /sys/class/net 조회. |
| tools/extras/chromium-sandbox/setup.sh / ec454099123c5fba5d3a416de3baf10ec3697fe3 | 21 | /etc/sysctl.d/99-chromium-userns.conf. |
| tools/extras/cve-2026-98432/setup.sh / 692a7ba981acaa29cc5a5076ac632ef6015017c7 | 27-31 | /etc/nft-cve-2026-98432.nft, /etc/systemd/system/cve-2026-98432-nft.service, /etc/sysctl.d/99-cve-2026-98432.conf, /etc/nft-cve-2026-98432.before, /etc/systemd/system/nftables.service.d/cve-2026-98432.conf (ROOT prefix 지원). |
| lanes/gguf-fetch.py / ddf50023085d5a270d2e76b249ca6f20309dcf83 | 114-151 | redirect credential 재전달은 scheme/hostname/port 일치 조건. 최초 URL은 HF_ENDPOINT override이며 HF_TOKEN을 전달한다. SA01-F10 후보: 최초 endpoint 신뢰/credential scope 계약(P4/P5/P8), 실제 외부 요청 NOT_RUN. |

### 단계 3 수용 판정
시스템 경로, port/bind, sudoers, Docker socket, auth, CSRF, 외부 요청 및 credential의 소스 인벤토리 범위를 충족. 실제 설치 환경/전체 의존 라이브러리 내부 포트/동적 socket 및 effective 권한은 미관측으로 유지. P0.4 감사 전체 IN_PROGRESS, 단계 4~7 원래 조건 유지. 입력 CI 48919332235 SUCCESS, 기준 merge 대비 compare 17개 문서 전용, too_large 아님. 기존 문서의 핵심 경로/credential/port 항목 9개 문자열 대조 일치; 영문 external 문자열 없음은 한글 외부 요청 섹션으로 확인(별도 기능 시험 아님). 신규 운영/부정 시험 NOT_RUN. 다음 단계 4 ownership/bypass에서 관측과 가설을 구분한다.

## 9. 단계 4 권한/인증 경계 매핑
입력 f2debf6925235253462bf4bf1dfacf193d0a9101. 아래는 실제 확인한 코드 분기와 후속 가설을 구분한 기록이다. 우회 성공을 재현하지 않았다.

| 경계 | OBSERVED_SOURCE | HYPOTHESIS / 기존 위험 |
|---|---|---|
| 사용자 → Docker | lanes/lanes.sh d75c47ba8ab76d76bab06bbda481a70a25d92814:1183-1217. socket/group 검사 및 기본 grant=yes, sudo group 부여 | 관리 앱의 권한 제한과 daemon 권한 별개; 별도 승인 및 제한 broker 필요. SA05-F07 |
| 사용자 → privileged unit | cockpit.py 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4:5067-5077, sudo install stage/daemon-reload 별도 실행 | 고정 argv만으로 stage 내용 및 소유권 신뢰를 보장하지 않음. SA05-F02/F08 |
| Gateway → engine | servers/keepalive-proxy.py bc2de50ed1c94f623475da4e550037740924ba8d:1496-1680. optional client map/upstream key, 공개 route 및 client allowlist, shared key 모드 | direct engine 경로 및 operator/client 역할 분리 검토. SA06-F01/F02 |
| Direct vLLM | servers/vllm_engine_auth.py 551098e29beb6a9fb8cf9fa9d31941cf84b5ddbe:23-64. key digest, Bearer, health/metrics 및 OPTIONS 예외 | 실제 engine route/namespace에 따른 예외 범위 확인 필요. SA06-F05 |
| Sidecar | 기존 단계 3 loopback/keyless 및 scheduler 제한 근거 | loopback은 동일 host actor 인증 자체가 아님. SA06-F01/F02/F05와 교차 검토 |
| Cockpit | cockpit.py 10240-10278,10341-10351. body 앞 인증, login origin 검사, CSRF kind/time/HMAC 검증 | session binding 및 역할/권한 분리 검토. SA09-F01/F02 |
| Agent relay | dashboard/agent_relay.py ffd095efcde3bcf119f4d779bd14b43325c3cf3d:179-219,520-556,632-665. origin gate, cookie, 제한 public GET, upstream Basic 주입, scrub, stream timeout 없음 | upstream 직접 경로/세션 변경/장시간 연결과 agent 권한 검토. SA06-F03/F04, SA09-F05 |
| Peer | 기존 단계 3 별도 TLS trust realm | peer 권한과 local operator 권한 분리 검토. SA06-F06 |

기존 방어 기능을 제거하지 않는다. 목표 권한 모델은 operator/client/agent/peer/automation 별도 role, 자원별 변경 승인, credential scope 및 감사 증거를 분리한다. 실제 privilege escalation, 인증 우회 및 network 시험 NOT_RUN. 단계 4 소스 매핑 범위 완료, 전체 감사 IN_PROGRESS.

## 10. 단계 5 workflow 실행 및 외부 쓰기 경계
입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f, CI 48925708592 SUCCESS. 4개 workflow 실제 trigger/permissions/runner/외부 호출을 재조회했다.

| Workflow / blob | 실제 trigger 및 권한 | 관측 및 이전 요구 |
|---|---|---|
| .github/workflows/platform-ci.yml / 78383a21827adfbb80f7ff2d8d1f5092f2c0a36e | pull_request, main/develop push, manual; contents:read | checkout persist-credentials:false, policy + 조건부 history/probe; YaRN/KV 회귀 포함. P0.2/P0.3 historical jobs branch-gated, 원본 blob 재현과 현재 시험 분리 유지. |
| .github/workflows/ci.yml / 701f0e3880ba5246bbf01657e9c7ecb6eaaf86f3 | manual only; contents:read; hosted ARM64 | pinned SGLang source/OpenCode release, pip, browser setup sudo apt/keyring 등 외부 및 runner 변경. 실제 DGX 실행 금지, full CPU 별도. |
| .github/workflows/nightly.yml / 5a80a03e9c82d0dd4a05d4703ac0cd268a378875 | manual only; contents:read; hosted ARM64 | checkout 기본 credential persistence, setup-node, pip 의존성, one-process 시험. 제목/설명 nightly와 실제 schedule 불일치. |
| .github/workflows/pin-watch.yml / 5df6ad0ffdfc216425f8e158df9962f04c228836 | manual only; contents:read, issues:write; hosted x86 | GITHUB_TOKEN으로 외부 metadata, 600s 후 재시도, GH_TOKEN으로 label create --force 및 issue create. 현재 GITHUB_REPOSITORY 대상으로 쓰기. issue 조회 실패를 echo 0으로 해석, 조회-생성 사이 동시성 및 출력 게시 경계 검토. |

현재 schedule trigger 없음. 기존 설명의 daily/nightly 문구는 역사적이며 자동 실행 증거 아님. SA08-F01/F03/F04 및 SA01-F09 연결; SA08-F06 후보: pin-watch issue dedup 조회 실패/동시 실행/출력 게시의 부작용, P8 및 CI 후속. 실제 issue/label 변경 및 외부 실행 NOT_RUN.

### 안전 이전 제안 (미구현)
- 기존 manual-only 정책 유지; 자동 schedule 활성화 별도 승인. 경량 PR gate와 외부 네트워크 의존 watch 분리.
- 외부 조회 job의 token/권한 최소화, checkout persist-credentials:false 및 action immutable pin 검토. 외부 request와 repository write를 분리하고, write job은 확인된 대상 repo/승인된 event에서만 허용. 외부 응답/로그를 게시하기 전 redaction 및 구조화. UNKNOWN/403/429/timeout과 실제 삭제를 분리한다.
- issue 조회 실패 시 쓰기 금지, 동시 실행 제어 및 중복 판정 재검증. 수동 dry-run/report-only 우선; 별도 승인 없이 schedule, issue/label, mirror, 배포 변경 금지.
- fixture로 wrong repository, missing token, lookup failure, malformed response, duplicate/concurrent event, credential leakage를 검증한 후 실제 외부 호출 승인. 기존 workflow 및 시험을 무조건 삭제하지 않는다.
- [Installer audit](INSTALLER-AUDIT.md)의 origin/bootstrap/release 이전 제안과 함께 P0.5 provenance 및 P8 release에 전달.

단계 5의 소스 검토와 안전 이전 제안 범위는 작성 완료. 전체 URL/의존성 license 전수 감사는 P0.5, 실제 workflow 및 updater 변경은 후속 Task. 운영 및 외부 실행 NOT_RUN.

## P0.4 최종 문서 수용
기존 부분 분석 기록은 역사적 근거로 보존한다. [위험 등록부](RISK-REGISTER.md) 및 [상세 분석 인덱스](source-analysis/README.md)의 최신 범위와 잔여 경계를 적용한다. 실제 실행/위험 재현 NOT_RUN, 운영 NOT_CERTIFIED. 후속 완화 및 검증은 등록부의 책임 Task에 연결한다.
