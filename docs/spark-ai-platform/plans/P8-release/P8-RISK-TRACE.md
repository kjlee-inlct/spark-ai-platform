# P8 — 기존 위험 및 권리 추적 (계획)

입력 47ba24b07f58986c27417e4fd1489033d458bd88, register blob c6801aafac7f6f50e51af44cfe02f954b7152afb. [등록부](../../audits/RISK-REGISTER.md), [이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [수용](P8-PLAN-ACCEPTANCE.md). Exact 45 original rows selected by owner P8; ID/severity/owner/status retained, original source references remain in register. No closure.

| ID | 등급 / 원 책임 / 상태 | 원 위험 / 완화 / 시험 / 잔여 | 계획 연결 |
|---|---|---|---|
| SA01-F01 | H / P8 / REVIEW / NOT_RUN | upstream origin 혼동; 독립 release identity와 immutable artifact; 다른 origin/미승인 SHA 거부; 기존 clone 전환 미검증 | IN01/02/09; BR02; RA01/03 |
| SA01-F02 | H / P8 / REVIEW / NOT_RUN | 업데이트 충돌 및 복구; 변경 전 충돌 검증 및 backup 증거; 복사 실패·dirty fixture에서 원본 보존; 실기 복구 미검증 | IN03/23; BR08/09/13; RA08 |
| SA01-F03 | H / P8 / REVIEW / NOT_RUN | 설치 부분 적용; 단계별 journal 및 승인 범위; 중간 실패 및 재실행 일관성; 실제 설치 복구 | IN17/23; BR12/13; RA08/15 |
| SA01-F04 | H / P3/P8 / REVIEW / NOT_RUN | 이름 기반 제거; ID/label 및 소유권 검증; 타 소유 container 변경 거부; 외부 daemon 경쟁 | IN24/25; BR16/19/21; RA15 |
| SA01-F05 | H / P3/P8 / REVIEW / NOT_RUN | 정지 실패 후 제거; 정지 확인 실패 시 차단; stop 실패 fixture에서 삭제 없음; 실제 종료 관측 | IN21/25; BR15/23; HW10; RA15 |
| SA01-F06 | H / P8 / REVIEW / NOT_RUN | 부분 제거 및 설정; 계획·승인·복구 journal; 부분 실패 및 설정 보존; 실기 복구 | IN17/23/25; BR12/13/23; RA08 |
| SA01-F07 | H / P8 / REVIEW / NOT_RUN | 설치 입력 신뢰; 입력 검증 및 shell 평가 경계 분리; 잘못된 설정 거부 및 기존 동작 유지; 실제 설정 조합 | IN06/18; BR10; RA07 |
| SA01-F08 | H / P8 / REVIEW / NOT_RUN | 설치 모드/권한 경계; 모드별 mutation 계약; 승인 없는 모드 변경 차단; 실기 모드별 검증 | IN05/11/12; BR21; RA07 |
| SA01-F09 | H / P0.5/P8 / REVIEW / NOT_RUN | mirror 외부 쓰기; license/목적지/별도 승인; 승인/출처 없으면 업로드 금지; 외부 registry 상태 | IN27; BR26; RA03/06 |
| SA01-F10 | H / P4/P5/P8 / REVIEW / NOT_RUN | 최초 다운로드 endpoint 신뢰; endpoint allowlist와 credential scope; 허용되지 않은 endpoint에 token 미전달; 외부 서비스 및 redirect | IN10; BR26; RA06 |
| SA02-F05 | H / P3/P8 / REVIEW / NOT_RUN | prove/restore 불일치; 검증과 복구 결과 독립 확인; 복구 실패 성공 오인 금지; 실기 복구 | IN23; BR14/15; HW17; RA08 |
| SA04-F05 | H / P2/P3/P8 / REVIEW / NOT_RUN | PLE 무결성/동시 writer; hash/manifest/lock 및 복구; 중단·동시 writer·손상 fixture; 실제 mount | BR06/17/18; HW11; RA08 |
| SA05-F02 | H / P3/P7/P8 / REVIEW / NOT_RUN | privileged staging 신뢰; 검증된 생성물 및 제한 broker; 미승인 stage 내용 설치 거부; 실제 effective 권한 | IN14/15; BR11; RA06/07 |
| SA05-F05 | H / P8 / REVIEW / NOT_RUN | installer 부분 권한 적용; 권한 회수 및 rollback journal; 중간 실패 복구 검증; 실기 권한 회수 | IN15/17/23; BR12/25; RA08 |
| SA05-F06 | M / P7/P8 / REVIEW / NOT_RUN | 진단/clock 권한; 최소 권한 및 감사; 허용 범위/정보 노출 시험; 실기 진단 | IN15; BR25; RA06 |
| SA05-F07 | H / P3/P8 / REVIEW / NOT_RUN | Docker 그룹 부여; 별도 권한 승인 및 broker; 미승인 그룹 변경 거부; root-equivalent 운영 권한 | IN15; BR25; RA06 |
| SA05-F08 | H / P3/P8 / REVIEW / NOT_RUN | pending 부분 적용; staging 검증 및 transaction; install/touch 실패 복구; 실제 systemd reload | IN14/17; BR12/13; RA08 |
| SA05-F09 | H / P3/P8 / REVIEW / NOT_RUN | 독립 privileged extras; 별도 승인/원상 복구 계약; 기존 설정 보존 및 실패 복구; 네트워크/kernel 실기 | IN15/27; BR25; RA06/08 |
| SA05-F10 | H / P3/P7/P8 / REVIEW / NOT_RUN | pending base 부재 및 다중 단계 변경; immutable payload/generation, UNKNOWN 차단, lease/journal; missing base/partial write/patch-reload 실패/경합 fixture, 복구 관측; 실제 권한/경합/운영 미검증 | IN12/13/17; BR04/12; RA08/09 |
| SA06-F01 | H / P4/P8 / REVIEW / NOT_RUN | bind/TLS/direct 노출; 명시 노출 정책과 rendered bind 검증; 미승인 외부 bind 거부; 실제 firewall | IN20; BR25; HW12; RA09 |
| SA06-F06 | H / P4/P8 / REVIEW / NOT_RUN | peer trust lifecycle; peer 인증/권한/회전; 잘못된 인증서·권한·재전송 거부; 실제 peer | IN20; BR11/25; HW12; RA09 |
| SA08-F01 | M / P8 / REVIEW / NOT_RUN | 주석/trigger 불일치; 현행 정책과 안내 동기화; trigger 및 문서 대조; 향후 정책 변경 | RA05/14 |
| SA08-F03 | H / P8 / REVIEW / NOT_RUN | 외부 설치/쓰기 포함 시험; 격리 runner 및 승인; 운영 host에서 실행 거부; 외부 의존성 | IN27; RA05/06 |
| SA08-F04 | H / P8 / REVIEW / NOT_RUN | CI credential 경계; 최소 권한/credential persistence 제한; 토큰 전달 및 외부 출력 fixture; 실제 CI 설정 | RA05/06/18 |
| SA08-F06 | M / P8 / REVIEW / NOT_RUN | pin-watch 외부 쓰기/중복; 조회 실패 차단/직렬화/redaction/별도 승인; 조회 실패·동시 실행·잘못된 대상 fixture에서 외부 쓰기 없음; 실제 GitHub API 상태 | RA06/18 |
| SA09-F02 | H / P7/P8 / REVIEW / NOT_RUN | session revoke/TLS/secret; 개별 revoke/secure cookie/파일 권한; 만료·회전·revoke·권한 fixture; 실제 TLS | IN19/20; BR11; RA09 |
| SA09-F04 | H / P3/P7/P8 / REVIEW / NOT_RUN | 자동 변경 권한; 자동화 actor 및 승인 범위; 승인 없는 자동 변경 금지; 실제 자동 복구 | IN12/17; BR14/21; RA06/09 |
| SA09-F06 | H / P3/P7/P8 / REVIEW / NOT_RUN | 브라우저 부분 적용; 서버 journal 및 readiness; 중단/재시도/실패 복구; 실제 UI | IN17/23; BR12/23; RA09 |
| SA09-F07 | M / P7/P8 / REVIEW / NOT_RUN | client/remote 부분 적용; config/remote transaction; 부분 실패와 remote 상태 구분; peer 복구 | IN18/20; BR12/25; RA09 |
| SA01-F11 | H / P3/P8 / REVIEW / NOT_RUN | 실행 코드 정리 시 조회 실패; 실행 identity 및 공유 참조 lease; 조회 오류 차단; 조회 실패 또는 사용 중 코드 보존; 외부 프로세스 경쟁; 연계 SA02-F10 | IN13/24; BR16/17; RA15 |
| SA01-F12 | H / P3/P8 / REVIEW / NOT_RUN | in-place runtime 변경 중 기존 자원 손실; generation staging 및 rollback; 중간 실패 시 이전 runtime/model 보존; 실제 복구; 연계 SA01-F03 | IN16/23; BR13/14; RA08 |
| SA01-F13 | H / P2/P3/P8 / REVIEW / NOT_RUN | room/stage의 숨은 mutation; 읽기/준비/적용 권한 분리; 무승인 choice/fetch/copy 차단; 실제 stage 부작용; 연계 SA01-F20 | IN04/11; BR01; RA07 |
| SA01-F17 | H / P3/P5/P8 / REVIEW / NOT_RUN | patch 다중 파일 부분 적용; generation transaction 및 backup provenance; 부분 실패/동시 reader에서 일관성 유지; 실제 rollback; 연계 SA05-F10 | IN14/17; BR12/13; RA08 |
| SA01-F18 | M / P3/P7/P8 / REVIEW / NOT_RUN | 추정 default와 승인 혼동; 관측/권고/승인/기록 분리; malformed record 및 override 명시 판정; 실제 설치 이력; 연계 SA01-F19 | IN18; BR10; RA07 |
| SA01-F19 | H / P3/P8 / REVIEW / NOT_RUN | no-service에서도 config 변경; 모드별 config mutation 승인 및 journal; 기존 unit/config 조합 보존 또는 승인; 실제 서비스 상태; 연계 SA01-F13 | IN11/18; BR01/12; RA07 |
| SA01-F20 | H / P3/P8 / REVIEW / NOT_RUN | plan 이전 marker migration; plan 무변경 계약; plan에서 marker 변경 없음; 기존 migration 호환; 연계 SA01-F13 | IN04/11; BR01; RA07 |
| SA01-F21 | H / P0.5/P3/P8 / REVIEW / NOT_RUN | origin/tag fallback provenance; immutable source 및 승인 origin; 동일명 tag 및 미승인 origin 거부; 외부 source 상태; 연계 SA01-F01 | IN01/09; BR02; RA01/03 |
| SA01-F22 | H / P3/P8 / REVIEW / NOT_RUN | get plan의 Git 변경; plan과 clone/fetch/stash/reset 분리; plan에서 Git ref/worktree 불변; 기존 bootstrap 호환; 연계 SA01-F20 | IN03/04; BR01; RA01/07 |
| SA01-F23 | H / P2/P3/P8 / REVIEW / NOT_RUN | uninstall 경로 소유권 불명; canonical root/owner/mount 검증; 외부 경로 및 symlink 삭제 거부; filesystem 경쟁; 연계 SA04-F12 | IN24/25; BR16/20; RA15 |
| SA01-F24 | H / P2/P3/P8 / REVIEW / NOT_RUN | Docker inventory 및 삭제 안내 불확실; UNKNOWN 및 immutable image identity; 실행 승인 분리; 조회 실패/공유 참조 시 삭제 안내 차단; 외부 daemon; 연계 SA04-F08 | IN08/25; BR19/23; RA15 |
| SA01-F25 | H / P1/P3/P8 / REVIEW / NOT_RUN | CLI 인자 및 assignment 신뢰; typed pin 및 strict argument validation; 추가/잘못된 인자 및 미승인 revision 거부; 기존 CLI 호환; 연계 SA01-F21 | IN06/09; RA01/07 |
| SA01-F26 | H / P3/P7/P8 / REVIEW / NOT_RUN | dashboard/agent 부분 설치 및 health 오판; 권한 transaction 및 identity readiness; 실패 시 권한/설정 복구 및 HTTP 오류 차단; 실제 agent 환경; 연계 SA05-F05 | IN15/17/22; BR12/15; RA09 |
| SA01-F27 | H / P3/P8 / REVIEW / NOT_RUN | 독립 host extras 원상 복구 한계; 별도 승인 및 기존 설정 snapshot/owner; 기존 qdisc/sysctl/firewall/정책 보존; 실제 host 복구; CVE 유효성 미확인; 연계 SA05-F09 | IN15/27; BR25; RA08 |
| SA01-F28 | H / P5/P8 / REVIEW / NOT_RUN | local base/tag provenance; digest/manifest 및 build lease; 미검증 base/tag 및 경쟁 변경 거부; 실제 build/registry; 연계 SA01-F21 | IN09/13; RA01/02/03 |
| SA06-F07 | H / P4/P8 / REVIEW / NOT_RUN | HTTP 응답과 serving readiness 혼동; HTTP status 및 target identity 검증; HTTP 오류/wrong owner에서 READY 금지; 실제 proxy/backend; 연계 SA02-F12 | IN22; BR15; HW09; RA09 |

## 권리 및 운영 경계
[F01/F11/F12](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [G1~8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md).
F01 R01/R03/I01/I02/D02/D05/B01/B03/B08; F11 R04/R08/I02; F12 R01/R04/I02/B08. Union 11 candidates, original G1/G2/G3/G4/G5/G6/G8. B01/B03/B08 BLOCKED, R01/R04/R08 conditional per owner, I02 independent, inherited F01 other candidates limited to prior owner phases. R-03 G7/restore UNKNOWN, independent archive protection retained. RA03/04/13/17/18 exact source/rights/approval and redacted evidence; no new reuse or release approval. P9.1/2 full synthetic variants, P9.3 approved runtime, P9.4 performance/stability, P9.5 approved installation/recovery, P9.6 final evidence. Actual operational conditions remain NOT_RUN.
