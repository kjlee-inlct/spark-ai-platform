# SA-04 - GB10 자원·메모리·PLE·저장소

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4-1 분석 범위, 잔여 경계 명시). 관련 Task: P0.2, P0.4, P2.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 아래 날짜별 근거 및 H 종합 참조(초기 미확인 기록 보존).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 (2026-12-13)
P0.4-1 DONE / REVIEWED (합의 범위, 사용자 승인). 기존 실제 근거와 F/G/H의 미확인 범위는 유지하며 전수 검토나 실제 안전성 인증으로 해석하지 않는다. [최종 수용 정정](README.md). 아래는 이전 검토 기록이다.

## 이전 검토 상태 — P0.4 단계 1 재점검 (2026-12-12)
SOURCE_REVIEWED (대표 범위), 전체 파트 IN_PROGRESS. 검토 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f. 후속 상세 감사: [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md). 단계 1 범위 수용은 전체 함수/분기 분석 또는 실제 안전 시험 PASS가 아니다. 운영 및 위험 재현 NOT_RUN. [재점검 근거](README.md).

아래 초기 템플릿의 미확인/NOT_RUN 문구는 작성 당시 역사적 기록이다. 최신 판정은 본 절과 날짜별 후속 근거를 따른다. 기존 기록은 보존한다.

## 목적 및 조사 범위
lanes/boxmem.py, lanes/engine-preflight.sh, lanes/flash-ats-check.sh, lanes/ple-table.py

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-12 / P0.4 자원 경계 부분 검토 (SOURCE_REVIEWED)
기준 commit 4f0504a6654ad79d6aa980eb912084eeed7a8227. 상태 IN_PROGRESS. 실제 파일을 읽되 아래 범위만 판정한다.

| 경로 / blob SHA | 줄 | 함수 및 관측 |
|---|---|---|
| lanes/boxmem.py / 510af274be3da0048c212d9b0c6d81d41d958f26 | 24-26,45-65,74-112,129-162 | mem_total/mem_class/fits/target_fits: MemTotal 110/48 GiB 경계, 64 GB allowlist, 환경변수와 CLI class override. 용량 등급은 현재 가용 자원이나 소유권 증명이 아니다. |
| lanes/engine-preflight.sh / e0087ccea2029c0754867fb1420b5a9ae82f1f67 | 41-48,56-97,109-147,152-220 | nvidia-smi PID/메모리 관측, docker inspect와 cgroup 문자열 비교, remnant 분류, orphan_gib 추정, 기본 2048 MiB/16 GiB 초과 시 대기, timeout 후 거부. 숫자 아닌 메모리 값은 제외한다. beside 모드에서는 살아 있는 PID를 remnant로 분류하지 않는다. |
| lanes/flash-ats-check.sh / d9f5e43919383884d2c241ee1a70908f204ae828 | 19-32 | 첫 GPU addressing mode 조회, HMM/None만 rc=1, ATS 및 조회 실패/미보고는 rc=0. |
| lanes/ple-table.py / 0dc953032a773a4019c4c8d39a5d5862a29016b8 | 61-112,129-136,165-215,245-277,281-335 | index의 ngram shard resolve, 파일명 해시 형태 검사, 복사 위치/디스크 검사, replacement blob containment, plan/mounts/named, copy의 SHA256/fsync/rename, manifest 기반 stale unlink. mounts는 크기만 검사한다. |

### 위험 후보 및 후속 검증
- SA04-F01: class override와 정적 allowlist는 시험/호환성 힌트로만 사용하고 P2 실제 자원 수용과 분리한다.
- SA04-F02: preflight의 N/A 제외 및 orphan 추정, PID/cgroup 관측 시점, 다른 프로세스/동시 시작에 대한 전역 lease 부재를 검토한다. rc=0은 독점 보증 아님. P2/P3.
- SA04-F03: ATS 미보고/timeout에서도 rc=0인 호환성 경로는 ATS 확인 완료로 해석하지 않는다. P2 fail-closed admission 검토.
- SA04-F04: table_files의 resolve 및 blob basename 검사는 replacement의 부모 containment 검사보다 약하다. index 경로/외부 symlink 합성 fixture로 경계 검증 필요. P2/P5.
- SA04-F05: mounts 크기 일치와 copy SHA256 확인의 차이, manifest/고정 .part 경로 및 동시 writer/중단/외부 파일 소유권 검토. P2/P3/P8.

