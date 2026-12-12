# Implementation status

Date: 2026-12-11. Baseline: d4d82c196e378133670f1c8825537845974c0ce5. Scope: documentation only.

| Item | Status | Evidence |
|---|---|---|
| Independent repository | OBSERVED | GitHub public non-fork metadata |
| Main/develop/baseline SHA | MATCHED at initial read | upstream main same SHA |
| Full history/tag/LFS audit | PARTIAL | parent readable; complete refs/object validation pending |
| P0 foundation docs | WRITTEN | this directory |
| P0 file-level audit | PARTIAL | BASELINE-AUDIT.md source map |
| Baseline CI | NOT RUN / NOT VERIFIED | no new execution claimed |
| Licensing | PARTIAL | MIT base; third-party review pending |
| P1-P8 new implementation | NOT STARTED | contracts are proposals |
| Hardware / operational certification | NOT CERTIFIED | no installation, GPU execution or production change |

Existing Alzeo features are inherited, not newly verified. Existing divergent branches are not incorporated. Next work: P0.2-P0.5 inventory, workflow/installer safety, licensing and CPU baseline; then acceptance of P1 contracts. Keep this file current and record actual evidence in each implementation commit.

Agent workflow bootstrap: root agent entry points, canonical [task checklist](../../task.md), [current cursor](workflow/CURRENT.md), per-task plans and evidence log added. P0.2 remains active; no new runtime or CPU evidence. See [session log](workflow/SESSION-LOG.md).

Git workflow policy drafted on docs/git-workflow-policy; inspect live PR for adoption. No branch protections configured, no P0.2 audit progress claimed.

Task branch/PR map added on governance PR #1. GOV-01 pending integration; all future task branch names reserved only, no new implementation or runtime evidence.

상시 Git 자동 실행 위임 및 한국어 메시지, 문서 생성 규약을 GOV-01 PR에 추가했다. PR 통합 및 검증 전에는 구현 완료로 간주하지 않는다.

GOV-01에서 CI 범위를 재구성하고 대소문자 충돌과 루트 목록을 수정했다. 최신 CI 검증 및 통합 대기; 전체 CPU 기준선은 P0.3.

사용자 지시(2026-12-11): 전체 CPU 회귀시험 및 운영 인증은 일반 Task PR Merge 필수 요소가 아니다. 필수 경량 CI, 변경 관련 시험 및 코드 검토는 유지하고 전체 회귀/운영 수용은 별도로 기록한다. 기존 ci.yml은 수동 실행 전용이다. 선택적 검증 미실행이나 실패를 PASS로 기록하지 않는다.

GOV-01 PR #1 MERGED (8d47e5e271bc4320606a4761ff4a74f232974ce3); 최신 필수 경량 CI PASS (run 48741143690). P0.2 재개 준비. 전체 CPU/운영 인증은 별도 검증으로 미실행.

P0.2: 828개 추적 파일 PATH_ONLY 인벤토리 초안 작성. 실제 소스 검토 및 독립 검증 미완료. PR #2 Draft.

P0.2: 사용자 지시에 따라 파트별 소스 분석 영구 문서 구조 및 인덱스를 등록했다. SA-01~SA-11 상세 분석은 NOT_RUN이며 구현 완료가 아니다.

Task별 분석 배치 및 기존 기록 보존 규칙을 추가한다. 실제 상세 분석은 미실행이며 P0.2 상태는 유지한다.

P0.2: SA-01/02/05 대표 실행 진입점 부분 검토 및 원격 인벤토리 독립 대조 828/828 성공, 부정 사례 4/4 거부. 전체 호출 매핑과 영구 검증기, 이력 검증은 미완료.

P0.2: 영구 인벤토리 검증기와 관련 회귀시험 구현 및 CI 연결. 실행 결과 미확인.

P0.2: 영구 검증기 포함 platform-ci run 48753745357 SUCCESS. 25 unit 및 2 launcher 후보, 공통 helper 진입점 매핑 추가. 상세 안전 감사 및 내부 미확인 항목 REVIEW 유지. 이력 검증 미완료.

P0.2 이력 감사 PARTIAL: upstream 3개 관측 branch 일치, 기준 tree 전체 대조 일치. tags connector 제한, 로컬 DNS 실패, LFS CLI 부재, fsck NOT_RUN. 이력 체크 미완료.

