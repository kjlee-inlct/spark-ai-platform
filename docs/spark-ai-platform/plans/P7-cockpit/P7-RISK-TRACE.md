# P7 — 기존 위험 및 권리 추적 (계획)

입력 0b477dca6d542faa8de6a8dd29cf722c6010189a, register blob c6801aafac7f6f50e51af44cfe02f954b7152afb, handoff blob 342c019e9518fc49fb53fdbc8b3249b64b7acac7. [등록부](../../audits/RISK-REGISTER.md), [이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [SA09](../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [SA06](../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md), [수용](P7-PLAN-ACCEPTANCE.md). 20/20 original IDs, severity/owner/status and mitigation/test/remaining condition retained. Original source reference stays in register. No closure.

| ID | 등급 / 원 책임 / 상태 | 원 위험 및 완화·시험·잔여 조건 | 계획 시험 연결 |
|---|---|---|---|
| SA05-F01 | H / P3/P7 / REVIEW / NOT_RUN | secret 파일 경계; 소유권/권한/atomic write 확인; symlink·동시 실행·권한 fixture; 실기 secret rotation | CT10/23; UI19/25; CL21/24; CA03/12 |
| SA05-F02 | H / P3/P7/P8 / REVIEW / NOT_RUN | privileged staging 신뢰; 검증된 생성물 및 제한 broker; 미승인 stage 내용 설치 거부; 실제 effective 권한 | CT14~16/23; UI10/14; CL09/12/19/21; CA06/11 |
| SA05-F06 | M / P7/P8 / REVIEW / NOT_RUN | 진단/clock 권한; 최소 권한 및 감사; 허용 범위/정보 노출 시험; 실기 진단 | CT14~16/23; UI10/19/25; CL09/12/24; CA06/12 |
| SA05-F10 | H / P3/P7/P8 / REVIEW / NOT_RUN | pending base 부재 및 다중 단계 변경; immutable payload/generation, UNKNOWN 차단, lease/journal; missing base/partial write/patch-reload 실패/경합 fixture, 복구 관측; 실제 권한/경합/운영 미검증 | CT13~18; UI11/14~17; CL08~11/21~22; CA05/07/11 |
| SA06-F03 | H / P4/P7 / REVIEW / NOT_RUN | relay origin/session/secret; origin/공개 예외/응답 보호; 교차 origin·미인증·민감 응답 시험; upstream 변경 | CT08/11/21; UI19~20; CL02~04/24; CA02/03/10 |
| SA06-F04 | M / P4/P7 / REVIEW / NOT_RUN | relay stream 수명; 취소/상한/session 재검사; 취소·만료·장시간 연결 시험; 실제 stream 부하 | CT19/21; UI12~13/20; CL10; CA09/10 |
| SA09-F01 | H / P7 / REVIEW / NOT_RUN | CSRF session binding; session별 token 및 검증; 다른 session token 거부; 브라우저 실제 환경 | CT05/07/08; UI02~03/14; CL03~04; CA02 |
| SA09-F02 | H / P7/P8 / REVIEW / NOT_RUN | session revoke/TLS/secret; 개별 revoke/secure cookie/파일 권한; 만료·회전·revoke·권한 fixture; 실제 TLS | CT05~10/23; UI03/14/19; CL02~04/24; CA02/03 |
| SA09-F03 | H / P3/P7 / REVIEW / NOT_RUN | process-local job lock; 통합 lease/UNKNOWN 차단; 동시 독립 호출 차단; 외부 actor | CT13~18; UI14~17; CL08~12; CA06/07 |
| SA09-F04 | H / P3/P7/P8 / REVIEW / NOT_RUN | 자동 변경 권한; 자동화 actor 및 승인 범위; 승인 없는 자동 변경 금지; 실제 자동 복구 | CT14~18/22; UI15~17/21/24; CL12/16/25; CA06/07/10 |
| SA09-F05 | H / P4/P7 / REVIEW / NOT_RUN | agent 권한/endpoint; 최소 권한/credential scope; 미승인 실행 및 endpoint 거부; agent 도구 변경 | CT03/11/21; UI19~21; CL03/12/24; CA03/10 |
| SA09-F06 | H / P3/P7/P8 / REVIEW / NOT_RUN | 브라우저 부분 적용; 서버 journal 및 readiness; 중단/재시도/실패 복구; 실제 UI | CT17~20/22; UI15~17/24; CL10~11/20/22; CA07/09/11 |
| SA09-F07 | M / P7/P8 / REVIEW / NOT_RUN | client/remote 부분 적용; config/remote transaction; 부분 실패와 remote 상태 구분; peer 복구 | CL21~23; UI25; CA11/12 |
| SA09-F08 | M / P6/P7 / REVIEW / NOT_RUN | agent 재개/benchmark 부하; 실행 주체/부하 승인; 미승인 요청 및 부하 차단; 실제 부하 | CT14~16/21~22; UI08~09/21; CL25; CA06/10 |
| SA01-F18 | M / P3/P7/P8 / REVIEW / NOT_RUN | 추정 default와 승인 혼동; 관측/권고/승인/기록 분리; malformed record 및 override 명시 판정; 실제 설치 이력; 연계 SA01-F19 | CT12~14; UI05/11; CL17~19; CA04/05 |
| SA01-F26 | H / P3/P7/P8 / REVIEW / NOT_RUN | dashboard/agent 부분 설치 및 health 오판; 권한 transaction 및 identity readiness; 실패 시 권한/설정 복구 및 HTTP 오류 차단; 실제 agent 환경; 연계 SA05-F05 | CT12/18/23; UI05/10/17/25; CL19/21~22; CA04/11/14 |
| SA02-F08 | H / P3/P7 / REVIEW / NOT_RUN | job lock과 전체 journey 불일치; journey 단위 lease/journal; 브라우저 중단/동시 호출에서 일관성; 외부 CLI; 연계 SA09-F03 | CT15~18; UI15~17; CL09~11; CA07/08 |
| SA02-F09 | H / P3/P7 / REVIEW / NOT_RUN | 취소 표시와 실제 종료 불일치; run identity 및 종료 관측; descendant/container 잔존 시 종료 성공 금지; 실제 process tree; 연계 SA02-F13 | CT18/20; UI17/25; CL11; CA08 |
| SA02-F13 | H / P3/P7 / REVIEW / NOT_RUN | busy 조회 실패 및 startup sweep; UNKNOWN 보존 및 run/file 귀속; deadline 이후 잔존 job 및 조회 실패에서 정리 차단; 실제 handoff; 연계 SA02-F09 | CT12~18; UI05/11/17; CL08/11; CA04/08 |
| SA09-F09 | H / P3/P7 / REVIEW / NOT_RUN | registry unavailable와 빈 lane 혼동; schema/version/unique target 및 UNKNOWN 차단; registry 실패 시 독립 action guard 약화 금지; backend action 전수 미확인; 연계 SA02-F13 | CT12~13/22; UI04/11/24; CL07~08/20; CA04/05/13 |
P7.4 minimum representative CA plus mandatory child safety/negative/contract/regression, P9.1/2 full variants, P9.3 approved actual TLS/relay/runtime/client, P9.4 stream/concurrency/stability, P9.5 approved config/peer/recovery/migration, P9.6 evidence. Existing risk owners including P3/P4/P6/P8 remain; SA09-F08 shared P6/P7, SA09-F07 P7/P8. Static follow-up on future token age/initial secret owner/mode/symlink under SA09-F02; no reproduced or closed risk. Actual acceptance does not remove P8/P9 remaining proof.

## F10 권리/기능
[F10](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [G1~8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md).
| 후보 | 원 게이트 | 책임 및 상태 |
|---|---|---|
| R04 | G1/G4/G5/G6 | P7.2 reference/reuse conditional |
| I02 | G1/G6 | independent P7.1~4, no unauthorized copy |
| D03 | G2/G6 | P7.2 conditional dependency |
| D05 | G1/G2/G5/G6 | P7.2 conditional dependency |
| B05 | G5/G8 | UI asset/font/vendor BLOCKED |
| B06 | G2/G8 | dependency BLOCKED |
| B08 | G2/G8 | artifact BLOCKED |
CA14 requires exact source/revision/path/blob/notice, dependency/asset provenance and actual approval before any adoption. No new external code/asset/dependency. Enterprise excluded, Full/Custom cannot bypass. R-03 G7/restore UNKNOWN, P5 YAML and P6 provider/dataset restrictions unchanged. Existing legacy rights/SA evidence preserved; actual source analysis delta and index update P7.4, global -6/-7 and P9 recheck.
