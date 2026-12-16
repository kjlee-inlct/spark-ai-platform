# P8 — 원본 코드 및 원본 분석 근거

P0.8-6 부분 H / 입력 a73e09fdea15e96b9cc5c6c6bc26e2881d4be9d9, CI 49929294381 SUCCESS. [상위 계획](implement_plan.md), [전수 기준](../P0.8-phase-closure/FINAL-EVALUATION-AND-SOURCE-LINKS.md). F01/F11/F12, IN28+BR28+HW20+RA18=94 그룹. 실제 설치·복구·시험 NOT_RUN.

## R-01 계승/비교
A=d4d82c196e378133670f1c8825537845974c0ce5, B=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D=a73e09fdea15e96b9cc5c6c6bc26e2881d4be9d9. 세 비절단 tree 대조: 19개 계승 A=D SAME_BLOB, B 12 동일/7 변경(get.sh, install.sh, uninstall.sh, dashboard/install-dashboard.sh, dashboard/install-agent.sh, lanes/vllm-lane.sh, tools/check-pins.sh). 별도 프로젝트 4경로: pin-watch/layout ADAPT, platform-ci 및 고지 PROJECT_ONLY. 변경 파일의 B 줄 대응/채택 미확정. [기존 delta](../../audits/P0.8-CONSISTENCY-REVIEW-B.md), [갱신 경계](../P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md). Child별 고정 원본 링크와 blob 및 요구를 아래에 연결; 기존 -5.8 본문 근거 재사용.

- [P8.1 원본·분석](P8.1-installer/SOURCE-REFERENCES.md) — IN28
- [P8.2 원본·분석](P8.2-backup-recovery/SOURCE-REFERENCES.md) — BR28
- [P8.3 원본·분석](P8.3-hardware-acceptance/SOURCE-REFERENCES.md) — HW20
- [P8.4 원본·분석](P8.4-release-readiness/SOURCE-REFERENCES.md) — RA18

## R-02 직접 조회 및 R-03 제한
- [install.sh](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/install.sh#L1-L75) / `497ed734a07a9b6b62f83523f514be86d2bced10`: profile, non-interactive default, prereq 관측. 기본 응답은 승인 아님.
- [doctor.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/doctor.py#L1-L85) / `153ffa341b0bfc8ab6ee76fb391c364ce7261ada`: probe 오류/timeout, version 결과 및 제한; UNKNOWN과 실제 정상 구분.
- [recovery.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recovery.py#L1-L95) / `1cef4272cabe854cbb494272448a587ec3d10f4c`: prefix 및 in-memory/DB, 조회 오류를 빈 목록으로 처리하는 경계; exact owner/positive observation/별도 승인 필요.

[F01/F11/F12](../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [R-01](../../research/repositories/ALZEO-ANALYSIS.md), [R-02](../../research/repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../../research/repositories/ORCHESTRATION-STACK-ANALYSIS.md), [권리 G1~8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../audits/P0.8-BLOCKER-DISPOSITION.md), [보존](../../workflow/UPSTREAM-ARCHIVE-STATUS.md). F01/F11/F12 후보 R01/R03/R04/R08/I01/I02/D02/D05/B01/B03/B08; B01/B03/B08 BLOCKED, G1/G2/G3/G4/G5/G6/G8 유지, R-03 G7/restore UNKNOWN. R-02 REFERENCE/조건부, 직접 복사·채택 없음. R-03 동일 P8 설치·복구·릴리스 구현 미확인, 기존 접근 제한 유지(이번 재조회 아님), INDEPENDENT/N/A 신규 기능. P8 실제 착수 시 정확 delta/rights 및 승인 재검토.

## 분석 및 수용
[설치 감사](../../audits/INSTALLER-AUDIT.md), [SA-01](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md), [SA-02](../../audits/source-analysis/SA-02-LIFECYCLE-CLEANUP.md), [SA-05](../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md), [SA-08](../../audits/source-analysis/SA-08-BENCH-TEST-CI.md), [SA-10](../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md), [45 위험](P8-RISK-TRACE.md), [94 원 그룹/P9 이관](P8-PLAN-ACCEPTANCE.md). Source sync/release/device update 독립, read-only plan ≠ 실행 승인, manifest ≠ restore proof, exact identity/ownership and positive evidence. 원 위험 REVIEW/NOT_RUN과 기존 권리/시험 유지. LINKED_WITH_LIMITATIONS, -7 전수 검증 별도, 실제 SOURCE_VERIFIED/운영 NOT_CERTIFIED.
