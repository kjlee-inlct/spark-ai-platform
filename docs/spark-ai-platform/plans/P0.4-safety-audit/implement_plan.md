# P0.4 — Installer, ownership and security audit

Status: DONE (SOURCE_ONLY 문서 산출물; 종료 근거 포함; 실제 통합 원격 확인). Dependencies: P0.2. Scope: SOURCE_ONLY unless separate approval.

## Goal
Audit all operational mutation paths before runtime refactor.

## Read first
Read install.sh, get.sh, uninstall.sh, switch-model.sh, lanes/, systemd/, dashboard/, servers/.

## Implementation checklist
- [x] 소스 분석 체크포인트 (SA-01, SA-02, SA-04, SA-05, SA-06, SA-09): 설치·권한·보안 감사 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 소유권, 실패 처리, 외부 부작용.
- [x] Trace start/stop/restart/cleanup/download/update call paths and authority.
- [x] Inventory system paths, ports, sudoers, Docker socket, auth, CSRF and external requests.
- [x] Map ownership and bypasses; distinguish observed source from hypotheses.
- [x] Review scheduled workflows and upstream URLs; propose safe migration.
- [x] Produce risk register with severity, evidence, mitigation, acceptance owner and residual risk.

- [x] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

- [x] 최초 세 외부 저장소 상세 비교 분석 및 설계 근거 영구 보존. [연구 인덱스](../../research/README.md), R-01–R-03, C-01–C-10, D-01–D-04, 문서 규약 및 후속 계획 연결. 복원 범위 원격 검증과 CI 근거는 아래 단계 8 기록 참조.

## 최신 수용 상태 (2026-12-13)
P0.4-1 DONE (합의된 정적 분석·문서 범위, 사용자 승인); 전체 8/8. 단계 6/7 DONE (문서 범위). 종료 근거 포함; 최종 종료 문서 CI 및 실제 통합 원격 확인. 아래 종전 전체 안전 범위 게이트는 이력 및 단계 7 전체 감사 대조 기준으로 보존하며 단계 1의 체크 여부는 최신 수용 정정을 따른다. 미확인 경계는 검토 완료로 간주하지 않는다.

## P0.4 필수 분석 마감 게이트
사용자 지시: SA-01/02는 P0.4에서 전체 소스 감사 범위를 마감하고, SA-04/05/06/09는 P0.4 관련 안전 경계 전체를 마감한다. 기존 대표 근거와 단계 2~4 수용 기록은 보존하되 단계 1을 보완 OPEN으로 되돌린다(현재 3/7, 이전 4/7은 역사적 범위 수용). 단계 5 부분 결과도 보존. 후속 P2~P8 구현/실기 및 별도 승인과 소스 감사 종료를 혼동하지 않는다.
[파트별 필수 마감 범위 및 누락 후보](../../audits/source-analysis/README.md)를 단계 1 재수용과 단계 7 종료에 적용한다. SA-01/02 전체, SA-04/05/06/09 P0.4 안전 범위와 SA-08 단계 5 범위의 소스 근거/분기/권한/부작용/실패/위험 및 제외 근거를 확인한다. 이후 단계에서 실제 변경이 발견되면 기존 수용도 재검토한다. 기존 체크리스트 및 이전 기록은 삭제하지 않는다.

## Deliverables
audits/RUNTIME-OWNERSHIP-AUDIT.md, INSTALLER-AUDIT.md, SECURITY-AUDIT.md, RISK-REGISTER.md.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Source-only audit; no service changes.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.

## 2026-12-12 부분 체크포인트
단계 1 미완료(0/7). SA-01/02 대표 경계의 근거를 상세 문서에 누적했다. SA-04/05/06/09 및 남은 설치 분기 검토 후 첫 체크 판정. 신규 시험 NOT_RUN.

2026-12-12 추가 부분 체크포인트: SA-04 대표 4개 파일과 SA-05 credential helper 검토 완료(부분 범위). PR #5 Draft, 직전 CI 48815404381 SUCCESS. 단계 1 여전히 미완료; 다음 SA-05 sudoers/unit 상세 및 SA-06/09, 남은 설치 분기. 위험 후보 재현 NOT_RUN.

2026-12-12 추가 부분 체크포인트: SA-05 sudoers/대표 unit/installer/진단 경계 검토. 직전 CI 48817007539 SUCCESS. 단계 1 미완료, 다음 SA-06/09 및 남은 설치/권한 분기. 신규 시험 NOT_RUN.

2026-12-12 추가 부분 체크포인트: SA-06 대표 gateway 경계 검토 및 위험 후보 6개 기록. 직전 CI 48818178301 SUCCESS. 단계 1 미완료, 다음 SA-09 및 남은 설치/권한 분기. 신규 시험 NOT_RUN.

