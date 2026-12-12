# P0.4 통합 위험 등록부

상태: DRAFT / SOURCE_ONLY / MERGE_HOLD. 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f, CI 48929855169 SUCCESS. 병행 단계 1 재점검의 SA04-F09 포함. 소스 상세 문서의 경로·blob·줄 근거를 링크로 참조하며 원본 분석을 보존한다. 아래 심각도 및 수용 책임 Task는 이 세션의 초기 제안이며 실제 발생 가능성·운영 영향/담당자 승인을 확정하지 않는다.

## 분류 및 수용 규칙
H=잠재적 고영향(데이터/권한/가용성/잘못된 mutation), M=제한적 또는 조건부 영향(상태/운영 오류); 실제 재현 전 잠정 평가. REVIEW는 관측된 소스 분기와 위험 가설이며 실제 결함 재현 아님. CLOSED/PASS_SOURCE_ONLY는 명시된 fixture 범위만. Owner는 수용 책임 Task 제안이며 실제 사람/승인자는 미지정. 잔여 위험 열은 개선 후 검증할 사항이며 이미 완화된 것으로 간주하지 않는다. 동일 근본 원인 후보는 ID를 보존하고 후속 통합 계약에서 연결한다.

## 등록부 (53개)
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

## 대조 및 제한
- 현재 명시 ID를 7개 상세 문서에서 JS regex로 추출하여 등록부와 비교: 발견 48개, 누락 0개, 등록부 53개, 중복 0개. 기존 P0.4 후보 집계 47개 + 병행 SA04-F09 = 48개, 별도 SA08-F01~F04 역사적 CI 후보 4개 및 SA08-F05 수정 결함 1개 포함(총 53개). 이전 집계의 범위를 혼동하지 않는다.
- SA08-F05 검증 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d CI 48921488203 SUCCESS, 종료 문서 CI 48921627644 SUCCESS. 원본 FAIL은 [CI 기준선](CI-BASELINE.md)에 보존. develop 미통합.
- 단계 1 병행 재점검으로 신규 ID/근거 추가 가능. 최종 위험 등록부 수용 전 모든 최신 상세 문서와 재대조, severity/owner/acceptance 재검토, source blob/line 근거 보완. 단계 6 아직 미완료. 단계 7 최종 수용 보류. 실제 위험 재현/운영 NOT_RUN (SA08-F05의 별도 fixture 제외), 운영 NOT_CERTIFIED.
- 사용자 별도 명시 승인 전 PR #5 Draft 유지, Merge 금지. P0.5 착수 보류.

- 2026-12-12 보완 B: 7693f5dfb2adb450e87d71d48d89f6493e10628f 실제 근거로 SA05-F10 추가. H 및 책임 Task는 임시 분류이며 실제 owner 수용 미완료. 기존 53개 집계는 초안 시점 역사적 기록; 현재 54개 행, 단계 1 신규 발견 전체 재대조 및 단계 6 최종 수용 미완료.
