# CI 실행 정책

Task: GOV-01 / 사용자 지시 2026-12-11. 일반 개발 PR 통합과 전체 검증·운영 인증을 분리한다.

- platform-ci: P2.2 체크 3 원본 패치 범위의 한정 처분 후에도 D1~D5 합성 자산 DEFER/HOLD를 유지하며 기존 정책 검사기로 보호 pin·신규 자원 경로를 검증한다([해소 절차](../plans/P2-resources/P2.2-memory-policy/SOURCE-FIRST-ARCHITECTURE-HOLD.md)). 모든 PR 및 main/develop push에서 경량 문서/경로/Task/문법 검사. 일반 Task PR의 필수 CI Gate. 변경 기능의 최소 핵심 단위·좁은 계약 및 변경 관련 필수 안전/통합/보안 시험과 diff 검토도 수행한다. 상세 variant/광범위 통합은 명시적 P9 이관 대상이다.
- 기존 ci.yml: 전체 CPU 회귀는 수동 실행 전용, 선택적 진단 및 Phase/Release 수용 근거로 사용한다. 일반 PR 또는 push에서 자동 실행하지 않으며 전체 CPU 회귀 성공·실행 여부는 일반 Task Merge의 필수 요소가 아니다.
- nightly 및 pin-watch: 수동 실행 전용. 외부 호출/Issue 작성 가능성에 유의. 실제 GPU 시험은 별도 승인. 운영 장비에서 CI 실행 금지.
- 전체 회귀, 실제 GPU 시험 및 운영 인증은 일반 Task PR Merge와 별개다. 해당 결과가 없거나 관련 없는 선택적 CI가 실패해도 그것만으로 Merge를 차단하지 않는다. 단, 알려진 변경 관련 기능/보안 결함이나 필수 경량 CI 및 관련 시험 실패는 해결하거나 명시적으로 차단 기록한다.
- CI 변경 자체의 필수 검증: 정책 검사 단위시험, 경로/링크 회귀, Workflow 트리거 및 diff 검토. 실패 검사 무조건 제거 금지. 기존 안전성, offline guard, mutation, coverage, sudoers 등 전체 회귀 검사는 수동 경로에 보존.
- 선택적 시험 미실행은 NOT_RUN 또는 SKIPPED_BY_POLICY, 실패는 FAIL로 기록한다. PASS로 바꾸지 않는다. 일반 PR Merge를 운영 인증으로 해석하지 않는다.
- 전체 회귀의 기존 로컬 진입점 tools/ci-local.sh 유지. Phase/Release/운영 수용은 별도의 해당 계획 및 증거에 따라 판정한다. 실제 운영 인증과 main 릴리스에는 기존 별도 승인 조건 유지.

2026-12-16 [구현 우선 및 P9 집중 검증](IMPLEMENTATION-VALIDATION-POLICY.md): P1~P8 소스 수용 후 P9 전체 검증. 기존 workflow와 필수 검사 변경 없음. 알려진 관련 결함, 필수 검증 실패 및 권리 차단 이관으로 우회 금지. 이관은 실제 PASS가 아님.

- 2026-12-20 [중간 운용 호환성](REFERENCE-REUSE-STANDARD.md): 기존 경로 보존 및 참조 코드 선행 확인은 변경 관련 최소 회귀/코드 검토 및 PR 체크리스트에서 확인한다. 전체 CPU/GB10 필수화 또는 자동 운영 배포를 의미하지 않는다. 알려진 변경 관련 기존 기능 회귀는 차단한다.

2026-12-20 체크 3 한정 처분: 기존 4개 합성 자산 보호, 신규 core/resources 경로 차단 및 관련 시험은 변경·완화하지 않는다. 원본/기존 관측 경로의 최소 패치만 다음 체크에서 진행 가능. [최종 처분](../plans/P2-resources/P2.2-memory-policy/CHECK-3-PATCH-CONTRACT-ALIGNMENT.md).

2026-12-21 P2.3 체크 2-A: 기존 PLE copy/path 및 명시 artifact pin 회귀 보존을 위해 policy에 기존 격리 `tests/test_ple_table.py`와 `tests/test_flash_local_stage.py TheHeadNotFetchedYetWaitsForTheLoad` (26건) 한 단계 추가. [관련 시험 근거](../plans/P2-resources/P2.3-ple-storage/CHECK-2-ORIGINAL-PLE-PATCH.md). 전체 CPU/실기 인증 요구를 추가하지 않으며 기존 필수 검사 유지.

