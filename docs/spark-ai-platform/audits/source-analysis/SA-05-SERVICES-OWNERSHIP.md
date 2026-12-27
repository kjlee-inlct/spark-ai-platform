# SA-05 - Systemd·Docker·소유권·권한

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4-1 분석 범위, 잔여 경계 명시). 관련 Task: P0.2, P0.4, P3.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 아래 날짜별 근거 및 H 종합 참조(초기 미확인 기록 보존).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 (2026-12-13)
P0.4-1 DONE / REVIEWED (합의 범위, 사용자 승인). 기존 실제 근거와 F/G/H의 미확인 범위는 유지하며 전수 검토나 실제 안전성 인증으로 해석하지 않는다. [최종 수용 정정](README.md). 아래는 이전 검토 기록이다.

## 이전 검토 상태 — P0.4 단계 1 재점검 (2026-12-12)
SOURCE_REVIEWED (대표 범위), 전체 파트 IN_PROGRESS. 검토 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f. 후속 상세 감사: [Security audit](../SECURITY-AUDIT.md) 및 [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md). 단계 1 범위 수용은 전체 함수/분기 분석 또는 실제 안전 시험 PASS가 아니다. 운영 및 위험 재현 NOT_RUN. [재점검 근거](README.md).

아래 초기 템플릿의 미확인/NOT_RUN 문구는 작성 당시 역사적 기록이다. 최신 판정은 본 절과 날짜별 후속 근거를 따른다. 기존 기록은 보존한다.

## 목적 및 조사 범위
systemd/, dashboard/sudoers-cockpit.template, lanes/engine-secrets.sh

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-11 / P0.2 진입점 검토 (SOURCE_REVIEWED)
기준 commit b9daebe61bbb82f5fbf58de06970971be5082dd0. 대표 unit 2개 및 sudoers의 부분 검토.

| 경로 및 blob SHA | 줄 | 관측된 동작 |
|---|---|---|
| systemd/qwen38-sglang.service.template / 8def25df64d5b5d9a3f0b2c32ed69de98c0a6305 | 17-23, 48, 81 | 이름 기반 사전 제거, preflight, secrets, docker run, docker stop |
| systemd/qwen38-flash.service.template / b4fc6c695ac07c0d2141a51fa8ab772beff2d928 | 17-22 | 사전 제거, preflight, launch-flash.sh, docker stop |
| dashboard/sudoers-cockpit.template / 2aa858a7c2c33ed445b9aa6fdf3ae05f7907756e | 16-86 | 명시된 서비스별 start/stop/restart NOPASSWD 권한 |

실행 흐름: systemd -> ExecStartPre -> ExecStart -> 엔진 컨테이너 또는 launcher -> ExecStop. 이름 기반 제거가 소유권 증거와 결합되는지, 나머지 unit 및 sudoers 전체 권한은 P0.4에서 검토한다. 실제 systemd/Docker/sudo 시험 NOT_RUN. REVIEW 유지. [Lifecycle 분석](SA-02-LIFECYCLE-CLEANUP.md) 참조.

## 2026-12-11 / P0.2 서비스 템플릿 진입점 확대
기준 commit 134eecf46d002b3a9237d8e5dc1f67698d821288. systemd/ 27개 파일의 시작/정지 지시문 및 launcher 후보를 조회했다. 아래 줄은 실제 지시문 위치이며 실행 검증은 아니다. launcher 내부 전체 흐름은 미검토.

| 템플릿 (qwen38- 접두사, .service.template 접미사 생략) | 시작 전 / 시작 / 정지 줄 | 실행 형태 |
|---|---|---|
| clipstral | 14 / 40,52 / 65 | Docker |
| cyber-frost-35b | 15,17 / 59,61 / 87 | Docker |
| embed | 14 / 37,48 / 61 | Docker |
| flash | 17,20 / 21 / 22 | launcher (flash-launch.sh.template:110 Docker) |
| flash-local | 15,17 / 77 / 122-123 | shell, Docker stop |
| flash-unsloth | 15,17 / 72,74 / 92 | Docker |
| image-h3 | 31 / 63 / 없음 | venv SGLang, TimeoutStopSec 60 (76) |
| image | 31 / 75 / 없음 | venv SGLang, TimeoutStopSec 60 (86) |
| keepalive | 없음 / 74 / 없음 | Python proxy |
| kolibri | 15,17,21 / 36 / 53-54 | Docker, stopping marker |
| inkling | 15,17,20 / 72 / 103 | Docker |
| lfm25 | 15,17,20 / 60 / 84 | Docker |
| lfm3 | 15,17,22 / 56 / 77-78 | Docker, stopping marker |
| nemotron | 15,17,21 / 53 / 85-86 | Docker, stopping marker |
| nemotron-super | 15,17,21 / 49 / 76-77 | Docker, stopping marker |
| ocr | 16,19,22 / 60 / 97,99 (Post) | 이름 필터 기반 페이지 컨테이너 정리 포함 |
| ornith-122b | 15,17 / 93 / 144-145 | Docker, stopping marker |
| qwen4-35b | 15,17,20 / 96 / 127 | Docker |
| qwen4-35b-fp8 | 15,17 / 56,58 / 84 | Docker |
| sglang | 17,20,23 / 48 / 81 | Docker |
| sglang-1m | 17,20,23 / 48 / 80 | 동일 qwen38-sglang 이름 |
| sglang-64 | 25,28,31 / 52 / 85 | 동일 qwen38-sglang 이름 |
| speech | 없음 / 34 / 없음 | launch-speech.sh, TimeoutStopSec 20 (37) |
| transcribe | 18,20 / 52,54 / 66 | Docker |
| video | 35 / 80 / 없음 | venv SGLang, TimeoutStopSec 3600 (100) |

