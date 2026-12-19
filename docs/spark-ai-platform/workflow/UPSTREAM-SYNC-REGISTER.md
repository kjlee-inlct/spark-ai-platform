# 외부 원본 갱신 추적 등록부

상태 ACTIVE / SOURCE_ONLY, P0.8-6 부분 J. 입력 35e35aa55241a2ed9956b840d5752928d7c9e24a, PR #9, platform-ci 49934070616 SUCCESS. [원본 정책](../UPSTREAM-POLICY.md), [갱신 경계](../plans/P0.8-phase-closure/SOURCE-SYNC-BOUNDARIES.md), [보존 현황](UPSTREAM-ARCHIVE-STATUS.md), [전체 원본 추적](../plans/P0.8-phase-closure/SOURCE-TRACE-INDEX.md). 원본의 새 관측, 비교 구간 검토 및 실제 채택은 별개이며, 이 등록부는 권리 승인/전체 원본 감사/포팅 완료 증거가 아니다.

## 고정 기준과 이번 원격 관측

2026-12-17 KST, GitHub branches/main GET 읽기 전용. 이전 [단계 1 관측](../audits/P0.8-BASELINE-ACCEPTANCE.md) 및 [보존 상태](UPSTREAM-ARCHIVE-STATUS.md)의 고정 기록은 변경하지 않는다.

