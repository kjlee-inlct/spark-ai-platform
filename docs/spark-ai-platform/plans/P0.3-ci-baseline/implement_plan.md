# P0.3 — CI and CPU baseline

Status: DONE (산출물 수용; PR 통합은 원격 확인). Dependencies: P0.2. Scope: SOURCE_ONLY unless separate approval.

## Goal
Reproduce inherited CPU baseline and assess CI side effects.

## Read first
Read docs/TESTING.md, tools/ci-local.sh and all .github/workflows.

## Implementation checklist
- [x] 소스 분석 체크포인트 (SA-08): CI 및 CPU 시험 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: Workflow, 시험 진입점 및 부작용.
- [x] Inventory CI jobs, triggers, dependencies, external writes and credentials.
- [x] Determine isolated arm64/x86 test capability; inspect runner before use.
- [x] Run safe static/CPU gates with exact commands and capture exit/status; document skipped architecture-specific tests.
- [x] Investigate reproducible failures, separate inherited from new; do not weaken tests to pass.
- [x] Record baseline and CI run URLs or NOT_RUN with blocker.

- [x] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
audits/CI-BASELINE.md; sanitized test evidence.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
No tests run. develop push does not trigger inherited ci.yml.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

GOV-01의 CI 변경 이후 최신 정책에 따라 전체 회귀 기준선을 검증한다. 문서 PR의 경량 PASS는 전체 기준선 PASS가 아니다.

전체 CPU 회귀는 독립 검증 업무이며 일반 Task PR Merge의 선행 필수 시험이 아니다. 실행하지 못한 결과는 NOT_RUN/BLOCKED로 기록한다. 실제 변경 관련 시험은 유지한다.

2026-12-11: P0.3 재개 위치 설정. GOV-02 PR #4 MERGED 9465969348eae9dc63ae82651023d92e0bc30430, PR CI 48765786749 SUCCESS. 기존 PR #3 비강제 동기화; P0.2 종료 내용은 develop 기준선에 이미 포함되어 이 PR에서 수정하지 않는다. 실제 분석 및 시험 미착수.

2026-12-11: SA-08 시험 전 소스 분석 완료 (9개 파일, 입력 cc0bc3656f3b8845d72324db4a19c9f4d568b9c3). [상세 분석](../../audits/source-analysis/SA-08-BENCH-TEST-CI.md). 다음 첫 미완료: CI job/trigger/dependency/외부 쓰기/자격증명 인벤토리. 신규 CPU 시험 NOT_RUN.

2026-12-11: CI 인벤토리 4 workflow / 12 job 완료. [CI-BASELINE](../../audits/CI-BASELINE.md). 다음 첫 미완료: 격리 arm64/x86 시험 환경 확인. 신규 CPU 시험 NOT_RUN.

2026-12-11: 체크리스트 3 진행 중. 로컬 x86 환경 실측 및 DNS 차단 확인. PR 전용 x86/arm 환경 probe 추가, 결과 확인 전 체크하지 않는다. 다음은 해당 probe CI 결과 확인.

2026-12-11: x86/arm hosted 환경 확인 완료 PASS_WITH_LIMITATIONS, run 48775073387, merge-ref tree 일치. network namespace rc=1 양쪽. 다음 첫 미완료: 안전한 정적/CPU 시험 선별 및 실행. 전체 CPU NOT_RUN.

2026-12-11: 단계 4 진행 중. YaRN/KV 합성 fixture 2개 및 대상 소스 검토 완료. 기존 x86/arm probe 뒤에 선별 AST/CPU 시험 실행 경로 추가. 신규 CI 결과 확인 전 체크하지 않는다. SA08-F05는 단계 5에서 재현/분류 후보.

2026-12-11: 단계 4 완료 PASS_WITH_LIMITATIONS. run 48780755008 양쪽 AST 6/6, YaRN script 성공, KV 15/15, 실제 tree 일치. 전체 회귀 및 architecture-specific 시험 제외. 다음 첫 미완료: 실패/기존 결함 분석, SA08-F05 재현.

2026-12-11: 단계 5 진행 중. Alzeo 원본/develop/head의 YaRN/KV blob 동일 확인, SA08-F05 합성 fixture 재현 및 KV 대조군 구현. 실제 CI 로그 확인 전 체크하지 않는다.

2026-12-11: 단계 5 완료. run 48792252717 양쪽 SA08-F05 재현, 원본 동일 blob 확인, INHERITED_DEFECT_REPRODUCED / safety FAIL, KV 대조군 PASS. 제품 수정 없음, P0.4/P1 후속 후보. 다음 첫 미완료: 기준선 및 CI 근거 기록.

2026-12-11: 단계 6 완료. CI-BASELINE.md에 누적 9개 CI run 및 최신 policy/양쪽 CPU/결함 재현 근거, 미실행 사유, 변경 범위 정리. 다음 첫 미완료: 소스 분석 마감 및 통합 인덱스 갱신. P0.3 종료 문서는 동일 PR #3에서 처리.

2026-12-11: 단계 7 완료, 7/7. 입력 13dd02721552ff40b9c28d1afdd3c6c4c9316a77, run 48797154849 SUCCESS. SA-08 P0.3 범위 REVIEWED, 전체 CPU NOT_RUN, SA08-F05 OPEN. 동일 PR #3 종료 문서 반영. 최종 head CI 및 diff 검토 후 통합; 다음 P0.4는 통합 확인 후 시작.
