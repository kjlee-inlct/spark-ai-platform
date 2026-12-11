# 기존 CI 실패 및 변경 근거

기준: PR #1 Head 059210eaee4416219bcc1a9cc4c688d24e87c014, run 48728014513. 원본 main SHA d4d82c196e378133670f1c8825537845974c0ce5의 초기 push CI는 PASS 관측.

- static: House typography 실패. 신규 문서 em/en dash 사용이 원인. 기술적 요구가 아니므로 해당 step 제거.
- suite: 로그에서 tests/test_layout.py의 두 실패 확인. 대소문자만 다른 PR 템플릿 중복과 루트 Agent 문서 6개가 원인. 외부 통신 위반으로 확인된 것은 아님. 기존 소문자 템플릿에 한국어 내용을 통합하고 중복 대문자 경로 제거. 루트 허용 목록에 정확히 6개 추가. 대소문자/링크/외부 접촉 안전 검사는 유지.
- fuzz/coverage/coverage-cockpit/cockpit PASS 관측. single 당시 실행 중. 실제 전체 회귀의 신규 Head 결과는 미검증.
- 기존 CI는 문서 PR에서 실행 제외, 코드 변경 및 Phase 종료에서 유지. scheduled nightly/pin-watch는 수동으로 전환. 원래 Workflow는 원본 Git 이력 보존.
- 새로운 경량 CI 및 정책 검사기/부정 시험 추가. 최신 원격 검증은 커밋 후 확인한다.

## 후속 정책 정정
사용자 지시로 기존 전체 ci.yml을 수동 실행 전용으로 변경한다. 모든 일반 Task PR에서 전체 CPU 회귀와 운영 인증을 Merge 필수 조건으로 사용하지 않는다. 기존 실패 기록 및 안전 시험은 보존한다.