25 service template + 2 launcher template. speech launcher (blob bb04877f6dfe5911b09cd668c490d1d544c54b81) 내부 호출 상세 REVIEW. 위 없음은 조회된 명시 지시문 없음이며 실제 종료 동작의 부재를 뜻하지 않는다. OCR 이름 필터와 SGLang 공용 이름, stopping marker 및 timeout 차이를 P0.4 검토 후보로 남긴다. engine-preflight.sh (e0087ccea2029c0754867fb1420b5a9ae82f1f67:56-191) 컨테이너/자원 관측 함수 존재. engine-secrets.sh는 호출 위치만 확인, 내부 계약 REVIEW. 운영 시험 NOT_RUN.

## 2026-12-11 / P0.2 분석 마감
주요 진입점 범위 완료. 기존 근거 보존, 상세 소유권/launcher 분석은 P0.4에서 이어간다. IN_PROGRESS, 운영 시험 NOT_RUN. [마감 검토](../P0.2-CLOSURE.md).

## 2026-12-12 / P0.4 자원 및 credential 경계 부분 검토
기준 commit 4f0504a6654ad79d6aa980eb912084eeed7a8227. engine-preflight.sh의 실제 PID/cgroup/timeout 분기는 [SA-04](SA-04-RESOURCES-STORAGE.md)에 기록했다. 소유권 인증이 아닌 관측이다.

lanes/engine-secrets.sh / 4e25f3b2afcd10fae1037b08633761e22f3303be, 줄 10-27: api-key 읽기, 빈 값/인용부호/역슬래시/제어 문자 거부, YAML 문자열 구성, 동일 내용 chmod 600, 변경 시 umask 077 및 고정 .tmp 파일에 기록 후 mv. argv 노출 방지 의도는 소스에서 확인되나 실제 secret 파일의 디렉터리 소유권, symlink, 기존 임시 파일 권한, 동시 실행 안전성은 미검증이다. SA05-F01 후보로 등록하고 단계 3/4/6 및 P3/P7에서 검토한다. 실제 키를 조회하거나 기록하지 않았다. sudoers 전체 권한 및 기타 unit 상세 분기는 남아 있다. 시험 NOT_RUN.

## 2026-12-12 / P0.4 sudoers 및 대표 unit 상세 경계 (SOURCE_REVIEWED)
기준 commit 2150d81ddfc1b75362249389d60aaf662b66ce4f. 고정 ref에서 6개 파일을 조회하고 sudoers 명령 행을 집계했다. 기존 기록 보존.

| 경로 / blob SHA | 줄 | 실제 관측 |
|---|---|---|
| dashboard/sudoers-cockpit.template / 2aa858a7c2c33ed445b9aa6fdf3ae05f7907756e | 16-87,88-132,133-153,154-164 | 고정 argv NOPASSWD: start/stop/restart 각 24, enable/disable 각 22, daemon-reload 1, install 21(20 unit 및 1 drop-in), pyspy 1, journalctl 1, GPU clock 4. 총 144개 명령 행. |
| dashboard/install-dashboard.sh / c87926af58eef482f89482a012604d51b41bd19e | 35-44,85-109,124,156-157 | root 직접 실행 거부, 기존 bind/port 보존, mktemp/EXIT trap, unit 설치 이후 sudoers 렌더/visudo/설치, daemon-reload 및 enable --now, try-restart. syntax 검사와 권한 안전성은 별개. |
| systemd/qwen38-sglang.service.template / 8def25df64d5b5d9a3f0b2c32ed69de98c0a6305 | 10-23,48,81-86 | Conflicts/After, 지정 사용자, 이름 기반 사전 제거 후 preflight/secrets, Docker GPU 실행, 이름 기반 stop 실패 무시, Restart=always. |
| systemd/qwen38-flash.service.template / b4fc6c695ac07c0d2141a51fa8ab772beff2d928 | 10-30 | 유사한 unit 경합 선언과 이름 기반 제거, preflight, launcher, restart 예외 78. |
| systemd/qwen38-ocr.service.template / a6dd18a4ad53901448e69246982d6fe2d8be97e2 | 4-22,60-95,97-108 | Conflicts 없음, beside preflight, 이름 필터 기반 페이지 컨테이너 제거, front/engine 병행 및 wait -n, 종료 후 정리, on-failure/78 예외. |
| dashboard/pyspy-scheduler.sh / fb9fe1d845879205f4f3364d3993cec0fa277055 | 9-20 | 지정 경로의 py-spy 후보 탐색, Docker top에서 scheduler PID 선택, proc 상태 관측. 전체 wrapper 안전성 추가 검토. |

