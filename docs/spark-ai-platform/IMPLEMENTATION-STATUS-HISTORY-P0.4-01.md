# 구현 상태 P0.4 전반

상태: HISTORICAL_RECORD / 원문 보존. 원본 문서 [IMPLEMENTATION-STATUS.md](IMPLEMENTATION-STATUS.md), 분할 입력 commit 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob b744a41e3864e8a33d9f8b86b6cb21c105445c4a, 원래 줄 77–143. 아래 본문은 해당 범위 원문이며 현재 지시/최신 판정은 상위 문서를 따른다.

---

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
