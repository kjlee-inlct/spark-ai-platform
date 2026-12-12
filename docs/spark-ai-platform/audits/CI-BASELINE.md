# P0.3 CI 및 CPU 기준선 감사

상태: DONE / SOURCE_ONLY (P0.3 수용 범위), 선별 PASS_WITH_LIMITATIONS, 전체 CPU NOT_RUN, 운영 NOT_CERTIFIED. [SA-08](source-analysis/SA-08-BENCH-TEST-CI.md) | [CI 정책](../workflow/CI-POLICY.md) | [계획](../plans/P0.3-ci-baseline/implement_plan.md).

## 상세 근거 인덱스
분할 입력 commit 4ec329f4c8974e29d71d5352d8927adcb152a6d5, 원본 blob 6bc9a0ecad6f1e174fb0859f7b27a7f782a23761. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/4ec329f4c8974e29d71d5352d8927adcb152a6d5/docs/spark-ai-platform/audits/CI-BASELINE.md). 기존 672줄 원문을 주제별 연속 구간으로 보존하고 재결합 EXACT 확인. 원래 대표 경로와 상대 링크 위치 유지.

| 상세 문서 | 원래 줄 | bytes |
|---|---|---:|
| [Workflow 및 Job 실행 계약](CI-BASELINE-01-WORKFLOW-INVENTORY.md) | 1–50 | 6814 |
| [격리 환경 및 Runner 실측](CI-BASELINE-02-RUNNER-ISOLATION.md) | 51–149 | 5092 |
| [선별 정적·CPU 시험](CI-BASELINE-03-SELECTED-CPU.md) | 150–339 | 7953 |
| [SA08-F05 기존 결함 재현](CI-BASELINE-04-DEFECT-REPRODUCTION.md) | 340–633 | 12665 |
| [기준선 수용 및 후속 수정](CI-BASELINE-05-ACCEPTANCE-FOLLOWUP.md) | 634–672 | 6390 |

## 기준선 및 후속 판정
## 단계 6 — 기준선 검증 근거 확정
입력 15408a0f552a1b4903f7d5a47543344757d971b4; develop 9465969348eae9dc63ae82651023d92e0bc30430. [platform-ci 48792987815](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48792987815) SUCCESS. 실제 merge ref b6fb3779233781954d2073504c3901d9a8c55259의 두 부모 및 tree 483755be96821c4396132a08680390c046ea57e5 일치 확인. 양쪽 job 로그와 policy 로그를 직접 조회했다.
| Gate | 근거 | 판정 |
|---|---|---|
| 필수 policy | job 150010659985: 정책 6, layout 8, inventory 5 tests OK, 변경 경로 검사 대상 15 | PASS |
| 환경 | x86 150010660257 / arm 150010660563: hosted, arch 일치, namespace rc=1 | PASS_WITH_LIMITATIONS |
| 선별 정적/CPU | 같은 job: AST 6/6, YaRN script rc=0/marker, KV 15/15 rc=0 각각 | PASS |
| SA08-F05 | 같은 job: YaRN rc=0 safety FAIL, KV rc=1 safety PASS, 양쪽 observation_matched true, 원본 blob 일치 | INHERITED_DEFECT_REPRODUCED / OPEN |
| P0.2 history-evidence | 150010662138 | SKIPPED_BY_POLICY |
| 전체 static/suite/single/coverage/coverage-cockpit/cockpit/fuzz/checks | ci.yml 수동 미실행; namespace 미수용, 일부 의존성 부재 및 외부 설치/접촉 경로 | NOT_RUN |
| nightly one-process | 수동 미실행, 같은 제한 | NOT_RUN |
| pin-watch | 외부 token/issue/label 쓰기 | SKIPPED_BY_POLICY |
| 실제 GPU/GB10/운영 서비스 | SOURCE_ONLY, 별도 승인 및 실기 없음 | NOT_RUN / NOT_CERTIFIED |

### 누적 CI 근거 인덱스
| 입력 Head | CI Run | 확인 범위 |
|---|---|---|
| cc0bc3656f3b8845d72324db4a19c9f4d568b9c3 | [48767242138](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48767242138) | 초기 경량 |
| 92bddd5d34775dfd8919f2a2e207bb02b88c6330 | [48774334615](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48774334615) | SA-08 |
| 71897fd1cbfad48a27e38ee4edbf04d0875aab78 | [48774690076](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48774690076) | CI 인벤토리 |
| 3d600480b992d8915d9d9894941e86ddaf9597a8 | [48775073387](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48775073387) | 양쪽 환경 |
| 9dc88e588cbfa6dcf3cfcbaac3a2c317c7efad47 | [48780153988](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48780153988) | 환경 문서 후 CI |
| 5e729e082f67b75a54313ec85df879831b3df1b2 | [48780755008](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48780755008) | 선별 CPU |
| 8ca0d6bf957a91dad4407e4257d141694d9926e9 | [48789609872](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48789609872) | CPU 문서 후 CI |
| db2bff93cd1f16467b0dbb9f0c915945f65b02bc | [48792252717](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48792252717) | 결함 재현 |
| 15408a0f552a1b4903f7d5a47543344757d971b4 | [48792987815](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48792987815) | 재현 문서 후 재검증 |

