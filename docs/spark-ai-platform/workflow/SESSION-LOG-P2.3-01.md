# 세션 로그 — P2.3-01

2026-12-21 KST: P2.2 5/5 DONE 원본 패치 SOURCE_VERIFIED + TEST_DEFERRED, PR #15 MERGED, 최종 head `e9f13f6878953d8c87df34812ea02558767e39b8` / [PR CI 50688076263](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50688076263) SUCCESS; develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, tree `961d39e018fff34d63560cede4fd86a20c39ab39`, [push CI 50688314815](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50688314815) SUCCESS, policy 156409442306 30/30, 선택 2 SKIPPED. Merge 부모 3037677434886a569dd64232cde22311cc80db23 및 e9f13f6878953d8c87df34812ea02558767e39b8, Alzeo baseline ancestor 보존. D1~D5 HOLD/33 BLOCKED/30 TEST_DEFERRED/MP 63 전체 P9 NOT_RUN; 신설 실제 자동 관리/권한 증명 아님. SOURCE_ONLY, GB10 NOT_RUN, 운영 NOT_CERTIFIED. [착수 입력](../plans/P2-resources/P2.3-ple-storage/START-READINESS.md). P2.3 0/5, branch feat/p2.3-ple-storage 준비, PR #16 Draft. 기존 P2.2 기록 보존. 신규 제품/시험 미착수; 준비 PR exact CI 다음 체크 1.

2026-12-21 PR #16 Draft 확인. 초기 준비 head f5a6de7f42b28271e677d5acef71728bc4108b21, tree 6078ffacba224961a8d5c9fd7e59bc4a8c0be0d3, 12/12 blob·fetch tree exact. CI 50688681244 진행 중. 0/5, 번호 반영 후 최신 CI 확인.

2026-12-21 체크 1 완료 1/5. 준비 head a37e04be592a88fb2d67d356ddbc133e41f3ed9f / CI 50688764203 SUCCESS. [원문·권리·delta 및 발견 D-P23-01~05](../plans/P2-resources/P2.3-ple-storage/CHECK-1-INPUT-REVIEW.md). R01 7 same/2 누적 patch, R02/R03 원문 비교, 실제 외부 채택 없음. 다음 체크 2 원본 ple-table 최소 경계·pin 보강, 제품 시험 및 실기 NOT_RUN. 최신 CI 확인 후 계속.

2026-12-21 체크 2-A [원본 PLE 경로·명시 pin 보강](../plans/P2-resources/P2.3-ple-storage/CHECK-2-ORIGINAL-PLE-PATCH.md). RED 2 test 재현, GREEN 46/46 관련 시험 PASS. 신규 fixture 없음. 기존 platform-ci에 26건 격리 회귀 step 추가, 원격 CI PENDING. 전체 체크 2 미완료 1/5, 다음 D-P23-03.

2026-12-21 체크 2-A head 110410c6278bbccebb35957d9167bf3a2837ba27 / CI 50695184143 SUCCESS(31/31). [체크 2-B](../plans/P2-resources/P2.3-ple-storage/CHECK-2-B-PLE-SNAPSHOT-SCOPE.md) snapshot/index/repo alias·shared store 경계, 56/56 PASS. D-P23-06 기존 writer 경계 sentinel 변경 재현 3건, BLOCKED; 실제 운영 변경 없음. 1/5 유지, 다음 writer 보강 및 capability/manifest/관측 경계. 신규 CI 확인 후 계속.

2026-12-21 2-B head f670811980a7ae7eaa62cbc829e00a022fda8ee8 / CI 50705742026 SUCCESS 31/31. [2-C writer](../plans/P2-resources/P2.3-ple-storage/CHECK-2-C-PLE-WRITER-BOUNDARY.md) RED 3/4 fail, GREEN 62/62; D-P23-06 정적 alias 보강. 경합/실기 NOT_RUN. 1/5, 다음 capability/manifest/관측 경계. 최신 CI 확인 후 계속.

2026-12-21 2-C head 0bc1ebf8f56888f6b19302657ca0bc77e2bfe331 / CI 50717227609 SUCCESS(31/31). [2-D](../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md) D-P23-07~09 ATS·pin/target 보강, 142/142 관련 PASS. 2/5 소스 범위 수용, 자동 gate·actual manifest/backend/reader/실기 BLOCKED/TEST_DEFERRED. 다음 체크 3 D-P23-04/05, Draft 유지, 최신 CI 확인.

