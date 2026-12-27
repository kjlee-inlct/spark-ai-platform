# P0.4 통합 위험 등록부

상태: REVIEWED / SOURCE_ONLY (P0.4-6/7 문서 수용; 위험 자체 미수용). 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f, CI 48929855169 SUCCESS. 병행 단계 1 재점검의 SA04-F09 포함. 소스 상세 문서의 경로·blob·줄 근거를 링크로 참조하며 원본 분석을 보존한다. 아래 심각도 및 수용 책임 Task는 이 세션의 초기 제안이며 실제 발생 가능성·운영 영향/담당자 승인을 확정하지 않는다.

## 분류 및 수용 규칙
H=잠재적 고영향(데이터/권한/가용성/잘못된 mutation), M=제한적 또는 조건부 영향(상태/운영 오류); 실제 재현 전 잠정 평가. REVIEW는 관측된 소스 분기와 위험 가설이며 실제 결함 재현 아님. CLOSED/PASS_SOURCE_ONLY는 명시된 fixture 범위만. Owner는 수용 책임 Task 제안이며 실제 사람/승인자는 미지정. 잔여 위험 열은 개선 후 검증할 사항이며 이미 완화된 것으로 간주하지 않는다. 동일 근본 원인 후보는 ID를 보존하고 후속 통합 계약에서 연결한다.

