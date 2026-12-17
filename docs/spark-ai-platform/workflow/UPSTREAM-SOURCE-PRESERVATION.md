# 외부 원본 소스 보존·복원 및 변경 비교 정책

상태: ACTIVE (정책). 실제 private mirror 3/3 및 고정 보호 tag/commit 4/4 원격 확인(SOURCE_REF_VERIFIED); R-01/R-02 로컬 Bundle 복원 PASS는 사용자 실행 출력, R-03 후속 Bundle/복원 UNKNOWN. 전체 객체·체크섬·서버 보호 설정의 독립 검증 미실행. [최신 보존 상태](UPSTREAM-ARCHIVE-STATUS.md)를 현재 상태의 기준으로 사용한다. 2026-12-15 사용자 요청. 관련 Task: P0.8 및 이후 P1~P9/유지보수. [Upstream 정책](../UPSTREAM-POLICY.md), [연구 인덱스](../research/README.md), [출처 pin manifest](../audits/external-repository-pins.json), [갱신 계획](../plans/P0.8-phase-closure/UPSTREAM-REVIEW-PLAN.md). 이 문서는 외부 소스 원본의 지속 비교 가능성을 규정한다. 실제 소스 복제/저장소 생성/외부 전송, artifact 다운로드, 운영·자동화 활성화는 이 정책 커밋으로 승인하거나 실행하지 않는다.

## 1. 정책 수립 당시 보존 상태와 최초 복구 기준 (역사적 기록)

P0.4-8은 최초 비교 분석 복원(연구 문서 18개, export 2,209줄, 고정 revision 파일 14개 선별 재조회) 범위 DONE이다. P0.5의 pin/notice·파일별 권리 자료는 근거 메타데이터이며 원본 Git 객체의 백업이 아니다. 과거 최초 비교의 정확 revision 일부 UNKNOWN을 유지한다. 아래는 입력 2d4a287e24b2f78e0dc0726b8d440feae9eb7621에서 확인한 기존 문서/브랜치 근거이며 현재 외부 HEAD 또는 실제 보존·복원 성공이 아니다.

| 연구 ID / 기준 종류 | 외부 고정 SHA | 기존 보존 근거 |
|---|---|---|
| R-01 계승 Alzeo | d4d82c196e378133670f1c8825537845974c0ce5 | 프로젝트 upstream/alzeo-baseline에 실제 ref 확인, P0.2 808 tree entries 대조 및 이력 PASS_WITH_LIMITATIONS; 전체 초기 migration/LFS/서버 객체 인증 아님 |
| R-01 비교 Alzeo | 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 | 비교 tree 809 entries 및 pin/분석 근거; 독립 보존 ref/백업 미확인 |
| R-02 Spark Studio | 6062680394b43e487a175c55c877350929fad2b6 | 비교 tree 329 entries 및 pin/분석 근거; 독립 보존 미확인 |
| R-03 Orchestration Stack | eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd | 비교 tree 138 entries 및 pin/분석 근거; 독립 보존 미확인, 권리 조건 별도 |

기준: [P0.2 이력 감사](../audits/GIT-HISTORY-PARITY.md), [P0.4-8 연구 기록](../research/README.md), [P0.5-3 수용](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-ACCEPTANCE.md), pin manifest. R-01~03은 연구 ID이며 권리 후보 ID와 다르다. 외부 저장소의 실제 접근성은 -1에서 재확인한다. 기존 P0.4-8/P0.5 완료 범위와 역사적 실패·제한을 변경하지 않는다.

## 2. 보존 영역 설계 및 승인 경계

