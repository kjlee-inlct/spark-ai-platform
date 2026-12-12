# SA-05 - Systemd·Docker·소유권·권한

상태: IN_PROGRESS / SOURCE_ONLY. 관련 Task: P0.2, P0.4, P3.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 미확인.
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 — P0.4 단계 1 재점검 (2026-12-12)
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