P0.2 이력 감사: 격리 CI 대체 검증 경로 구현, 실행 결과 미확인. 전체 이력 parity 미검증.

P0.2 이력 체크 완료 PASS_WITH_LIMITATIONS: 격리 checkout fsck 성공, upstream 371 refs 일치, LFS pointer 빈 목록. 최초 migration manifest 및 전체 서버/LFS object 인증은 미완료. 분석 마감 남음.

P0.2 체크리스트 8/8 완료, PR 통합 대기. 이력 감사 PASS_WITH_LIMITATIONS 및 상세 분석 후속 범위 유지.

P0.2 DONE / PR #2 MERGED 768efaa32344a63d76ee5231b99f5cb569407b6f; 통합 CI 48762593579 SUCCESS. GOV-02 종료 문서 정정으로 동일 Task PR 종료 게이트 보강. P0.3 실제 분석/시험 미착수, PR #3는 정정 통합 후 동기화.

P0.3: 기존 Draft PR #3 재개 위치 설정. 실제 분석/시험 미실행. 이전 Task 완료 문서는 기준선에 이미 반영됨.

P0.3: SA-08 시험 전 소스 분석 1/7 완료. 외부 쓰기 및 설치 경로와 skip 한계 식별. 신규 CPU 시험 NOT_RUN. 다음 CI 인벤토리.

P0.3: CI 인벤토리 2/7 완료, 4 workflow/12 job 및 부작용/자격증명 경로 분류. 신규 CPU 시험 NOT_RUN. 다음 격리 환경 확인.

P0.3 2/7 유지: 로컬 환경 실측 및 원격 runner probe 구현, 신규 CI 결과 대기. CPU 기준선 NOT_RUN.

P0.3 3/7 완료: arm64/x86 hosted runner 관측 PASS_WITH_LIMITATIONS, run 48775073387. 네트워크 namespace 미수용 및 의존성 부재. CPU 기준선 NOT_RUN.

P0.3 3/7 유지: 선별 AST/CPU fixture 시험 실행 경로 구현, 결과 미확인. SA08-F05 revision fallback 소스 관측.

P0.3 4/7 완료: 선별 CPU/AST 양쪽 PASS_WITH_LIMITATIONS, run 48780755008. 전체 CPU NOT_RUN. 다음 SA08-F05 재현/분류.

P0.3 4/7 유지: SA08-F05 원본 blob 동일 확인, 양쪽 재현/대조군 관측 경로 추가. 결과 미확인.

P0.3 5/7 완료: SA08-F05 INHERITED_DEFECT_REPRODUCED, safety FAIL, KV 대조군 PASS, run 48792252717. 제품 수정 없음. 다음 기준선/CI 근거 정리.

P0.3 6/7 완료: 누적 CI 근거와 실행/제외 판정 정리. 최신 입력 run 48792987815 SUCCESS. 선별 PASS_WITH_LIMITATIONS, 전체 CPU NOT_RUN, SA08-F05 OPEN. 마지막 분석 마감 및 동일 PR 종료 문서 대기.

P0.3 DONE (산출물 7/7), SA-08 P0.3 범위 REVIEWED. 입력 run 48797154849 SUCCESS. 선별 PASS_WITH_LIMITATIONS, 전체 CPU NOT_RUN, 운영 NOT_CERTIFIED, SA08-F05 OPEN. PR #3 최종 head CI/diff 및 통합 대상; 실제 통합 미확정.

P0.4 IN_PROGRESS (0/7): SA-01/02 대표 소스 근거 누적. 전체 감사, 신규 시험 및 운영 인증 미완료. P0.3 실제 통합 SHA 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380, 통합 CI 48799120057 SUCCESS 관측. SA08-F05 OPEN 유지.

P0.4 0/7 유지: PR #5 Draft, 이전 head 4f0504a6654ad79d6aa980eb912084eeed7a8227 platform-ci 48815404381 SUCCESS. SA-04 대표 4개 파일 및 SA-05 credential helper 근거 추가, 신규 위험 후보 6개. 제품 및 운영 변경 없음. 신규 head CI 미확인.