- 개발 repo의 main/develop/계승 baseline 및 제품 소스와 외부 원본 보존 영역은 분리한다. Alzeo 최초 계승 ref는 불변 유지. 참고 저장소를 개발 repo의 branch/submodule/vendor로 통째로 넣지 않는다.
- 권리와 저장 위치/소유자/접근권한이 확인된 독립 관리 영역에 repository별 bare mirror와 immutable snapshot ref, 필요 시 독립 복구용 Git bundle을 사용한다. 보존 영역의 실제 위치(승인된 별도 private repository, 관리된 파일 저장소 등), 권한/비용/용량·보유 책임·백업 위치·보관 기간·복구 책임은 P0.8-4에서 결정하거나 명시적으로 차단한다. 비공개 저장이라고 복제/재배포 권리를 추정하지 않는다. 동일 호스트/계정의 단일 mirror만으로 독립 재해복구를 인증하지 않는다.
- 최초 고정 비교 revision, 이후 검토 기준과 신규 후보, 실제 채택 또는 보류 근거에 필요한 revision은 보호 ref로 유지한다. 예시: 보존 repo 내부의 refs/archive/r02/<full-sha>. upstream tracking ref와 분리하고 이미 존재하는 보호 ref는 다른 SHA로 갱신하지 않는다. 원격 mirror의 자동 prune/force sync/GC로 보호 ref와 참조 객체가 사라지지 않도록 구성한다. 삭제/retention 정리는 별도 승인과 참조/권리 검토 필요. mirror fetch의 refspec이 archive ref를 덮어쓰지 않는지 먼저 확인한다.
- 소스 보존 대상은 허가 범위의 Git commit/tree/blob/필요한 refs/tags. 서브모듈 gitlink 및 LFS pointer는 실제 payload와 별도 범위·권리·검증 상태로 기록한다. 모델/이미지/대형 바이너리/데이터/비밀·자격 증명의 자동 다운로드·실행·공개 전송 금지. Git 이력에 이러한 객체가 포함되어 전체 mirror가 부적합하면 허가된 snapshot/부분 근거 또는 메타데이터만 보존하고 FULL_ARCHIVE로 표시하지 않는다. R-03 사용자 보고 허가의 원문/권리자/범위와 G1~G8 및 제3자 권리 조건 유지.
- 원본 관측과 보존/검토/실제 채택은 별도 상태다. SHA/URL 또는 API 조회 성공은 독립 보존 증거가 아니다. 접근 실패·권리 차단 시 해당 범위 UNKNOWN/BLOCKED로 기록하고 과거 검토·채택 기록을 삭제하지 않는다. 보존 불가가 Phase 종료/해당 구현 착수에 미치는 영향은 기존 게이트로 평가한다. 독립 보존 없는 원본 의존 변경은 재현 가능하다고 주장하지 않는다.

## 3. 보존 및 비교 절차

| 순서 | 수행 원칙 (실제 보존은 승인 후) |
|---|---|
| 1. 확인 | repo ID/URL/ref/UTC/commit/tree, 기존 보존 및 관측/검토/채택 기준, 권리/공간/접근 확인. 고정 SHA 접근 실패는 변경 없음이 아님 |
| 2. 확보 | 승인된 격리 환경에서 원본 Git 객체 및 필요한 ref를 정확 SHA로 읽기 전용 확보. source mirror와 작업 repo를 분리, checkout/빌드/설치/실행 없음. 보호 ref 생성 및 기존 SHA 일치 검사 |
| 3. 검증 | commit/tree/전체 경로·mode/type/blob의 일치 범위, 누락 객체, Git fsck, shallow/partial 여부, LFS/submodule/제외 범위 확인. 실패 시 보존 상태 승격 금지 |
| 4. 백업·복원 | 허가된 보호 ref가 포함된 self-contained bundle 또는 독립 복구 사본. SHA-256/크기/보관 위치 식별자 기록; 격리 신규 저장소에서 원본 네트워크 없이 복원하여 보호 ref·commit/tree 및 객체 검증. incremental bundle이면 prerequisite 전체와 순서 검증. 단순 bundle verify만으로 복원 PASS 아님 |
| 5. 변경 비교 | 이전 검토 기준 A와 새 관측 후보 B의 commit graph, ancestry 및 diff. 추가/수정/삭제/rename, 라이선스/의존성/설정/보안 영향 기록. A/B 양쪽 확보 가능성과 검토 범위 구분 |
| 6. 프로젝트 대조 | 고정 develop D와 A/B의 실제 경로·기능·계약·채택 이력을 대조. Alzeo는 공통 조상/계승 delta 활용; 참고 저장소는 독립 이력이므로 경로·함수·기능/계약·Port Mapping 기반 비교(공통 조상 또는 직접 merge/cherry-pick 성공 가정 금지) |
| 7. 선별 적용 | 기존 ADOPT/ADAPT/ALREADY_PRESENT/DEFER/REJECT/BLOCKED 분류, 권리·위험·시험 검토 및 별도 sync/책임 Task PR. 원본→프로젝트 commit/path/hunk/기능 매핑과 rollback 단위를 기록. 전체 blind merge 금지 |
| 8. 갱신 | 실제 검토·보존·채택 상태와 PR/merge/CI를 각각 기록. 이전 보호 ref/backup/판정/backlog 유지. 검토 경계는 해당 범위가 실제 분류되고 미검토/누락이 없다는 근거가 있을 때만 이동 |

