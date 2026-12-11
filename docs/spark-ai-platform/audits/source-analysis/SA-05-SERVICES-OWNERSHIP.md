# SA-05 - Systemd·Docker·소유권·권한

상태: IN_PROGRESS / SOURCE_ONLY. 관련 Task: P0.2, P0.4, P3.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 미확인.
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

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