## 등록부 (88개)
| ID | Severity | 영향/위험 | 근거(상세 문서의 blob/줄 연결) | 완화 제안 | 수용 책임 Task | 수용 조건(제안) | 잔여 위험 | 상태 / 검증 |
|---|---|---|---|---|---|---|---|---|
| SA01-F01 | H | upstream origin 혼동 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): get.sh 48-63,186; cockpit.py 5474-5484 | 독립 release identity와 immutable artifact | P8 | 다른 origin/미승인 SHA 거부 | 기존 clone 전환 미검증 | REVIEW / NOT_RUN |
| SA01-F02 | H | 업데이트 충돌 및 복구 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): get.sh 250-326,345-409 | 변경 전 충돌 검증 및 backup 증거 | P8 | 복사 실패·dirty fixture에서 원본 보존 | 실기 복구 미검증 | REVIEW / NOT_RUN |
| SA01-F03 | H | 설치 부분 적용 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): install.sh 13,1099-1371,2406-2422,4679-4709 | 단계별 journal 및 승인 범위 | P8 | 중간 실패 및 재실행 일관성 | 실제 설치 복구 | REVIEW / NOT_RUN |
| SA01-F04 | H | 이름 기반 제거 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): uninstall.sh 277-309 | ID/label 및 소유권 검증 | P3/P8 | 타 소유 container 변경 거부 | 외부 daemon 경쟁 | REVIEW / NOT_RUN |
| SA01-F05 | H | 정지 실패 후 제거 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): uninstall.sh 277-309 | 정지 확인 실패 시 차단 | P3/P8 | stop 실패 fixture에서 삭제 없음 | 실제 종료 관측 | REVIEW / NOT_RUN |
| SA01-F06 | H | 부분 제거 및 설정 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): uninstall.sh 318-399 | 계획·승인·복구 journal | P8 | 부분 실패 및 설정 보존 | 실기 복구 | REVIEW / NOT_RUN |
| SA01-F07 | H | 설치 입력 신뢰 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): install.sh 1099-1371 | 입력 검증 및 shell 평가 경계 분리 | P8 | 잘못된 설정 거부 및 기존 동작 유지 | 실제 설정 조합 | REVIEW / NOT_RUN |
| SA01-F08 | H | 설치 모드/권한 경계 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): install.sh 2406-2422,4679-4709 | 모드별 mutation 계약 | P8 | 승인 없는 모드 변경 차단 | 실기 모드별 검증 | REVIEW / NOT_RUN |
| SA01-F09 | H | mirror 외부 쓰기 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): tools/mirror-pins.sh 104-135,152-161 | license/목적지/별도 승인 | P0.5/P8 | 승인/출처 없으면 업로드 금지 | 외부 registry 상태 | REVIEW / NOT_RUN |
| SA01-F10 | H | 최초 다운로드 endpoint 신뢰 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): lanes/gguf-fetch.py 114-151 | endpoint allowlist와 credential scope | P4/P5/P8 | 허용되지 않은 endpoint에 token 미전달 | 외부 서비스 및 redirect | REVIEW / NOT_RUN |
| SA02-F01 | M | boot/serving 혼동 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): switch-model.sh 289-346,383-391 | 상태 모델 분리 | P3 | boot 변경을 ready로 보고하지 않음 | 실제 부팅 | REVIEW / NOT_RUN |
| SA02-F02 | H | foreground 경쟁 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): lanes/run.sh 120-150 | GPU/port lease 및 UNKNOWN 차단 | P2/P3 | 동시 시작/조회 실패 거부 | 외부 실행 경쟁 | REVIEW / NOT_RUN |
| SA02-F03 | H | prepare/fetch mutation | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): lanes/prepare-lane.sh 281-297; lanes/vllm-lane.sh 339-352 | 읽기와 변경 권한 분리 | P3/P5 | 무승인 fetch 및 준비 차단 | 다운로드 중단 | REVIEW / NOT_RUN |
| SA02-F04 | H | 공유 runtime/cache 참조 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): lanes/vllm-lane.sh 146-166 | 공유 참조와 lease 기반 정리 | P3/P5 | 다른 lane 사용 중 삭제 거부 | 외부 reader | REVIEW / NOT_RUN |
| SA02-F05 | H | prove/restore 불일치 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): lanes/vllm-lane.sh 362-455 | 검증과 복구 결과 독립 확인 | P3/P8 | 복구 실패 성공 오인 금지 | 실기 복구 | REVIEW / NOT_RUN |
| SA04-F01 | M | 정적 용량 class override | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): lanes/boxmem.py 45-65,129-162 | 호환성/실제 admission 분리 | P2 | override만으로 자원 승인 금지 | 장치별 용량 | REVIEW / NOT_RUN |
| SA04-F02 | H | GPU 관측/lease 부재 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): lanes/engine-preflight.sh 152-220 | UNKNOWN 및 lease 계약 | P2/P3 | N/A·timeout·동시 요청 거부 | 외부 GPU process | REVIEW / NOT_RUN |
| SA04-F03 | H | ATS 미보고 허용 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): lanes/flash-ats-check.sh 19-32 | ATS 상태 명시 및 fail-closed | P2 | 미보고/timeout 승인 금지 | 실제 driver | REVIEW / NOT_RUN |
| SA04-F04 | H | PLE 경로 containment | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): lanes/ple-table.py 61-112,129-136 | canonical root 및 blob 소유 검증 | P2/P5 | 외부 symlink/index 거부 | 파일 시스템 경쟁 | REVIEW / NOT_RUN |
| SA04-F05 | H | PLE 무결성/동시 writer | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): lanes/ple-table.py 165-215,245-335 | hash/manifest/lock 및 복구 | P2/P3/P8 | 중단·동시 writer·손상 fixture | 실제 mount | REVIEW / NOT_RUN |
| SA04-F06 | M | 비GB10 경고 후 진행 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): install.sh 2616-2645 | 장치 호환성 및 admission 분리 | P2 | 미지원 장치 기본 차단 | 다른 장치 지원 | REVIEW / NOT_RUN |
| SA04-F07 | H | registry 삭제 경쟁 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): dashboard/registry.py 368-406,464-623 | reader lease 및 공유 참조 보호 | P2/P3/P5 | 경쟁·부분 scan·참조 오류 차단 | 외부 reader | REVIEW / NOT_RUN |
| SA04-F08 | H | Docker 오류/부재 혼동 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): dashboard/cockpit.py 487-518,8474-8577 | PRESENT/ABSENT/UNKNOWN 분리 | P2/P3/P5 | nonzero/timeout에서 삭제 성공 금지 | daemon/context 상태 | REVIEW / NOT_RUN |
| SA04-F09 | H | 메모리 부족/빈 관측 허용 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): systemd/qwen38-flash-launch.sh.template 49-63; clipstral 51; embed 47; OCR 77 | UNKNOWN/INSUFFICIENT/READY와 승인 예외 | P2/P3 | 빈 값·부족·timeout·경쟁 차단 | 실제 OOM/driver | REVIEW / NOT_RUN |
| SA05-F01 | H | secret 파일 경계 | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): lanes/engine-secrets.sh 10-27 | 소유권/권한/atomic write 확인 | P3/P7 | symlink·동시 실행·권한 fixture | 실기 secret rotation | REVIEW / NOT_RUN |
| SA05-F02 | H | privileged staging 신뢰 | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): dashboard/sudoers-cockpit.template 133-153; cockpit.py 5067-5077 | 검증된 생성물 및 제한 broker | P3/P7/P8 | 미승인 stage 내용 설치 거부 | 실제 effective 권한 | REVIEW / NOT_RUN |
| SA05-F03 | H | unit 이름 기반 제거 | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): systemd/qwen38-sglang.service.template 17-23,81-86; OCR 97-108 | ID/label/lease와 종료 확인 | P3 | 타 소유 및 stale ID 거부 | 실제 daemon | REVIEW / NOT_RUN |
| SA05-F04 | H | Conflicts 범위 제한 | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): systemd/qwen38-sglang.service.template 10-23 | 전역 authority 및 beside budget | P2/P3 | 독립 실행 충돌 차단 | 외부 관리자 | REVIEW / NOT_RUN |
| SA05-F05 | H | installer 부분 권한 적용 | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): dashboard/install-dashboard.sh 85-109,124 | 권한 회수 및 rollback journal | P8 | 중간 실패 복구 검증 | 실기 권한 회수 | REVIEW / NOT_RUN |
| SA05-F06 | M | 진단/clock 권한 | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): dashboard/sudoers-cockpit.template 154-164 | 최소 권한 및 감사 | P7/P8 | 허용 범위/정보 노출 시험 | 실기 진단 | REVIEW / NOT_RUN |
| SA05-F07 | H | Docker 그룹 부여 | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): lanes/lanes.sh 1183-1217 | 별도 권한 승인 및 broker | P3/P8 | 미승인 그룹 변경 거부 | root-equivalent 운영 권한 | REVIEW / NOT_RUN |
| SA05-F08 | H | pending 부분 적용 | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): lanes/lanes.sh 331-358 | staging 검증 및 transaction | P3/P8 | install/touch 실패 복구 | 실제 systemd reload | REVIEW / NOT_RUN |
| SA05-F09 | H | 독립 privileged extras | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): tools/extras/cake-ingress/setup.sh 17-43; chromium-sandbox/setup.sh 21-46; cve-2026-98432/setup.sh 29-128 | 별도 승인/원상 복구 계약 | P3/P8 | 기존 설정 보존 및 실패 복구 | 네트워크/kernel 실기 | REVIEW / NOT_RUN |
| SA05-F10 | H | pending base 부재 및 다중 단계 변경 | [SA-05](source-analysis/SA-05-SERVICES-OWNERSHIP.md): lanes/lanes.sh 533-540; dashboard/cockpit.py 4884-4900,4984-5104 | immutable payload/generation, UNKNOWN 차단, lease/journal | P3/P7/P8 | missing base/partial write/patch-reload 실패/경합 fixture, 복구 관측 | 실제 권한/경합/운영 미검증 | REVIEW / NOT_RUN |
| SA06-F01 | H | bind/TLS/direct 노출 | [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md): servers/keepalive-proxy.py 988-989,10783-10822 | 명시 노출 정책과 rendered bind 검증 | P4/P8 | 미승인 외부 bind 거부 | 실제 firewall | REVIEW / NOT_RUN |
| SA06-F02 | H | client/operator 역할 혼용 | [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md): servers/keepalive-proxy.py 1496-1680 | route/method 및 credential scope | P4 | client key의 operator 요청 거부 | backend route 변경 | REVIEW / NOT_RUN |
| SA06-F03 | H | relay origin/session/secret | [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md): dashboard/agent_relay.py 179-219,520-556,632-665 | origin/공개 예외/응답 보호 | P4/P7 | 교차 origin·미인증·민감 응답 시험 | upstream 변경 | REVIEW / NOT_RUN |
| SA06-F04 | M | relay stream 수명 | [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md): dashboard/agent_relay.py 632-665,787-814 | 취소/상한/session 재검사 | P4/P7 | 취소·만료·장시간 연결 시험 | 실제 stream 부하 | REVIEW / NOT_RUN |
| SA06-F05 | H | middleware 공개 예외 | [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md): servers/vllm_engine_auth.py 23-64; keepalive-proxy.py 1568-1608 | route 예외 정합성 및 direct 정책 | P4 | 미승인 route 접근 거부 | backend 실제 route | REVIEW / NOT_RUN |
| SA06-F06 | H | peer trust lifecycle | [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md): servers/keepalive-proxy.py 4480,4599-4637,6783-6800 | peer 인증/권한/회전 | P4/P8 | 잘못된 인증서·권한·재전송 거부 | 실제 peer | REVIEW / NOT_RUN |
| SA08-F01 | M | 주석/trigger 불일치 | [SA-08](source-analysis/SA-08-BENCH-TEST-CI.md): nightly.yml/pin-watch.yml: workflow_dispatch; CI-BASELINE | 현행 정책과 안내 동기화 | P8 | trigger 및 문서 대조 | 향후 정책 변경 | REVIEW / NOT_RUN |
| SA08-F02 | M | skip과 PASS 혼동 | [SA-08](source-analysis/SA-08-BENCH-TEST-CI.md): tools/ci-local.sh 122-186; tests/run_single.py 89-168 | 실행/skip/rc 별도 보고 | P6 | 부분 skip fixture에서 전체 PASS 금지 | 전체 suite 미실행 | REVIEW / NOT_RUN |
| SA08-F03 | H | 외부 설치/쓰기 포함 시험 | [SA-08](source-analysis/SA-08-BENCH-TEST-CI.md): ci.yml 1408-1447,1789-1796; pin-watch.yml | 격리 runner 및 승인 | P8 | 운영 host에서 실행 거부 | 외부 의존성 | REVIEW / NOT_RUN |
| SA08-F04 | H | CI credential 경계 | [SA-08](source-analysis/SA-08-BENCH-TEST-CI.md): nightly.yml/pin-watch.yml checkout 및 token; CI-BASELINE | 최소 권한/credential persistence 제한 | P8 | 토큰 전달 및 외부 출력 fixture | 실제 CI 설정 | REVIEW / NOT_RUN |
| SA08-F05 | H | 명시 Revision fallback | [SA-08](source-analysis/SA-08-BENCH-TEST-CI.md): lanes/patch-yarn.py 원본 8107d7d0df69b726a8fcf615afb04b30f498bba2; 수정 5cf69ab73be203f749b240ba771693628beb6dd4 | 명시 누락 fail-closed 및 영구 회귀 | P0.4 | 15개 부정+양성 및 KV 15개 PASS | ARM64/실기 미검증; 일반 경로/동시성 별도 | CLOSED / PASS_SOURCE_ONLY |
| SA08-F06 | M | pin-watch 외부 쓰기/중복 | [SA-08](source-analysis/SA-08-BENCH-TEST-CI.md): .github/workflows/pin-watch.yml: issue 조회 실패 fallback 및 label/issue write (Security audit 10절) | 조회 실패 차단/직렬화/redaction/별도 승인 | P8 | 조회 실패·동시 실행·잘못된 대상 fixture에서 외부 쓰기 없음 | 실제 GitHub API 상태 | REVIEW / NOT_RUN |
| SA09-F01 | H | CSRF session binding | [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md): dashboard/cockpit.py 9653-9666,10341-10351 | session별 token 및 검증 | P7 | 다른 session token 거부 | 브라우저 실제 환경 | REVIEW / NOT_RUN |
| SA09-F02 | H | session revoke/TLS/secret | [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md): dashboard/cockpit.py 9155-9232,9287-9344,9820-9846 | 개별 revoke/secure cookie/파일 권한 | P7/P8 | 만료·회전·revoke·권한 fixture | 실제 TLS | REVIEW / NOT_RUN |
| SA09-F03 | H | process-local job lock | [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md): dashboard/cockpit.py 9088-9151; lifecycle.py 654-683 | 통합 lease/UNKNOWN 차단 | P3/P7 | 동시 독립 호출 차단 | 외부 actor | REVIEW / NOT_RUN |
| SA09-F04 | H | 자동 변경 권한 | [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md): dashboard/cockpit.py 3055,4552,4577,9064 | 자동화 actor 및 승인 범위 | P3/P7/P8 | 승인 없는 자동 변경 금지 | 실제 자동 복구 | REVIEW / NOT_RUN |
| SA09-F05 | H | agent 권한/endpoint | [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md): dashboard/install-agent.sh 114-135,183-215; clients/claude-local.py 205-235 | 최소 권한/credential scope | P4/P7 | 미승인 실행 및 endpoint 거부 | agent 도구 변경 | REVIEW / NOT_RUN |
| SA09-F06 | H | 브라우저 부분 적용 | [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md): dashboard/static/js/base.js 1325-1449,1634-1698 | 서버 journal 및 readiness | P3/P7/P8 | 중단/재시도/실패 복구 | 실제 UI | REVIEW / NOT_RUN |
| SA09-F07 | M | client/remote 부분 적용 | [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md): clients/oc-fit-limits.py 505-574; clients/pair.py 646-683 | config/remote transaction | P7/P8 | 부분 실패와 remote 상태 구분 | peer 복구 | REVIEW / NOT_RUN |
| SA09-F08 | M | agent 재개/benchmark 부하 | [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md): tools/extras/opencode/auto-continue.js 153-193; bench/conc-check.py 72-152 | 실행 주체/부하 승인 | P6/P7 | 미승인 요청 및 부하 차단 | 실제 부하 | REVIEW / NOT_RUN |