2026-12-12 추가 부분 체크포인트: SA-09 대표 인증/작업/CLI 경계 및 후보 5개 기록. 직전 CI 48818892669 SUCCESS. 6개 파트 대표 근거 확보, 단계 1 미완료; 다음 남은 설치/권한 분기 및 수용 검토. 신규 시험 NOT_RUN.

2026-12-12 단계 1 범위 한정 수용: 지정 6개 파트의 실제 대표 소스와 공통 설치/권한 helper 보완 근거 확보. 소유권/실패 처리/외부 부작용 초기 조사 충족. 전체 파트 IN_PROGRESS 유지, 나머지 호출 추적/권한/보안/위험 등록부 및 마감은 미완료. 직전 CI 48821592781 SUCCESS. 신규 실행 시험 NOT_RUN. 1/7.

2026-12-12 단계 2 부분 체크포인트: Runtime/Installer audit 초기 생성 및 cockpit 삭제/fetch helper 실제 근거 기록. 1/7 유지; UI Load, registry 내부, 나머지 installer/CLI 추적 미완료. 직전 CI 48822149544 SUCCESS. 실행 시험 NOT_RUN.

2026-12-12 단계 2 부분 체크포인트: UI Load/Registry 삭제 내부 근거 및 후보 2개 누적. 1/7 유지; 나머지 installer/CLI 추적 미완료. 직전 CI 48824451297 SUCCESS. 실행 시험 NOT_RUN.

2026-12-12 단계 2 부분 체크포인트: 20개 installer 진입점 및 대표 CLI/외부 도구 근거 추가. 1/7 유지; 단계 2 수용 범위 확인 및 누락 경로 검토 필요. 직전 CI 48913987912 SUCCESS. 실행 시험 NOT_RUN.

2026-12-12 단계 2 수용: start/stop/restart/cleanup/download/update 및 authority의 실제 주요 진입점 근거를 두 감사 문서에 연결, installer 20/20 blob 대조 및 독립 부가 도구 및 benchmark 추가. 입력 CI 48914617128 SUCCESS, base diff 16개 문서 전용. 전체 분기/운영 실측/시험 NOT_RUN. 단계 3~7 원래 조건 유지. 2/7.

2026-12-12 단계 3 부분 체크포인트: SECURITY-AUDIT 초기 생성, 시스템 경로/16개 서비스 포트/권한/인증 및 CSRF 근거. 직전 CI 48916895218 SUCCESS. 외부 요청 및 누락 범위/수용 미완료. 2/7, 운영 NOT_RUN.

2026-12-12 단계 3 부분 체크포인트: 외부 요청/credential 범주 및 pair bind, sudoers 144개 독립 재집계 일치. 직전 CI 48918571086 SUCCESS. 내부 socket/누락 범위 및 수용 미완료. 2/7, 운영 NOT_RUN.

2026-12-12 단계 3 수용: Security audit 시스템 경로/port/sudoers/Docker/auth/CSRF/외부 요청 및 credential, 내부 launcher/socket 근거. 입력 CI 48919332235 SUCCESS, compare 17개 문서 전용. 동적 socket/실제 권한 및 운영 시험 NOT_RUN. 단계 4~7 유지. 3/7.

2026-12-12 사용자 승인 추가 작업 SA08-F05: 명시 revision fallback 제거/회귀시험/경량 CI 연결. 기존 7개 체크리스트 변경 없음(3/7). 관련 시험 및 신규 CI 확인 후 결함 수용, 이후 단계 4 재개. 입력 dcba3cf53b638b88abbabfe282f1126fef5e3c13 CI 48920320893 SUCCESS. 기존 P0.3 FAIL 보존.

2026-12-12 추가 결함 작업 수용: 검증 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d, source blob 5cf69ab73be203f749b240ba771693628beb6dd4, test blob 746a507bf7d39e11fb73110a0ce5144a23a845b1. platform-ci run 48921488203 / policy job 150461532851 SUCCESS. 로그: SA08-F05: 15 refusal cases, valid ref and omitted revision OK; test_patch_yarn: OK; KV 15 tests OK. 정책/구조/링크/고정 인벤토리 828개 및 변경 문법 검사 성공. 이전 P0.3 원본 재현 FAIL 보존. 현재 결함 범위 CLOSED / SOURCE_ONLY PASS (hosted x86_64); 수정 후 ARM64, 전체 회귀 및 운영 검증 NOT_RUN. 일반 경로 신뢰/동시 변경/실제 운영 cache는 별도 검토. PR #5 Draft, develop 미통합.
기존 체크리스트 3/7 유지, 단계 4 재개.

2026-12-12 단계 4 부분 체크포인트: Runtime/GPU/port/storage 관측과 가설 분리, SA04-F08 후보. 입력 fd3faf30ba7ea241a98c654d993ba1657762b80a CI 48921627644 SUCCESS. 단계 4 미완료, 3/7 유지. 운영 NOT_RUN.