P0.4 0/7 유지: PR #5 직전 head 2150d81ddfc1b75362249389d60aaf662b66ce4f platform-ci 48817007539 SUCCESS. SA-05 sudoers/대표 unit/installer/진단 경계 및 위험 후보 5개 누적. 제품 변경 없음. 신규 CI 미확인.

P0.4 0/7 유지: PR #5 직전 head 5a0445d00aa2cd7e159e1070ad9338b12639377f platform-ci 48818178301 SUCCESS. SA-06 대표 gateway 인증/relay/bind/자원 경계와 위험 후보 6개 누적. 제품 변경 없음, 신규 CI 미확인.

P0.4 0/7 유지: PR #5 직전 head 464dab719567e5b84909fc68a9eb7685ac66d0d9 platform-ci 48818892669 SUCCESS. SA-09 대표 인증/작업/CLI 경계 및 후보 5개 누적. 6개 파트 대표 근거 확보, 남은 설치 분기 검토 필요. 제품 변경 없음, 신규 CI 미확인.

P0.4 1/7: PR #5 직전 head c9ac08724f60703a3c9d765bb5c038caf5b65c11 platform-ci 48821592781 SUCCESS. 공통 설치/권한/복구 근거 및 후보 5개 추가. 단계 1 범위 한정 수용, 나머지 호출/권한/보안 감사 미완료. 제품 변경 없음, 신규 CI 미확인.

P0.4 1/7 유지: 단계 2 호출 경로 초기 산출물 2개 생성, 삭제 및 fetch helper 근거 연결. 직전 head 6d21afdf792bc1007697ddb6d61c43c5d21196d8 CI 48822149544 SUCCESS. 신규 CI 미확인, 운영 변경 없음.

P0.4 1/7 유지: UI Load/Registry 삭제 내부 실제 소스 근거와 후보 2개 누적. 직전 head b913c75126a4282c751a8b20653171fb6e847cce CI 48824451297 SUCCESS. 남은 installer/CLI 호출 경로 미완료. 신규 CI 미확인.

P0.4 1/7 유지: 20개 installer 진입점 및 대표 CLI/외부 도구 근거 추가, 후보 2개 누적. 직전 head 6e07ce83959ef7bd4e8fe2aa790041bcb20e8a46 CI 48913987912 SUCCESS. 단계 2 수용 검토 미완료. 신규 CI 미확인.

P0.4 2/7: 단계 2 호출 경로 추적 범위 수용. 20/20 installer SHA 대조, 독립 부가 도구 및 benchmark 근거 및 후보 2개 누적. 직전 head 581983a35d8638d72dc6ded14ac1a218647821bc CI 48914617128 SUCCESS, diff 16개 문서 전용. 신규 CI 미확인, 실제 운영 변경 없음.

P0.4 2/7 유지: 단계 3 SECURITY-AUDIT 초기 생성. 직전 head 599b4d00ea2e3fbf992685127c125d677236095d CI 48916895218 SUCCESS (문서 경로 검사 정정 후). 외부 요청/누락 인벤토리 및 수용 미완료. 신규 CI 미확인.

P0.4 2/7 유지: 단계 3 외부 요청/credential 및 pair bind 근거, sudoers 144개 재집계 일치. 직전 head 296b97cde17e6601f7b360f0fa57fb26face5a81 CI 48918571086 SUCCESS. 내부 socket/누락 범위 및 수용 미완료. 신규 CI 미확인.

P0.4 3/7: 단계 3 소스 보안 인벤토리 범위 수용. 직전 head 9a0cacd0ee293106db8f7eef8170fc7d423581d5 CI 48919332235 SUCCESS, compare 17개 문서 전용. SA01-F10 후보 추가. 신규 CI 미확인, 실제 운영 NOT_RUN.

SA08-F05: 사용자 승인으로 P0.4 활성 PR에서 YaRN explicit revision fail-closed 보완 및 관련 회귀시험/경량 CI 연결. 입력 dcba3cf53b638b88abbabfe282f1126fef5e3c13 CI 48920320893 SUCCESS. 신규 시험/CI 미확인, OPEN / FIX_IMPLEMENTED / VERIFICATION_PENDING. P0.4 3/7 유지.