### 위험 후보 (추가)
- SA05-F02 (우선 검토 높음): 고정 argv는 입력 명령 제한이지만 사용자 영역 staging 파일 내용의 신뢰성까지 보장하지 않는다. privileged unit/drop-in 설치 경계에서 root 소유 검증된 생성물과 제한된 broker 계약을 요구한다. 실제 권한 상승 재현은 하지 않음. P3/P7/P8.
- SA05-F03: 대표 unit은 이름으로 컨테이너를 제거/정지하고 오류를 무시하는 지시문이 있다. 관리 소유 ID/label/lease 확인 및 실패 후 관측을 요구한다. OCR의 이름 필터 범위도 포함. P3.
- SA05-F04: Conflicts/After는 등록된 unit 간 관계이며 foreground/외부 Docker/동시 prepare까지의 전역 소유권 계약이 아니다. beside lane은 별도 자원 예산 필요. P2/P3.
- SA05-F05: installer의 unit/wrapper/sudoers/enable 변경은 여러 단계로 분리된다. 실패 후 부분 설치, 권한 회수 및 rollback 검증 필요. P8.
- SA05-F06: 진단 wrapper, kernel journal 및 GPU clock 변경 권한의 최소 권한/감사/정보 노출 검토. P7/P8.

재사용 판단 REVIEW. 정확한 argv allowlist는 유용한 제한이나 내용 승인 및 단일 runtime authority를 대체하지 않는다. SA01-F04~F08, SA02-F02, SA04-F02 및 SA08-F04와 교차 검토. 실제 sudo/서비스/Docker/GPU 시험 NOT_RUN. 나머지 unit별 세부 분기와 wrapper 전체, 계정/파일 소유권 실측은 미완료.

## 2026-12-12 / P0.4 공통 설치 권한 보완
기준 commit c9ac08724f60703a3c9d765bb5c038caf5b65c11. lanes/lanes.sh / d75c47ba8ab76d76bab06bbda481a70a25d92814: 331-358 unit_put (동일 내용, pending, 의존성 변경, sudo install/touch, 개별 실패 반환); 1165-1217 docker_session/docker_grant (socket 오류 및 group 확인, DOCKER_GRANT=no 거부, 기본 yes에서 sudo usermod 후 그룹 확인과 재실행). SA05-F07: Docker 그룹 부여는 root-equivalent 권한 경계로 별도 승인 및 broker 설계 검토 (P3/P8). SA05-F08: pending/설치/mtime 변경의 부분 실패 및 복구 계약 검토 (P3/P8). 실제 sudo, group 변경, Docker 실행 NOT_RUN.

P0.4 단계 2 추가: 독립 privileged extras의 설치/제거 및 시스템 정책 변경을 [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md)에 기록. SA05-F09 후보(P3/P8). 실제 시스템 변경 NOT_RUN.

P0.4 단계 4: [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md) 및 [Security audit](../SECURITY-AUDIT.md)에 현재 관측/독립 권한 경계와 목표 식별자 계약 연결. 기존 후보 유지, 실제 권한 시험 NOT_RUN.

## P0.4 필수 마감 범위 (2026-12-12 사용자 지시)
상태: IN_PROGRESS / 마감 미충족. P0.4 서비스·권한 범위 종료가 필요하다. 25개 unit/2개 launcher, dashboard/agent/extra unit 및 privileged wrapper, sudoers 144행의 허용 대상/내용 신뢰/실패 처리, Docker daemon/context, secret 및 독립 실행/자동 재시작/권한 부여·회수. P3의 단일 runtime authority 구현은 후속. [범위 및 검증 기준](README.md). 기존 분석 근거 유지. 위험 등록부와 단계 7 확인 전 REVIEWED로 전환하지 않는다.