재사용 판단 REVIEW. 관측 로직과 mutation(copy/unlink)을 분리한다. 기존 엔진/사용자 파일을 변경하지 않았다. 실제 GPU/ATS/PLE 성능 및 위 위험의 재현 시험 NOT_RUN. SA-05와 preflight 근거 공유. SA08-F05 기존 결함과 별도로 추적한다.

## 2026-12-12 / P0.4 설치 자원 검사 보완
기준 commit c9ac08724f60703a3c9d765bb5c038caf5b65c11. install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a: 2616-2645 경로 검사, fstab 미마운트 거부, nvidia-smi 조회 실패 거부, GPU 이름이 GB10과 일치하지 않아도 경고 후 진행. SA04-F06: 호환성 경고와 자원 admission 분리 (P2). 장치 실측/재현 NOT_RUN.

## 2026-12-12 / P0.4 단계 2 Registry 삭제 보완
기준 b913c75126a4282c751a8b20653171fb6e847cce. dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202: 368-406,428-461,464-558,561-584,587-623. revision/whole repo plan, 공유 .refs, inode 및 권한 검사, 실제 rmtree/unlink/refs replace. SA04-F07: 최근 incomplete 기반 관측과 실제 삭제 간 경쟁, lock 파일 제거 및 부분 실패/경로 신뢰 검토(P2/P3/P5). [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md). 실제 삭제 시험 NOT_RUN.

P0.4 단계 4: [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md)에 GPU/port/storage 관측과 가설 분리. SA04-F08 후보: cockpit.py 487-518,8474-8526,8534-8577 Docker nonzero 조회 및 삭제 확인 경계. 실제 재현 NOT_RUN. 후속 P2/P3/P5.

## P0.4 필수 마감 범위 (2026-12-12 사용자 지시)
상태: IN_PROGRESS / 마감 미충족. P0.4 자원 안전 범위 종료가 필요하다. GPU/ATS/PLE/host memory 및 disk/cache/image의 사전 검사, UNKNOWN/오류 분류, 공유 참조/삭제/lock/경쟁/소유권과 권한. P2의 resource scheduler 구현, telemetry 및 실기 성능은 후속. [범위 및 검증 기준](README.md). 기존 분석 근거 유지. 위험 등록부와 단계 7 확인 전 REVIEWED로 전환하지 않는다.

## 2026-12-12 / 단계 1 보완 A: SA04-F09 (REVIEW, OBSERVED_SOURCE)
입력 c4d5874c1f5240ca8d130ddd07ee4ec8fe894e9a. flash launcher 38440b0eabdeab14eb31db0ea190176063650d1f:49-63은 기본 96 GiB 미달 시 최대 180초 대기 후에도 launch. clipstral 9c45d33a6186c72b8ef9512ca92fde601ede96c7:51, embed bcdecb07a32ee27391dbda9c4e435902135e7eef:47, OCR a6dd18a4ad53901448e69246982d6fe2d8be97e2:77은 v가 빈 경우 조건 통과. 관측 실패/부족을 admission 성공으로 해석하지 않는다. UNKNOWN/INSUFFICIENT/READY 및 승인된 예외, lease, 후속 관측 계약과 빈 값/timeout/부족/경쟁 fixture 제안(P2/P3). 기존 보호 보존. [SA-05](SA-05-SERVICES-OWNERSHIP.md). 실제 OOM/위험 재현 NOT_RUN; 단계 6 등록부에 심각도/완화/책임자/잔여 위험 연결 필요.

## 2026-12-12 / P0.4-1 보완 C1
[SA-01](SA-01-INSTALL-UPDATE.md)의 clipstral/embeddings/OCR old code 정리, OCR PDF reader 교체, speech model 패턴 제거 및 native runtime in-place 변경 근거를 SA04-F05 공유 참조/삭제 안전 경계와 연결. SA01-F11/F12 소스 후보, 실제 삭제/경쟁 NOT_RUN. IN_PROGRESS. 위험 등록부는 이 세션에서 변경하지 않음.

## 2026-12-12 / P0.4-1 보완 C2
[SA-01](SA-01-INSTALL-UPDATE.md) Flash-Local table/marker 정리, TensorFold view/size 검증 및 공유 image tag prune, vllm-lane.sh disk estimate와 lanes.sh 661-787 보호 경계. SA04-F05 및 SA01-F13/F14 소스 근거 확대. installed unit 문자열/marker/size를 실제 identity/소유권/경쟁 검증과 구분. ple-table.py 및 fetch/file checker 내부 후속 분석. 실제 삭제/경합 NOT_RUN.