SA08-F05 최신 판정: 검증 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d, source blob 5cf69ab73be203f749b240ba771693628beb6dd4, test blob 746a507bf7d39e11fb73110a0ce5144a23a845b1. platform-ci run 48921488203 / policy job 150461532851 SUCCESS. 로그: SA08-F05: 15 refusal cases, valid ref and omitted revision OK; test_patch_yarn: OK; KV 15 tests OK. 정책/구조/링크/고정 인벤토리 828개 및 변경 문법 검사 성공. 이전 P0.3 원본 재현 FAIL 보존. 현재 결함 범위 CLOSED / SOURCE_ONLY PASS (hosted x86_64); 수정 후 ARM64, 전체 회귀 및 운영 검증 NOT_RUN. 일반 경로 신뢰/동시 변경/실제 운영 cache는 별도 검토. PR #5 Draft, develop 미통합.
P0.4 3/7 유지, 단계 4 재개.

P0.4 3/7 유지: 단계 4 초기 소유권 매핑, SA04-F08 후보 추가. 입력 fd3faf30ba7ea241a98c654d993ba1657762b80a CI 48921627644 SUCCESS (SA08-F05 종료 문서 포함). 신규 CI 미확인. 실제 운영 NOT_RUN.

P0.4 4/7: 단계 4 소스 소유권/독립 권한 매핑 범위 수용. 입력 f2debf6925235253462bf4bf1dfacf193d0a9101 CI 48923459230 SUCCESS. develop 대비 22개 경로, SA08-F05 승인 소스/시험/CI 이외 문서. 실제 우회/경쟁 검증 NOT_RUN. 신규 CI 미확인.

P0.4 4/7 유지: 단계 5 workflow/upstream 안전 이전 초안, SA08-F06 후보. 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f CI 48925708592 SUCCESS. 신규 CI 및 단계 5 수용 검토 미완료. 실제 외부 실행 NOT_RUN.

단계 1 재점검: 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f, CI 48925708592 SUCCESS. 지정 6개 상세 문서의 명시 경로/blob 31/31 일치, 선별 실제 줄 범위 8개 재조회. 초기 템플릿과 최신 검토 상태를 구분하고 기존 근거 보존. 전체 파트 IN_PROGRESS, 단계 1 범위 한정 수용 및 P0.4 4/7 유지. 실제 운영/위험 재현 NOT_RUN. 단계 5 부분 기록 보존, 다음 안전 이전 제안 수용 검토, 단계 6/7 미완료. [근거](audits/source-analysis/README.md).

P0.4 범위 정정 (사용자 지시): 사용자 지시: SA-01/02는 P0.4에서 전체 소스 감사 범위를 마감하고, SA-04/05/06/09는 P0.4 관련 안전 경계 전체를 마감한다. 기존 대표 근거와 단계 2~4 수용 기록은 보존하되 단계 1을 보완 OPEN으로 되돌린다(현재 3/7, 이전 4/7은 역사적 범위 수용). 단계 5 부분 결과도 보존. 후속 P2~P8 구현/실기 및 별도 승인과 소스 감사 종료를 혼동하지 않는다. 입력 dbc35cbbea416ed50db04de6ed3318f9716693a4, CI 48927622094 SUCCESS. 6개 그룹 고정 인벤토리 125개 중 SHA 문자열 발견 62/미발견 63(검토율 아님). [필수 마감 기준](audits/source-analysis/README.md). 신규 소스 선별 조회 4개, 실제 실행 NOT_RUN.

P0.4 4/7 (단계 1 OPEN, 단계 2~5 DONE): 단계 5 제안 범위 수용. 입력 c4d5874c1f5240ca8d130ddd07ee4ec8fe894e9a CI 48928397912 SUCCESS. 병행 단계 1 재점검 중, 단계 6/7 독립 작업 허용. 사용자 지시 2026-12-12: 다른 세션에서 P0.4-1 재점검 중. 이 세션은 단계 5~7의 독립 가능한 작업을 진행하되, 단계 1 재수용과 신규 위험/근거 대조가 끝나기 전에는 단계 7 최종 수용 및 Task DONE을 강제하지 않는다. 7/7 달성하더라도 PR #5 Merge 금지, Draft 유지, 사용자 별도 명시 승인까지 MERGE_HOLD. 기존 상시 Merge 위임에 대한 이 PR 한정 예외이며 다음 P0.5 착수/통합도 보류. 각 커밋 직전 최신 PR head를 확인하고 non-force CAS로 병행 기록을 보존한다.