2026-12-12 단계 4 수용: 소유권/독립 실행/권한·인증 경계의 소스 관측과 가설 분리 및 목표 식별자 계약. 입력 f2debf6925235253462bf4bf1dfacf193d0a9101 CI 48923459230 SUCCESS, compare 22개 경로(SA08-F05 승인 변경 3개 및 문서). 실제 우회/운영 NOT_RUN. 4/7, 단계 5~7 유지.

2026-12-12 단계 5 부분 체크포인트: workflow 4개 및 upstream update/mirror 실제 소스 근거와 안전 이전 제안. SA08-F06 후보. 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f CI 48925708592 SUCCESS. 최종 수용 검토 및 신규 CI 미확인. 4/7 유지. 외부 실행 NOT_RUN.

2026-12-12 단계 1 재점검: 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f, CI 48925708592 SUCCESS. 지정 6개 상세 문서의 명시 경로/blob 31/31 일치, 선별 실제 줄 범위 8개 재조회. 초기 템플릿과 최신 검토 상태를 구분하고 기존 근거 보존. 전체 파트 IN_PROGRESS, 단계 1 범위 한정 수용 및 P0.4 4/7 유지. 실제 운영/위험 재현 NOT_RUN. 단계 5 부분 기록 보존, 다음 안전 이전 제안 수용 검토, 단계 6/7 미완료. [근거](../../audits/source-analysis/README.md).

2026-12-12 사용자 범위 정정: 사용자 지시: SA-01/02는 P0.4에서 전체 소스 감사 범위를 마감하고, SA-04/05/06/09는 P0.4 관련 안전 경계 전체를 마감한다. 기존 대표 근거와 단계 2~4 수용 기록은 보존하되 단계 1을 보완 OPEN으로 되돌린다(현재 3/7, 이전 4/7은 역사적 범위 수용). 단계 5 부분 결과도 보존. 후속 P2~P8 구현/실기 및 별도 승인과 소스 감사 종료를 혼동하지 않는다. 기준 입력 dbc35cbbea416ed50db04de6ed3318f9716693a4 CI 48927622094 SUCCESS. 후보 그룹 125개 중 고정 인벤토리 Blob 문자열 62개 발견/63개 미발견(검토율 아님), 상세 근거 및 경계 보완을 재개한다. 다음: SA-01/02 운영 mutation 경로 및 unit/launcher의 누락 후보부터 실제 소스 대조. 단계 5 수용 보류. 신규 운영 시험 NOT_RUN.

## 2026-12-12 병행 작업 및 Merge hold
사용자 지시 2026-12-12: 다른 세션에서 P0.4-1 재점검 중. 이 세션은 단계 5~7의 독립 가능한 작업을 진행하되, 단계 1 재수용과 신규 위험/근거 대조가 끝나기 전에는 단계 7 최종 수용 및 Task DONE을 강제하지 않는다. 7/7 달성하더라도 PR #5 Merge 금지, Draft 유지, 사용자 별도 명시 승인까지 MERGE_HOLD. 기존 상시 Merge 위임에 대한 이 PR 한정 예외이며 다음 P0.5 착수/통합도 보류. 각 커밋 직전 최신 PR head를 확인하고 non-force CAS로 병행 기록을 보존한다.
단계 5 수용: 4개 workflow의 실제 trigger/권한/runner/외부 쓰기 및 upstream bootstrap/release/mirror 이전 제안을 Installer/Security audit에 기록했고 해당 문서 commit 000418f76e2061e24113c5243b63482b5796f26c CI 48927291392 SUCCESS를 다른 세션의 재점검 기록과 대조했다. 최신 입력 c4d5874c1f5240ca8d130ddd07ee4ec8fe894e9a CI 48928397912 SUCCESS, 병행 diff 13개 문서 경로, 단계 5 산출물 변경 없음. 단계 5는 소스 검토/제안 범위로 수용한다(단계 1 OPEN, 4/7). 실제 workflow/updater/mirror 실행 NOT_RUN. 단계 6 위험 등록부는 현재 발견된 위험 기준으로 시작하며 단계 1 신규 후보를 병합하기 전 최종 수용하지 않는다.

2026-12-12 P0.4 단계 1 보완 A: 입력 c4d5874c1f5240ca8d130ddd07ee4ec8fe894e9a, CI 48928397912 SUCCESS. systemd 25 unit/2 launcher 실제 조회 및 고정 인벤토리 blob 27/27 일치, 추가 unit 3개 조회. SA-05에 지시문·선별 launcher 내부 및 위험 근거 누적, SA04-F09 후보 추가. 단계 1 OPEN, 전체 4/7(병행 단계 5 수용 유지), 운영 NOT_RUN. 다음 단계 1: SA-01/02 installer 모드·helper 및 unit/launcher 렌더·설치 호출자, 제거·복구 분기. 병행 단계 6 위험 등록부에 신규 후보 최종 대조 필요. MERGE_HOLD 유지. [근거](../../audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md).