## 2026-12-12 / P0.4-1 보완 D1: cache 및 GPU 관측 경계
lanes/lanes.sh d75c47ba8ab76d76bab06bbda481a70a25d92814:810-876 checkpoint 검사에서 ref 해석 및 index shard exists(), 970-982 draft config+단일 shard 이상, 948-961 H3 encoder 후보 중 하나의 shard 존재. 683-711 token map nonempty+size 이름으로 reuse. 400-532 unit_needs에서 인식하는 형식의 dependency 관측, 963-1049 disk estimate. SA04-F10 (상세 소스 후보 / OBSERVED_SOURCE): EXISTS/COMPLETE/INTEGRITY_VERIFIED/REVISION_VERIFIED/실행 READY 분리. size/hash/manifest/revision 및 token map identity 미입증 상태를 전체 무결성으로 승격 금지. SA04-F05/F06 연계. 실제 corruption NOT_RUN.
lanes/engine-preflight.sh e0087ccea2029c0754867fb1420b5a9ae82f1f67:35-48 defaults 60초/2048MiB/16GiB, 56-98 registry 또는 installed unit 기반 llama.cpp 이름, timeout Docker inspect 일부 결과 수용; 109-147 cgroup ID/comm/cmdline 및 beside 예외; 152-181 SMI timeout 실패 반환, malformed PID/MiB/N/A skip, /proc 조회 실패 별도 UNKNOWN 미출력; 184-191 orphan memory 추정 및 MemAvailable 표시; 193-220 잔류/추정 임계 초과 또는 SMI 실패 대기 후 거부, 그 외 시작 허용(다른 프로그램 GPU 사용은 안내). SA04-F02/F09 보강: 관측 불완전/미분류 및 memory accounting 오류와 clean 상태를 구분; 실제 lease/독점 확보 아님. SMI timeout/partial rows/N/A, /proc unreadable, Docker partial, meminfo 오류, competing process fixture 필요. 기존 timeout/잔류 guard는 조건부 REUSE. 실제 GPU/경합 NOT_RUN.

## 2026-12-12 / P0.4-1 D2
[SA-01](SA-01-INSTALL-UPDATE.md)의 3개 fetch/progress helper 근거: SA04-F10 existing size/exists와 신규 hash 및 byte count 구분, SA04-F11 disk metadata/zero/unknown/partial/동시 소비 후보. 실제 시험 NOT_RUN.

## P0.4-1 D3
[SA-01](SA-01-INSTALL-UPDATE.md): token map 생성 검증과 기존 size filename reuse identity 차이, patch source revision 및 backup provenance. SA04-F10 보강. 실제 검증 NOT_RUN.

## P0.4-1 D4
[SA-01 상세](SA-01-INSTALL-UPDATE.md)의 SA04-F12 table containment/mapping, SA04-F13 marker/참조/경합, SA04-F14 file checker UNKNOWN/필수 목록 후보를 주 근거로 연결. ATS unknown 기존 정책 SA04-F03, backing file과 shard copy 구분 SA04-F04/F05, size/hash SA04-F10 보강. 실제 PLE/GPU/삭제 NOT_RUN.

## P0.4-1 D5-A
[SA-01](SA-01-INSTALL-UPDATE.md): engine-inputs 발견 입력/mtime/image 관측 SA04-F15, boxmem class vs admission SA04-F01/F06, CPU hogs/SMI unknown. 실제 runtime NOT_RUN.

## P0.4-1 D5-B
[SA-01](SA-01-INSTALL-UPDATE.md): registry 22 lane metadata/ports/fits 및 conformity default parser, 20 installer caller index. 호환성/정적 metadata와 실제 자원 승인 분리. SA04-F01/F06/F15 연결.

## P0.4-1 E3 교차 근거
[SA-01](SA-01-INSTALL-UPDATE.md) uninstall.sh 30-49,84-136,229-247,429-459: mount/env/marker 기반 저장소 후보 및 dedup, unavailable/empty 구분, PLE/Flash-Local copy 삭제 명령 출력, 실제 참조·경로 귀속 별도. SA04-F05/F07/F13 및 SA01-F23/F24 연결. 문서 전용.

