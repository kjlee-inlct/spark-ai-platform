# SA-02 — Registry·자원 관측 및 최종 수용

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-02](SA-02-LIFECYCLE-CLEANUP.md), 분할 입력 commit 7ca443b84b2c367e53882e583151c978a1cd6322, 원본 blob 052bc305f877504cec6d07d4aa4718e6420e633f, 원래 줄 166–205. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 범위이며 최신 수용 판정과 전체 순서는 대표 문서를 따른다.

---

## 2026-12-12 P0.4-1 F-B2-B — Registry 관측 완전성·삭제 대상 식별·자동 정리
입력 1198c4f94474c89899c6fc794d7f9622bad2ecb2, CI 48985940240 SUCCESS. F-B2-A의 문서 경로 정정에 대한 기존 CI 성공 확인. 직전 세션의 실제 소스 조회 결과를 기존 후보와 대조해 기록한다.
| 파일 / blob SHA | 줄 | 관측된 경계 |
|---|---|---|
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 5550-5564,9478-9497,9500-9544 | 고정 unit 목록에서 읽기 오류를 빈 문자열로 대체, cache realpath dedup 및 hub 존재 확인. pin 재조회 결과의 missed를 partial로 사용; partial이면 모든 stray 삭제 거부. 개별 cache scan OSError는 skip하고 partial에 추가하지 않음. installed unit revision 문자열 보호. |
| 같은 파일 | 9550-9627 | Docker tag/digest listing, target checkpoint/draft/allow/parts 및 H3 encoder 관측, video refs/main, pin/parts 누락 unknown. 여러 cache에서 complete 후보 발견 가능; 현재 installed unit이 실제 읽는 cache의 identity 증명과 구분. |
| 같은 파일 | 8152-8208,8337-8348 | library-keep 이름/digest/ID 보호 및 scan 기반 enum, keep 파일 OSError는 빈 dict; scan enum exception은 거부. 별도 lane의 부분 모델 keep은 target complete 판정 및 allowlist 의존. |
| 같은 파일 | 8504-8526 | image unit 참조, unique size 조회, local built tag prefix 또는 registry inspect 성공으로 obtainable 판단, DockerRootDir 미조회 시 '/' mount fallback. 재생성 recipe/digest 동일성 보증 아님. |
| 같은 파일 | 8638-8716 | realpath dedup; Flash PLE unit mount/default의 패턴 파일과 완료 marker(본체 존재 시), Flash-Local mount/chosen/default 및 TABLE_COPIES 64hex 목록, regular/non-symlink file 및 .part, 목록 마지막. compile cache는 mount directory/ancestor 보존하되 unit read 실패 시 mount 목록 없음; speech WorkingDirectory 기반 child 목록. |
| 같은 파일 | 4887-4898,4955-4981 | pending .base 없으면 stale=False; 기존 base read/hash 오류는 stale=True. patch 대상은 PENDING_UNITS, source read 실패/--model-path 부재는 성공 no-op. target 기본값 및 revision main fallback, shell helper 호출 timeout 300. |
| 같은 파일 | 7494-7523,7526-7571,10515-10530 | video list 조회 예외 시 busy=False, individual poll unknown; handoff watcher generation/run change/terminal/missing 또는 deadline 후 staged unlink, turbo 해제, lock release; startup sweep는 busy guard 이후 두 폴더의 패턴 삭제. |
| 같은 파일 | 1350-1363 | proxy 실패 뒤 vLLM/llama.cpp/TensorFold direct abort 미지원 거부, 나머지 SGLang direct 호출; F-B2-A abort 마지막 분기 보강. |
| dashboard/registry.py / 14c9f22c35d28bbb8ec873b2a8e95482d46ad202 | 113-160,185-255 | cache/pin regex 추출, image rows parsing/engine name filtering; safetensors index 및 split/component/extra/GGUF 존재 검사. 파일 크기/hash의 실제 무결성 인증 아님. |
| 같은 파일 | 307-362,696-716 | incomplete 최근 mtime, stat 오류 skip, repo bytes st_ino dedup(논리 st_size), revision bytes dev+inode dedup, classify 최초 revision→pin var 및 repo membership, pinned/pin-elsewhere/stray/unmanaged. 물리 blocks/공유 store 및 실제 reader 증명과 구분. |