2026-12-21 P2.3 체크 2-B: 기존 PLE step의 test file/class 자체에 10개 관련 회귀 추가(29+7=36건, workflow 변경 없음); [검증 근거](../plans/P2-resources/P2.3-ple-storage/CHECK-2-B-PLE-SNAPSHOT-SCOPE.md). 새로운 전체/실기 게이트 없음.

2026-12-21 2-C 기존 PLE 검증에 6개 회귀 추가(35+7=42), workflow·기존 게이트 유지. [2-C](../plans/P2-resources/P2.3-ple-storage/CHECK-2-C-PLE-WRITER-BOUNDARY.md).

2026-12-21 P2.3 2-D 기존 PLE policy step 확대(35 PLE + 20 ATS + 30 Stage/복구 = 85건), Resource 49+8 기존 단계 유지. [근거](../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md). 변경 관련 격리 시험만, 새로운 전체/실기 조건 없음.

2026-12-21 2-D [정정](../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md#5-동결-충돌-정정-및-재검증-2026-12-21): 85 PASS 제출 이후 필수 CI 50720103642 FAIL, 기존 frozen profile-pins 검사 변경 금지. installer 복구 후 원본 84 PASS/2 XFAIL(차단 caller 명시, PASS 아님), Resource 57 PASS, 다른 필수 단계 유지. P2.3 Merge 차단 해소 전까지 금지.

2026-12-21 독립 [3-A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-A-REGISTRY-DEVICE-INODE.md) 관련 Registry 33건 추가, 기존 PLE XFAIL 및 실패 이력 보존. 전체/실기 게이트 없음.

2026-12-21 독립 [3-B](../plans/P2-resources/P2.3-ple-storage/CHECK-3-B-DISK-AVAILABILITY.md) 공유 가용량 및 원본 caller 62건을 platform-ci에 한 단계 추가, 기존 필수/실패/XFAIL 및 P9 전체/실기 경계 유지.

2026-12-21 독립 [3-C1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md) 기존 공통 디스크 단계 62→122건 확대(신규·기존 vLLM, Switch, ckpt-fetch, 준비 회귀), 기존 필수/실패/XFAIL 및 P9 경계 유지.

2026-12-21 [3-C1 정정](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md#4-제출-ci-실패-및-원본-복구-2026-12-21): CI 50731864683 FAIL(LegacyCatalog reference Switch blob). 검증 규칙 유지/원본 byte exact 복구. 해당 단계 121 PASS 및 신규 3 XFAIL(기존 성공 검증 약화 없음), D-P23-10 BLOCKED 및 기존 D-P23-08 XFAIL 2 유지.

2026-12-21 독립 [3-C2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md) 설치 디스크 경계 관련 100 methods 한 단계 추가, 기존 게이트·XFAIL 5 유지. 실제 runner 용량에 의존하던 준비 fixture는 df 모의값 격리, 경계 시험 별도 유지.

2026-12-22 [3-D1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md) 기존 fetch 시험 38→42건, HF progress/one_fetch/Xet 관련 47건 한 단계 추가, 기존 경량 필수 및 XFAIL 5 보존. ckpt_whole 8 로컬 추가 회귀, 전체/P9 미실행.

2026-12-22 [3-D2A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) 기존 동일 단계 fetch 42→46, progress 34→37, one_fetch/Xet 유지(합 96 PASS), ckpt_whole 8 로컬 추가 회귀. 신규 workflow 추가 없음, 기존 필수 및 XFAIL 5 보존.

2026-12-22 3-D2A 제출 CI 50930455968 FAIL(기존 메시지 정적 assertion). [3-D2B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) 실제 오류 문구/단위 및 fetch 미호출 검증 강화, 공통 디스크 단계 Text 2개 및 vLLM 기존 파일 신규 3 methods 반영. 3개 관련 policy 단계 284 PASS/3 XFAIL 로컬, 원격 exact CI 확인. 다른 필수·동결 규칙 및 XFAIL 5 유지.

2026-12-22 3-D2B1 exact CI 50932417905 SUCCESS. [3-D2B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 기존 3 policy 단계 내 신규 8 methods(HF 3, 멀티모달/Video 5), 총 292 PASS/3 기존 XFAIL 로컬. workflow·기존 필수 게이트 변경 없음. 동결 및 5 XFAIL 유지, 원격 exact CI 확인.

2026-12-22 3-D2B2 exact CI 50940263516 SUCCESS. [3-D3A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) 기존 Registry 필수 단계 내 신규 8 methods, 41 PASS + 관련 기존 20+40 PASS. workflow·필수 게이트 변경 없음, 5 기존 XFAIL Merge BLOCKED, 원격 exact CI 확인.

2026-12-26 3-D3A exact CI 50946783483 SUCCESS. [3-D3B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) 기존 Registry 필수 단계 45 PASS + 신규 실제 Cockpit caller 3 methods를 필수 단계에 명시(기존 35 단계 유지), 관련 기존 plan/recipe 등 143 PASS 로컬; Legacy pin 직접 수정 실패 복구, 44+12 PASS. 원격 exact CI 확인 예정, 5 기존 XFAIL Merge BLOCKED.

2026-12-26 [3-D3B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) 기존 Registry 필수 step에 repo plan 모듈과 실제 named-ref consumer method를 추가. 기존 경량 35 steps와 pin 정책 유지. [3-D3C](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3C-PLE-SIZE-BOUNDARY.md)는 기존 PLE step에 포함.

2026-12-26 [D-P23-08/10 처분](../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md): profile-pins의 갱신된 exact fixture hash와 역사 provenance 확인 시험 1개(정책 10/10), 기존 디스크 step에 실제 symlink/shared room 회귀 4/4 추가. 기존 FAIL 이력, 3개 합성 동결/신규 경로 차단 및 경량 필수 단계 유지. 새 CI 확인 예정.

2026-12-26 D-P23-08/10 exact CI 51928825336 SUCCESS: 정책 35/35, 선택 2 SKIPPED, 두 원본 caller 5 former XFAIL 정상 PASS. [근거](../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md).

2026-12-27 [P2.3 3-E](../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md): 기존 경량 디스크 step에 Root disk/전체 Docker/df unknown·same-device 기존 시험 선택 추가, 정책 exact pin 검사 역사 보존 강화. 원격 CI 대기.

2026-12-27 CI 51979245304 SUCCESS(35/35, 2 SKIPPED), [3-E](../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) 변경 관련 필수 단계와 exact pin 검증 수용.

2026-12-27 [P2.3 체크 5-A](../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md): 기존 정책 검사 step에 tests/test_p23_transfer_manifest.py 정적 7 methods 추가. 기존 workflow trigger/권한/steps 및 검사 유지, 전체 P9/실기 게이트 추가 없음. 정책 10/10·layout 8/8·신규 7/7 및 대표 67/67 로컬 PASS, exact CI 대기.

2026-12-27 [P3.1 체크 1 D-P31-01](../plans/P3-orchestration/P3.1-runtime-journal/CHECK-1-INPUT-REVIEW.md): 기존 Cockpit GPU 관측 시간 및 UNKNOWN 단계에 기존 one-engine gate suite 선택을 추가(최종 48 PASS, 동시성 6 PASS 로컬). 필수 36 단계 유지. 제출 exact CI 대기/선택 및 전체 검증 미승격.

2026-12-27 D-P31-01 제출 CI 52111634277 SUCCESS 36/36, 선택 2 SKIPPED. [D-P31-02](../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-A-LEGACY-JOURNAL.md) 기존 Cockpit 단계에 원본 journal bounded class 선택 추가(54 PASS 로컬), 게이트 단계 수 동일, 제출 CI 대기.

2026-12-27 D-P31-02 exact CI 52112421716 SUCCESS 36/36, 선택 2 SKIPPED. [D-P31-03](../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-B-AUDIT-CONSUMER.md) 기존 공통 디스크 및 준비 경계에 installer early-restart module 추가(16 PASS), P1 exact pin/historical regression 갱신, 36 단계 유지, 제출 CI 대기.

2026-12-27 D-P31-03 exact CI 52113394776 SUCCESS 36/36, 선택 2 SKIPPED. [D-P31-04](../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-C-JOURNAL-TAIL.md) 기존 Cockpit 단계 내 journal class 3 tests 보강, 명령/단계 수 36 불변, 로컬 57 PASS 및 추가 동시성 7 PASS. 제출 exact CI 대기.

2026-12-27 D-P31-04 exact CI 52114035347 SUCCESS 36/36, 선택 2 SKIPPED. [2-D](../plans/P3-orchestration/P3.1-runtime-journal/CHECK-2-D-REFERENCE-READINESS.md) source-only 참고 원문/판정 기록, 제품/시험/CI selector 변경 없음.