| SA01-F11 | H | 실행 코드 정리 시 조회 실패 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): clipstral/embeddings 137-142; OCR 171-185 | 실행 identity 및 공유 참조 lease; 조회 오류 차단 | P3/P8 | 조회 실패 또는 사용 중 코드 보존 | 외부 프로세스 경쟁; 연계 SA02-F10 | REVIEW / NOT_RUN |
| SA01-F12 | H | in-place runtime 변경 중 기존 자원 손실 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): speech 197-220,227-253,275-291; image/video update | generation staging 및 rollback | P3/P8 | 중간 실패 시 이전 runtime/model 보존 | 실제 복구; 연계 SA01-F03 | REVIEW / NOT_RUN |
| SA01-F13 | H | room/stage의 숨은 mutation | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): Flash-Local 211-225,473-492 | 읽기/준비/적용 권한 분리 | P2/P3/P8 | 무승인 choice/fetch/copy 차단 | 실제 stage 부작용; 연계 SA01-F20 | REVIEW / NOT_RUN |
| SA01-F14 | H | TensorFold view swap 중 canonical path 소실 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): TensorFold helper 107-131 | generation별 staging 및 원자적 promotion/복구 | P3/P5 | 중단/경합 시 이전 view 복원 | filesystem 경쟁; 연계 SA04-F05 | REVIEW / NOT_RUN |
| SA01-F15 | H | revision ref/link 부분 적용 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): ckpt-fetch.py 227-246; gguf-fetch.py 84-96,305-309 | revision 단위 lock/manifest/promotion | P3/P5 | 중간 실패 및 동시 pin에서 기존 ref 보존 | 외부 cache writer; 연계 SA01-F14 | REVIEW / NOT_RUN |
| SA01-F16 | H | template explicit revision fallback | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): patch-template.py 233-249 | 명시 ref 누락 시 fail-closed | P1/P5 | missing/empty/dangling ref에서 no-write | 실제 template 적용; 연계 SA08-F05 (별개 경로) | REVIEW / NOT_RUN |
| SA01-F17 | H | patch 다중 파일 부분 적용 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): template 331-332; KV 110-115; YaRN 105-119 | generation transaction 및 backup provenance | P3/P5/P8 | 부분 실패/동시 reader에서 일관성 유지 | 실제 rollback; 연계 SA05-F10 | REVIEW / NOT_RUN |
| SA01-F18 | M | 추정 default와 승인 혼동 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): conformity.py 304-377,431-464,585-637,640-717 | 관측/권고/승인/기록 분리 | P3/P7/P8 | malformed record 및 override 명시 판정 | 실제 설치 이력; 연계 SA01-F19 | REVIEW / NOT_RUN |
| SA01-F19 | H | no-service에서도 config 변경 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): install.sh 3235-3252,4825-4826,4992-4995 | 모드별 config mutation 승인 및 journal | P3/P8 | 기존 unit/config 조합 보존 또는 승인 | 실제 서비스 상태; 연계 SA01-F13 | REVIEW / NOT_RUN |
| SA01-F20 | H | plan 이전 marker migration | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): install.sh 1397,2590-2608; lanes.sh 68-83,140-165 | plan 무변경 계약 | P3/P8 | plan에서 marker 변경 없음 | 기존 migration 호환; 연계 SA01-F13 | REVIEW / NOT_RUN |
| SA01-F21 | H | origin/tag fallback provenance | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): get.sh 61-66,182-200,409-418 | immutable source 및 승인 origin | P0.5/P3/P8 | 동일명 tag 및 미승인 origin 거부 | 외부 source 상태; 연계 SA01-F01 | REVIEW / NOT_RUN |
| SA01-F22 | H | get plan의 Git 변경 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): get.sh 93,156-169,268,346-388,409-418 | plan과 clone/fetch/stash/reset 분리 | P3/P8 | plan에서 Git ref/worktree 불변 | 기존 bootstrap 호환; 연계 SA01-F20 | REVIEW / NOT_RUN |
| SA01-F23 | H | uninstall 경로 소유권 불명 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): uninstall.sh 152-167,317-359,394-395 | canonical root/owner/mount 검증 | P2/P3/P8 | 외부 경로 및 symlink 삭제 거부 | filesystem 경쟁; 연계 SA04-F12 | REVIEW / NOT_RUN |
| SA01-F24 | H | Docker inventory 및 삭제 안내 불확실 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): uninstall.sh 95-119,410-459 | UNKNOWN 및 immutable image identity; 실행 승인 분리 | P2/P3/P8 | 조회 실패/공유 참조 시 삭제 안내 차단 | 외부 daemon; 연계 SA04-F08 | REVIEW / NOT_RUN |
| SA01-F25 | H | CLI 인자 및 assignment 신뢰 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): switch-model.sh 85-123,179,199,423,2426 | typed pin 및 strict argument validation | P1/P3/P8 | 추가/잘못된 인자 및 미승인 revision 거부 | 기존 CLI 호환; 연계 SA01-F21 | REVIEW / NOT_RUN |
| SA01-F26 | H | dashboard/agent 부분 설치 및 health 오판 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): dashboard installer 89-109,126-131; agent installer 138-166,299-305,358-393 | 권한 transaction 및 identity readiness | P3/P7/P8 | 실패 시 권한/설정 복구 및 HTTP 오류 차단 | 실제 agent 환경; 연계 SA05-F05 | REVIEW / NOT_RUN |
| SA01-F27 | H | 독립 host extras 원상 복구 한계 | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): SA-01 F-A: CAKE/Chromium/CVE extras | 별도 승인 및 기존 설정 snapshot/owner | P3/P8 | 기존 qdisc/sysctl/firewall/정책 보존 | 실제 host 복구; CVE 유효성 미확인; 연계 SA05-F09 | REVIEW / NOT_RUN |
| SA01-F28 | H | local base/tag provenance | [SA-01](source-analysis/SA-01-INSTALL-UPDATE.md): build-image.sh 11-25,67 | digest/manifest 및 build lease | P5/P8 | 미검증 base/tag 및 경쟁 변경 거부 | 실제 build/registry; 연계 SA01-F21 | REVIEW / NOT_RUN |
| SA02-F06 | H | check-then-act 및 marker 실패 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): SA-02 D1; SA-01 lanes.sh marker/독립 호출 | 통합 lease 및 UNKNOWN 차단 | P2/P3 | 동시 요청/marker 실패/다른 UID 거부 | 외부 actor; 연계 SA02-F02 | REVIEW / NOT_RUN |
| SA02-F07 | H | 독립 foreground 우회 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): run.sh 123-183 (SA-01 D5-A) | GPU/port/owner 공통 admission | P2/P3 | CLI/service/auto 경합 및 관측 오류 차단 | 외부 foreground; 연계 SA02-F06 | REVIEW / NOT_RUN |
| SA02-F08 | H | job lock과 전체 journey 불일치 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): cockpit.py 9121-9136,5962,6168; base.js 1634-1698 | journey 단위 lease/journal | P3/P7 | 브라우저 중단/동시 호출에서 일관성 | 외부 CLI; 연계 SA09-F03 | REVIEW / NOT_RUN |
| SA02-F09 | H | 취소 표시와 실제 종료 불일치 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): cockpit.py 5943-5945,5998-6025,6078-6088,6116-6172 | run identity 및 종료 관측 | P3/P7 | descendant/container 잔존 시 종료 성공 금지 | 실제 process tree; 연계 SA02-F13 | REVIEW / NOT_RUN |
| SA02-F10 | H | 삭제 직전 관측/lease 불일치 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): cockpit.py 8217-8334,8439-8446,8548-8560,8934-8948 | immutable ID 및 reader lease | P2/P3/P5 | 조회 실패/alias 변경/reader 존재 시 거부 | 외부 reader; 연계 SA04-F07/F08 | REVIEW / NOT_RUN |
| SA02-F11 | H | registry 삭제 및 ref 경쟁 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): registry.py 482-488,514-525,587-623 | canonical owner 및 ref transaction | P3/P5 | 계획 후 새 참조 및 부분 실패 차단 | 외부 cache writer; 연계 SA02-F10 | REVIEW / NOT_RUN |
| SA02-F12 | H | proxy/direct abort 부분 성공 | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): cockpit.py 1295-1355,2201-2232,7957-8020 | activation identity 및 capability/결과 분리 | P3/P4 | unsupported/partial abort를 전체 성공으로 보고 금지 | 실제 backend; 연계 SA06-F07 | REVIEW / NOT_RUN |
| SA02-F13 | H | busy 조회 실패 및 startup sweep | [SA-02](source-analysis/SA-02-LIFECYCLE-CLEANUP.md): cockpit.py 7494-7507,7514-7523,7537-7561,10515-10530 | UNKNOWN 보존 및 run/file 귀속 | P3/P7 | deadline 이후 잔존 job 및 조회 실패에서 정리 차단 | 실제 handoff; 연계 SA02-F09 | REVIEW / NOT_RUN |
| SA04-F10 | H | 존재/size와 integrity 혼동 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): lanes.sh 683-711,810-876,948-982; SA-01 fetch/token map | manifest/hash/revision/READY 분리 | P1/P2/P5 | same-size corruption 및 wrong revision 거부 | 실제 artifact 무결성; 연계 SA04-F14 | REVIEW / NOT_RUN |
| SA04-F11 | H | 용량 metadata/zero/UNKNOWN 혼동 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): SA-01 ckpt-fetch.py 175-204; gguf-fetch.py 292-301; hf-progress.py 45-73 | reservation 및 정확한 byte/UNKNOWN 정책 | P2/P5 | zero/unknown/동시 소비 시 admission 차단 | 실제 disk full; 연계 SA04-F02 | REVIEW / NOT_RUN |
| SA04-F12 | H | PLE replacement containment 비대칭 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): SA-01 ple-table.py 61-98,165-191,264-276 | canonical mapping 및 digest/owner 검증 | P2/P5 | 외부 replacement 및 잘못된 mapping 거부 | filesystem 경쟁; 연계 SA04-F04 | REVIEW / NOT_RUN |
| SA04-F13 | H | PLE marker/part 정리 경쟁 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): SA-01 ple-table.py 281-335; installer 162-199 | generation 참조/lease 및 부분 실패 복구 | P2/P3/P5 | 공유 source/외부 owner/active reader 보존 | 실제 mount 경합; 연계 SA04-F05 | REVIEW / NOT_RUN |
| SA04-F14 | H | file checker 불완전 및 UNKNOWN | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): SA-01 flash-local-files.sh 38-51,71-80; tensorfold-files.sh 23-39 | manifest 필수 목록 및 오류 구분 | P1/P2/P5 | missing link/empty index/find 오류에서 READY 금지 | 실제 시작; 연계 SA04-F10 | REVIEW / NOT_RUN |
| SA04-F15 | H | mtime/image 관측과 실행 identity 혼동 | [SA-04](source-analysis/SA-04-RESOURCES-STORAGE.md): SA-01 engine-inputs.py 63-109,135-175 | expected input/image/generation binding | P2/P3 | unknown image/omitted input/stopped container에서 READY 금지 | 실제 runtime 관측; 연계 SA04-F10 | REVIEW / NOT_RUN |
| SA06-F07 | H | HTTP 응답과 serving readiness 혼동 | [SA-06](source-analysis/SA-06-GATEWAY-PROTOCOLS.md): SA-01 install.sh 5560-5565,5955-5960,4644-4664,4718-4758,5522-5549; switch-model.sh 2818-2929 | HTTP status 및 target identity 검증 | P4/P8 | HTTP 오류/wrong owner에서 READY 금지 | 실제 proxy/backend; 연계 SA02-F12 | REVIEW / NOT_RUN |
| SA09-F09 | H | registry unavailable와 빈 lane 혼동 | [SA-09](source-analysis/SA-09-COCKPIT-CLIENTS.md): cockpit.py 4053-4076,4314-4320; SA-01 D5-B | schema/version/unique target 및 UNKNOWN 차단 | P3/P7 | registry 실패 시 독립 action guard 약화 금지 | backend action 전수 미확인; 연계 SA02-F13 | REVIEW / NOT_RUN |

