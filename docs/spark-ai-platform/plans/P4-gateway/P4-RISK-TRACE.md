# P4 — 기존 위험 10개 및 후속 책임 추적

입력 13732f339749a4caa546c5d58c0ed4b5ae561597, [위험 원문](../../audits/RISK-REGISTER.md), [P0.8 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [계획 수용](P4-PLAN-ACCEPTANCE.md), [P4.5](P4.5-gateway-acceptance/implement_plan.md). 원 이관 P4 10/10 ID 및 책임 일치. 원 상태 REVIEW / NOT_RUN, 실제 해결 아님. 원 위험별 조건은 등록부 기준. Slash/range는 동일 prefix. P7/P8 실제 relay/network/peer/migration 책임 및 승인 유지.
| 원 위험 ID | 기존 위험 | 기존 책임 | P4 계획 그룹 | 원 상태 |
|---|---|---|---|---|
| SA01-F10 | 최초 다운로드 endpoint 신뢰 | P4/P5/P8 | NG-08, OL-17, LGW-03/05/14, GA-03/09 | REVIEW / NOT_RUN |
| SA06-F01 | bind/TLS/direct 노출 | P4/P8 | NG-01/04/08/15, OL-01, LGW-03/08/14/16, GA-01/03/11 | REVIEW / NOT_RUN |
| SA06-F02 | client/operator 역할 혼용 | P4 | NG-02/03/04/08, PA-01/02, OL-01/17, LGW-04/05/06/08, GA-02/03 | REVIEW / NOT_RUN |
| SA06-F03 | relay origin/session/secret | P4/P7 | NG-02/14, PA-10/16, OL-03/12, LGW-04/05/14, GA-02/09 | REVIEW / NOT_RUN |
| SA06-F04 | relay stream 수명 | P4/P7 | NG-05/10/11/12/13, PA-13~17, OL-09~12, LGW-11/12, GA-06/07/08 | REVIEW / NOT_RUN |
| SA06-F05 | middleware 공개 예외 | P4 | NG-03/04/15, PA-01/02, OL-01/17, LGW-03/08, GA-02/03 | REVIEW / NOT_RUN |
| SA06-F06 | peer trust lifecycle | P4/P8 | NG-04/08/15, LGW-04/05/08/14, GA-03/09 | REVIEW / NOT_RUN |
| SA09-F05 | agent 권한/endpoint | P4/P7 | NG-02/04/08, PA-08/10, OL-05/17, LGW-04/05/08/14, GA-02/03/09 | REVIEW / NOT_RUN |
| SA02-F12 | proxy/direct abort 부분 성공 | P3/P4 | NG-09/12/13, PA-17, OL-12/16, LGW-09/12, GA-07/08 | REVIEW / NOT_RUN |
| SA06-F07 | HTTP 응답과 serving readiness 혼동 | P4/P8 | NG-08/09/15, PA-06, OL-04/08, LGW-07/15, GA-04/08/10 | REVIEW / NOT_RUN |

SA01-F10 P5/P8 actual download/credential/endpoint 별도; P4 egress/route deny. SA06-F01/F06 fake checks not live firewall/TLS/peer proof; P8/P9 actual. SA06-F03/F04 and SA09-F05 P7 relay Origin/Host/session/agent/UI ownership retained. SA02-F12 P3 lifecycle/settlement, P4 scoped abort and partial/unsupported/unknown. SA06-F07 HTTP status alone never READY. F05/F06 rights unchanged. R01-DELTA-04 and P08-C01/R01-DELTA-05 in [계획 수용](P4-PLAN-ACCEPTANCE.md). No actual closure.
