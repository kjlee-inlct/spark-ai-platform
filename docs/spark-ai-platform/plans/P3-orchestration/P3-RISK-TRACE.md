# P3 — 기존 위험 50개 및 후속 책임 추적

입력 0107678ce51a1127d22f74e6b3bfd7aabb2318a1, [위험 원문](../../audits/RISK-REGISTER.md), [P0.8 이관](../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [P3 계획 수용](P3-PLAN-ACCEPTANCE.md), [P3.5](P3.5-runtime-acceptance/implement_plan.md). 원 이관 P3 50개 고유 ID와 위험 등록부 P3 책임을 대조. 원 상태 REVIEW / NOT_RUN, 실제 해결/권리 해제 아님. 원 위험별 조건은 등록부가 기준. 아래 그룹은 P3 계약/시험 계획 연결, 실제 host/artifact/privilege 변경은 명시된 후속 Phase의 책임과 별도 승인 유지. OA08/09는 금지된 효과/실패 경계의 fake 검증이지 실제 installer/cleanup/권한 수용이 아니다. 표의 slash 표기는 동일 prefix ID(예 RJ-05/07 = RJ-05, RJ-07). 모든 ID와 계획 그룹 연결 정적 확인.
| 원 위험 ID | 기존 위험 | 기존 책임 | P3 계획 그룹 | 원 상태 |
|---|---|---|---|---|
| SA01-F04 | 이름 기반 제거 | P3/P8 | RJ-05/07, LM-05, OA-03 | REVIEW / NOT_RUN |
| SA01-F05 | 정지 실패 후 제거 | P3/P8 | RJ-09, LM-05/06, OA-03/07 | REVIEW / NOT_RUN |
| SA02-F01 | boot/serving 혼동 | P3 | RJ-11, LM-01/13, OA-01 | REVIEW / NOT_RUN |
| SA02-F02 | foreground 경쟁 | P2/P3 | RJ-03/05/06, AQ-06, OA-02/03 | REVIEW / NOT_RUN |
| SA02-F03 | prepare/fetch mutation | P3/P5 | RJ-07/12, LM-02/03, OA-08 | REVIEW / NOT_RUN |
| SA02-F04 | 공유 runtime/cache 참조 | P3/P5 | RJ-07, LM-03/06, OA-08 | REVIEW / NOT_RUN |
| SA02-F05 | prove/restore 불일치 | P3/P8 | LM-10/12, OA-07 | REVIEW / NOT_RUN |
| SA04-F02 | GPU 관측/lease 부재 | P2/P3 | RJ-05/06, LM-02/07, OA-02/03 | REVIEW / NOT_RUN |
| SA04-F05 | PLE 무결성/동시 writer | P2/P3/P8 | RJ-02/07, LM-03/06/12, OA-08 | REVIEW / NOT_RUN |
| SA04-F07 | registry 삭제 경쟁 | P2/P3/P5 | RJ-05/07, LM-06, OA-08 | REVIEW / NOT_RUN |
| SA04-F08 | Docker 오류/부재 혼동 | P2/P3/P5 | RJ-05, LM-05/06, OA-03/08 | REVIEW / NOT_RUN |
| SA04-F09 | 메모리 부족/빈 관측 허용 | P2/P3 | RJ-06, LM-06/07, AQ-06, OA-03 | REVIEW / NOT_RUN |
| SA05-F01 | secret 파일 경계 | P3/P7 | RJ-01/12, AQ-12, OA-09 | REVIEW / NOT_RUN |
| SA05-F02 | privileged staging 신뢰 | P3/P7/P8 | RJ-05/07/12, LM-14, OA-08/09 | REVIEW / NOT_RUN |
| SA05-F03 | unit 이름 기반 제거 | P3 | RJ-03/05, LM-05, OA-03 | REVIEW / NOT_RUN |
| SA05-F04 | Conflicts 범위 제한 | P2/P3 | RJ-03/06, LM-13, OA-02/03 | REVIEW / NOT_RUN |
| SA05-F07 | Docker 그룹 부여 | P3/P8 | RJ-07/12, LM-14, OA-09 | REVIEW / NOT_RUN |
| SA05-F08 | pending 부분 적용 | P3/P8 | RJ-02/09, LM-03/12, OA-07/08 | REVIEW / NOT_RUN |
| SA05-F09 | 독립 privileged extras | P3/P8 | RJ-07/12, LM-14, OA-08/09 | REVIEW / NOT_RUN |
| SA05-F10 | pending base 부재 및 다중 단계 변경 | P3/P7/P8 | RJ-01/02/05/09, LM-02/03/12, OA-07/08 | REVIEW / NOT_RUN |
| SA09-F03 | process-local job lock | P3/P7 | RJ-03/08, AQ-05/06, OA-02/04 | REVIEW / NOT_RUN |
| SA09-F04 | 자동 변경 권한 | P3/P7/P8 | RJ-07/09, PT-01/04/11, OA-06/09 | REVIEW / NOT_RUN |
| SA09-F06 | 브라우저 부분 적용 | P3/P7/P8 | RJ-09, LM-11/12, OA-07 | REVIEW / NOT_RUN |
| SA01-F11 | 실행 코드 정리 시 조회 실패 | P3/P8 | RJ-05/07, LM-05/06, OA-08 | REVIEW / NOT_RUN |
| SA01-F12 | in-place runtime 변경 중 기존 자원 손실 | P3/P8 | RJ-02/09, LM-03/12, OA-07/08 | REVIEW / NOT_RUN |
| SA01-F13 | room/stage의 숨은 mutation | P2/P3/P8 | RJ-07, LM-02/03, OA-08 | REVIEW / NOT_RUN |
| SA01-F14 | TensorFold view swap 중 canonical path 소실 | P3/P5 | RJ-02/07/09, LM-03/12, OA-08 | REVIEW / NOT_RUN |
| SA01-F15 | revision ref/link 부분 적용 | P3/P5 | RJ-01/07, LM-02/03, PT-02/03, OA-08 | REVIEW / NOT_RUN |
| SA01-F17 | patch 다중 파일 부분 적용 | P3/P5/P8 | RJ-02/09, LM-03/12, OA-07/08 | REVIEW / NOT_RUN |
| SA01-F18 | 추정 default와 승인 혼동 | P3/P7/P8 | RJ-01/11, AQ-01/02, OA-01/09 | REVIEW / NOT_RUN |
| SA01-F19 | no-service에서도 config 변경 | P3/P8 | RJ-07/11, LM-03/13, OA-08/09 | REVIEW / NOT_RUN |
| SA01-F20 | plan 이전 marker migration | P3/P8 | RJ-07/12, LM-03, OA-08 | REVIEW / NOT_RUN |
| SA01-F21 | origin/tag fallback provenance | P0.5/P3/P8 | RJ-01/12, LM-02, AQ-01, OA-08/09 | REVIEW / NOT_RUN |
| SA01-F22 | get plan의 Git 변경 | P3/P8 | RJ-07/12, LM-03, OA-08/09 | REVIEW / NOT_RUN |
| SA01-F23 | uninstall 경로 소유권 불명 | P2/P3/P8 | RJ-05/07, LM-05/06, OA-08 | REVIEW / NOT_RUN |
| SA01-F24 | Docker inventory 및 삭제 안내 불확실 | P2/P3/P8 | RJ-05/07, LM-06, OA-03/08 | REVIEW / NOT_RUN |
| SA01-F25 | CLI 인자 및 assignment 신뢰 | P1/P3/P8 | RJ-01, LM-02, AQ-01, OA-01/09 | REVIEW / NOT_RUN |
| SA01-F26 | dashboard/agent 부분 설치 및 health 오판 | P3/P7/P8 | RJ-05/09/11, LM-10/12, OA-07/09 | REVIEW / NOT_RUN |
| SA01-F27 | 독립 host extras 원상 복구 한계 | P3/P8 | RJ-07/12, LM-14, OA-08/09 | REVIEW / NOT_RUN |
| SA02-F06 | check-then-act 및 marker 실패 | P2/P3 | RJ-02/03/05, AQ-06/07, OA-02/04 | REVIEW / NOT_RUN |
| SA02-F07 | 독립 foreground 우회 | P2/P3 | RJ-03/05/06, LM-05/08, OA-02/03 | REVIEW / NOT_RUN |
| SA02-F08 | job lock과 전체 journey 불일치 | P3/P7 | RJ-02/09, LM-11/12, OA-04/07 | REVIEW / NOT_RUN |
| SA02-F09 | 취소 표시와 실제 종료 불일치 | P3/P7 | RJ-08/09, LM-11, AQ-09, OA-05 | REVIEW / NOT_RUN |
| SA02-F10 | 삭제 직전 관측/lease 불일치 | P2/P3/P5 | RJ-05/07, LM-06, OA-08 | REVIEW / NOT_RUN |
| SA02-F11 | registry 삭제 및 ref 경쟁 | P3/P5 | RJ-02/07, LM-06, OA-08 | REVIEW / NOT_RUN |
| SA02-F12 | proxy/direct abort 부분 성공 | P3/P4 | RJ-08, LM-04/11, AQ-09, OA-05 | REVIEW / NOT_RUN |
| SA02-F13 | busy 조회 실패 및 startup sweep | P3/P7 | RJ-05/09/10, LM-04/11, PT-08, OA-05/08 | REVIEW / NOT_RUN |
| SA04-F13 | PLE marker/part 정리 경쟁 | P2/P3/P5 | RJ-07/09, LM-03/06, OA-08 | REVIEW / NOT_RUN |
| SA04-F15 | mtime/image 관측과 실행 identity 혼동 | P2/P3 | RJ-05/11, LM-02/10, AQ-13, OA-01/03 | REVIEW / NOT_RUN |
| SA09-F09 | registry unavailable와 빈 lane 혼동 | P3/P7 | RJ-01/10, AQ-01/06, LM-02, OA-01/09 | REVIEW / NOT_RUN |

## 추가 기존 발견·차단
[P0.8 blocker](../../audits/P0.8-BLOCKER-DISPOSITION.md): R01-DELTA-01/P08-C02 actual identity/unknown unit/port→RJ-05/11, LM-02/10, OA-01/03; R01-DELTA-02/P08-C03 missing/empty/stale runtime note, pending/partial prepare→RJ-01/09/11, LM-02/03/12, OA-07/08. G1/G6 및 후속 P1.3/P7/P8 조건 유지, 실제 포팅 미승인. R01-DELTA-03/04/05 및 P08-C01/C04는 원 담당 Phase 유지, P4 identity/lease 인터페이스 입력, P3에서 승인/해소 판정 없음. 원 P0.8 전체 87개 미해결 및 역사적 1개 보존, P3 이관 50개는 다른 Phase와 중복 책임을 삭제하지 않는다. -6에서 전체 위험/시험/권리 역대조, -7 실행 가능성 재검증.
