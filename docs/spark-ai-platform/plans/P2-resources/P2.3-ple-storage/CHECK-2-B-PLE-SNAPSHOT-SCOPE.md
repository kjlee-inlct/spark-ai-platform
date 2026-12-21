# P2.3 체크 2-B — 원본 snapshot·공유 blob 경계

2026-12-21 KST / SOURCE_ONLY / P2.3 1/5. 입력 PR #16 Draft head 110410c6278bbccebb35957d9167bf3a2837ba27, tree 59371ec5a492d11e4ac03714cb8138dddddcdba6, develop be3d51d89127201d07f12b0dfba8b05544e43aac (4 ahead/0 behind, clean), [CI 50695184143](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50695184143) SUCCESS, policy 156431226457 31/31 및 선택 2 SKIPPED. [체크 1](CHECK-1-INPUT-REVIEW.md) 및 [2-A](CHECK-2-ORIGINAL-PLE-PATCH.md) 보존.

## 1. 원본 계승 및 결함

- Alzeo lanes/ple-table.py 원본 blob 0dc953032a773a4019c4c8d39a5d5862a29016b8, 현재 입력 e3a004df1a814cab0560f118f7f2aa47437b4cff, table_files/where/replacement/room. table_files는 index의 절대/상위 상대 경로, 타 repo 또는 임의 64-hex 파일을 거부하지 않으며 최종 resolve basename을 논리 identity로 사용. replacement는 own blobs containment 때문에 정상 공유 store link도 거부. room은 모든 SystemExit를 미다운로드로 처리. D-P23-03 (PS-03/04/08, SA04-F04/F10/F12/F14).
- 실제 dashboard/registry.py blob 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 L447–450 _hop, L464–584 repo_deletion_plan/hub_bytes, L677–679 upstream_verdict: repository blob의 Hub SHA와 공유 store의 이름이 다를 수 있고 repository 전체가 다른 disk를 가리킬 수 있다. dashboard/tests/test_registry_delete_repo.py blob 5aefaad67b3030d2b785a050b35b000801d273f9 L38–65, L306–318, L327–339 실제 공급 형태. 첫 hop 보존·canonical backing 경계 기존 개념 REUSE/EXTEND, 삭제/refs writer 호출 없음.
- Caller lanes/install-flash-local.sh blob be99cb7a26c2a3953b51efa677df41952a338731 L214–216,345–397,469: check/room/copy/mounts/named, pin 명시 및 미다운로드 update 렌더. 변경 없음. systemd/qwen38-flash-local.service.template mount 생성 경계 유지. REPO/REV 실제 고정 pin 사용.
- 외부 참고 원문/시험은 동일 고정 입력의 [체크 1 R-02/R-03 비교](CHECK-1-INPUT-REVIEW.md) 결과 재사용. 조사 범위에서 동등 PLE snapshot/shared store 검증 구현 미확인. 외부 포팅/신규 의존/신규 관리 계층 없음, G7/R09/B02/B03 불변.

## 2. 변경 및 범위

| 결함/시험 | 최소 변경 | 상태 |
|---|---|---|
| D-P23-03 / PS-03/04 | repo/revision component 및 snapshot 상대 경로 검사, index 파일(regular 또는 repo의 40/64 hex blob) 및 shard first hop 검증; logical repo blob ID, own 또는 hub/blobs/2hex/64hex shared backing, 정규 파일 및 조회 당시 link/target dev+ino 일치. malformed index 실패, 유효 경로의 미다운로드만 code 2. | 정적/격리 경계 SOURCE_VERIFIED |
| D-P23-02/03 | replacement 동일 검사. 명시 pin은 logical repo blob 이름 비교(dangling link에도 적용), 미다운로드 유효 path의 기존 named/mounts placeholder 보존. | 좁은 회귀 PASS |
| D-P23-01/03 | 명시/기본 copy folder에서 lexical cache 및 현재 요청의 relocated repo/replacement/shared store canonical root 보호. 미사용 in-place 경로 유지. | 좁은 회귀 PASS |
| D-P23-03 / PS-08 | room은 missing code 2만 추정 fallback, 경로 오류/형식 오류 거부. 기존 사전 download room 출력 보존. | 좁은 회귀 PASS |