### 변경 범위 및 판정
develop 대비 15개 변경 경로: workflow 1, 신규 P0.3 도구 3, 문서 11(기존 task.md 포함). runtime 및 기존 시험 소스 변경 없음. 기존 baseline의 결함을 수정한 것이 아니며 기존 회귀 조건 완화 없음. 신규 관측기의 성공은 제품 안전 FAIL을 숨기지 않는다. SA08-F01 문서 안내 반영, F02/F03 선별 실행 제한, F04/F05 후속 P0.4 감사 후보(F05 P1 설계 후보 포함). 전체 CPU 기준선은 NOT_RUN; 선별 기준선은 PASS_WITH_LIMITATIONS. P0.3 체크리스트 6의 근거 기록 완료, 마지막 분석 마감 및 동일 PR 종료 문서/최종 CI는 아직 미완료. 이 기록은 입력 head에 대한 것이며 신규 문서 커밋의 CI를 선행 주장하지 않는다.

## 단계 7 — P0.3 소스 분석 마감
입력 13dd02721552ff40b9c28d1afdd3c6c4c9316a77; [platform-ci 48797154849](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48797154849) SUCCESS. policy 150025230987 SUCCESS; x86 150025231419 및 arm 150025231468 SUCCESS; history-evidence 150025233220 SKIPPED. 양쪽 로그에서 checkout 0da36374c806cb461eb6217c2964ac2da5b79741, AST rc=0, YaRN script rc=0, KV 15/15 rc=0, YaRN 안전 FAIL 및 KV 대조군 PASS 재확인. merge ref 부모 및 tree 806863eefe0fe69e8e57274771006a51af4115f4 일치.
P0.3 범위의 분석/선별 시험/기존 결함 분류/근거 기록 완료. SA-08의 P0.3 범위 REVIEWED; Benchmark(P6) 및 전체 suite 내부 감사 미완료. 신규 도구 3개와 PR 전용 matrix는 P0.3 증거 재현용이며 일반 PR에서 실행되지 않는다. 고정 blob 관측기는 후속 제품 수정에 일반 회귀 gate로 전용하지 않는다. SA08-F04/F05를 P0.4 위험 감사 후보로 전달하며 F05의 fail-closed 개선은 P1 설계 후보; OPEN 및 안전 FAIL 보존. 기존 분석/실패/수용 조건 유지.
최종 산출물 판정 DONE / 선별 PASS_WITH_LIMITATIONS; 전체 CPU NOT_RUN, 운영 NOT_CERTIFIED. 동일 PR #3 종료 문서에 7/7 반영, 실제 통합은 최종 head 필수 CI와 diff 검토 후에만 수행한다. 아직 발생하지 않은 merge 결과는 주장하지 않는다.

## 2026-12-12 — SA08-F05 후속 수정 수용 (P0.4)
검증 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d, source blob 5cf69ab73be203f749b240ba771693628beb6dd4, test blob 746a507bf7d39e11fb73110a0ce5144a23a845b1. platform-ci run 48921488203 / policy job 150461532851 SUCCESS. 로그: SA08-F05: 15 refusal cases, valid ref and omitted revision OK; test_patch_yarn: OK; KV 15 tests OK. 정책/구조/링크/고정 인벤토리 828개 및 변경 문법 검사 성공. 이전 P0.3 원본 재현 FAIL 보존. 현재 결함 범위 CLOSED / SOURCE_ONLY PASS (hosted x86_64); 수정 후 ARM64, 전체 회귀 및 운영 검증 NOT_RUN. 일반 경로 신뢰/동시 변경/실제 운영 cache는 별도 검토. PR #5 Draft, develop 미통합.
P0.3 기준선의 FAIL은 변경하지 않는다. 현재 수정 결과는 별도 검증 head의 결과다.

위 절은 탐색용 발췌이다. 원문은 05 상세 파일에도 그대로 보존되어 있다. P0.3 당시 SA08-F05 FAIL/OPEN 및 후속 P0.4 CLOSED / SOURCE_ONLY PASS는 별도 결과이며 이전 실패를 변경하지 않는다. PR #5 실제 통합은 develop 5c5bfa09c519ea8690ab0dab507be0e5300f8426, CI 49001461437 SUCCESS. 수정 후 ARM64/전체 CPU/운영은 이 감사로 인증하지 않는다. 문서 구조만 변경.