## P0.4-1 E4 교차 근거
입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18. [SA-01](SA-01-INSTALL-UPDATE.md) 상세 분기 참조. switch-model.sh 694-717,978-985,1370-1422,1533-1545,2298-2305,2460-2604: room/cache/ref/target+draft 및 shared image, fetch와 stage 분리, storage 변경은 fetch-only에도 존재. SA04-F12/F13/F15 및 SA01-F17 연결. 정적 소스/문서만, 실행 제외.

## P0.4-1 F-A 교차 근거
입력 b3efe51149e6a841962e4e905cd9d4e90090d227. [SA-01](SA-01-INSTALL-UPDATE.md) F-A 실제 파일 및 줄 근거 참조. build-image.sh local base/tag/manifest, CAKE IFB 및 공유 qdisc 귀속. SA01-F27/F28. 정적 문서만.

## P0.4-1 F-B1 교차 근거
입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1. [SA-02](SA-02-LIFECYCLE-CLEANUP.md) F-B1 파일/줄 지도 참조. LIFE snapshot vs lock, direct pool flush/memory floor abort, Library 계획과 실제 삭제 재검사. SA02-F08/F09. 실행 제외.

## P0.4-1 F-B2-A 교차 근거
입력 0b21964fbcced11b00d6d0847c5b08461ef83add. [SA-02](SA-02-LIFECYCLE-CLEANUP.md) 실제 파일/줄 근거 참조. registry.py 368-406,464-558,587-623 shared refs 및 own blob, whole repo realpath/lock/refs rewrite; cockpit.py reader/mount/disk before-after 및 direct memory floor. SA02-F10~F12. 실행 제외.

## P0.4-1 F-B2-B 교차 근거
입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2. [SA-02](SA-02-LIFECYCLE-CLEANUP.md)의 실제 파일/줄 근거 참조. registry partial의 cache 오류 누락, keep read 오류, PLE manifest/compile mount 보호와 경로 귀속, snapshot existence/논리 bytes vs integrity/physical usage. 기존 SA04-F05/F07/F08/F10/F12/F13/F15, SA02-F10/F11 보강. 실행 제외.

## P0.4-1 G 마감 — 안전 범위 분석 산출물
입력 49bc0aae72e79aea71cf2dfd82b8fb878ec695db, CI 48988082315 SUCCESS. F 마감 및 범위 동결을 적용한다. 아래는 기존 실제 소스 근거의 종합 및 후속 설계 판단이며 신규 소스 전수 조사/시험 결과가 아니다.

| 안전 경계 | 기존 근거 | 재사용 및 보강 판단 |
|---|---|---|
| GB10 class, ATS, GPU/host memory admission | SA04-F01/F02/F03/F06/F09; boxmem.py, engine-preflight.sh, flash launcher, installer | 정적 호환성/잔류 검사와 대기 조건부 REUSE; 실제 admission과 UNKNOWN/INSUFFICIENT/READY, owner/lease REFACTOR |
| PLE backing/copy, mount, manifest, 경로 | SA04-F04/F05/F12/F13; ple-table.py 및 SA01/02 | hash/목록/대상 제한 REUSE; canonical identity, 외부 경로, shared refs 및 writer ownership 보강 |
| Checkpoint/용량/입력 관측 | SA04-F10/F11/F14/F15; lanes.sh, fetch/checker, engine-inputs, registry | 존재/size/manifest/byte count 검사 REUSE; integrity/revision/physical space/실제 READY 별도 |
| Cache/Image/삭제 | SA04-F07/F08, SA02-F10/F11; registry.py, cockpit.py | keep/reader/mount/recheck/non-force 보호 REUSE; 관측 실패와 부재 분리, lock 및 단계적 복구 보강 |
미확인: 실제 device/driver/ATS/PLE 및 mmap/외부 writer 귀속, 전체 helper/실제 런타임 조합의 검증; 일부 간접 호출의 안전 경계. 정적 분석 근거와 실제 측정/재현을 구별한다. P2/P3/P5/P8의 구현·검증 요구로 연결하며 기존 후보 ID 유지. G 산출물 완료, 전체 안전 범위 수용은 H에서 판정. 운영 NOT_RUN.

## P0.4-1 H 최종 판정
입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 해당 파트 F/G 종합 산출물은 문서 범위에서 마감. 검토된 경계 SOURCE_REVIEWED, 미확인 범위는 위 F/G 절 참조. 전체 파트 수용은 IN_PROGRESS 유지(기존 수용 조건 부분 충족). 추가 하위 분석 단계 없음. [통합 인덱스](README.md)의 H 최종 판정과 동일. 실제 운영 NOT_RUN, 신규 시험 제외. 기존 모든 근거 보존.

