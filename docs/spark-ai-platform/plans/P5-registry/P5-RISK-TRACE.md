# P5 — 기존 위험 18개 및 후속 책임 추적

입력 cfaf676ad2dfe5acb41436617862b6a13a2e71e9, [위험 원문](../../audits/RISK-REGISTER.md), [P0.8 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [계획 수용](P5-PLAN-ACCEPTANCE.md), [P5.4](P5.4-registry-acceptance/implement_plan.md). 원 이관 P5 18/18 ID 및 책임 일치, original REVIEW / NOT_RUN. 위험별 원 조건은 등록부 기준, slash/range same prefix. No actual closure.
| 원 위험 ID | 기존 위험 | 기존 책임 | P5 계획 그룹 | 원 상태 |
|---|---|---|---|---|
| SA01-F10 | 최초 다운로드 endpoint 신뢰 | P4/P5/P8 | IR-13/15/18, SI-04/11/12/14/16, FA-07/09~11/17, RA-06/08 | REVIEW / NOT_RUN |
| SA02-F03 | prepare/fetch mutation | P3/P5 | IR-06~11/18, SI-14/16, FA-09~12, RA-04/06 | REVIEW / NOT_RUN |
| SA02-F04 | 공유 runtime/cache 참조 | P3/P5 | IR-10/11/17, SI-16~19, FA-11~16/18~20, RA-10/11 | REVIEW / NOT_RUN |
| SA04-F04 | PLE 경로 containment | P2/P5 | IR-12, SI-05/07/12, FA-10/12/13, RA-06 | REVIEW / NOT_RUN |
| SA04-F07 | registry 삭제 경쟁 | P2/P3/P5 | IR-06~11/17, SI-16~19, FA-12/16/18~20, RA-10/11 | REVIEW / NOT_RUN |
| SA04-F08 | Docker 오류/부재 혼동 | P2/P3/P5 | IR-08/10/11/17, SI-14/16~19, FA-15/16/19, RA-09/10/11 | REVIEW / NOT_RUN |
| SA01-F14 | TensorFold view swap 중 canonical path 소실 | P3/P5 | IR-06/07/12/17, SI-19, FA-10~15/18/19, RA-06/07/11 | REVIEW / NOT_RUN |
| SA01-F15 | revision ref/link 부분 적용 | P3/P5 | IR-02/06/07/12/17, SI-17/19, FA-12~15/18, RA-06/07/11 | REVIEW / NOT_RUN |
| SA01-F16 | template explicit revision fallback | P1/P5 | IR-02/12/13, SI-05/09/10/13, FA-04/10/13, RA-01/03/06 | REVIEW / NOT_RUN |
| SA01-F17 | patch 다중 파일 부분 적용 | P3/P5/P8 | IR-06/07/17, SI-19, FA-12~15/18/19, RA-06/07/11/13 | REVIEW / NOT_RUN |
| SA01-F28 | local base/tag provenance | P5/P8 | IR-12/13, SI-05/13, FA-07/09~11/17, RA-06/08 | REVIEW / NOT_RUN |
| SA02-F10 | 삭제 직전 관측/lease 불일치 | P2/P3/P5 | IR-08~11/17, SI-16~19, FA-12/15/16/19/20, RA-09/10/11 | REVIEW / NOT_RUN |
| SA02-F11 | registry 삭제 및 ref 경쟁 | P3/P5 | IR-06/07/11/17, SI-17/19, FA-12~16/18~20, RA-07/10/11 | REVIEW / NOT_RUN |
| SA04-F10 | 존재/size와 integrity 혼동 | P1/P2/P5 | IR-12~14, SI-05/07/13, FA-10/13/17/19, RA-01/06 | REVIEW / NOT_RUN |
| SA04-F11 | 용량 metadata/zero/UNKNOWN 혼동 | P2/P5 | IR-12/15/17, SI-13/19, FA-03/11/12, RA-06/11 | REVIEW / NOT_RUN |
| SA04-F12 | PLE replacement containment 비대칭 | P2/P5 | IR-12, SI-05/07/12/13, FA-10~13/17, RA-06 | REVIEW / NOT_RUN |
| SA04-F13 | PLE marker/part 정리 경쟁 | P2/P3/P5 | IR-06/11/17, SI-16~19, FA-12/15/16/18~20, RA-10/11 | REVIEW / NOT_RUN |
| SA04-F14 | file checker 불완전 및 UNKNOWN | P1/P2/P5 | IR-12~14, SI-05/07/13, FA-10/13/17/19, RA-06/09 | REVIEW / NOT_RUN |

P1 identity/manifest, P2 actual reservation/owned root/observations, P3 sole execution/lease/release, P4 egress, P8 actual download/build/patch/migration/rollback responsibilities retained. P5 no actual cleanup/GC; reference unknown held, old immutable artifacts and rollback history protected. Endpoint/token scope and artifact rights checked before effects; no automatic source fetch. P9 actual filesystem/crash/storage/engine tests separately approved. F01/F07 and G/B gates in [계획 수용](P5-PLAN-ACCEPTANCE.md), R05 conditional, R09/G7/B02 blocked, R-03 restoration UNKNOWN and converter fresh access 404; no inferred rights. All planned/NOT_RUN.