P0.4 단계 6 초안: 위험 등록부 53개(현재 P0.4 후보 48, 역사 CI 후보 4, 수정 결함 1). 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f CI 48929855169 SUCCESS. 상세 문서 명시 ID 48개 대조, 누락 0, 중복 0. 잠정 severity/수용 책임 Task/완화/수용 조건/잔여 위험. 단계 1 병행 신규 근거 최종 대조 전 단계 6 미완료, 4/7 유지. MERGE_HOLD.

2026-12-12 단계 1 보완 B: 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f CI 48929855169 SUCCESS. 20개 installer parser/render/install/remove, systemd 27 template 주요 생성 호출자, 추가 3 unit 호출자 및 공통 helper/pending 전환 근거 기록. SA05-F10 후보 추가, 단계 6 초안 53개에 신규 후보 1개 반영(54개, 최종 대조 미완료). 단계 1 OPEN, 전체 4/7, MERGE_HOLD 유지. 다음: 20개 installer 모드별 실제 부작용/실패/복구와 공통 helper 내부, root get/install/uninstall/switch 전체 분기. 운영 NOT_RUN. [근거](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md).

## P0.4-8 — 최초 외부 비교 분석 영구 보존 (2026-12-12 사용자 지정)
- 상태: DONE / SOURCE_ONLY 문서 복원 범위. 작업 브랜치 및 PR은 상위 P0.4와 동일: docs/p0.4-safety-audit, PR #5 Draft.
- 산출물: [연구 인덱스](../../research/README.md), 신규 18개 및 기존 보강 21개 Markdown 파일. 원본별 분석 3, 기능 비교 10, 결정 근거 4, 인덱스 1. 문서 규약 11절, P0.5~P0.7/P1~P8 계획 연결.
- 수용 근거: 커밋 ae6169018272c3b738dedbe8d210bf114dc86d76, parent 1d57c43baf55ac24c6123f3c37a9fbbda34f5c3e, 원격 diff 39개 Markdown, 삭제/제품 코드/CI 설정 변경 0. platform-ci run 48931132991 SUCCESS (정책/구조·링크/인벤토리/명시 revision 안전 회귀/문법 검사); 선택적 history-evidence/p03-runner-probe SKIPPED.
- 범위 제한: 최초 원시 응답 전체 및 정확한 당시 외부 SHA/줄 범위 일부 미확인. 이번 조회 메타데이터와 초기 복원 기록 분리. 실제 외부 파일별 재감사, 라이선스 허용 판단, 정식 ADR 및 운영 인증은 P0.5 이후 기존 계획 유지. P0.4-8 완료는 해당 후속 Task 완료를 뜻하지 않는다.
- 기존 단계 1~7 및 과거 7개 기준 수용 기록 보존. 단계 8 추가 후 현재 5/8; P0.4 상위 Task IN_PROGRESS. 단계 7 최종 수용 시 신규 단계 8의 링크/근거도 대조한다. 단계 8은 병행 문서 작업으로 수행했으며 별도 브랜치/PR을 생성하지 않는다. PR #5 MERGE_HOLD는 8/8이어도 사용자 별도 명시 승인 전 유지. P0.5 착수 보류.

