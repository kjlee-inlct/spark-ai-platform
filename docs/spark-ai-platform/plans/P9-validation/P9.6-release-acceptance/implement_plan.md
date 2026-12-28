# P9.6 — 최종 검증 및 릴리스 수용

상태 TODO / P0.8-5.9 부분 F 계획. 입력 e8808cf0ccf2a5084af19059b6810781b9f2c32f, PR #9 Draft, platform-ci 49899872799 SUCCESS(policy SUCCESS, 선택 job 2개 SKIPPED). 실제 선행 P9.5 해당 범위 수용, develop 통합 CI 및 READY. 예약 branch docs/p9.6-release-acceptance, base develop, PR [P9.6] docs: 최종 검증 및 릴리스 수용. SOURCE_ONLY 계획; 실제 검증/릴리스/배포 NOT_RUN.

## 1. 목표 및 책임
[상위](../implement_plan.md), [P9.1 등록부](../P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md), [P9.2 격리](../P9.2-cpu-integration/CPU-INTEGRATION-CONTRACT.md), [P9.3 실기](../P9.3-gb10-engine/GB10-EXECUTION-CONTRACT.md), [P9.4 측정](../P9.4-performance-stability/PERFORMANCE-STABILITY-CONTRACT.md), [P9.5 복구](../P9.5-install-recovery/INSTALL-RECOVERY-EXECUTION-CONTRACT.md), [P8.4 준비](../../P8-release/P8.4-release-readiness/implement_plan.md), [최종 증거 계약](FINAL-EVIDENCE-CONTRACT.md). 원 조건과 최종 후보의 실제 시험/권리/승인/복구 증거를 판정한다. Source DONE, VERIFIED, 운영 CERTIFIED, release approval 및 실제 배포는 별도 상태. P9.6 문서 merge 자체는 배포 권한이 아니다.