2026-12-12 P0.4 단계 1 보완 A: 입력 c4d5874c1f5240ca8d130ddd07ee4ec8fe894e9a, CI 48928397912 SUCCESS. systemd 25 unit/2 launcher 실제 조회 및 고정 인벤토리 blob 27/27 일치, 추가 unit 3개 조회. SA-05에 지시문·선별 launcher 내부 및 위험 근거 누적, SA04-F09 후보 추가. 단계 1 OPEN, 전체 4/7(병행 단계 5 수용 유지), 운영 NOT_RUN. 다음 단계 1: SA-01/02 installer 모드·helper 및 unit/launcher 렌더·설치 호출자, 제거·복구 분기. 병행 단계 6 위험 등록부에 신규 후보 최종 대조 필요. MERGE_HOLD 유지. [근거](audits/source-analysis/SA-05-SERVICES-OWNERSHIP.md).

P0.4 단계 6 초안: 위험 등록부 53개(현재 P0.4 후보 48, 역사 CI 후보 4, 수정 결함 1). 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f CI 48929855169 SUCCESS. 상세 문서 명시 ID 48개 대조, 누락 0, 중복 0. 잠정 severity/수용 책임 Task/완화/수용 조건/잔여 위험. 단계 1 병행 신규 근거 최종 대조 전 단계 6 미완료, 4/7 유지. MERGE_HOLD.