## 2026-12-12 / P0.4 단계 1 보완 A: 서비스·launcher 전수 경로 대조
검토 입력 c4d5874c1f5240ca8d130ddd07ee4ec8fe894e9a, CI 48928397912 SUCCESS. P0.2 고정 인벤토리의 systemd/ 27개(25 unit + 2 launcher)를 실제 조회하여 blob 27/27 일치 확인. 추가 dashboard/extra unit 3개 실제 조회. 점검 중 병행 단계 5 수용 및 MERGE_HOLD 커밋 776e275b559634b8fb58f4e358c455bc1f3e56cb (CI 48929542980 SUCCESS)이 추가되어 비교한 7개 Markdown 변경을 보존하고 그 head를 부모로 사용한다. 제품 소스 변경 없음. 지시문 및 선별 내부 흐름 SOURCE_REVIEWED이며 전체 내부 분기/렌더/운영 검증은 아님.

### 25개 unit 비교
경로: systemd/qwen38-<이름>.service.template. 25개 User/Group은 렌더 변수. Docker형 20개는 이름 기반 사전 rm -f 및 stop(ocr은 StopPost), native 5개는 프로세스 종료 경계. '-' 지시문은 실패 무시이며 성공 보증 아님.

| 이름 | blob SHA | 검토 줄 | 호출·변경·실패 경계 |
|---|---|---|---|
| clipstral | 9c45d33a6186c72b8ef9512ca92fde601ede96c7 | 12-14,40-52,65-70 | CPU Docker, model/memory 검사, on-failure, 78 예외 |
| cyber-frost-35b | b3b54dd1c24aed57ddec231b805f1d2ec1cb425e | 8-17,59-61,87-94 | GPU Docker, TensorFold file helper, always, 78 예외 |
| embed | bcdecb07a32ee27391dbda9c4e435902135e7eef | 12-14,37-48,61-66 | CPU Docker, model/memory 검사, on-failure, 78 예외 |
| flash-local | b99527a37efde5ff4ab83863289b876ca0ed0b90 | 8-17,77-79,122-140 | GPU Docker, file helper, stopping marker, always, 78 예외 |
| flash-unsloth | b9303893feb06e2b84dc6e76bb8b1c58f04a0115 | 8-17,72-74,92-100 | GPU Docker, llama.cpp helper, always, 78 예외 |
| flash | b4fc6c695ac07c0d2141a51fa8ab772beff2d928 | 10-30 | GPU Docker via launch-flash.sh, always, 78 예외 |
| image-h3 | 46f84116588c998567ba1e2069d72d93b6392c42 | 9-43,63-76 | native venv, preflight, offline, config 격리, IP loopback, on-failure, stop 60s |
| image | 190e5e1184097ade8c7d4b312f3252eae27be99d | 8-54,75-86 | native venv, preflight, offline, config 격리, IP 렌더, on-failure, stop 60s |
| inkling | 6c2b84d970ecb5ea48a41d5b5e8f418aecba9b86 | 8-20,72,89,101-108 | GPU Docker, preflight/secrets, readonly secret mount, always |
| keepalive | ea00d466fe47f611cb97028077b47da82327108a | 8-9,72-76 | native proxy, Docker socket 차단, always 3s |
| kolibri | f698036762ea7cf7dfb7d8b3095c54e5ed1db59e | 13-21,36,52-67 | GPU Docker, preflight/secrets, marker rc143, always |
| lfm25 | 4c678025d17b63623206ada21ce7a714fdf66629 | 13-20,60,84-89 | GPU Docker, preflight/secrets, always, 137/143 |
| lfm3 | 31e4366bc058d0587da18f5481615b11adf1e866 | 13-22,56,76-89 | GPU Docker, preflight/secrets, marker rc143, always |
| nemotron-super | 6e7923f6bc08fe8328c2c7688fa0970313e45789 | 13-21,49,75-90 | GPU Docker, preflight/secrets, marker rc143, always |
| nemotron | 956cef503e58d0ce96811477c06e371326aa4d76 | 13-21,53,84-99 | GPU Docker, preflight/secrets, marker rc143, always |
| ocr | a6dd18a4ad53901448e69246982d6fe2d8be97e2 | 13-22,60-82,97-108 | GPU Docker beside, model/PDF/memory 검사, page 이름 필터 정리, on-failure, 78 예외, stop 40s |
| ornith-122b | 05d5bd59cfbd8a02048006f30fa290e059f7f707 | 13-17,93,143-158 | GPU Docker, preflight, marker rc143, always |
| qwen4-35b-fp8 | 7360c4fafec086abb89311ed579783d6f186620f | 13-17,56-58,84-91 | GPU Docker, TensorFold helper, always, 78 예외 |
| qwen4-35b | e4ffd2233dff465e2cfbdb111779a11b992d8ab5 | 13-20,96,127-131 | GPU Docker, preflight/secrets, always |
| sglang-1m | 96c9604e5ac8a444dbf612571f1343e499a2e50a | 15-23,48,80-85 | GPU Docker, qwen38-sglang 공통 이름/preflight, always |
| sglang-64 | 5c1df5003fc0d1ab35b8ddfa5558cb94dbdabb62 | 23-31,52,85-90 | GPU Docker, qwen38-sglang 공통 이름/preflight, always |
| sglang | 8def25df64d5b5d9a3f0b2c32ed69de98c0a6305 | 15-23,48,81-86 | GPU Docker, qwen38-sglang 공통 이름/preflight, always |
| speech | ec2efc7b8f8cb74dcf78bd929e17499ee2fcf49c | 14-37 | native CPU, CPUAffinity, MemoryHigh/Max, launcher, on-failure, stop 20s |
| transcribe | 2fdc634cb6a58e0d4e580a6394ca1705c338f987 | 16-20,52-54,66-74 | GPU Docker, llama.cpp helper, always, 78 예외 |
| video | 234bcbd6b1631034d8aac7ba9e707349c477a63d | 18-35,47-58,80-100 | native venv, preflight, config 격리, IP 렌더, on-failure, stop 3600s |