## 대조 및 제한
- 현재 명시 ID를 7개 상세 문서에서 JS regex로 추출하여 등록부와 비교: 발견 48개, 누락 0개, 등록부 53개, 중복 0개. 기존 P0.4 후보 집계 47개 + 병행 SA04-F09 = 48개, 별도 SA08-F01~F04 역사적 CI 후보 4개 및 SA08-F05 수정 결함 1개 포함(총 53개). 이전 집계의 범위를 혼동하지 않는다.
- SA08-F05 검증 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d CI 48921488203 SUCCESS, 종료 문서 CI 48921627644 SUCCESS. 원본 FAIL은 [CI 기준선](CI-BASELINE.md)에 보존. develop 미통합.
- 단계 1 병행 재점검으로 신규 ID/근거 추가 가능. 최종 위험 등록부 수용 전 모든 최신 상세 문서와 재대조, severity/owner/acceptance 재검토, source blob/line 근거 보완. 단계 6 아직 미완료. 단계 7 최종 수용 보류. 실제 위험 재현/운영 NOT_RUN (SA08-F05의 별도 fixture 제외), 운영 NOT_CERTIFIED.
- 사용자 별도 명시 승인 전 PR #5 Draft 유지, Merge 금지. P0.5 착수 보류.

- 2026-12-12 보완 B: 7693f5dfb2adb450e87d71d48d89f6493e10628f 실제 근거로 SA05-F10 추가. H 및 책임 Task는 임시 분류이며 실제 owner 수용 미완료. 기존 53개 집계는 초안 시점 역사적 기록; 현재 54개 행, 단계 1 신규 발견 전체 재대조 및 단계 6 최종 수용 미완료.

