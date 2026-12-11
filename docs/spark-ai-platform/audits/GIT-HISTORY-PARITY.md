# P0.2 Git 이력 및 기준선 일치 감사

2026-12-11 / SOURCE_ONLY / PARTIAL. 입력 1fcb9864c3aa0342ae91b155493bae380102175d. 관련 Task P0.2. [기준선 감사](../BASELINE-AUDIT.md), [인벤토리](SOURCE-INVENTORY.md).

## 원격 관측
| 항목 | Origin | Upstream | 판정 |
|---|---|---|---|
| main | d4d82c196e378133670f1c8825537845974c0ce5 | d4d82c196e378133670f1c8825537845974c0ce5 | MATCH |
| upstream/alzeo-baseline | d4d82c196e378133670f1c8825537845974c0ce5 | 해당 없음 | 보존 |
| feat/platform-doctor | bc03cc8812430f433fed3870e596db4c31f1634f | 동일 | MATCH |
| claude/epic-mccarthy-evpuhg | c683c66e91bddf1cd73a348b7512614ddb9921e0 | 동일 | MATCH |
| develop | 8d47e5e271bc4320606a4761ff4a74f232974ce3 | 해당 없음 | ahead, ahead 9, behind 0 |

GitHub branches?per_page=100 응답: origin 7개, upstream 3개. 현재 관측된 upstream 3개 모두 origin의 동일 이름 ref와 일치. 초기 migration 전체 ref/tag manifest는 확보하지 못했으므로 과거 전체 ref 보존을 증명하지 않는다.

기준 commit tree: 540d71728bda96b1af131228c85d8c53d4b917bf; upstream tree: 540d71728bda96b1af131228c85d8c53d4b917bf. 양쪽 recursive tree 808개, truncated=false, path/mode/type/SHA/size 전체 비교 MATCH. Parent origin 15e5568d568c234ec1a05539ad8d6cc4c5e9778e; upstream 15e5568d568c234ec1a05539ad8d6cc4c5e9778e. 동일 commit/tree 참조는 전체 객체 보유 또는 무결성 증명이 아니다.

## 검증 제한
| 항목 | 결과 | 근거 |
|---|---|---|
| tags | BLOCKED | 양쪽 /tags?per_page=100 connector HTTP 400 (허용 endpoint 아님) |
| Submodule | SNAPSHOT_NO_GITLINK | 기준선 양쪽 및 현재 task tree에서 mode 160000 없음, .gitmodules 없음. 전체 역사 미검증 |
| LFS | PARTIAL | 기준선 양쪽 및 현재 task tree에 .gitattributes 없음; pointer/전체 역사/LFS object 무결성 미검증 |
| 로컬 Git | AVAILABLE | git version 2.47.3 |
| Git LFS CLI | BLOCKED | git lfs version: git 명령 아님 |
| 로컬 upstream refs | BLOCKED | git ls-remote --heads --tags https://github.com/hasso5703/alzeo.git: rc=128, Could not resolve host: github.com |
| 로컬 origin refs | BLOCKED | git ls-remote --heads --tags https://github.com/kjlee-inlct/spark-ai-platform.git: rc=128, 동일 DNS 실패 |
| git fsck --full | NOT_RUN / BLOCKED | 실제 대상 clone 확보 불가; 빈 임시 저장소 검사로 대체하지 않음 |

## 재개
접근 가능한 격리 clone에서 기존 migration manifest와 refs/tags 비교, git fsck --full, LFS pointer 및 object 검증을 수행한다. 기존 [기준선 감사](../BASELINE-AUDIT.md)의 명령과 정책을 유지한다. 현재 전체 이력 parity는 미검증이며 P0.2 이력 체크는 미완료 상태를 유지한다. 운영 변경 없음.

## 2026-12-11 / 차단 해소 시도: 격리 CI
기준 929be41ec11ffad4b85213f3adbed9715bfa6e05, 기존 platform-ci 48755301870 SUCCESS. 로컬 DNS 및 connector tag 제한을 우회하기 위해 P0.2 PR에 한정된 격리 runner의 이력 근거 job을 추가한다. tools/git_history_audit.py는 공개 refs/tags 및 peeled ref를 읽고, 전체 checkout 여부, 기준 객체, HEAD 조상 관계, git fsck --full, 로컬 LFS pointer 목록을 확인한다. 모델/LFS object 다운로드 및 운영 변경은 수행하지 않는다. LFS object 무결성 및 최초 migration manifest는 여전히 미확인이다. 신규 job 실행 결과는 아직 NOT_RUN이며 기존 제한 기록은 보존한다. 전체 parity 성공으로 해석하지 않는다.
