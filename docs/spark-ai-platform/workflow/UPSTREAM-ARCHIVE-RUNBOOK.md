# 원본 Git 아카이브 구축 실행 절차

상태: 도구 구현 및 격리 합성 Git 시험 PASS; 사용자 별도 private mirror 3/3 구축 및 보호 commit 4/4 원격 확인. R-01/R-02 로컬 복원 성공 사용자 출력, R-03 후속 Bundle/복원 UNKNOWN. [최신 보존 상태](UPSTREAM-ARCHIVE-STATUS.md). 아래 초기 DNS/권리 차단은 역사적 실행 기록. 입력 d5cb81a221432b3ea62710b17ac06f6af0c05c2b, PR #9 Draft, CI 49395908825 SUCCESS. 사용자 2026-12-15 원본 mirror/복제/bundle 구축 요청. [원본 보존 규칙](UPSTREAM-SOURCE-PRESERVATION.md), [P0.8 계획](../plans/P0.8-phase-closure/implement_plan.md). P0.8 제품 코드/실제 장비 시험 제외는 유지. 이번 승인은 private 원본 보존 작업에 한정; 공개 재배포, 운영 변경, 무단 외부 전송, 제품 포팅 및 권리 해제 아님.

## 초기 접근 결과 (역사적 기록)

- 연결 도구의 세 비교 revision 조회 성공: R-01 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4, R-02 6062680394b43e487a175c55c877350929fad2b6, R-03 eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. SOURCE_REF_VERIFIED 범위(고정 commit API 조회만), 원본 객체 보존/복원 성공 아님.
- 격리 로컬 환경 Git 2.47.3, R-01/R-02 읽기 전용 git ls-remote 실제 실행 rc=128, Could not resolve host: github.com. 보존 도구 시도도 두 건 BLOCKED, 실행 종료 1, 빈 bare 초기화 및 실패 manifest만 생성, 실제 clone/fetch, bundle 미생성. R-03은 권리 원문/범위 확인 전 clone 미실행. 실제 restore NOT_RUN. GitHub 도구에 별도 비공개 repo 생성 및 Git 객체 Push 동작 없음, 현재 제품 repo public 확인. 원본 파일/Bundle을 공개 PR/Actions artifact로 올리지 않음. 당시 사용자 관리 비공개 개발 PC/저장 디스크에서 실행이 필요했다. 이후 실제 구축 상태는 최신 보존 상태 문서를 따른다.
- 이미 존재하는 Alzeo 계승 baseline과 P0.4-8/P0.5 완료·권리 조건 그대로 유지. 이번 부분 조회는 P0.8-1 전체 완료 아님.

## 로컬 구축 도구

[도구](../../../tools/upstream_archive.py), [시험](../../../tests/test_upstream_archive.py). Linux(Python 3.10+, Git, 파일 잠금 지원) 전용. 제품 repo 밖 소유자 private(0700) 경로 지정. 기본 모든 저장소이나 R-03은 운영자가 권리자 및 복제/보존 범위를 확인한 로컬 허가 원문 파일이 필요(해시만 저장, 파일 자동 검증/재배포 승인 아님). 기존 G1~G8·제3자 권리 유지. 소스 Git objects의 full history 범위에 대한 권리/데이터·자산·비밀 포함 여부를 운영자가 확인한 후 명시적 확인 옵션 사용. Git LFS payload/submodule repo/숨은 server refs는 수집 범위 밖. 모델/이미지 다운로드·실행·Push 없음. Git checkout이나 upstream 코드 실행 없음.

제품 repo에서 실행 예시 (개발 Ubuntu PC, 보존 위치는 예시):

```bash
python3 tools/upstream_archive.py \
    --root "$HOME/Workspace/spark-source-archives" \
    --repo r01 --repo r02 \
    --confirm-private-storage-and-rights \
    --restore-check
```

R-03의 원문 증거와 범위를 확인한 경우에만 `--repo r03 --r03-permission-file <실제_로컬_허가_파일>` 을 추가하거나 별도 실행. 부여되지 않은 권리를 추정하지 않는다. Bundle을 별도 디스크에 보관하려면 `--bundle-root <승인된_소유자_private_경로>` 지정. 기본 bundle 위치는 archive root 하위여서 같은 디스크의 사본이며 재해 복구용 독립 매체가 아니다. 위 경로/파일은 실제 존재 확인 후 실행. 반복 실행은 기존 보호 refs 및 이전 bundle을 보존하고 새 capture/bundle/manifest 생성. upstream ref 이동은 보호 refs와 분리된 tracking namespace에서만 수행하며 prune/Push 금지. 전체 Git 서버 mirror가 아닌 광고된 heads/tags 및 지정 commit 객체 보존이다.

기본 검증: mirror git fsck --full, exact pin/tree 인벤토리 및 SHA-256, bundle list-heads 대조, 빈 bare repo에서 bundle verify. 이 검증은 payload 실제 복원 PASS를 뜻하지 않는다. `--restore-check` 는 생성된 bundle을 일시적 별도 bare repo로 fetch, ref 동일성 및 fsck 확인(외부 네트워크 불필요, 제품/설치/실기 시험 없음). 최초 구축에는 최소 1회 권장, 이후 반복 여부는 정책/매체에 맞게 결정. 생략 시 restore NOT_RUN 기록. 실제 bundle SHA/크기/manifest 및 완료 상태는 도구 실행 출력으로 확인. 원본 없는 경우 PARTIAL/BLOCKED. R-03 권리 근거 미제공 시 BLOCKED. 종료 0은 선택된 저장소의 보존 범위 검증 성공; 1은 하나 이상 차단/부분 성공. raw manifest 경로·권리/민감 정보 공개 금지; 공유 가능한 비민감 SHA/상태만 영구 등록.

## 관련 검증

격리 로컬 합성 Git 저장소에서 실제 `python3 test_upstream_archive.py` 실행: 5 tests, rc=0, PASS. 최초 보존/verify-only 및 checksum, 후속 commit/삭제된 branch·tag의 객체·이전 bundle 보존 및 offline restore, 누락 pin PARTIAL, 작업 repo 내부 저장 거부, immutable ref 불일치 차단. 로컬 검증 도구 Git blob 1520e837062c3651b99c1bacd6a8852382e148c8 / SHA-256 e4330f8c17e390c1a7500dfc066d085f3691343a6dbd392622b86c1177979560. 시험 blob 64b53366cc55e9e7252076926777fd9d73866182. 원격 커밋 내용이 동일한지 조회 후 대조. 실제 세 외부 저장소 백업 또는 복원 성공을 뜻하지 않는다. 기존 필수 CI 및 P0.8 체크포인트는 유지; 별도 CI 트리거/자동 source upload 없음.

## 실제 사용자 구축 후 갱신 (2026-12-15)
[최신 보존 상태](UPSTREAM-ARCHIVE-STATUS.md)에 원격 확인·사용자 로컬 결과·제한을 분리했다. 도구 자체의 Push 금지는 유지하며, 운영자가 명시적으로 승인된 별도 private 보존 repo에 non-force Push한 건이다. 제품/원본 repo에 push --mirror 또는 force push 금지. 후속 사용 시 명시 upstream/main 또는 exact SHA 사용; private locator/허가 원문/raw manifest는 공개 문서에 넣지 않는다.