### 2개 launcher 내부 흐름
| 경로 / blob | 관측 줄 및 흐름 | 안전성 및 재사용 판단 |
|---|---|---|
| systemd/qwen38-flash-launch.sh.template / 38440b0eabdeab14eb31db0ea190176063650d1f | 13 set -euo pipefail; 21-25 ATS rc1 및 비어 있지 않은 메시지일 때 exit78; 39-41 PLE_DIR mkdir 및 table/complete 패턴 삭제; 49-63 기본 96 GiB floor, 최대 18회 10초 대기 후 부족해도 진행; 103 secrets; 110-141 Docker exec, 110g memory/swap, host network/IPC, HF/PLE writable, config readonly, offline, patch helper mount, bind/port 렌더 | SA04-F03/F05/F09, SA02-F04, SA05-F03/F04, SA06-F01. PLE 삭제 선행과 lease, ATS/메모리 예외를 분리. 기존 파일 검증/대기/설정 격리 보존, admission 및 cleanup REFACTOR 후보. |
| systemd/qwen38-speech-launch.sh.template / bb04877f6dfe5911b09cd668c490d1d544c54b81 | 4 set -u; 7 CUDA_VISIBLE_DEVICES 비움; 13-17 taskset ASR llama-server CPU/loopback, PID 저장; 19-24 TTS front와 ASR URL, PID 저장; 26-31 wait -n, rc 저장, 두 PID kill, wait, rc0을 1로 변경 | 한쪽 종료 시 양쪽 정리와 on-failure 재시작 의도. 부분 시작 실패, signal, child 회수/포트 소유권 검증 필요. SA02-F05/SA05-F04/SA06-F01. 기존 child 정리 조건부 REUSE. |

### 추가 unit 3개
| 경로 / blob | 줄 | 관측 및 경계 |
|---|---|---|
| dashboard/qwen38-dashboard.service.template / 1fd6b33e8e30172f5a551b8a606c5875c3e00c6e | 8-28,52-59 | bind/port/repo/agent 변수, AUTOHEAL=0, cockpit Python, always 3s, NoNewPrivileges=no, ProtectSystem=full, config 및 /etc/systemd/system writable. sudoers/Docker 권한 결합 확인 필요. SA05-F02/F07/F08. |
| dashboard/opencode-web.service.template / 07553bf6fac2367b3277df1dde5e4a2c6c8a6b50 | 8-25,35-43 | HOME/PATH/env file/config, capability/auto/serve flags 렌더, loopback, always 3s, control-group kill, timeout 20s. 실제 capability/agent 권한과 relay 추가 검토. SA05-F01/SA09-F05/SA06-F03. |
| tools/extras/cake-ingress/cake-ingress.service.template / 925a0fa6c20be2e181f64f70aab566f7dce61f9b | 7-16 | oneshot, RemainAfterExit=yes, IF/RATE_DOWN 변수, wrapper start/stop, User 미지정(시스템 unit 기본 root). 내부 변경/복구 미검토. SA05-F09. |

### 횡단 판정
- Docker 이름 기반 사전 제거가 GPU preflight보다 앞서는 경계, SGLang 3 variant의 공통 이름 및 preflight 인자 확인. 설치자가 단일 unit에 렌더하는지/동시 등록 가능한지 확인 전 독립 instance로 간주하지 않는다. SA05-F03/F04, SA02-F01/F02. 단일 identity/lease 기반 mutation 필요.
- flash-local/kolibri/lfm3/nemotron/nemotron-super/ornith의 stopping marker와 rc 분류: marker lifetime, stale 상태, restart/실제 자원 회수 관계는 미검토. SA02-F05. 정상 종료 구분은 조건부 REUSE.
- clipstral/embed/OCR memory 관측값이 빈 경우 통과(51/47/77), Flash 부족 후 launch. SA04-F09 후보. 기존 retry와 보호는 유지하면서 UNKNOWN/INSUFFICIENT/READY 분리 필요.
- Native image/image-h3/video의 config/IP 제한 및 keepalive socket 차단은 조건부 REUSE. 실제 렌더/커널 enforcement, mount/caps/device, Conflicts 전체 관계, 설치·삭제 호출자, helper 내부 변경, 실패/복구 fixture는 미완료. 실제 systemctl/Docker/sudo/network/GPU/삭제 NOT_RUN. 27/27은 경로 및 blob 대조와 지시문/선별 분기 근거이지 전체 감사 완료율 아님.