## P0.4-6 최종 대조 (2026-12-13)
2026-12-13 P0.4-6 문서 마감: 입력 70e3747a3652b5d2a556f74691f6761fca98f429, platform-ci 48995957305 SUCCESS. 기존 54행 보존 및 신규 34개 상세 후보 등록, 총 88행/고유 ID 88개. 7개 SA 상세 문서의 자기 파트 명시 ID와 대조하여 누락 0, 중복 ID 0; 축약 범위는 기존 번호 범위와 함께 보존. 동일 원인 후보는 개별 경로의 차이를 유지하고 연계 ID로 통합 대응한다. 심각도와 책임 Task는 잠정 제안이며 실제 담당자 승인/위험 해결/운영 인증이 아니다. SA08-F05 기존 CLOSED/PASS_SOURCE_ONLY 및 원본 FAIL 보존, 나머지 REVIEW/NOT_RUN. 신규 Fixture/시험/제품/Engine/서비스 변경 없음. 단계 6 DONE (등록부 문서 범위), 전체 7/8, 단계 7 최종 감사 및 최신 CI 확인 남음. PR #5 Draft/MERGE_HOLD 유지; 사용자 조건부 Merge 승인 기록, 조건 충족 전 해제 금지. P0.5 미착수.

공통 계약 연결: 소유권/lease(SA02-F02/F06/F07/F08, SA09-F03), transaction/복구(SA01-F03/F12/F14/F15/F17/F19/F26, SA05-F10), plan/stage(SA01-F13/F20/F22), provenance(SA01-F01/F16/F21/F25/F28), 공유 삭제(SA01-F11/F23/F24, SA02-F10/F11, SA04-F12/F13), integrity/UNKNOWN(SA04-F10/F11/F14/F15, SA09-F09), readiness/취소(SA06-F07, SA02-F09/F12/F13). SA01-F16은 SA08-F05와 별개로 미검증이다. 미확인 안전 경계와 실제 발생 가능성은 기존 상세 문서 및 단계 7에서 유지한다.


