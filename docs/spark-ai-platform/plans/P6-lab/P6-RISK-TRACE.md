# P6 — 기존 위험 및 권리 추적 (계획)

입력 272f60236089c0f61110aa616bdf7772015a27ad. [등록부](../../audits/RISK-REGISTER.md), [P0.8 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [SA08](../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA09](../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [계획 수용](P6-PLAN-ACCEPTANCE.md). P6 원 위험 2/2, original owner/status/condition unchanged.

| ID | 원 책임 / 상태 | 원 위험·해소 조건 | 계획 시험 연결 |
|---|---|---|---|
| SA08-F02 | P6 / REVIEW / NOT_RUN (M) | skip과 PASS 혼동; 실행/skip/rc 별도 보고; 부분 skip fixture에서 전체 PASS 금지; 전체 suite 미실행 | BM06/10/17/19/22; EV16/20/22/23/24; AF12/17/18/21/22; OP12/13/14/21/22; LA03/13/14 |
| SA09-F08 | P6/P7 / REVIEW / NOT_RUN (M) | agent 재개/benchmark 부하; 실행 주체/부하 승인; 미승인 요청 및 부하 차단; 실제 부하 | BM08/13/14/17/20; EV10~14/18/19/22; AF03/05/08/13~16/19/20; OP16~20; LA04/07~12/13; P7.1~4 joint trace |
P6.5 mandatory minimum plus P9.1/2 complete variants, P9.3/4 approved actual workload/agent isolation, P9.5 recovery, P9.6 proof. P7 retains shared risk and actual acceptance obligation. No closure from plan/static/fake result; original evidence and prior FAIL retained.

## 권리/기능 연결
[F08/F09](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [G1~8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md).
| 후보 | 원 게이트 | 책임 및 계획 상태 |
|---|---|---|
| R04 | G1/G4/G5/G6 | BM/EV, conditional |
| R06 | G1/G2/G4/G6 | BM/EV, conditional |
| R07 | G1/G2/G6 | EV/AF/OP, conditional |
| I02 | G1/G6 | independent implementation, no unauthorized copy |
| D03 | G2/G6 | BM/EV/AF/OP, conditional |
| D04 | G2/G4/G6 | BM/EV, conditional |
| D05 | G1/G2/G5/G6 | BM/EV, conditional |
| B04 | G4/G8 | BM/EV dataset, BLOCKED |
| B06 | G2/G8 | BM/EV/AF/OP dependency, BLOCKED |
| B07 | G2/G4/G8 | BM/EV distribution/upload, BLOCKED |
| B08 | G2/G8 | BM/EV actual artifact, BLOCKED |
F08/F09 original candidate union; LA08/14 verifies rights and scope, no original gate reduced. R-03 G7/restore UNKNOWN, YAML dependency approval unchanged. Source/dataset/model/vendor/provider/runner actual rights and external transmission separately approved. No source copy or dependency adoption in this checkpoint. No actual new risk closure; any future findings added through existing register/Task policy with original IDs preserved. SA08/09 re-review at implementation and source-analysis index closure at P6.5, -6/-7 global trace, P9 actual verification.