2026-12-12 단계 1 보완 B: 입력 7693f5dfb2adb450e87d71d48d89f6493e10628f CI 48929855169 SUCCESS. 20개 installer parser/render/install/remove, systemd 27 template 주요 생성 호출자, 추가 3 unit 호출자 및 공통 helper/pending 전환 근거 기록. SA05-F10 후보 추가, 단계 6 초안 53개에 신규 후보 1개 반영(54개, 최종 대조 미완료). 단계 1 OPEN, 전체 4/7, MERGE_HOLD 유지. 다음: 20개 installer 모드별 실제 부작용/실패/복구와 공통 helper 내부, root get/install/uninstall/switch 전체 분기. 운영 NOT_RUN. [근거](audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 병행 문서 보강: [외부 비교 분석](research/README.md) 초기 연구 기록 복원, P0.5~P0.7 및 P1~P8 후속 검증 연결. 외부 파일별 감사 및 운영 검증 NOT_RUN. P0.4 기존 단계 및 MERGE_HOLD 유지, P0.5 미착수.

2026-12-12 사용자 지정: P0.4-8 외부 비교 분석 영구 보존 DONE (문서 복원 범위, ae6169018272c3b738dedbe8d210bf114dc86d76, CI 48931132991 SUCCESS). P0.4 5/8 / IN_PROGRESS; 기존 단계 1~7 상태 유지. PR #5 Draft/MERGE_HOLD, P0.5 미착수. 전체 CPU/운영 인증 및 외부 파일별 재감사 미실행.

2026-12-12 P0.4-1 보완 C1: 사용자 지시로 이 세션은 P0.4-1 소스 분석만 진행한다. 입력 ae6169018272c3b738dedbe8d210bf114dc86d76, CI 48931132991 SUCCESS. 7/20 installer(clipstral/embeddings/OCR/image/image-h3/video/speech) mode 내부 주요 변경·실패·복구 근거와 SA01-F11/F12 소스 후보 기록. 20개 parser/27 template 기존 근거 유지. 다음: 남은 13개 text installer 및 공통 helper, root 전체 분기 및 다른 SA 안전 범위. 단계 1 OPEN; 병행 단계 8 수용으로 5/8 유지, 다른 단계 판정/위험 등록부/제품/운영 변경 없음. MERGE_HOLD 유지. [근거](audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 C2: 입력 23604a99e945d5fcfda119813b6de7e437961ed0, CI 48931809717 SUCCESS. 나머지 13개 엔진 installer의 주요 mode 내부 변경/실패/복구 및 공통 helper 선별 근거 분석, C1 포함 20/20 주요 mode 경계 기록. SA01-F13/F14 상세 소스 후보, 기존 SA02/04/05 근거 보강. 전체 helper/root 및 다른 SA 안전 범위 미완료. 다음: 공통 fetch/patch/PLE/file-checker/cleanup helper 전수 및 root 분기. 단계 1 OPEN, 다른 단계 판정 및 위험 등록부/제품/운영 변경 없음, MERGE_HOLD 유지. [근거](audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D1: 입력 154616739c9f13f6aa0aa501674f5398d8198a52, CI 48932661517 SUCCESS. 이전 미커밋 분석과 재조회 결과를 SA-01/02/04/05에 누적. lanes.sh 주요 함수 그룹, sglang/llamacpp helper, engine-preflight/secrets 분석, SA02-F06/SA04-F10 상세 소스 후보. C2의 vLLM/TensorFold 근거 유지. 호출자 전수 및 Python helper/PLE/file checker/root/다른 SA 안전 범위 미완료. 다음 D2: ckpt-fetch.py/gguf-fetch.py 및 patch/helper 내부. 단계 1 OPEN, 위험 등록부 및 다른 단계 판정/제품/운영 미변경, MERGE_HOLD. [근거](audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D2: 입력 ddaee8e7a4ab4745c149c9e0d59d0bc5a483a1b5, CI 48940154074 SUCCESS. ckpt-fetch/gguf-fetch/hf-progress 3개 전체 본문과 직접 호출자 선별, 기존 fixture 이름 조회. SA01-F15/SA04-F11 상세 소스 후보 및 기존 F10 보강. 실제 다운로드/fixture 실행 NOT_RUN, GGUF 관련 시험 위치 전수 미완료. 다음 D3 patch/helper, D4 PLE/file checker, D5 호출자 및 root/다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부 및 다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D3: 입력 cb03f9272a9b358e46d0599d5843ea2905986d03, 병행 head ce7c5f99340c5089f1a474f79e65766c573e71d7 CI 48951472261 SUCCESS. patch-yarn/patch-kv/patch-template/build-token-map 4개 본문, 선별 호출자 및 7개 fixture 파일 조회. SA01-F16/F17 상세 후보, SA04-F10 및 SA05-F10/SA09 근거 보강. SA08-F05 CLOSED/PASS 유지. 병행 research 변경 보존. 실제 patch/fixture 실행 NOT_RUN. 다음 D4 PLE/file-checker, D5 호출자/root 및 다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 보완 D4: 입력 7fe342b3477ffdc3fb44b224f6fb5a59a8a89aaf, CI 48951742335 SUCCESS. PLE/file checker/ATS 5개 본문 및 inventory blob 5/5, 선별 호출자/서비스/시험 3개. SA04-F12/F13/F14 상세 소스 후보, 기존 SA04-F03/F04/F05/F10 근거 보강. 실제 PLE copy/delete/ATS/fixture NOT_RUN. 다음 D5 공통 helper 호출자 전수, root 분기 및 다른 SA 안전 범위. 단계 1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 D5-A: 입력 0068e40b25cdea30c56a5890c24dbde2807ce19f CI 48956253732 SUCCESS; parent a226cc85e199630c9ef40d333f615c33617d07c3. 독립 run/prepare 및 추가 helper 8개 주요 내부/호출 경계, fixture 7개 조회. SA02-F07/SA04-F15/SA01-F18 후보. 병행 research 변경 5개 보존. D5 caller 전수/conformity CLI/default parser 미완료. 다음 D5-B lane_registry 및 20 installer caller mapping, root 및 다른 SA 안전 범위. 실제 실행/fixture NOT_RUN, 단계1 OPEN, 위험 등록부/다른 단계/제품/운영 미변경, MERGE_HOLD. [근거](audits/source-analysis/SA-01-INSTALL-UPDATE.md).

2026-12-12 P0.4-1 D5-B: 입력 594bc279aaca0e879f1a11f6f2a97c36edd9f465 CI 48964633856 SUCCESS, parent c7ad94ef126f8e0a16e3c10648351a5d2c5a4a67. lane_registry/conformity 잔여 및 20 installer 직접 helper 참조 인덱스, 기존 시험 소스, 6개 SA 기준 inventory gap 93/125(문자열 지표) 기록. SA09-F09 후보. 다음 E1 root install 전체 분기, E2-E4 및 G에서 간접/외부 caller 연결. 사용자 2026-12-12 명시: P0.4-1은 정적 소스 분석 및 문서 정리만 수행한다. 실제 Engine 실행, 서비스 전환, 신규 Fixture 시험 작성/실행 및 제품 코드 수정은 범위 제외. 기존 시험 소스와 기존 결과는 근거로 조회할 수 있으며 문서 CI 상태 확인은 유지. 신규 시험이나 실기 검증은 이 단계 완료 조건이 아니며 후속 Task의 검증 후보로만 기록한다. 기존 SA08-F05 수정 및 PASS 기록 보존. 단계1 OPEN, 다른 단계/위험 등록부/제품 미변경, MERGE_HOLD. [근거](audits/source-analysis/SA-01-INSTALL-UPDATE.md).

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

## 2026-12-13 P0.4-1 H 최종 문서 마감 (이전 판정; 아래 수용 정정 참조)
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


2026-12-13 P0.5 착수: 사용자 진행 승인으로 기존 착수 보류 해제. PR #5 MERGED, develop 5c5bfa09c519ea8690ab0dab507be0e5300f8426, 통합 platform-ci 49001461437 SUCCESS. 기존 P0.5 브랜치 동일 SHA에서 재개. P0.5-1 부분 근거: 3개 LICENSE 원문 조회 및 Orchestration tree/개별 MIT 허가 사용자 확인. 0/8, 다음 D-03 후보 파일/함수/줄/의존성 대조. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 이 변경의 CI/PR은 원격 확인.


2026-12-13 P0.5-1 부분 대조 A: 입력 4bb69b4cd672a5d2a56d2d019c2028a349727109, PR #6 OPEN Draft, platform-ci 49002995392 SUCCESS. 외부 고정 revision 18개 파일(각 원본 6개)의 blob/선언 행/직접 import 근거 기록. 전체 함수 및 파일별 권리 감사 아님. 0/8 유지. 다음 Studio benchmark/agent/engine 및 Orchestration launcher/guard/recipe 후보, Alzeo 기존 SA 범주 대조. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 대조 B: 입력 2fe61dde642725688bc703e3a233a7d4a6d115ba, CI 49003260572 SUCCESS, PR #6 Draft. Studio 잔여 명시 후보 13개 조회 및 선언/선별 import/Blob 기록, 누적 31개(Alzeo 6/Studio 19/Orchestration 6). 사용자 지시: 각 부분 종료마다 상세 근거·잔여 파일·재개 위치를 동일 커밋에 기록. 다음 Orchestration launcher/guard/recipe 6개(정확한 목록은 감사 상세), 이후 Alzeo 범주별 SA 대조. 0/8 유지; 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 대조 C: 입력 e00de22205d5b904e0147253ef7e774ecccddd0f, CI 49003725910 SUCCESS, PR #6 Draft. Orchestration 잔여 6개 고정 revision 본문/Blob/선별 선언·명령 근거 기록. 누적 명시 후보 37/37 (Alzeo 6/Studio 19/Orchestration 12), 전체 함수/권리/의존성 수용 아님. 다음 Alzeo installer/Lane/systemd/diagnostic/bench/tests 기존 SA-01/02/04/05/08/09 근거 대조 및 단계 1 수용 조건 확인. 상세 감사 문서에 재개 위치 보존. 0/8 유지, 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 D 및 단계 1 수용: 입력 b9677a1ac523ffe594f70d2769519603d4dfb104, CI 49003978283 SUCCESS, PR #6 Draft. Alzeo 계승/외부 비교/프로젝트 tree 3개 대조, R-01 명시 22개 경로 기준선/프로젝트 blob 22/22 동일, 7개 SA 상세 근거 연결, 추가 5개 직접 조회(Studio hostinfo/vitals/db/sparkrun_service, Alzeo sudoers 시험). A–D 누적 42개 고유 직접 조회. 단계 1 비교 근거 범위 DONE, 1/8; 파일별 권리/전이 의존성 및 미확인 경계 유지. 다음 P0.5-2 SA-10 실제 출처·이미지·pin·라이선스 근거 누적. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.