## 2026-12-13 P0.4 통합 전 종료 기록
2026-12-13 통합 전 종료 체크포인트: P0.4 8/8 DONE / SOURCE_ONLY 문서 범위. 수용 head d806c0a18ffffb0145dfcfcc479a2def142dc43b, platform-ci 48999301335 SUCCESS; 기준 develop 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380. 위험 88개(87 REVIEW/NOT_RUN, SA08-F05만 CLOSED/PASS_SOURCE_ONLY), 연구 18개 문서, 기존 미확인 경계/FAIL 보존. 사용자 조건부 Merge 승인에 따라 이 종료 기록을 PR #5에 포함하고 해당 최종 head의 필수 CI 및 차단 검토/충돌 여부를 확인한 뒤 merge commit 방식으로 통합한다. 실제 Merge SHA와 결과는 아직 미발생이며 GitHub PR 기록 및 통합 커밋을 권위 있는 근거로 사용한다. 이 기록은 완료 처리의 책임을 다음 Task로 넘기지 않는다. 통합 후 P0.4 재개 금지, 활성 Task/브랜치 없음; P0.5는 TODO / 착수 금지(사용자 별도 지시 대기). 이번 변경은 문서만, 신규 시험/제품/운영 변경 없음.

2026-12-20 SA04-F02/SA04-F09 연계 실제 하위 결함: [원본 preflight host 회계 UNKNOWN 오판](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md). 없는/빈/잘못된 meminfo를 회수 완료로 처리함을 fake source에서 재현, 기존 원본 guard에서 bounded wait/refuse로 수정. broader GPU 관측/lease/launcher/floor 리스크 REVIEW 유지; 실제 GB10 및 P9 NOT_RUN. 기존 88개 위험의 수용 상태는 변경하지 않음.

