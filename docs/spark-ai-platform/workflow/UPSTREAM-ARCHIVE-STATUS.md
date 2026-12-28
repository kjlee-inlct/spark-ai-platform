# 외부 원본 보존 구축 상태

2026-12-15 사용자 로컬 구축 및 Push 완료 보고. 입력 78251d220ee3275f2385f0f0aeffd11e1dd848df, PR #9 Draft, platform-ci 49414449027 SUCCESS. [보존 정책](UPSTREAM-SOURCE-PRESERVATION.md), [실행 절차](UPSTREAM-ARCHIVE-RUNBOOK.md), [연구 인덱스](../research/README.md). 실제 GitHub 연결 도구의 읽기 전용 확인과 사용자 로컬 출력 근거를 구분한다. 제품 repo는 공개 상태이므로 비공개 mirror URL, 로컬 절대 경로, 허가 원문, raw manifest는 이 문서에 기록하지 않는다. 원본 코드/Bundle은 제품 repo에 포함하지 않는다.

## 1. 보존 원격 검증

2026-12-15 재확인: PR #9 입력 head `1ab9937ed53de708c41fe58f01e89dda825dce70`, platform-ci 49431639971 SUCCESS. 연결 도구로 세 repo의 private 설정 및 명시 `upstream/main` SHA 3/3, 아래 보호 tag가 해석되는 commit 4/4를 재조회해 기존 표와 모두 일치했다. 이번 재확인은 로컬 Bundle/전체 Git 객체/서버 ruleset 검증이 아니다.

| 연구 ID | 별도 보존 repo | 원격 공개 범위 | upstream/main 확인 SHA | 보호 tag의 정확한 commit 확인 |
|---|---|---|---|---|
| R-01 Alzeo | 운영자 관리 R-01 mirror | private 확인 | 403c88ea909ef70b83cfe1df20039c2a40acfd0b | 2/2 MATCH |
| R-02 Spark Studio | 운영자 관리 R-02 mirror | private 확인 | 6062680394b43e487a175c55c877350929fad2b6 | 1/1 MATCH |
| R-03 Orchestration Stack | 운영자 관리 R-03 mirror | private 확인 | eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd | 1/1 MATCH |

보호 tag와 commit SHA 직접 조회 양쪽 성공 (4/4):
- R-01 계승: refs/tags/archive/r01/d4d82c196e378133670f1c8825537845974c0ce5
- R-01 비교: refs/tags/archive/r01/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4
- R-02 비교: refs/tags/archive/r02/6062680394b43e487a175c55c877350929fad2b6
- R-03 비교: refs/tags/archive/r03/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd

각 mirror의 upstream/main과 upstream/ 브랜치 조회 성공. 보호 tag는 정해진 SHA의 ref가 존재한다는 증거이며 서버 측 tag 변경 방지 ruleset 활성화, 모든 원본 refs/tags/객체 완전성 및 실제 복원 성공을 의미하지 않는다. 초기 원격 응답은 전체 ref 목록 인증이 아니다. mirror default branch는 upstream/main과 다를 수 있으므로 관측 시 반드시 명시 upstream/main 또는 정확 SHA를 사용한다. 원본 HEAD와 mirror HEAD 동기화 여부는 별도 실제 비교 대상. Alzeo mirror의 upstream/main은 기존 비교 pin과 다르므로 신규 delta 후보로 등록하되 전체 검토/채택 완료로 처리하지 않는다.

## 2. 로컬 Bundle 및 복원

| ID | 사용자 제공 실행 출력 | 근거 수준 | 남은 확인 |
|---|---|---|---|
| R-01 | RESTORE_VERIFIED / restore PASS | USER_REPORTED_LOCAL_OUTPUT | Bundle SHA-256/bytes/manifest 및 전체 보존 범위 독립 대조 미실행 |
| R-02 | RESTORE_VERIFIED / restore PASS | USER_REPORTED_LOCAL_OUTPUT | Bundle SHA-256/bytes/manifest 및 전체 보존 범위 독립 대조 미실행 |
| R-03 | 첫 실행 BLOCKED (local author permission/scope evidence required); 이후 Push 완료 보고, 원격 보호 ref 확인 | 원격 SOURCE_REF_VERIFIED / 초기 로컬 BLOCKED 역사 보존 | 이후 Bundle·복원 실행 결과 UNKNOWN, G7 원문/범위 확인 미완료 |

R-01/R-02의 성공 출력은 이전에 차단된 ChatGPT 환경의 DNS 결과를 대체하는 실제 사용자 실행 근거다. 다만 로컬 파일이나 Bundle을 직접 읽지 않았으므로 independent restore PASS로 표기하지 않는다. R-03의 원격 보존 사실은 권리 확인/복원 성공으로 승격하지 않는다. 사용자 제공 허가 원문은 로컬에 유지하고 비민감 해시/확인 상태 및 범위만 필요한 시점에 기록한다. 기존 G1~G8, R09 조건부 및 B02 차단 유지. 실제 포팅 및 공개 재배포 없음.

## 3. 이후 관리