세 비교의 역할은 A→B 원본 변경, A↔D 기존 독자 변경/채택, B↔D 신규 반영 및 충돌 판단이다. 원본 이력 rewrite/non-ancestor·원본 삭제 시 자동 덮어쓰기/강제 sync 금지. 보존된 A로부터 복구·비교하고 신규 이력은 별도 후보로 등록한다. A가 없으면 원래 delta를 재구성했다고 주장하지 않으며 기존 연구와 확보 가능한 새 기준을 구분해 변경 검토를 보류 또는 재설정 승인·근거를 기록한다.

### 승인 후 로컬 격리 검증 명령의 예 (계획, NOT_RUN)

```sh
# 실제 repository path / exact ref는 승인된 환경 및 manifest에서 확인.
git -C "$ARCHIVE_REPO" rev-parse "$ARCHIVE_REF^{commit}"
git -C "$ARCHIVE_REPO" rev-parse "$ARCHIVE_REF^{tree}"
git -C "$ARCHIVE_REPO" fsck --full
git -C "$ARCHIVE_REPO" ls-tree -r -t "$ARCHIVE_REF"
git -C "$ARCHIVE_REPO" log --topo-order --oneline "$A..$B"
git -C "$ARCHIVE_REPO" diff --find-renames --name-status "$A" "$B"
# 별도 승인된 보관 경로 및 새 격리 복원 repo에서만 수행.
git -C "$ARCHIVE_REPO" bundle create "$BUNDLE" "$ARCHIVE_REF"
git -C "$ARCHIVE_REPO" bundle verify "$BUNDLE"
sha256sum "$BUNDLE"
git init --bare "$RESTORE_REPO"
git -C "$RESTORE_REPO" fetch "$BUNDLE" "$ARCHIVE_REF:$ARCHIVE_REF"
git -C "$RESTORE_REPO" fsck --full
git -C "$RESTORE_REPO" rev-parse "$ARCHIVE_REF^{commit}" "$ARCHIVE_REF^{tree}"
```

A/B ancestry 검증은 기존 Upstream 정책을 따른다. 복원 repo는 빈 새 경로, 외부 원격 접근 없이 검증한다. 실제 명령/환경/exit/비교 결과와 정확 보존 범위를 기록한다. fsck는 연결/객체 무결성 증거이며 원본 전체 역사/LFS payload/제3자 권리의 인증이 아니다. 해당 기능을 지원하지 않는 remote-only Agent는 계획 및 메타데이터 검토로 제한하고 실제 저장/복원은 NOT_RUN/BLOCKED로 보고한다.

## 4. 공통 Manifest 및 상태

P0.8-6의 예정 [UPSTREAM-SYNC-REGISTER.md] 경로(workflow/UPSTREAM-SYNC-REGISTER.md, 아직 미생성)에서 저장소별 보존 정보를 기존 관측·검토·채택 이력과 연결한다. 기존 pin/notice/inventory 자료는 역사적 고정 근거로 보존하며 역할을 중복시키지 않는다. 실제 생성할 기계 판독 Manifest의 위치/스키마/분할은 -4/-6에서 확정한다.