전체 repo relocation, nested tensor 상대 경로, cache root symlink, shared store logical/physical 이름 차이를 유지한다. snapshot·blobs **하위 디렉터리 자체**가 repo 외부를 향하는 별도 alias, direct shard→타 repo/임의 파일, 탈출하는 snapshot name은 검증되지 않은 경로로 거부한다. 전체 repo 또는 명시 cache root relocation과 구분. 기존 copy SHA/fsync/rename 유지; logical copy/hash/mount 문자열 및 alias backing bytes 읽기. 실제 Docker mount 해석, external shared backing/FS별 용량, .refs/owner/lease, root fd 및 open 시점 경합, byte hash(특히 in-place/size-only mount), ATS exact device/freshness, manifest 완료 시점/상주량 미수용. 새 admission/release 허용 증명 아님. 기존 room in-place 분기는 공간 검사가 불필요하다는 의미, manifest/identity PASS 아님.

## 3. 신규 확인 결함 D-P23-06 — BLOCKED (SA04-F05/F13)

기존 keep_list는 고정 .qwen38-ple-copies.part에 write_text, copy는 고정 shard .part에 shutil.copyfile 후 hash/fsync/rename. 경로 엔트리 자체의 symlink/hardlink, 소유자, 경합 검증 없음. 기존 FakeCache/TableFiles의 각 독립 tempdir에서 외부 sentinel(같은 테스트 tempdir 안, copy folder 밖) 연결을 만들어 기존 copy 실행:
- shard part symlink: rc 0, sentinel_changed True.
- shard part hardlink: rc 0, sentinel_changed True.
- manifest part symlink: rc 0, sentinel_changed True.

실제 운영 경로/파일에는 접근하지 않았다. 재현된 기존 결함이며 체크 2 종료 전 **고정 임시 파일 및 manifest reader/writer의 안전한 기존 경로 보강**을 진행. 정상 interrupted copy resume/fsync/rename, 소유 manifest 및 unit 이름 유지, 외부 파일 손상/예외 시 보존, 정규 파일/owner/nlink 검증 시험. size-only copy alias 및 stale 참조도 점검. 전체 root handle/동시 writer 및 active reader lease/atomic settlement는 P3/P5/P8 기존 단일 권한 경계와 연결; 취약한 원본 writer를 신규 자동 admission 증거로 사용 금지. 보안 결함 미해결 상태라 PR #16 Merge 금지. 새로운 writer/lock 서비스 신설이나 실기 변경 아님.

## 4. 실제 검증

기존 tempdir FakeCache/Box 사용, 새 fixture 파일 없음. Python 3.12.16 uid 1000.
- RED 입력: TableFiles 신규 6개 실행 → 5개 test FAIL(절대/상대 2 subtest 포함 총 6 failures), 기존 relocation/index blob 1 PASS. relocated repo 원래/실제 경로 copy folder check 1 test FAIL(2 subtests) 별도 재현 후 수정.
- GREEN 최종 source blob e2217c81190df9b115346bcb3500fa242a7a43af, test blobs 4f57edfd5a18b3d214bcccf5d54ed758ac48362c / 7724cb849c660d9f9862cfda1dcc38bd33deb8a8: PYTHONDONTWRITEBYTECODE=1 python3 tests/test_ple_table.py (29/29), PYTHONDONTWRITEBYTECODE=1 python3 tests/test_flash_local_stage.py TheHeadNotFetchedYetWaitsForTheLoad TheStagedUnit CopiesDeletedAreTheLoadsToMakeAgain (27/27) PASS. 총 56/56. 기존 late mount test ResourceWarning 2건은 기존 후보 유지. D-P23-06 실증은 별개 FAIL(미해결), 56건 PASS에 포함하지 않음.
- 기존 platform-ci 2-A step 명령 변경 없이 29+7=36건(두 script/class) 실행 예정, 신규 CI PENDING. 제품/GB10, 실제 GPU/engine/service/mount/다운로드, 전체 P9 NOT_RUN.
- 체크 2 전체 미완료 1/5. 다음 D-P23-06 및 capability/manifest/관측 경계, D-P23-04/05 체크 3, 이후 4~5 순서 유지.

로컬 최종 검증: 문서/Task/경로 1482 PASS, 변경 문법 21개 대상 PASS, layout 8/8, policy 9/9, git diff --cached --check PASS.

2026-12-21 입력 2-B head f670811980a7ae7eaa62cbc829e00a022fda8ee8 / CI 50705742026 SUCCESS. D-P23-06 [2-C 실제 보강](CHECK-2-C-PLE-WRITER-BOUNDARY.md) 정적 alias SOURCE_VERIFIED; 경합/운영 미확인 유지. 위 BLOCKED는 당시 기록.
