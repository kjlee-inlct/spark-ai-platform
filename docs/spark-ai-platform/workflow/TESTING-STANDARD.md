# 시험 규약

L0 문서: platform-ci 문서·Task·링크·대소문자 경로 검사. L1 정적: 변경 Python AST, Shell syntax, JSON parse 및 기존 전체 CI의 정적 검사. L2 단위: 기능별 정상/오류 시험. L3 통합: 경합, 복구, 보안, 호환성. L4 전체 회귀: 기존 ci.yml 및 isolated CPU/Fake 테스트, 별도 Phase 수용 계획에 따라 실행하며 일반 PR Merge의 필수 요소가 아니다. L5 실제 GB10: 별도 승인, 사전 환경 확인. L6 Release: 설치, 복구, 안정성, 라이선스 및 운영 수용.

검증 기록은 SHA, 명령, 환경, 종료 코드, 결과, 제외 이유를 포함한다. 신규 기능의 관련 시험 명세와 해당 산출물을 구현과 함께 작성한다. P1~P8의 실제 실행은 최소 핵심 관련 단위·좁은 계약 및 변경 관련 필수 안전/보안 검증, 상세 variant/광범위 통합/전체 회귀·실기는 P9로 이관한다. 현재 자동화는 L0/L1 일부 및 전체 회귀 경로이며 세부 모듈별 선택 실행기는 아직 구현하지 않았다. 네트워크/운영 자원을 사용하지 않는 격리 시험을 우선한다.

[구현 우선 및 P9 집중 검증 정책](IMPLEMENTATION-VALIDATION-POLICY.md) (2026-12-16)이 기존 시험 시점을 구체화한다. 기존 L0~L6 정의/합격 조건과 필수 platform-ci 유지. 테스트 수/FAIL/NOT_RUN/이관 이유 및 목적지 기록, P9 전체 실행 시 exact identity와 원 조건 대조.

## 기존 시험 자산 우선 (2026-12-18)
[원본 계승 판단](AUTONOMOUS-DEVELOPMENT.md)에 따라 Alzeo 기존 관련 test/fixture/benchmark와 실패·회귀 조건을 확인해 안전한 재사용·확장 또는 최소 신규 시험을 선택한다. 기존 동작·신규 차이·실제 연결·격리/timeout/no-effect 구분. 기존 시험 삭제·완화 및 합성 PASS로 원본 기능 인증 금지. 필수 검사/P9 실행 정책 불변.

2026-12-20: [중간 운용 호환성 불변조건](REFERENCE-REUSE-STANDARD.md)에 따라 변경 영향 기존 installer/Lane/전환·실행·Proxy/client/Cockpit/config/data 경로의 관련 회귀를 기존 시험 우선으로 선정한다. 미완성 확장 제외 상태에서도 기존 경로가 동작하도록 변경 관련 negative/equivalence·호환 검토를 포함한다. 문서 전용은 소스 비변경 확인 및 문서 CI; 실제 GB10/전체 회귀/P9 이관 정책 불변.