## 2026-12-12 / 단계 1 보완 B: pending 적용과 권한 경계
입력 7693f5dfb2adb450e87d71d48d89f6493e10628f. [SA-01](SA-01-INSTALL-UPDATE.md)의 27 template 생성자 및 [SA-02](SA-02-LIFECYCLE-CLEANUP.md) 연결. SGLang 3 variant는 install.sh:4859-4866에서 동일 UNIT_PATH의 입력 선택(실제 외부 등록 상태 미확인).
dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4:
| 함수/줄 | 상태 전이 |
|---|---|
| pending_stale 4884-4900 | 설치 unit 또는 Flash launcher와 .base SHA 비교. base 부재 False, 읽기 오류/빈 파일 True. |
| job_apply_pending 4984-5019 | src 없으면 no-update 성공. stale/Flash launcher 누락이면 pending 제거 및 실패. unit_needs timeout120, nonzero/lacks 거부. |
| 5024-5055 | Flash 임시 copy/.prev(backup 오류 무시)/chmod/replace 후 patch; patch 실패면 새 base와 pending 유지, 실패. 성공이면 pending 삭제, restart 별도. |
| 5056-5076 | fixed switch-stage copy/.prev(backup 오류 무시), sudo -n install, 실패 stage 제거; 성공 시 stage 제거 및 daemon-reload. |
| 5078-5104 | patch 실패 새 base/pending 유지. 성공 후 pending clear/audit, reload 실패이면 새 unit이 디스크에 남은 상태로 실패 반환. 성공 시 restart 필요. |

SA05-F10 신규 후보 (REVIEW / OBSERVED_SOURCE): lanes.sh:533-540에서 pending payload/needs/base 별도 변경 및 base hash 실패 허용; cockpit.py:4884-4900 .base 부재 시 stale=False. 검증/복사/권한 적용이 분리된 상태. base 없는 데이터 호환 의도와 별개로 identity/내용/세대 불완전 또는 검증 후 변경을 안전 승인으로 간주하지 않는다. SA05-F02/F08, SA02-F05 연계. 제안: immutable payload digest, old/new generation, explicit UNKNOWN, 동일 lease의 검증/적용, journal/단계별 복구·재관측. 기존 stale 거부/.prev/재시도 조건부 REUSE. negative fixture: missing/empty base, stage 교체, patch/reload 오류, backup 실패, partial write, 독립 CLI 경합(P3/P7/P8). 실제 권한 우회/경쟁/운영 재현 NOT_RUN.

## 2026-12-12 / P0.4-1 보완 C2
[SA-01](SA-01-INSTALL-UPDATE.md)의 13개 installer와 vllm-lane.sh 39-46,70-142,146-208,278-455, lanes.sh 661-787, tensorfold-lane.sh 97-131/201-217. bind/port 상속, client/agent 변경, sudo cache cleanup, shared auth/checker/tag/installed unit 보호 및 proof journal key 검사. SA05-F02/F03/F08 근거 보강, sibling assignment eval 및 staging 변경 경계. 실제 권한/운영 NOT_RUN, P0.4-1 OPEN.

## 2026-12-12 / P0.4-1 보완 D1
[SA-01](SA-01-INSTALL-UPDATE.md): lanes.sh 24-31 rootless mapping, 1063-1217 docker session/relaunch/grant 및 1263-1299 host_packages. group membership 추가는 root-equivalent 권한 변경이며 relaunch 실패 후에도 남음; APT install/update 재시도는 host 변경. SA05-F07 및 SA01-F03 보강. lanes/engine-secrets.sh 4e25f3b2afcd10fae1037b08633761e22f3303be:10-27 key 검증/600/umask077 및 고정 tmp 경계로 SA05-F01 보강. lanes.sh 316-358/533-550 pending 및 install 실패, SA05-F10 기존 근거 유지. [SA-04](SA-04-RESOURCES-STORAGE.md)의 preflight 관측과 실제 자원 권한 분리. 실제 group/apt/secret/서비스 변경 NOT_RUN.

## 2026-12-12 / P0.4-1 D2
[SA-01](SA-01-INSTALL-UPDATE.md): gguf-fetch.py 114-151 HF_ENDPOINT 초기 credential 및 redirect same-origin, 200-248 blob lock/권한/replace, ckpt-fetch.py 207-246 선택적 hash와 ref 직접 쓰기, caller host/container 권한 분리. SA05-F02 및 SA01-F10/F15 연계. 실제 외부 요청/권한 변경 NOT_RUN.