## 2. 고정 project source 및 분석
6개 고정 blob의 지정 줄 정적 확인. 기존 코드 관측이며 신규 기능 실제 검증 아님.
| 고정 경로 / blob | 관측 및 요구 |
|---|---|
| [.github/workflows/platform-ci.yml](https://github.com/kjlee-inlct/spark-ai-platform/blob/e8808cf0ccf2a5084af19059b6810781b9f2c32f/.github/workflows/platform-ci.yml#L1-L44) / 78383a21827adfbb80f7ff2d8d1f5092f2c0a36e | 필수 policy와 제한된 credentials, CI와 제품 인증 분리. |
| [.github/workflows/pin-watch.yml](https://github.com/kjlee-inlct/spark-ai-platform/blob/e8808cf0ccf2a5084af19059b6810781b9f2c32f/.github/workflows/pin-watch.yml#L11-L60) / 5df6ad0ffdfc216425f8e158df9962f04c228836 | 수동 trigger, 외부 조회/issue write, 별도 승인. |
| [tools/platform_ci.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/e8808cf0ccf2a5084af19059b6810781b9f2c32f/tools/platform_ci.py#L1-L75) / a74bd42c07d7979cc1b7d9d1ffc0a096ee514002 | 정적 링크 및 Task 검사, 실제 기능 증명 아님. |
| [tests/test_install_records_release.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/e8808cf0ccf2a5084af19059b6810781b9f2c32f/tests/test_install_records_release.py#L1-L70) / e3f6a2bbb77fd0daaaf8c25f18cce58189820629 | installed receipt와 clone SHA 구분, 기록 실패가 legacy 성공을 막지 않음. |
| [dashboard/tests/test_cockpit_version.py](https://github.com/kjlee-inlct/spark-ai-platform/blob/e8808cf0ccf2a5084af19059b6810781b9f2c32f/dashboard/tests/test_cockpit_version.py#L1-L65) / 0c085715c5e049b3fb5f0e0f073d3f339c75259d | code-on-disk 버전과 서비스 installed release 구분. |
| [docs/spark-ai-platform/THIRD-PARTY-LICENSES.md](https://github.com/kjlee-inlct/spark-ai-platform/blob/e8808cf0ccf2a5084af19059b6810781b9f2c32f/docs/spark-ai-platform/THIRD-PARTY-LICENSES.md#L1-L23) / 7eebcd3365324e7774be99f96ffe7338685227df | 고지·권리 범위, 사용자 보고 허가와 배포 권리 구분. |
[SA-01](../../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [SA-05](../../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-08](../../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA-09](../../../audits/source-analysis/SA-09-COCKPIT-CLIENTS.md), [SA-10](../../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md), [원본 연결 요구](../../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). 실제 upstream exact repo/commit/path/blob/range 대응은 -6/-7 전수 확인; 권리·보존 미확인 범위 유지.

## 3. 실제 실행 순서
- [ ] P9.5 exact integrated candidate, P1~8 acceptance/transfer manifest, P9.1~5 actual ledgers, previous known-good, 승인 및 차단 상태 확보.
- [ ] 원 572 qualified group과 variant별 expected/route/attempt/증거 대조, FV 별도 등록. 실제 variant 수는 구현 후 확정. P9.6 명시 major route 16개 및 전체 final disposition 확인.
- [ ] 실패와 source/test/config/fixture/environment 변경의 영향 closure 분석. 수정은 소유 Task/추적 정정 PR에서, 직접·전이 영향 시험 재실행, 실제 효과 별도 승인. 최종 고정 후보에 요구되는 범위 재시험. 과거 PASS는 역사적 증거.
- [ ] immutable artifact/build/notice/rights, installed receipt, recovery/quality/hardware scope 대조. 필수 unknown 차단; optional 제외는 이유·범위·검토와 함께 명시.
- [ ] scope별 수용 보고서, 잔여 실패/위험/권리/조건, rollback/유지보수, exact head CI 및 review 기록. 통합 후 실제 develop SHA/CI 및 delta 재평가.
- [ ] 별도 release/main/tag/publish/deploy 승인 없으면 외부 효과 없음. 필수 조건 미충족 시 해당 운영 범위 NOT_CERTIFIED.
예정 logical assets: versioned candidate manifest, final variant disposition/evidence index, impact/retest map, final acceptance report, synthetic tests/contract/test_final_acceptance.py. 실제 경로/schema/selector는 Task 시작 시 기존 구현과 대조.

## 4. FV24 자체 검증 그룹 (NOT_RUN)
| ID | 조건 | 부정/차단 |
|---|---|---|
| FV-01 | 고정 후보 SHA/tree/base 및 artifact digest | mutable ref, stale SHA, mixed artifact |
| FV-02 | 원 572 복합 키 및 variant inventory | 누락/중복/orphan/RA namespace 충돌 |
| FV-03 | 원 expected assertions 및 spec revision | 합격 조건 완화, silent N/A |
| FV-04 | attempt/target/env/fixture/config hash | 서로 다른 후보·장비·환경 증거 혼합 |
| FV-05 | expected/collected/executed/count/rc/assertions | empty/timeout/skip/rc-only PASS |
| FV-06 | 변경의 직접·전이 영향 분석 및 재시험 | 불명확 영향/오래된 증거 |
| FV-07 | 실패·수정·재실행 이력 연결 | FAIL 삭제/덮어쓰기/임의 waive |
| FV-08 | exact head 필수 CI 및 통합 CI | 선택 skip과 필수 실패 혼동 |
| FV-09 | P9.1~2 전체 applicable 시험 증거 | 계획/소스 수용의 실제 시험 승격 |
| FV-10 | P9.3 실제 GB10/engine/limits/identity | fake/health-only/미승인 결과 |
| FV-11 | P9.4 workload/quality/성능/안정성 | 비교 불가·추정치·미확정 threshold |
| FV-12 | P9.5 설치/backup/restore/recovery | clone!=installed, backup!=restore |
| FV-13 | 승인 identity/effect/limit/expiry | 이전 승인 재사용/범위 확대 |
| FV-14 | 기존 위험·신규 결함·차단 범위 | 필수 안전 결함 또는 unknown |
| FV-15 | G1~8 및 실제 component/notice/license/asset 권리 | 제3자/모델/이미지/데이터 권리 미확인 |
| FV-16 | 원본/계승 source mapping 및 독립 보존 | R-03 G7/restore UNKNOWN 자동 해제 |
| FV-17 | build recipe/toolchain/lock/재현 증거 | source hash만으로 binary 재현 주장 |
| FV-18 | 지원 matrix 및 운영 scope/제외 조건 | 미검증 환경 지원 주장 |
| FV-19 | known-good/rollback/복구/보호 resource | 복구 미검증 또는 불가 |
| FV-20 | 증거 보존·접근·해시·redaction | secret/private locator/raw data 공개 |
| FV-21 | self-review와 독립 검토 구별 | 허위 승인/충돌/정책 우회 |
| FV-22 | scope별 상태 및 residual risk/해소 조건 | 일부 PASS로 전체 CERTIFIED |
| FV-23 | 별도 release 승인 및 main/tag/publish/deploy | 미승인 외부 쓰기 |
| FV-24 | 통합 SHA/CI 재평가 및 유지보수 인계 | 미래 SHA 예측/인증 자동 연장 |
FV24는 원 572 및 이전 P9 자체 110 그룹과 별도. 전체 P9 자체 계획 그룹 134개, 실제 시험 수 아님. 예정 최소 명령 `python3 -m unittest discover -s tests/contract -p 'test_final_acceptance.py' -v` (Python 3.12, synthetic/tempdir, network/GPU/service 없음, timeout 120s); 실제 command/rc/count/hash는 구현 시 확정. P9.1~5 재시험은 원 승인된 runner/환경 및 selector/timeout 재사용. 필수 CI 및 관련 재시험 기존 정책 적용.

## 5. 수용 및 제한
[위험](../../../audits/RISK-REGISTER.md), [P8 위험 45](../../P8-release/P8-RISK-TRACE.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [검증](../../../workflow/VERIFICATION-GATES.md), [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md). 기존 위험 88/후보 24/G1~8, B01/B03/B08, R-03 G7/restore UNKNOWN 유지. All applicable mandatory evidence on final exact candidate; no unresolved mandatory failure or unknown rights for claimed scope. BLOCKED/FAIL/NOT_RUN 구분; 제외 범위를 VERIFIED로 홍보 금지. 별도 release approval 필요. P9 종료 후 유지보수 및 source sync 계획 재평가; owned non-force Git correction only. 실제 P9.6 TODO.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B4 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B4-P9-VALIDATION.md): 현재 workflow delta(Recipe/Engine/cross contract 3 steps)와 original pins preserved. Exact candidate/evidence/CI/rights, all 572 plus 134 own groups + supplements final dispositions, no false PASS/waiver/unchecked self SHA. FV24, actual final and separate main/tag/deploy approval. 실제 TODO, 선행·원 체크박스·수용 조건 불변.

## Phase 융합 수용 직접 연결 (GOV-04)
기존 마지막 종료 평가 체크에 [필수 융합 수용](../../../workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다. 당초 due 요구별 원본/참조 소스·실제 제품 caller·권리/검증·차이와 9축 누적 판정, 미달의 책임·해소 조건을 기존 종료 기록에 추가한다. 해당 Phase의 기존 계획·체크·시험 ID 및 P9/별도 승인 유지. 원래 후속 Phase 요구는 NOT_DUE로 구분하며 일반 Task Merge와 융합 PASS를 분리한다. 이 문서 연결 자체로 실제 수용/READY 아님.