| 연구 ID / repo / ref | 초기 비교 pin | 이번 관측 | 검토 경계 | 실제 채택 |
|---|---|---|---|---|
| R-01 [Alzeo](https://github.com/hasso5703/alzeo), refs/heads/main | 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 | 403c88ea909ef70b83cfe1df20039c2a40acfd0b, 이전 관측과 동일 | 비교 pin→관측 SHA 14 commits/24 paths 정적 변경 검토; 전체 과거 구간 UNKNOWN | 신규 NONE; 계승 d4d82c196e378133670f1c8825537845974c0ce5 유지 |
| R-02 [Studio](https://github.com/TheAwaken1/Spark-Studio), refs/heads/main | 6062680394b43e487a175c55c877350929fad2b6 | 6062680394b43e487a175c55c877350929fad2b6, 이전 관측과 동일 | 고정 선택 파일/분석만, 전체 이력/채택 경계 UNKNOWN | NONE |
| R-03 [Orchestration](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama), refs/heads/main | eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd | HTTP 404, UNKNOWN; 이전 관측 pin 보존 | 이전 선택 파일/역사적 감사만, 현재 ref/전체 검토 UNKNOWN | NONE / G7 및 B02 제한 |

R-01/R-02는 이번 읽기 결과에서 직전 관측과 같은 ref다. R-03의 404는 삭제·비공개 전환·변경 없음 중 어느 것도 입증하지 않는다. 원본 담당자/운영자가 접근 및 보호 SHA를 확보할 때 다시 비교한다. private mirror 3/3 및 보호 ref 4/4는 기존 확인 사실, 이번 mirror 재조회 또는 독립 복원 인증 아님. R-01/02 사용자 로컬 restore PASS 보고, R-03 후속 복원 UNKNOWN. ACL, 보호 ruleset, 전체 Git 객체/LFS/submodule, 독립 복구 매체/retention은 운영자 확인 전 UNKNOWN; 임의 prune/삭제/force 금지. 공개 문서에는 비공개 locator 및 권리 원문을 기록하지 않는다.

## 비교 구간과 표기

- 계승 대응(-6 SOURCE-REFERENCES): A=d4d82c196e378133670f1c8825537845974c0ce5, B=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, D=개별 입력 project SHA. SAME_BLOB은 지정 path/blob만 증명한다.
- 변경 연구(-2): A=56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, B=403c88ea909ef70b83cfe1df20039c2a40acfd0b, D=9963e0a911d75d4b1a7009fbd6a18160b69770ca. [A: 3-way 24 경로](../audits/P0.8-CONSISTENCY-REVIEW-A.md), [B: 14 commit/24 patch](../audits/P0.8-CONSISTENCY-REVIEW-B.md), [분류](../audits/P0.8-BLOCKER-DISPOSITION.md). 같은 A/B 기호가 다른 비교 구간에 쓰이므로 반드시 full SHA와 문서 범위를 함께 해석한다. 두 구간을 합쳐 최신 upstream을 전수 검토했다고 판단하지 않는다.

## 보류/차단 backlog

등록 키: 연구 ID + canonical repo + ref + full observed commit SHA + candidate ID(필요 시 path/blob). 아래 다섯 행은 R-01/main/403c88ea909ef70b83cfe1df20039c2a40acfd0b 공통, 이전 24-path patch 원문을 그대로 참조한다. 후보 ID R01-DELTA와 권리 R01~R09는 별도 namespace다. 전부 신규 포팅/PR/merge/채택 시험 NOT_RUN.

| 후보 | 판정 | 기존 해소 책임/검증 | 재검토 조건 |
|---|---|---|---|
| R01-DELTA-01 | ADAPT / 보류 | P1.3/P3.1/3.2/P7.2/7.3/7.4; P08-C02, G1/G6 | 표시 fallback과 실제 identity 분리, unknown dispatch 차단 |
| R01-DELTA-02 | ADAPT / 보류 | P1.3 관측, P3.1/3.2/P8.1/8.2; P08-C03, G1/G6 | missing/empty/damaged note와 pending/restore 증거, 원 설치 변경 보호 |
| R01-DELTA-03 | BLOCKED | P6.2/P7.1~3/P8.1/8.4; P08-C04, G1/G2/G6/G8/B08 | 기존 OpenCode 2.4.3 유지; 2.5.1 정확 source/binary 및 arm64/x64 digest, SBOM/권리, 권한/egress/회귀/rollback 승인 |
| R01-DELTA-04 | ADAPT / 보류 | P4.1/4.5/P6.5/P8.4; G1/G6 | bounded log wait와 실제 cancel/close/release assertion 분리, 기존 CI 정책 보존 |
| R01-DELTA-05 | ADAPT / 원본 raw rewrite BLOCKED | P1.2/P4.1/4.2/4.5; P08-C01 G1/G2/G6 | 구조화 text-only 변환과 opaque field 보호, target capability/generation 및 부정/회귀 |
| R-02 선택 검토 잔여 | DEFER / 전체 경계 UNKNOWN | P1/P2/P5~P8 해당 기능, R04/R05/R06/R07/R08 등 정확 원 권리 | 관련 child 착수 전 delta/source/rights, UI/vendor/data 별도; 실제 복사 미승인 |
| R-03 ref/rights/restore | BLOCKED (채택), UNKNOWN (현재 관측/복원) | P2/P3/P5, R09/B02/G7; 운영자와 해당 child | 고정 source 접근 및 권리 원문/권리자/제3자 범위, 필요한 독립 보존·복원 증거; 독립 구현과 분리 |

[전역 정합성](../audits/P0.8-GLOBAL-TRACE-REVIEW.md) 및 [기존 위험/권리 이관](../audits/P0.8-RISK-RIGHTS-HANDOFF.md)으로 기능/SA/계약/시험 추적을 연결한다. 역사적 분기 claude/epic-mccarthy-evpuhg REVIEW_ONLY 및 feat/platform-doctor CONDITIONAL_REUSE는 [권리 원문](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)에 따라 유지, 전체 merge 금지.

## 후속 갱신 및 Port Mapping

새 관측마다 repo/ref, 관측 시간 및 결과, old/new SHA, ancestry/compare 범위, 변경별 exact source/path/blob/줄 또는 patch, F/SA/계약/시험/권리, 판정 및 근거, 책임/보류/재검토 조건, 실제 대상 path/commit 및 검증/rollback을 기록한다. 관측 SHA를 검토 경계나 채택 SHA로 자동 이동시키지 않는다. 승인된 실제 포팅 시에만 PR/merge SHA 및 exact CI/시험/검토/권리 결과 추가; 현재 모든 신규 포팅 결과 NONE/NOT_RUN. 변경 또는 실패 시 기존 정책과 활성 Task 보호, 별도 승인된 sync PR 및 non-force correction/revert. 장비 설치/재시작/삭제/릴리스는 P8/P9 별도 승인. -7에서 정상/신규/이력 변경/404/충돌/CI 실패 및 대화 없는 재개를 문서 검증한다.

## 2026-12-17 P0.8-7 D 관측 갱신
입력 181af398fe3b4535d2d0c6e1a6bdcfc4b38c3a78 / CI 50007202557 SUCCESS. GitHub main commit 조회: R-01 403c88ea909ef70b83cfe1df20039c2a40acfd0b 및 R-02 6062680394b43e487a175c55c877350929fad2b6 이전 관측과 동일, R-03 HTTP 404 UNKNOWN. 관측/검토/채택 경계 불변, 포팅 NONE, 기존 5 후보 및 권리/보존 제한 유지. 실제 private mirror/Bundle/전체 객체 재검증 NOT_RUN. [D 시나리오](../plans/P0.8-phase-closure/AUTONOMOUS-SCENARIO-VERIFICATION.md).

## 2026-12-18 5R-1A 신규 관측
R-01 main 9255180436e10c7d47d8da339d9e6f0e18f6e9c7 (직전 관측 403c88ea909ef70b83cfe1df20039c2a40acfd0b, ahead 8/behind 0, 131 paths). 실제 latest lane_registry 23/30 및 ds4 신규. [신규 delta 인벤토리·부분 영향](../plans/P1-core/P1.2-engine-contract/UPSTREAM-DELTA-2026-12-18.md). 관측 SHA만 갱신; 기존 전체 검토/채택·계승 기준선 및 과거 5 후보는 유지. 새 변경 전체 상세 분류·권리/보존/복원 검증 TODO, 신규 채택 DEFER/NONE, 실제 포팅 NOT_RUN. R-02 6062680394b43e487a175c55c877350929fad2b6 동일, R-03 404 UNKNOWN/B02/G7. 기존 archive 상태는 이전 관측 기준, 새 SHA 보존 미확인.

## 2026-12-19 P1.3 착수 관측
R-01 main 29a2c976035821a37375cc1d2d5e3a07f80fcca8, 직전 9255180436e10c7d47d8da339d9e6f0e18f6e9c7 대비 ahead 1/behind 0, README.md +10/-0, blob 73bc2ec6ca23d02233aff442901984c0d57cc62b L83~91 (차기 모델 계획만), [비교](https://github.com/hasso5703/alzeo/compare/9255180436e10c7d47d8da339d9e6f0e18f6e9c7...29a2c976035821a37375cc1d2d5e3a07f80fcca8). 현재 계승 22/29, latest upstream 23/30 (ds4 별도 DEFER), 기존 22 declaration values exact. F01/F03 실기·기능 확장 미확인/채택 NONE; 해당 모델 구현·source·권리·보존 근거 있을 때 이후 재검토. 기존 포팅·검토 경계 및 계승 pin 불변. R-02 6062680394b43e487a175c55c877350929fad2b6 동일, R-03 main 404 UNKNOWN/G7/B02. [P1.3 착수](../plans/P1-core/P1.3-lane-adapters/START-READINESS.md).

## 2026-12-19 P1.3 체크 3 마감 관측
R-01 main `618a673d9d60d4e78f249e460c22c5ac70603c4a` (직전 `29a2c976035821a37375cc1d2d5e3a07f80fcca8`, ahead 1/behind 0, README.md +26/-2, blob `8e46eccb023561ee9330b074727b22bca3c51a15` L85~115, [비교](https://github.com/hasso5703/alzeo/compare/29a2c976035821a37375cc1d2d5e3a07f80fcca8...618a673d9d60d4e78f249e460c22c5ac70603c4a)). README 계획/조사 추가: Granite Docling V2 OCR(개발 중), GLM-5.3-Flash(계획), LFM3-Audio-2B(조사); 사용자별 auth/role/session, release 변경 표시, one-click update, lane별 boot, 2 Spark split, LoRA, 음성 agent, Podman/quadlet, GB10 optimizer, 기여 kit, roadmap, community matrix. F01/F03 및 P3/P4/P5/P6/P7/P8 관련 향후 재평가 후보(DEFER); 코드 변경 0, 신규 기능/안전/실기/권리 증거 아님. 현재 계승 22/29, ds4 별도 DEFER, 기존 구현 범위/검토/채택 pin 불변. R-02 `6062680394b43e487a175c55c877350929fad2b6` 동일, R-03 main 404 UNKNOWN/G7/B02. 실제 포팅 NONE, 신규 보존/복원 UNKNOWN/NOT_RUN. 관련 기능 구현 및 권리·보존 근거 시 재평가; 현재 P1.3 체크 4 승인 범위를 변경하지 않는다.

## 2026-12-19 P1.3 체크 4 제출 직전 관측
새 R-01 main `37081f5b4265170dd3fa0aa1a47d9a1c8ec49090` (직전 `618a673d9d60d4e78f249e460c22c5ac70603c4a`, ahead 3/behind 0, README.md +19/-7, docs/img/nano-engine{-still}.svg·nano-kernels{-still}.svg 신규 4개; 제품 코드 변경 0), [비교](https://github.com/hasso5703/alzeo/compare/618a673d9d60d4e78f249e460c22c5ac70603c4a...37081f5b4265170dd3fa0aa1a47d9a1c8ec49090). README blob 82af21b1234a0e8e9ceb267793debc784c222607 L82~107에 Mistral 5 Nano GB10 전용 엔진 작업 중/아직 lane 아님, 원본 정밀도 유지 및 reference 한 stream MTP depth 2에서 greedy 44.1 vs 29.4 tokens/s, temperature 1 sampling 41.8 vs 27.9라는 주장(UPSTREAM_REPORTED, project 실제 검증 아님), Nemotron-Labs Cascade 3 lane 계획 추가. 별도 F01/F03/엔진·format 확장 및 P6 관련 향후 재평가 DEFER, 실제 채택/권리/보존/포팅 NONE/UNKNOWN/NOT_RUN. R-02 동일, R-03 404 UNKNOWN/G7/B02. 현재 P1.3 소스 구현 기준 및 22/29/8 불변.

## 2026-12-19 P1.4 체크 6 / P2 재평가 읽기 전용 관측
R-01 main 비교 기준 `37081f5b4265170dd3fa0aa1a47d9a1c8ec49090` identical, R-02 main `6062680394b43e487a175c55c877350929fad2b6` identical, R-03 compare 404 UNKNOWN/G7/B02(삭제 또는 갱신 없음으로 해석 금지). 신규 변경/채택 없음; 기존 ds4/nano DEFER, rights/G1~8 유지. Mirror/복원/포팅 실행 없음. [근거](../plans/P2-resources/P1-TO-P2-READINESS.md).