2026-12-20 SA04-F02/F09 추가 하위 결함: [GPU remnant 사용량 UNKNOWN](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md#후속-gpu-remnant-사용량-unknown-구분-2026-12-20). 기존 remnant 분류에 한정하여 N/A/invalid를 기존 bounded wait/refuse로 연결. broader partial/ownership/lease/관측 위험 REVIEW 및 실제 P9/GB10 NOT_RUN 유지.

2026-12-20 SA04-F02/F09 관련 관측 하위 결함: [원본 Pool 이력 표본 검증](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-POOL-HISTORY.md). malformed 이력/실제 응답의 정수 coercion에 따른 예외 및 오염을 기존 경로에서 보완. 실제 identity/freshness/admission/GB10 P9와 기존 위험 수용 REVIEW 유지.

2026-12-20 SA04-F02/F09 하위 관측 결함 [Fit/Floor](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-FIT-FLOOR.md): invalid floor 관측 및 invalid/cross-lane pool 자동 조정 경계 보강. [AutoFit 세대 경계](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-FIT-FLOOR.md#후속-autofit-동일-lane-활성화-경계) 부분 보강; 외부 변경 원자성/manual fit 기타 입력 잔여, 전체 위험 REVIEW 및 P9/GB10 NOT_RUN 유지.

2026-12-20 SA04-F02/F09 연계 [합성 구조 분류/수동 Fit](../plans/P2-resources/P2.2-memory-policy/CHECK-3-SYNTHETIC-DISPOSITION.md): 수동 CLI malformed Pool/model 경계 보강. 실제 profile bound 및 generation/freshness/ceiling 위험 REVIEW 유지; GB10/P9 NOT_RUN.

2026-12-20 SA04-F02/F09 [Proxy 관측 경계](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PROXY-POOL.md): malformed/expired pool/window 보강, [감지된 무효화 후 generation race](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PROXY-POOL.md#6-후속-in-flight-세대-경계) 보강, [TensorFold 관측 경계](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PROXY-POOL.md#7-후속-tensorfold-관측-경계) 보강, 기타 generation/GB10·P2.3/P3 반환 미검증, REVIEW 유지.

2026-12-21 SA04-F04/F05/F12/F13/F14 연계 [P2.3 체크 2-B](../plans/P2-resources/P2.3-ple-storage/CHECK-2-B-PLE-SNAPSHOT-SCOPE.md): D-P23-03 source 경계 일부 보강, D-P23-06 임시 파일/manifest writer 외부 sentinel 변경 재현 H/BLOCKED, P2.3 체크 2 종료 전 최소 보강, 경합/owner/실기 REVIEW 유지.

2026-12-21 D-P23-06 [2-C](../plans/P2-resources/P2.3-ple-storage/CHECK-2-C-PLE-WRITER-BOUNDARY.md) 정적 alias source 회귀 PASS, 실제 root/동시 writer/reader lease REVIEW/BLOCKED 유지(SA04-F05/F13).

2026-12-21 P2.3 D-P23-07~09 / SA04-F03/F04/F12/F13 [2-D](../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md): 복수 ATS 행, cached replacement pin/동일 크기 손상, selected target 불일치 실제 재현 후 기존 경로 SOURCE_VERIFIED; 자동 backend/whole manifest/reader/ownership/실기 BLOCKED, 기존 위험 REVIEW 및 P9 이관 유지.

2026-12-21 D-P23-08 [정정](../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md#5-동결-충돌-정정-및-재검증-2026-12-21): installer cached recipe pin propagation 및 invalid render 수정은 P2.2 profile-pins 동결 충돌(필수 CI FAIL)로 원본 복구. content-vs-blob SHA 보강 유지, wrong recipe pin mounts/copy XFAIL 2, BLOCKED, 사용자 명시 exact pin 처분 후 재검증 필수. 원 위험 REVIEW 및 운영 금지.

2026-12-21 D-P23-05 [3-A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-A-REGISTRY-DEVICE-INODE.md) cross-FS 같은 inode apparent bytes 누락만 보강/33 PASS. partial/refs/actual allocated 및 release/권한 위험 REVIEW/BLOCKED 유지.

2026-12-21 D-P23-04 [3-B](../plans/P2-resources/P2.3-ple-storage/CHECK-3-B-DISK-AVAILABILITY.md) 공통 helper floor/UNKNOWN 및 device 보수 합산 부분 SOURCE_VERIFIED; 독립 caller/vlane_room, apparent/cached/PLE size-only, 실제 quota/inode/partial/refs 및 admission/release 위험 REVIEW/BLOCKED 유지.

2026-12-21 D-P23-04 [3-C1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md) vLLM 최소 및 UNKNOWN, Switch 공유 floor, ckpt 명시 0 부분 SOURCE_VERIFIED. 독립 [3-C2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md) installer 100 PASS; [3-D1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md) HF credit 97 PASS; [3-D2A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) fallback 부분 104 PASS(로컬, 제출 CI FAIL); [3-D2B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) Text/vLLM 및 단위 시험 정정 284 PASS/3 XFAIL (CI 50932417905 SUCCESS); [3-D2B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 멀티모달 292 PASS/3 XFAIL; Shell/UNKNOWN·Switch Video/partial/refs/실제 quota/inode REVIEW/BLOCKED.

2026-12-21 D-P23-10 [3-C1 정정](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md#4-제출-ci-실패-및-원본-복구-2026-12-21): 기존 Switch df -BG sub-GiB/negative/failed-stdout 거부 결함 3 XFAIL, Legacy Catalog exact pin 충돌 FAIL 및 원본 복구, H/BLOCKED. 명시 pin 처분 후 최소 patch 및 무 XFAIL 재검증 필요.

2026-12-22 D-P23-05 [3-D3A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) blob partial/alloc 관측만 부분 SOURCE_VERIFIED (101 PASS). 불완전 flag의 UI/recipe/삭제 plan 전파 및 hub/root/snapshot/ref 불확실성 미해소: 기존 REVIEW/BLOCKED 유지, 다음 3-D3B.

2026-12-26 D-P23-05 [3-D3B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) root/snapshot/consumer unknown 관측 부분 SOURCE_VERIFIED (188 PASS). 기존 recipes.py pin 직접 변경 로컬 FAIL→byte-exact 복구 및 유일 제품 caller mask. 기존 refs/main/.refs 직접 plan, hub partial, 경쟁/reader·ownership 및 실제 회수 미해소: REVIEW/BLOCKED 유지, 3-D3B2.

2026-12-26 D-P23-05 [3-D3B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) partial/refs/shared owners/alias 131 PASS, 회수량 추정은 physical settlement 아님; [3-D3C](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3C-PLE-SIZE-BOUNDARY.md) 66 PASS/2 XFAIL, D-P23-08/10 동결 5 XFAIL, P3 authority 및 P5/P8 reader/writer/lock/TOCTOU REVIEW/BLOCKED. 별도 새 Task 신설 없음(기존 PS/RL 범위).

2026-12-26 [D-P23-08/10 처분](../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md): D-P23-08/10 prior 실패 보존 및 기존 원본 patch 복구, 5 XFAIL 로컬 정상 PASS. 실제 운영 artifact 안전·physical allocation/P3 authority 미검증, root installer pin 및 Video Switch device/cache grouping은 D-P23-04 잔여. stale symlink 확인 시험 2 subtest FAIL→공유 caller·actual device fixture 4 PASS. 최종 CI 대기.

2026-12-26 [CI 51928825336 SUCCESS](../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md) D-P23-08/10 5 XFAIL 기존 증인 일반 PASS(좁은 source 범위). D-P23-04 잔여 [3-E](../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video actual RED, pin 처분 대기, exact quota/physical release/authority 미인증. 별도 신규 Phase/Task 생성 아님.

2026-12-27 [3-E](../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) D-P23-04 root/Video 공통 회계 보강 213 PASS 로컬, exact pin 처분/CI 대기. 추가 D-P23-04 H3 Image Switch unrelated apparent credit RED (3-F), 실제 quota·physical·authority BLOCKED. 소스 범위 수용 전.

2026-12-27 [3-F](../plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md): H3 Switch D-P23-04 unrelated/stale/alias credit 최소 보강, 127/127 PASS 로컬, exact Switch pin 및 원격 CI 대기. 실제 quota/physical/reader/authority/P9 미인증, P2.2 D1~D5 HOLD, 2/5 유지.

2026-12-27 [3-F exact 수용](../plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md) CI 52030412223 SUCCESS, 체크 3 기존 소스 SOURCE_VERIFIED + TEST_DEFERRED(3/5). D-P23-04 해당 caller 소스 보강 완료, D-P23-05 actual reader/quota/physical/TOCTOU 미검증. 체크 4 authority BLOCKED 및 5 variant/최종 수용 미완료, 전체 P9 NOT_RUN.

2026-12-27 [P2.3 체크 5-A](../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) [PS/RL 인덱스](../../../tests/manifest/p9/p2.3-ps-rl-transfer.json): 13/77 의미 변형(43 P9.1/34 P9.2, 29 TEST_DEFERRED/48 BLOCKED), 역사 56 blob/67 representative method refs; 정적 7+대표 67 PASS, exact CI 대기. 원 572 그룹 및 P9 자체 134 불변. 전체 P9 NOT_RUN, 실제 FS/reader 및 P2.2/P3 authority와 RL 차단 유지. P2.3 3/5, 체크 4/5 미완료.

2026-12-27 [P2.3 체크 5-B](../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md): SA02-F02 및 SA01-F13/F23/F24, SA02-F06/F07/F10의 PS/RL 원 그룹 mapping 보존; P3/P5/P8 실제 책임 유지. [권한 순환 의존](../plans/P2-resources/P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md#2026-12-27-착수-순환-의존-검토) CHANGE_REQUIRED/BLOCKED, 위험 마감 아님.

2026-12-27 [P2.3 최종 평가](../plans/P2-resources/P2.3-ple-storage/FINAL-EVALUATION.md) 및 [수용 범위 처분](../plans/P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): D-P23-01~10 원본 source 해당 범위 및 관련 회귀 확인; D-P23-04/05/06 actual quota/reader/physical/TOCTOU, actual backend/whole manifest, P3 authority 및 48 BLOCKED 위험은 해소 아님. 원 위험/권리/후속 owner 유지, 신규 구현/운영 승인 아님.