2026-12-12 P0.4-1 보완 C1: 사용자 지시로 이 세션은 P0.4-1 소스 분석만 진행한다. 입력 ae6169018272c3b738dedbe8d210bf114dc86d76, CI 48931132991 SUCCESS. 7/20 installer(clipstral/embeddings/OCR/image/image-h3/video/speech) mode 내부 주요 변경·실패·복구 근거와 SA01-F11/F12 소스 후보 기록. 20개 parser/27 template 기존 근거 유지. 다음: 남은 13개 text installer 및 공통 helper, root 전체 분기 및 다른 SA 안전 범위. 단계 1 OPEN; 병행 단계 8 수용으로 5/8 유지, 다른 단계 판정/위험 등록부/제품/운영 변경 없음. MERGE_HOLD 유지. [근거](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 C2: 입력 23604a99e945d5fcfda119813b6de7e437961ed0, CI 48931809717 SUCCESS. 나머지 13개 엔진 installer의 주요 mode 내부 변경/실패/복구 및 공통 helper 선별 근거 분석, C1 포함 20/20 주요 mode 경계 기록. SA01-F13/F14 상세 소스 후보, 기존 SA02/04/05 근거 보강. 전체 helper/root 및 다른 SA 안전 범위 미완료. 다음: 공통 fetch/patch/PLE/file-checker/cleanup helper 전수 및 root 분기. 단계 1 OPEN, 다른 단계 판정 및 위험 등록부/제품/운영 변경 없음, MERGE_HOLD 유지. [근거](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D1: 입력 154616739c9f13f6aa0aa501674f5398d8198a52, CI 48932661517 SUCCESS. 이전 미커밋 분석과 재조회 결과를 SA-01/02/04/05에 누적. lanes.sh 주요 함수 그룹, sglang/llamacpp helper, engine-preflight/secrets 분석, SA02-F06/SA04-F10 상세 소스 후보. C2의 vLLM/TensorFold 근거 유지. 호출자 전수 및 Python helper/PLE/file checker/root/다른 SA 안전 범위 미완료. 다음 D2: ckpt-fetch.py/gguf-fetch.py 및 patch/helper 내부. 단계 1 OPEN, 위험 등록부 및 다른 단계 판정/제품/운영 미변경, MERGE_HOLD. [근거](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D2: 입력 ddaee8e7a4ab4745c149c9e0d59d0bc5a483a1b5, CI 48940154074 SUCCESS. ckpt-fetch/gguf-fetch/hf-progress 3개 전체 본문과 직접 호출자 선별, 기존 fixture 이름 조회. SA01-F15/SA04-F11 상세 소스 후보 및 기존 F10 보강. 실제 다운로드/fixture 실행 NOT_RUN, GGUF 관련 시험 위치 전수 미완료. 다음 D3 patch/helper, D4 PLE/file checker, D5 호출자 및 root/다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부 및 다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D3: 입력 cb03f9272a9b358e46d0599d5843ea2905986d03, 병행 head ce7c5f99340c5089f1a474f79e65766c573e71d7 CI 48951472261 SUCCESS. patch-yarn/patch-kv/patch-template/build-token-map 4개 본문, 선별 호출자 및 7개 fixture 파일 조회. SA01-F16/F17 상세 후보, SA04-F10 및 SA05-F10/SA09 근거 보강. SA08-F05 CLOSED/PASS 유지. 병행 research 변경 보존. 실제 patch/fixture 실행 NOT_RUN. 다음 D4 PLE/file-checker, D5 호출자/root 및 다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D4: 입력 7fe342b3477ffdc3fb44b224f6fb5a59a8a89aaf, CI 48951742335 SUCCESS. PLE/file checker/ATS 5개 본문 및 inventory blob 5/5, 선별 호출자/서비스/시험 3개. SA04-F12/F13/F14 상세 소스 후보, 기존 SA04-F03/F04/F05/F10 근거 보강. 실제 PLE copy/delete/ATS/fixture NOT_RUN. 다음 D5 공통 helper 호출자 전수, root 분기 및 다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 D5-A: 입력 0068e40b25cdea30c56a5890c24dbde2807ce19f CI 48956253732 SUCCESS; parent a226cc85e199630c9ef40d333f615c33617d07c3. 독립 run/prepare 및 추가 helper 8개 주요 내부/호출 경계, fixture 7개 조회. SA02-F07/SA04-F15/SA01-F18 후보. 병행 research 변경 5개 보존. D5 caller 전수/conformity CLI/default parser 미완료. 다음 D5-B lane_registry 및 20 installer caller mapping, root 및 다른 SA 안전 범위. 실제 실행/fixture NOT_RUN, 단계1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 D5-B: 입력 594bc279aaca0e879f1a11f6f2a97c36edd9f465 CI 48964633856 SUCCESS, parent c7ad94ef126f8e0a16e3c10648351a5d2c5a4a67. lane_registry/conformity 잔여 및 20 installer 직접 helper 참조 인덱스, 기존 시험 소스, 6개 SA 기준 inventory gap 93/125(문자열 지표) 기록. SA09-F09 후보. 다음 E1 root install 전체 분기, E2-E4 및 G에서 간접/외부 caller 연결. 사용자 2026-12-12 명시: P0.4-1은 정적 소스 분석 및 문서 정리만 수행한다. 실제 Engine 실행, 서비스 전환, 신규 Fixture 시험 작성/실행 및 제품 코드 수정은 범위 제외. 기존 시험 소스와 기존 결과는 근거로 조회할 수 있으며 문서 CI 상태 확인은 유지. 신규 시험이나 실기 검증은 이 단계 완료 조건이 아니며 후속 Task의 검증 후보로만 기록한다. 기존 SA08-F05 수정 및 PASS 기록 보존. 단계1 OPEN, 다른 단계/위험 등록부/제품 미변경, MERGE_HOLD. [근거](../../audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 E1-A: 입력 8cc000eb94dc333702aad47351869ffd785851fe / CI 48972787885 SUCCESS, 상세 기록 c3f656df9d4e5df11c583ea4ac79dcfc66c9c647. install.sh 초기화/CLI/수렴/preflight/준비/secondary 주요 분기 정적 분석, SA01-F19 후보. E1-B client/proof/systemd/start 및 앞 구간 잔여, E2-E4/F/G/H 미완료. 단계1 OPEN, 5/8, MERGE_HOLD. 신규 시험/제품/운영 변경 없음.

2026-12-12 P0.4-1 E3: 입력 37d586186c52421d55f40bc01b1f91838589985f, CI 48979921323 SUCCESS. 최신 SA-01에 이미 반영된 E1-B/E2 보존 및 확인; uninstall.sh 460행 전체 주요 분기, SA01-F23/F24 상세 후보 및 교차 근거. 다음 E4 switch-model 전체 주요 분기, F/G/H 및 E1 세부 잔여. 사용자 재확인: 정적 소스 분석 및 문서 정리만; 신규 Fixture 작성/시험, 실제 Engine 실행, 서비스 전환, 제품 수정 제외(완료 조건 아님). 단계1 OPEN, 5/8, 위험 등록부/다른 단계 미변경, MERGE_HOLD.

2026-12-12 P0.4-1 E4: 입력 4dcecff0d2372c9beb2852aae5ab5b4a31d80f18, CI 48982407014 SUCCESS. switch-model.sh 2989행 조회, 19개 주요 분기 범위 및 fetch/clients/general 부작용 지도, SA01-F25 및 기존 후보 교차 보강. E4 주요 지도 기록 완료. 다음 F SA01/02 수용 기준별 누락 검토, G SA04/05/06/09, H 최종 정합성. 세부 미확인 근거는 완료로 승격하지 않음. 문서 전용; 신규 시험/실기/제품 변경 제외. 단계1 OPEN, 5/8, MERGE_HOLD.

2026-12-12 P0.4-1 F-A: 입력 b3efe51149e6a841962e4e905cd9d4e90090d227, CI 48983489120 SUCCESS. dashboard/agent installer, 독립 host extras 및 build-image 총 12개 파일 주요 변경/실패/복구 경계, SA01-F26~F28 후보 및 교차 연결 기록. 기준 125개 선별 inventory SHA 문자열 대조 95/125(root4/4,lanes48/48,systemd27/27,dashboard11/15,clients2/19,servers3/12); 문자열 지표이며 분석 완료율 아님. 미발견 dashboard 4/clients17/servers9, 변경된 최신 blob 별도 대조. 다음 F-B UI/자동 lifecycle caller 및 extras 잔여/E1 세부/누락 판정, G/H. 단계1 OPEN, 5/8, MERGE_HOLD. 문서 전용, 신규 시험/제품/운영 제외, 위험 등록부 및 다른 단계 미변경.

2026-12-12 P0.4-1 F-B1: 입력 1a58881590ba0b3f12ad2503a22057d3f4b326d1, CI 48985116824 SUCCESS. cockpit.py/lifecycle.py 및 UI base/lanes/ops 실제 소스 선별 분기, 18 action 및 자동 origin/직접 mutation 지도, SA02-F08/F09 후보와 pending/recovery/lock/취소 경계 연결. F-B2 삭제 handler/registry/direct abort/sweep 및 잔여 caller, 독립 도구 및 E1 세부/누락 판정, F-C/G/H 잔여. 문서 전용, 신규 시험/제품/운영 제외. 단계1 OPEN, 5/8, MERGE_HOLD, 위험 등록부/다른 단계 변경 없음.

2026-12-12 P0.4-1 F-B2-A: 입력 0b21964fbcced11b00d6d0847c5b08461ef83add, CI 48985512923 FAILURE(layout 검사: F-B1 상태 문서 6개 이동 경로 축약 표현). 해당 표현만 정정, 테스트/제품 변경 없음. cockpit/registry 삭제 계획·실행, reader/mount, shared refs, abort/flush/smoke/startup sweep 주요 근거 및 SA02-F10~F12 후보 기록. 다음 F-B2-B registry_snapshot/runtime helpers/image_plan/video busy 및 독립 도구 호출자와 E1 잔여, F-C/G/H. 단계1 OPEN, 5/8, MERGE_HOLD. 신규 시험/실기/제품 변경 제외, 위험 등록부 및 다른 단계 미변경.

2026-12-12 P0.4-1 F-B2-B: 입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2, CI 48985940240 SUCCESS(이전 문서 경로 정정 확인). 직전 실제 registry/PLE/cache/image/pending/video busy 및 cleanup 분석을 영구 문서에 반영; 기존 SA02-F10~F12/SA04/05 후보 보강, 신규 SA02-F13. 다음 F-B2-C 독립 도구 호출자/plugin 및 E1 세부 잔여, F-C/G/H. 단계1 OPEN, 5/8, MERGE_HOLD. 문서 전용, 신규 시험/실기/제품 변경 제외, 위험 등록부/다른 단계 미변경.

## 2026-12-12 P0.4-1 F 마감 및 범위 동결
입력 800b98044a611621227a0d4a0a83369172f4a211, CI 48987847346 SUCCESS. 최신 P0.4-8 계획 표기 정정 보존. 사용자 요청에 따라 F-B2-C 별도 진행 취소, A~F-B2-B 분석 기록 보존. F 산출물(SA-01/02 주요 mutation 경계/재사용 판단/잔여 범위) 정리 완료. 이후 G(4개 안전 범위 정리), H(최종 근거/정합성/수용 판정)만 진행하며 새 하위 단계 생성 금지. 기존 전체 수용 조건은 역사 및 현재 판정 기준으로 보존하고 미확인 안전 범위를 REVIEWED 또는 PASS로 승격하지 않는다. F 산출물 완료와 전체 파트 수용 구분; SA01/02 상태 IN_PROGRESS 유지, H에서 실제 근거 및 명시적 미확인으로 최종 판정. 신규 시험/제품/운영 제외, 위험 등록부/타 단계 미변경. 단계1 OPEN, 5/8, MERGE_HOLD.

## 2026-12-12 P0.4-1 G 마감 — 안전 범위 종합
입력 49bc0aae72e79aea71cf2dfd82b8fb878ec695db, CI 48988082315 SUCCESS. SA-04/05/06/09의 기존 후보와 실제 근거를 안전 경계별 REUSE/REFACTOR 및 미확인 범위로 종합 완료. F/G 산출물 마감, 다음은 H 최종 정합성/수용 판정 한 단계만 남음. 신규 하위 단계 없음. 전체 파트 수용을 아직 선언하지 않으며 안전 경계 미확인 및 운영 NOT_RUN을 보존한다. 단계1 OPEN, 5/8, MERGE_HOLD. 제품/시험/위험 등록부 및 타 단계 변경 없음.

## 2026-12-13 P0.4-1 H 최종 문서 마감
검토 입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 사용자 요청에 따른 F/G/H 산출물 정리 종료; F-B2-C 취소 유지, 추가 하위 단계 생성 금지. 주요 기능/호출/부작용/실패 경계, 실제 소스 근거, 재사용·재설계 판단, 미확인 범위 정리 완료. 단 기존 전체 안전 경계 수용 조건은 부분 충족이며 미확인 caller/server/client 내부 안전 범위가 존재한다. 따라서 P0.4-1 **문서 작업 종료 / 전체 수용 보류(OPEN)**, SA-01/02/04/05/06/09 IN_PROGRESS (검토 범위 SOURCE_REVIEWED), 전체 P0.4 5/8 유지. 사용자 요청의 분석 범위 동결을 전체 감사 면제나 무조건 DONE 승인으로 확대 해석하지 않는다. 추가 분석 작업을 자동 재개하지 않는다. 기존 수용 조건을 변경하려면 별도 사용자 범위 결정 필요. 실제 운영 NOT_RUN/NOT_CERTIFIED, 신규 fixture 미작성/미실행, 제품 변경 없음.
위험 등록부 읽기 대조: 기존 54행/고유 ID 54개. 지정 6문서의 자기 파트 명시 ID(정규식 문자 그대로, 범위 축약 미확장) 77개 중 미등록 34개: SA01-F11–F28(18), SA02-F06–F13(8), SA04-F10–F15(6), SA06-F07(1), SA09-F09(1). 82는 F/G의 번호 범위 집계이며 명시 문자열 집계와 다르다. 신규 후보의 실제 분류/통합은 P0.4-6 권한 범위, 이 커밋에서 등록부/타 단계 수용을 변경하지 않는다. P0.4-7 전체 수용은 보류. 기존 SA08-F05 CLOSED/PASS 및 P0.4-8 DONE 보존. PR #5 Draft/MERGE_HOLD, P0.5 미착수.

## 2026-12-13 P0.4-1 최종 수용 정정 (사용자 승인)
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자는 H 수용 보류 이유를 확인한 뒤, 합의한 정적 분석 및 문서 범위에서 P0.4-1 DONE으로 정정하는 제안에 진행을 승인했다. 이 판정은 이전 H의 OPEN 판단을 대체한다. P0.4-1 DONE / SOURCE_ONLY, P0.4 6/8 (단계 1–5 및 8 완료, 6/7 미완료). 지정 6개 SA 문서는 REVIEWED (합의된 P0.4-1 분석 범위); 주요 기능/호출/권한/부작용/실패, 실제 경로·blob·줄 근거, 재사용·재설계 및 미확인 범위 문서화를 수용 기준으로 한다. 전수 함수·분기 및 모든 안전 경계 검토 완료나 운영 안전성 PASS를 뜻하지 않는다. H/F/G의 미확인 caller/server/client 및 기타 세부 경계, 이전 전체 감사 요구와 근거를 삭제하지 않는다. 전체 감사 수용은 P0.4-7에서 남은 경계/위험과 함께 판정하며 미검토를 PASS로 승격하지 않는다. H의 위험 등록부 미반영 후보 34개는 P0.4-6 대조 대상; 위험 등록부 및 해당 단계 판정은 본 변경에서 유지. 신규 시험, 실기, 제품 변경 없음; 운영 NOT_RUN/NOT_CERTIFIED, 기존 SA08-F05 CLOSED/PASS 보존. 추가 F-B 단계 없음. PR #5 Draft/MERGE_HOLD, P0.5 미착수. 이번 작업은 단계 1 상태 정정만이며 단계 6/7 실행은 별도 작업이다.


## 2026-12-13 P0.4-6 위험 등록부 마감
2026-12-13 P0.4-6 문서 마감: 입력 70e3747a3652b5d2a556f74691f6761fca98f429, platform-ci 48995957305 SUCCESS. 기존 54행 보존 및 신규 34개 상세 후보 등록, 총 88행/고유 ID 88개. 7개 SA 상세 문서의 자기 파트 명시 ID와 대조하여 누락 0, 중복 ID 0; 축약 범위는 기존 번호 범위와 함께 보존. 동일 원인 후보는 개별 경로의 차이를 유지하고 연계 ID로 통합 대응한다. 심각도와 책임 Task는 잠정 제안이며 실제 담당자 승인/위험 해결/운영 인증이 아니다. SA08-F05 기존 CLOSED/PASS_SOURCE_ONLY 및 원본 FAIL 보존, 나머지 REVIEW/NOT_RUN. 신규 Fixture/시험/제품/Engine/서비스 변경 없음. 단계 6 DONE (등록부 문서 범위), 전체 7/8, 단계 7 최종 감사 및 최신 CI 확인 남음. PR #5 Draft/MERGE_HOLD 유지; 사용자 조건부 Merge 승인 기록, 조건 충족 전 해제 금지. P0.5 미착수.


## 2026-12-13 P0.4-7 최종 감사 마감
2026-12-13 P0.4-7 최종 감사: 입력 223f521868ce4485494efaf98821ec96b73dd678, platform-ci 48998746061 SUCCESS. P0.4-1~6 및 8 기존 수용 근거와 Installer/Runtime/Security audit, 위험 등록부 및 재사용·외부 연구 인덱스를 대조했다. 위험 88행/고유 88, 열 형식 오류 0, 책임 Task 미등록 0; 명시 ID 누락 0은 단계 6 근거 유지. 연구 트리 18개 파일 존재(원본별 3, 비교 10, 결정 4, 인덱스 1), 이전 연구 복원 CI 및 링크/후속 계획 근거 유지. 전체 PR diff의 비문서 변경은 이전 승인 SA08-F05 3개 경로뿐이며 이번 문서 변경은 신규 시험/제품/Engine/서비스 변경 없음. 기존 FAIL 및 SA08-F05 CLOSED/PASS_SOURCE_ONLY 보존. 나머지 위험 REVIEW/NOT_RUN, 실제 운영 NOT_CERTIFIED. 미확인 caller/server/client/세부 분기, 외부 정확 revision/license 및 성능 검증 한계 보존; 전수 안전 검토나 위험 해결을 선언하지 않는다. 사용자 승인된 문서 범위에서 P0.4-7 DONE, P0.4 8/8 DONE(산출물 수용), 통합 미실행. 사용자 조건부 Merge 승인에 따라 최신 최종 head 필수 CI 성공, 문서 정합성 및 차단 검토 없음 확인 후에만 MERGE_HOLD 해제. P0.5 미착수 및 착수 금지 유지.


## 2026-12-13 P0.4 통합 전 종료 기록
2026-12-13 통합 전 종료 체크포인트: P0.4 8/8 DONE / SOURCE_ONLY 문서 범위. 수용 head d806c0a18ffffb0145dfcfcc479a2def142dc43b, platform-ci 48999301335 SUCCESS; 기준 develop 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380. 위험 88개(87 REVIEW/NOT_RUN, SA08-F05만 CLOSED/PASS_SOURCE_ONLY), 연구 18개 문서, 기존 미확인 경계/FAIL 보존. 사용자 조건부 Merge 승인에 따라 이 종료 기록을 PR #5에 포함하고 해당 최종 head의 필수 CI 및 차단 검토/충돌 여부를 확인한 뒤 merge commit 방식으로 통합한다. 실제 Merge SHA와 결과는 아직 미발생이며 GitHub PR 기록 및 통합 커밋을 권위 있는 근거로 사용한다. 이 기록은 완료 처리의 책임을 다음 Task로 넘기지 않는다. 통합 후 P0.4 재개 금지, 활성 Task/브랜치 없음; P0.5는 TODO / 착수 금지(사용자 별도 지시 대기). 이번 변경은 문서만, 신규 시험/제품/운영 변경 없음.