### 기존 후보 대조 및 추가 관측
- SA02-F10/F11 및 SA04-F07/F08/F15 보강: partial의 명시 보호는 유지하되 unreadable cache/unit/keep와 실제 부재를 구별해야 한다. library-keep OSError와 missing의 동일 반환, registry cache scan skip이 partial에 미반영, installed unit revision 검색의 불완전성은 동일 관측 계약 문제로 연결한다. 신규 중복 ID 생성하지 않음.
- SA04-F05/F10/F12/F13 보강: PLE 이름/manifest 및 non-symlink 보호, compile-cache mount 폴더 보존, snapshot existence 검사와 canonical owner/hash/physical usage의 구분. image obtainable prefix/registry inspect는 재현성 또는 provenance 인증 아님(SA01-F28).
- SA05-F10/SA02-F05 보강: pending base가 없는 legacy/불완전 상태와 정상 일치 구별, patch no-op 성공과 실제 patch 검증 분리. 기존 stale hash 및 retry 보호 유지.
- SA02-F13 (OBSERVED_SOURCE): cockpit.py 7494-7507/7514-7523/7537-7561/10515-10530. admission/startup sweep의 조회 실패=not busy와 poll unknown 처리 차이, handoff deadline 이후 lane job 잔존 가능성과 staged 파일 정리. 상태 UNKNOWN이면 보존하는 정책 및 run identity/파일 귀속, lock release와 실제 종료 구분 필요. SA02-F09/SA09 안전 경계 연결. 실제 위험 재현 없음.
- SA02-F12 보강: abort 마지막 unsupported/fallback 분기 확인. 기존 proxy-first 보호 유지.
F-B2-B 문서 반영 완료. SA01/02 IN_PROGRESS. 다음 F-B2-C 독립 도구 실제 호출자/잔여 plugin 및 E1 세부, F-C 수용 조건 대조. 신규 시험/실기/제품 변경 제외.

## P0.4-1 F 마감 — Lifecycle 분석 산출물
입력 800b98044a611621227a0d4a0a83369172f4a211, CI 48987847346 SUCCESS.
| 범위 | 누적 실제 근거 | 후속 설계 판단 |
|---|---|---|
| CLI 및 root | A~E4: switch/prepare/run/uninstall, mode별 변화/복구 | 명시 옵션과 사전 검사 REUSE; 전역 owner 및 rollback REFACTOR |
| systemd/launcher | A~D: 25 unit/2 launcher 및 공통 helper | 단위 실행 계약 조건부 REUSE; 독립 실행·재시작 통합 authority 필요 |
| UI/자동 | F-B1: action table, browser journey, job lock, autoheal/zombie/autofit/boot 및 direct guard | allowlist/lock/InvocationID 조건부 REUSE; 전역 lease·실패/취소 상태 REFACTOR |
| Cache/image/runtime/PLE | F-B2-A/B: plan/apply, refs, reader/mount, pending 및 staged cleanup | 재검사/keep/대상 제한 REUSE; 관측 UNKNOWN/공유 소유권/부분 변경 계약 보강 |
판정: **F 산출물 마감, SOURCE_REVIEWED (주요 운영 변경 경계)**. SA02-F01~F13 및 교차 근거 보존. 실제 시험 NOT_RUN.
명시적 미확인: 일부 간접/독립 caller, 세부 분기 및 모든 자동 경로의 전수 증명, 외부 프로세스와의 실제 경쟁 및 복구 검증. 미확인 안전 경계는 H 잔여 판정에 포함하고, 실제 구현/운영 시험은 후속 승인 범위로 구분한다. 전체 파트 수용 충족 선언 아님. F의 새 하위 단계 없이 G/H만 진행.

## P0.4-1 H 최종 판정
입력 8492b53014d06f1e6432a408f8f254eee4cbfce6, CI 48990965942 SUCCESS. 해당 파트 F/G 종합 산출물은 문서 범위에서 마감. 검토된 경계 SOURCE_REVIEWED, 미확인 범위는 위 F/G 절 참조. 전체 파트 수용은 IN_PROGRESS 유지(기존 수용 조건 부분 충족). 추가 하위 분석 단계 없음. [통합 인덱스](README.md)의 H 최종 판정과 동일. 실제 운영 NOT_RUN, 신규 시험 제외. 기존 모든 근거 보존.

## 2026-12-13 P0.4-1 최종 수용 정정
입력 2b939c096b665013a4736bfef39c640b131fb3d7, CI 48994167300 SUCCESS. 사용자 승인에 따라 해당 파트의 합의된 P0.4-1 분석 및 문서 범위 REVIEWED, 단계 1 DONE. 위 H의 IN_PROGRESS 수용 보류 판정은 이력으로 보존하고 본 판정으로 대체한다. F/G/H의 미확인 범위는 그대로 유지; 전체 안전 감사 수용 및 실제 시험과 구분한다. [통합 인덱스](README.md). 신규 분석/시험/제품 변경 없음.