## 2026-12-13 P0.4-1 최종 수용 정정
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자 승인에 따라 해당 파트의 합의된 P0.4-1 분석 및 문서 범위 REVIEWED, 단계 1 DONE. 위 H의 IN_PROGRESS 수용 보류 판정은 이력으로 보존하고 본 판정으로 대체한다. F/G/H의 미확인 범위는 그대로 유지; 전체 안전 감사 수용 및 실제 시험과 구분한다. [통합 인덱스](README.md). 신규 분석/시험/제품 변경 없음.

2026-12-19 P2.1 체크 1: [현재 head 소스·호출자·계승 판단](../../plans/P2-resources/P2.1-resource-observation/CHECK-1-INPUT-REVIEW.md), 입력 c44dac25e78e890cfeb86a728b7f71da36aad8eb. SA04-F01/02/03/06/09/11/15, SA05-F03/F04 기존 근거/위험 유지. 신규 typed observation 독립 합성 계층, 기존 실행/표시 기능 KEEP, 실제 권한/실기/시험 NOT_RUN.

2026-12-20 P2.1 소스 수용: [최종 평가](../../plans/P2-resources/P2.1-resource-observation/FINAL-EVALUATION.md), 입력 `cdf24cd0d6a8466b87b42c7a87b015487e1e41ea`, CI 50505591647 SUCCESS. SA04-F01/02/03/06/09/11/15·SA05-F03/F04 연결, 기존 caller KEEP 및 신규 read-only 합성 typed observer/소유권 증거 확인. RO-01~08 80 variant TEST_DEFERRED, 기존 위험/권리/운영 미확인 원문 유지. P2.1 SOURCE_VERIFIED, 실제 P2.1 통합/GB10/운영 검증과 구분.

2026-12-21 P2.2 체크 5 A: [MP 이관/SA 처분](../../plans/P2-resources/P2.2-memory-policy/CHECK-5-MP-TRANSFER.md). SA04-F01/F06 및 F02/F09 원본 패치 경계 검토, F03/F05/F10/F14/F15 P2.3/P1/P5 및 MP 이관. 기존 위험 상태/권리/실기 NOT_RUN 유지, 4/5 최종 수용/통합 대기.

2026-12-21 P2.3 체크 2 [2-D ATS·pin·관측 원문/검증](../../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md): D-P23-07~09, SA04-F03/F04/F12/F13, 142/142 격리 PASS. 2/5 소스 범위; exact backend/manifest/mount/reader/ownership 및 실제 allocated/resident 미검증, 3/4 및 P9 이관. 기존 SA 위험 REVIEW 유지.