2026-12-21 2-D 제출 head 6a843c528cd93aa5dc261ffca4128df680c18014 / CI 50720103642 FAIL Legacy 8/44; P2.2 동결 profile-pins 보호 위해 installer byte exact 복구. [정정](../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md#5-동결-충돌-정정-및-재검증-2026-12-21) 141 PASS/2 XFAIL, Legacy 44+12 memory 26 PASS; 1/5 D-P23-08 caller BLOCKED, 독립 3 가능, Merge 금지.

2026-12-21 독립 [3-A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-A-REGISTRY-DEVICE-INODE.md): D-P23-05 cross-FS inode 충돌 RED 1, GREEN registry 33/33, legacy apparent bytes/UI 유지. 1/5, 2/3 미완료 및 Merge 차단.

2026-12-21 3-A head 1c15c95c3412b378a2157475495114d06879c2a9 / CI 50721226379 SUCCESS 32/32, 2 SKIPPED. 독립 [3-B](../plans/P2-resources/P2.3-ple-storage/CHECK-3-B-DISK-AVAILABILITY.md) RED 17 subtest failures, GREEN 62 PASS + 추가 좁은 회귀 40 PASS, 기존 Vector 최초 x86 환경 FAIL 이력 및 fixture 보강 기록. D-P23-04 공유 가용량·장치합계 보강, 1/5 및 Merge 차단 유지; 다음 3-C 독립 caller/cached/partial/refs.

2026-12-21 3-B head dae60fa1e74f120db4250b33104b0d547243ed3c / CI 50730692465 SUCCESS 33/33, 2 SKIPPED. 독립 [3-C1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md) RED 10 failures, GREEN 관련 122 + 추가 29 = 151 PASS. vLLM 동일 장치/UNKNOWN, Switch 공유 helper 및 ckpt 명시 0, 1/5 및 Merge 차단 유지; 다음 3-C2.

2026-12-21 3-C1 제출 head cfb9b25f147e23eef226b1d3710fadb4c71a6a18 / CI 50731864683 FAIL: LegacyCatalogTests.test_reference_blobs Switch 고정 1/44 재현. [정정](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md#4-제출-ci-실패-및-원본-복구-2026-12-21) Switch byte exact 원복, 121 PASS/3 XFAIL + 추가 29 PASS, Legacy 56 PASS; D-P23-10 BLOCKED, vLLM/ckpt 0 보강 유지. 1/5 및 Merge 차단, 다음 독립 3-C2.

2026-12-21 3-C1 원복 exact head 14c7657088a24a4d3d7ab95adf9432b84281ceaa / CI 50732278271 SUCCESS 33/33, 선택 2 SKIPPED. 독립 [3-C2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md) 원본 4 installer 공통 가용량 검사 100 PASS + 기존 49 PASS, 초기 fixture runner 용량 의존 FAIL 및 격리 정정 근거 포함. 다음 3-D cached/partial/ref/allocated/PLE size-only; D-P23-08/10 pin BLOCKED, 1/5, Merge 금지.

2026-12-22 3-C2 exact head a22baf59bdfa45b5bfe3af4bfe0768af59b0078d / CI 50800897323 SUCCESS 34/34, 선택 2 SKIPPED. 독립 [3-D1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md) HF revision metadata/credit 15 RED 실패→97 PASS(89 필수+8 추가), 기존 partial resume 및 fallback 경계 유지. 다음 3-D2 fallback/apparent-size·partial/refs/allocated/PLE size-only, 1/5, D-P23-08/10 BLOCKED.

2026-12-22 3-D1 exact head 880e1669f65b77f663ec977d737d9f518a7782b0 / CI 50905415231 SUCCESS 35/35, 선택 2 SKIPPED. 독립 [3-D2A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) fallback 9 RED→104 PASS, repo identity/partial 중복 제외 및 known subset 부족 추정 유지. 다음 3-D2B Shell apparent-size/partial/refs/allocated/PLE size-only, 1/5, D-P23-08/10 BLOCKED.

2026-12-22 3-D2A exact head 173b91d757b90f99c6d09a95946efdad2f92f552 / CI 50930455968 FAIL(기존 GB/GiB 정적 문자열 검사). [3-D2B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) 실제 출력 검증 강화 및 Text/vLLM 기존 apparent-size 공통 HF 관측 연결. 신규 3 RED→GREEN, fixture 3 FAIL 정정(실제 helper/정상 ID), 영향받은 3 policy steps 284 PASS/3 XFAIL, Legacy 44+12 PASS. 1/5, D-P23-08/10 BLOCKED, 다음 3-D2B2 멀티모달/Video transformed cache, 원격 exact CI 확인.

2026-12-22 3-D2B1 exact head 62a304cda0bf2cd0a7f7195d8a4e7abc11278d50 / CI 50932417905 SUCCESS, policy 157227848786 35/35, 선택 2 SKIPPED. [3-D2B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 멀티모달 HF helper 재사용 및 Video 변환 cache logical regular/dev+ino 계상(RED 5→GREEN), 기존 단위/모드/동결 유지. 영향 292 PASS/3 XFAIL, Legacy 44+12 PASS. 다음 3-D3 partial/refs/allocated/PLE size-only, 1/5, D-P23-08/10 5 XFAIL 및 Merge BLOCKED, 원격 CI 확인.

2026-12-22 3-D2B2 exact head f2c6a3ee180438a56022381b58b7bbe5bceb02bb / CI 50940263516 SUCCESS, policy 157254341094 35/35, 선택 2 SKIPPED. [3-D3A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) 기존 Registry blob partial/alloc/관측 flag additive 및 hub regular 보강, 101 PASS(41 필수+20+40 기존 모의). 1/5, 체크 2/3 미완료, 다음 3-D3B root/snapshot/refs/unknown 및 3-D3C PLE size-only, D-P23-08/10 5 XFAIL Merge BLOCKED. 원격 exact CI 확인.

2026-12-26 3-D3A exact head c50a26268b054913e643c86b6b05a01dba8b7418 / CI 50946783483 SUCCESS, policy 157276103750 35/35, 선택 2 SKIPPED. [3-D3B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) root/snapshot unknown 및 기존 partial/recipe/target 전달, 188 PASS. recipes.py 직접 변경 Legacy FAIL 1 재현 및 byte-exact 복구, 제품 호출자 최소 보강, Legacy 44+12 PASS. 다음 3-D3B2 refs/plan/hub partial, 3-D3C PLE size-only; 1/5, D-P23-08/10 XFAIL 5 Merge BLOCKED.

2026-12-26 3-D3B1 exact head 038b9496f48c28cbcbdc854fb2d9f6b3e4698c74 / CI 51874325734 SUCCESS, policy 160378643708 35/35, 선택 2 SKIPPED. [3-D3B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) 131 PASS; [3-D3C](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3C-PLE-SIZE-BOUNDARY.md) 66 PASS/2 XFAIL. [4](../plans/P2-resources/P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md) authority BLOCKED, [5](../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) 13 원 그룹 인계 준비. 1/5, D-P23-08/10 5 XFAIL 및 체크 2~5 미완료, 다음 정확 CI 및 pin 처분, P2.4 TODO.

2026-12-26 소스 head `89c9947c6681eda3a9efa5c2d2e923e1af5469d8`, tree `07a9484d03836e76f59dd95bc70a263d13214d30`, [CI 51926000510](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/51926000510) SUCCESS, policy 160544006440 35/35 SUCCESS, 선택 2 SKIPPED. 32/32 원격 blob exact, 독립 Git fetch/staged tree 일치 및 develop 20 ahead/0 behind, baseline ancestor 확인. PR #16 open Draft, mergeable=true, 실질 차단으로 Merge 금지. 다음 D-P23-08(install-flash-local.sh/profile-pins), D-P23-10(Switch/LegacyCatalog reference blob) 한정 사용자 명시 pin 처분 대기. 변경 전 원본·새 provenance 및 동등성 근거, 5 XFAIL 정상화 후 재검증; P2.2 D1~D5/HOLD 및 P3 authority는 별도. 사용자 승인 없음, 1/5, 체크 2~5 미체크.

2026-12-26 입력 2bc0e5538c296320567a527349b5167bd279b055 / CI 51926395413 SUCCESS, policy 160545251057 35/35, 선택 2 SKIPPED. [D-P23-08/10 처분](../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md): 직전 좁은 변경 계속 지시로 해석하여 기존 두 source blob 복구. 5 XFAIL 로컬 정상 PASS, Legacy 56/56, memory 26/26, Flash Local 53 PASS/1 SKIP, Switch 16/16, P1 integration 31/31, 정책 10/10, stale stat selector 정정 후 4/4. exact CI 후 체크 2 재판정. P2.2/P3 HOLD, root install/Video Switch 잔여.