## P0.4-1 D4
[SA-01](SA-01-INSTALL-UPDATE.md): 5개 service checker 및 install/remove 호출자, shared checker 참조 및 ATS gate, PLE marker ownership. SA05-F03/F10 및 SA04-F12/F13/F14 연결. 실행 권한/실제 운영 NOT_RUN.

## P0.4-1 D5-A
[SA-01](SA-01-INSTALL-UPDATE.md): run.sh pin eval/direct bind/container, conformity record lock vs 전체 mutation lock, sglang-start container patch, SA05-F02/F07/F10. 실제 권한 변경 NOT_RUN.

## P0.4-1 E3 교차 근거
[SA-01](SA-01-INSTALL-UPDATE.md) uninstall.sh 261-310,361-408: privileged 존재/승인과 실제 stop 성공 분리, 이름 기반 container 제거, GPU reset 실패 후 marker 제거, sudo 거부 및 config purge 경계. SA05-F03/F05/F06/F07 및 SA01-F23/F24 연결. 문서 전용.

## P0.4-1 E4 교차 근거
입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18. [SA-01](SA-01-INSTALL-UPDATE.md) 상세 분기 참조. switch-model.sh 115-123,250-307,502-579,2622-2703,2725-2835: trusted checkout eval, fixed stage privileged install, pending base/needs 및 순차 boot/legacy proxy. SA05-F08/F10 및 SA01-F25 연결. 정적 소스/문서만, 실행 제외.

## P0.4-1 F-A 교차 근거
입력 b3efe51149e6a841962e4e905cd9d4e90090d227. [SA-01](SA-01-INSTALL-UPDATE.md) F-A 실제 파일 및 줄 근거 참조. dashboard/agent unit/wrapper/sudoers/credential 순차 변경, extras host privileges 및 제거 경계. SA01-F26/F27/F28. 정적 문서만.

## P0.4-1 F-B1 교차 근거
입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1. [SA-02](SA-02-LIFECYCLE-CLEANUP.md) F-B1 파일/줄 지도 참조. pending fixed stage/prev best effort/patch failure/reload failure, job process group root 생존, action lock 범위. SA05-F10 및 SA02-F08/F09. 실행 제외.

## P0.4-1 F-B2-A 교차 근거
입력 0b21964fbcced11b00d6d0847c5b08461ef83add. [SA-02](SA-02-LIFECYCLE-CLEANUP.md) 실제 파일/줄 근거 참조. cockpit.py 8217-8334 접근 불가 process 및 Docker timeout/nonzero/inspect JSON, image alias와 owner; registry.py whole repo/lock 및 runtime path. SA02-F10/F11. 실행 제외.

## P0.4-1 F-B2-B 교차 근거
입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 실제 파일/줄 근거 참조. unit read 오류 및 pending .base 부재/patch no-op, image obtainable/alias, compile mount 경계. SA05-F10 및 SA02-F10/F11/F13 연결. 실행 제외.

## P0.4-1 G 마감 — 안전 범위 분석 산출물
입력 49bc0aae72e79aea71cf2dfd82b8fb878ec695db, CI 48988082315 SUCCESS. F 마감 및 범위 동결을 적용한다. 아래는 기존 실제 소스 근거의 종합 및 후속 설계 판단이며 신규 소스 전수 조사/시험 결과가 아니다.

| 안전 경계 | 기존 근거 | 재사용 및 보강 판단 |
|---|---|---|
| Unit/launcher 및 container lifecycle | SA05-F03/F04; 25 unit/2 launcher 및 SA02 호출 지도 | Conflicts/After/stop 및 preflight 조건부 REUSE; 이름 기반 관리에서 identity/lease 및 외부 실행 통제 REFACTOR |
| sudoers/staging/privileged wrapper | SA05-F02/F05/F06/F08/F10; 144행 분류, unit_put, pending/apply 및 installer | 정확한 argv 제한/visudo/hash/.prev REUSE; 승인된 payload/내용 신뢰, 원자성/부분 실패/회수 계약 필요 |
| Docker 및 host 권한 | SA05-F07/F09; docker_session/grant 및 독립 도구 | session/실패 확인 REUSE; root-equivalent 권한 승인, broker, host 변경 원상복원 계약 |
| Credential 및 자동 권한 경계 | SA05-F01, SA09-F05, SA02-F08/F09 | secret 검증/0600/umask 및 audit REUSE; 경로 귀속/임시 파일/자동 호출 권한 검증 |
미확인: 실제 sudoers 적용 상태, 계정/group/socket/context, rootless/외부 daemon, 전체 독립 도구 간접 호출 및 실제 권한 회수/복구. P3/P7/P8 설계 및 운영 수용과 분리. G 산출물 완료, 전체 안전 범위 수용은 H에서 판정. 운영 NOT_RUN.