2026-12-21 P2.3 2-D [정정](../../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md#5-동결-충돌-정정-및-재검증-2026-12-21): 제출 CI FAIL, P2.2 동결 보존으로 installer 원본 blob 복구. D-P23-08 recipe pin caller BLOCKED, PLE content-vs-blob 및 target/ATS 보강 유지; 141 PASS/2 XFAIL, 1/5, 독립 3 가능, Merge 금지.

2026-12-21 [3-A Registry device/inode 원문 및 회귀](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-A-REGISTRY-DEVICE-INODE.md) D-P23-05 cross-FS inode 충돌 부분 수정 33/33 PASS, actual alloc/partial/ref/owner 미검증. 기존 SA 상태 유지.

2026-12-21 [3-B 공통 디스크 가용량](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-B-DISK-AVAILABILITY.md) D-P23-04, 기존 df -BG 오판/UNKNOWN 덮어쓰기 보강. 정확 physical quota/inode 및 직접 caller/partial/ref/allocated 미완료.

2026-12-21 [3-C1 기존 디스크 소비자](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md) D-P23-04, vLLM 동일 장치·UNKNOWN, Switch 공유 FLOOR, ckpt 명시 0 보강. 독립 installer/Video 및 cache/ref/allocated 잔여.

2026-12-21 [3-C1 정정](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md#4-제출-ci-실패-및-원본-복구-2026-12-21): D-P23-10 Switch 원본 SHA 복구, wrapper 수정 취소/3 XFAIL, 독립 vLLM 및 ckpt 명시 0 보강 유지.

2026-12-21 [3-C2](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md) installer 공통 helper 적용, 원본 4개 blob 비교·100 PASS·잔여 cache/partial/ref/allocated. Switch/root 동결 유지.

2026-12-22 [3-D1](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md) HF metadata/credit 진행률 분리(97 PASS), exact resume/physical 및 fallback 미수용.

2026-12-22 [3-D2A](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) fetch fallback final/partial/aliases/dev+ino 중복 보강, known subset 유지; [3-D2B1](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) Text/vLLM 공통 관측 재사용, [3-D2B2](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 멀티모달 HF·Video 변환 regular bytes 중복 제외, exact resume/physical/refs 미수용.

2026-12-22 [3-D3A](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) 기존 scan_hf_cache/hub_bytes의 regular blob apparent/partial/allocated 및 entry unknown 관측 보강, 101 PASS. root/snapshot/refs·consumer unknown/실제 회수 미수용, SA 상태 유지.

2026-12-26 [3-D3B1](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) 기존 scan_hf_cache/cockpit 부분 관측의 partial 차단·recipe/target unknown 전달, 188 PASS. Legacy 직접 recipe pin 보존. 직접 refs/plan/hub partial 및 실제 release/ownership 미수용, SA 상태 유지.

2026-12-26 [3-D3B2/C](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) 부분 read-only refs/plan/hub 및 PLE size-only 경계, [4](../../plans/P2-resources/P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md) 실제 authority BLOCKED; [5](../../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 예비 이관. SA 최종 수용/실기 미완료.

2026-12-26 [D-P23-08/10 처분](../../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md): 기존 caller pin/df FLOOR 문제의 과거 두 CI FAIL·원복 근거에서 실제 Git source patch 복구, 5 XFAIL 정상 PASS(로컬). 공유 helper symlink actual cross-device 회귀 보강; SA 전체/실기 미수용.

2026-12-26 [정확 CI/체크 2 소스 수용](../../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md) 및 [3-E 실제 root/Video 소비 경계 RED](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md). SA 전체/실기 수용 미완료.

2026-12-27 [3-E](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) D-P23-04 root/Video 공통 회계 보강 213 PASS 로컬, exact pin 처분/CI 대기. 추가 D-P23-04 H3 Image Switch unrelated apparent credit RED (3-F), 실제 quota·physical·authority BLOCKED. 소스 범위 수용 전.

2026-12-27 [3-F](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md): H3 Switch D-P23-04 unrelated/stale/alias credit 최소 보강, 127/127 PASS 로컬, exact Switch pin 및 원격 CI 대기. 실제 quota/physical/reader/authority/P9 미인증, P2.2 D1~D5 HOLD, 2/5 유지.

2026-12-27 [3-F exact 수용](../../plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md) CI 52030412223 SUCCESS, 체크 3 기존 소스 SOURCE_VERIFIED + TEST_DEFERRED(3/5). D-P23-04 해당 caller 소스 보강 완료, D-P23-05 actual reader/quota/physical/TOCTOU 미검증. 체크 4 authority BLOCKED 및 5 variant/최종 수용 미완료, 전체 P9 NOT_RUN.

2026-12-27 [P2.3 체크 5-A](../../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) [PS/RL 인덱스](../../../../tests/manifest/p9/p2.3-ps-rl-transfer.json): 13/77 의미 변형(43 P9.1/34 P9.2, 29 TEST_DEFERRED/48 BLOCKED), 역사 56 blob/67 representative method refs; 정적 7+대표 67 PASS, exact CI 대기. 원 572 그룹 및 P9 자체 134 불변. 전체 P9 NOT_RUN, 실제 FS/reader 및 P2.2/P3 authority와 RL 차단 유지. P2.3 3/5, 체크 4/5 미완료.

2026-12-27 [P2.3 최종 소스 평가](../../plans/P2-resources/P2.3-ple-storage/FINAL-EVALUATION.md) 및 [수용 범위/후속 책임](../../plans/P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): SA 해당 기존 source patch·관련 시험 검토 마감, 실제 mutation/권리/미구현 위험 BLOCKED/REVIEW 유지(P3/P5/P8). 기존 시험·위험 이력 보존.

2026-12-27 [P2.4 체크 4 source scope 마감](../../plans/P2-resources/P2.4-resource-acceptance/CHECK-4-P9-HANDOFF.md): F01/F02/F11, SA 기존 source boundary 및 evidence-only RA 검증, exact CI 52053352166 SUCCESS 36/36, 이관 13/13 local PASS. 원 31/220 + RA 8/15, actual 88 BLOCKED·147 TEST_DEFERRED, P9 NOT_RUN. 실제 authority/ownership/settlement/실기·권리 미승격, P3/P5/P8 책임 유지.