| 필드 그룹 | 최소 필드 |
|---|---|
| identity | research ID, canonical repo URL, source ref, observed UTC, exact commit/tree, tag, parent/ancestry, schema version |
| preservation | archive locator(비밀 없는 식별자), protected ref, capture timestamp, scope(full/partial/metadata), Git object/refs/tags/inventory 범위, LFS/submodule 및 제외/누락, 권리 근거, owner/access/retention |
| integrity | 실제 명령·환경/exit, tree/path/mode/type/blob 검증 범위·결과, fsck 상태, bundle SHA-256/size/prerequisites, backup ID, restore test evidence/일시 |
| comparison | 이전/신규 고정 SHA, project D, diff 범위·근거, R/C/D/F/SA/위험/권리/계약, 미검토/재검토 조건 |
| adoption | 원본 SHA별·필요 시 경로/hunk/기능 판정, 담당 Task, 적용 commit/PR/merge, 검증/rollback 및 backlog |

보존 상태 예: METADATA_ONLY, SOURCE_REF_VERIFIED (실제 고정 ref 접근만), ARCHIVE_VERIFIED (허가된 객체 범위 보존 및 무결성 확인), RESTORE_VERIFIED (별도 격리 복원 증거 있음), PARTIAL, BLOCKED, UNKNOWN. 보존 범위와 상태 및 복원/비교/권리의 개별 결과는 분리한다. 최초 Alzeo 기준선과 과거 P0.2 제한은 보존. 체크섬은 실제 생성·확인 전 기록하지 않는다.

## 5. P0.8 수용과 실행 제한

[갱신 계획](../plans/P0.8-phase-closure/UPSTREAM-REVIEW-PLAN.md)에 -1 보존/접근 실태, -2 분석 연결 및 delta, -3 권리/접근/장치 차단, -4 보존 방식·위치·권한·복원 기준과 실제 구축 담당/시점, -5.n 필요한 영향, -6 Manifest/추적, -7 정상·오류·복원 비교 시나리오, -8 준비도 및 착수 차단 판정을 배치한다. 실제 장치가 필요하면 승인 및 검증 책임/정확 수행 시점을 명시한다. P0.8 종료를 위해 모든 저장소를 무조건 복제하거나 권리를 해제하지 않는다. 반대로 미구축/미복원을 준비 완료로 위장하지 않는다. 필요한 원본 보존·비교 근거가 확보되지 않은 후속 채택은 차단하며 P1 착수와 Phase 0 종료에 필요한 조건은 별도로 평가한다. 계획 확정과 물리 보존/복원 시험 성공은 독립 결과로 기록한다. 최초 정책 수립 당시 15개 체크포인트/35개 Child; 이후 P9 추가로 현행 16개/41개. 기존 조건 및 별도 운영 승인 유지.

## 초기 구축 시도 및 차단 이력 (2026-12-15 사용자 요청)
[원본 보존 실행 절차](UPSTREAM-ARCHIVE-RUNBOOK.md)와 로컬 archive 도구를 연결한다. 사용자 승인된 원본 보존 작업을 시도했으나 실제 Git 네트워크 DNS 차단 및 독립 비공개 저장소 생성/Push 도구 부재. R-03 권리 원문/범위 게이트 유지. 실제 source archive/bundle 미생성, 격리 합성 시험 PASS만 별도 기록. 당시 실제 private 보관 위치 및 실행 결과는 운영자 환경에서 확인할 필요가 있었다. 이후 구축 결과는 아래 최신 기록을 따른다. 최초 최소 bundle 복원 검사는 권장하며 생략 시 NOT_RUN; 제품·실기 시험과 무관. 이전 정책의 실제 검증 요구와 미확인 상태는 유지.

## 사용자 별도 보존 영역 구축 결과 (2026-12-15)
[최신 보존 상태](UPSTREAM-ARCHIVE-STATUS.md): private mirror 3/3 확인, 고정 보호 tag와 직접 commit 조회 4/4 일치, R-01/R-02 로컬 RESTORE_VERIFIED 사용자 출력. R-03의 첫 권리 근거 차단 기록 및 후속 원격 확인을 구분하고 Bundle/복원 UNKNOWN, G7 기존 조건 유지. 원격 보호 정책 및 전체 객체/Bundle 체크섬 독립 검증은 미확인. 이전 DNS 차단은 역사적 근거이며 P0.8 단계별 수용은 별도.