P0.8-1에서 세 저장소의 원본/보존 ref 및 현 상태를 재사용하고 현재 관측 HEAD와 고정 비교 pin을 구분한다. -2에서 Alzeo 56c3b64…→403c88e…의 변경 범위를 실제 ancestry/파일로 확인하고 다른 원본의 delta도 필요 범위만 조사한다. R-02/03 mirror upstream/main과 비교 pin 일치만으로 최신 원본에 변경이 없다고 판단하지 않는다. -3에서 권리·보존/복원 미확인 및 해소 책임, -4/-6에서 보존 위치 식별자/접근/Manifest/추적 정책, -7/-8에서 복원과 비교의 필요한 검증 및 실제 착수 차단을 평가한다.

보호 ref 변경/삭제 금지(정책). 기존 승인된 별도 private mirror에만 non-force push, 원본/제품 repo에 mirror push 금지. upstream ref 이동/삭제의 경우 보호 ref와 이전 Bundle을 보존하며 충돌/비조상 자동 강제 반영 금지. 추가 Bundle 재검증은 새 원본 확보 시 필요한 범위에서 수행한다. 당시 결과는 원본 보존의 선행 근거이며 P0.8-1 전체 완료가 아니었다(당시 0/15). 현재 P0.8-3 [차단 분류](../audits/P0.8-BLOCKER-DISPOSITION.md) 및 [CURRENT](CURRENT.md) 참조; 기존 35개 child 유지. 제품/실기/운영 시험 NOT_RUN/NOT_CERTIFIED.

2026-12-18 5R-1A: R-01 신규 관측 9255180436e10c7d47d8da339d9e6f0e18f6e9c7 (직전 보호/관측 403c88ea909ef70b83cfe1df20039c2a40acfd0b 이후 8 commits). 신규 SHA의 private mirror/보호 ref/Bundle/독립 복원은 UNKNOWN/NOT_RUN. 기존 기준선/보호 ref와 사용자 보고 복원 이력은 유지. [신규 delta](../plans/P1-core/P1.2-engine-contract/UPSTREAM-DELTA-2026-12-18.md). 자동 미러·포팅·삭제 없음.

2026-12-19 P1.3 착수: R-01 추가 관측 29a2c976035821a37375cc1d2d5e3a07f80fcca8 (직전 9255180436e10c7d47d8da339d9e6f0e18f6e9c7 이후 README-only 1 commit), 신규 mirror/보호 ref/Bundle/독립 복원 UNKNOWN/NOT_RUN, 이전 보존 기록 불변. [관측](UPSTREAM-SYNC-REGISTER.md). 신규 포팅/자동 mirror/삭제 없음.

2026-12-19 P1.3 체크 3 마감: R-01 `618a673d9d60d4e78f249e460c22c5ac70603c4a` 추가 README-only 1 commit 관측. 신규 mirror/보호 ref/Bundle/독립 복원 UNKNOWN/NOT_RUN. 기존 보존 이력/검토·채택 경계 보존, 신규 포팅/자동 mirror/삭제 없음. [갱신 기록](UPSTREAM-SYNC-REGISTER.md).

2026-12-19 P1.3 체크 4 제출 직전 R-01 `37081f5b4265170dd3fa0aa1a47d9a1c8ec49090` 추가 3 commits(README 및 SVG 이미지 4개). 신규 mirror/보호 ref/Bundle/독립 복원 UNKNOWN/NOT_RUN. 기존 이력 보존, 자동 포팅/미러/삭제 없음. [갱신](UPSTREAM-SYNC-REGISTER.md).

2026-12-20 참고 코드 ADAPT 재평가: R-03 공개 ref `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`의 README, LICENSE, gpu_admission, launcher, recipe_tool 조회 404. 운영자 관리 R-03 보존본에서 동일 pin recursive tree 138 entries/truncated=false 및 README, GPU admission, adaptive launcher, recipe converter, stable memory helper, large-model guard, 관련 시험 5개 원문 직접 조회 성공. LICENSE는 404 유지. 기존 pin 및 launcher/recipe/README historical blob 일치, 신규 선별 source/test blob은 [P1](../audits/P1-P2.2-SOURCE-REUSE-P1.md)·[P2](../audits/P1-P2.2-SOURCE-REUSE-P2.md)에 기록. 보존 pin의 기술적 읽기 가능성만 확인(SOURCE_REVIEWED), 최신 공개 HEAD·전체 원문·독립 Bundle 복원·G7 허가 범위는 미확인. private mirror URL/원문/허가 자료를 공개 제품 repo에 포함하지 않음. 권리 차단 유지, 포팅/실행/자동 mirror/삭제 없음.

2026-12-27 [P3.1 체크 2-D](../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-D-REFERENCE-READINESS.md): R-03 운영자 관리 private 보존본 pull 및 exact commit/5 source·시험 blob 조회 성공. LICENSE 404, 공개 upstream UNKNOWN, G7/Bundle 독립 복원 UNKNOWN, 채택 BLOCKED. 비공개 locator/권리 원문 기록 없음.