## P0.4-1 H 최종 판정
입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 해당 파트 F/G 종합 산출물은 문서 범위에서 마감. 검토된 경계 SOURCE_REVIEWED, 미확인 범위는 위 F/G 절 참조. 전체 파트 수용은 IN_PROGRESS 유지(기존 수용 조건 부분 충족). 추가 하위 분석 단계 없음. [통합 인덱스](README.md)의 H 최종 판정과 동일. 실제 운영 NOT_RUN, 신규 시험 제외. 기존 모든 근거 보존.

## 2026-12-13 P0.4-1 최종 수용 정정
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자 승인에 따라 해당 파트의 합의된 P0.4-1 분석 및 문서 범위 REVIEWED, 단계 1 DONE. 위 H의 IN_PROGRESS 수용 보류 판정은 이력으로 보존하고 본 판정으로 대체한다. F/G/H의 미확인 범위는 그대로 유지; 전체 안전 감사 수용 및 실제 시험과 구분한다. [통합 인덱스](README.md). 신규 분석/시험/제품 변경 없음.

2026-12-19 P2.1 체크 1: [현재 head 소스·호출자·계승 판단](../../plans/P2-resources/P2.1-resource-observation/CHECK-1-INPUT-REVIEW.md), 입력 c44dac25e78e890cfeb86a728b7f71da36aad8eb. SA04-F01/02/03/06/09/11/15, SA05-F03/F04 기존 근거/위험 유지. 신규 typed observation 독립 합성 계층, 기존 실행/표시 기능 KEEP, 실제 권한/실기/시험 NOT_RUN.

2026-12-20 P2.1 소스 수용: [최종 평가](../../plans/P2-resources/P2.1-resource-observation/FINAL-EVALUATION.md), 입력 `cdf24cd0d6a8466b87b42c7a87b015487e1e41ea`, CI 50505591647 SUCCESS. SA04-F01/02/03/06/09/11/15·SA05-F03/F04 연결, 기존 caller KEEP 및 신규 read-only 합성 typed observer/소유권 증거 확인. RO-01~08 80 variant TEST_DEFERRED, 기존 위험/권리/운영 미확인 원문 유지. P2.1 SOURCE_VERIFIED, 실제 P2.1 통합/GB10/운영 검증과 구분.

2026-12-21 P2.2 체크 5 A: [MP 이관/SA 처분](../../plans/P2-resources/P2.2-memory-policy/CHECK-5-MP-TRANSFER.md). SA05-F04 기존 unit ordering/관측은 전역 ownership authority 아님, MP-06/07/09 및 P2.3/P3 남은 책임 유지. 기존 위험 상태/권리/실기 NOT_RUN 유지, 4/5 최종 수용/통합 대기.

2026-12-27 [P2.3 체크 5-A](../../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) [PS/RL 인덱스](../../../../tests/manifest/p9/p2.3-ps-rl-transfer.json): 13/77 의미 변형(43 P9.1/34 P9.2, 29 TEST_DEFERRED/48 BLOCKED), 역사 56 blob/67 representative method refs; 정적 7+대표 67 PASS, exact CI 대기. 원 572 그룹 및 P9 자체 134 불변. 전체 P9 NOT_RUN, 실제 FS/reader 및 P2.2/P3 authority와 RL 차단 유지. P2.3 3/5, 체크 4/5 미완료.

2026-12-27 [P2.3 최종 소스 평가](../../plans/P2-resources/P2.3-ple-storage/FINAL-EVALUATION.md) 및 [수용 범위/후속 책임](../../plans/P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): SA 해당 기존 source patch·관련 시험 검토 마감, 실제 mutation/권리/미구현 위험 BLOCKED/REVIEW 유지(P3/P5/P8). 기존 시험·위험 이력 보존.

2026-12-27 [P2.4 체크 4 source scope 마감](../../plans/P2-resources/P2.4-resource-acceptance/CHECK-4-P9-HANDOFF.md): F01/F02/F11, SA 기존 source boundary 및 evidence-only RA 검증, exact CI 52053352166 SUCCESS 36/36, 이관 13/13 local PASS. 원 31/220 + RA 8/15, actual 88 BLOCKED·147 TEST_DEFERRED, P9 NOT_RUN. 실제 authority/ownership/settlement/실기·권리 미승격, P3/P5/P8 책임 유지.

2026-12-28 [P3.1 체크 2-E](../../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-E-ACTION-IDENTITY.md): 기존 action/identity/Resource consumer 경계; SA02 D-P31-05 진단 이력 정정, exact ownership/managed authority 및 P2 HOLD 불변, 다음 2-F producer-consumer.

2026-12-28 [P3.1 체크 2-F](../../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-F-MARKER-IDENTITY.md): installer marker 진단 D-P31-06 정정, local PID/start는 exact owner/boot_id/generation/namespace 불충분, actual authority/HOLD 불변.
