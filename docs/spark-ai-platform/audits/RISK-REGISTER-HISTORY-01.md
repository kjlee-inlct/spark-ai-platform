## 대조 및 제한
- 현재 명시 ID를 7개 상세 문서에서 JS regex로 추출하여 등록부와 비교: 발견 48개, 누락 0개, 등록부 53개, 중복 0개. 기존 P0.4 후보 집계 47개 + 병행 SA04-F09 = 48개, 별도 SA08-F01~F04 역사적 CI 후보 4개 및 SA08-F05 수정 결함 1개 포함(총 53개). 이전 집계의 범위를 혼동하지 않는다.
- SA08-F05 검증 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d CI 48921488203 SUCCESS, 종료 문서 CI 48921627644 SUCCESS. 원본 FAIL은 [CI 기준선](CI-BASELINE.md)에 보존. develop 미통합.
- 단계 1 병행 재점검으로 신규 ID/근거 추가 가능. 최종 위험 등록부 수용 전 모든 최신 상세 문서와 재대조, severity/owner/acceptance 재검토, source blob/line 근거 보완. 단계 6 아직 미완료. 단계 7 최종 수용 보류. 실제 위험 재현/운영 NOT_RUN (SA08-F05의 별도 fixture 제외), 운영 NOT_CERTIFIED.
- 사용자 별도 명시 승인 전 PR #5 Draft 유지, Merge 금지. P0.5 착수 보류.

- 2026-12-12 보완 B: 7693f5dfb2adb450e87d71d48d89f6493e10628f 실제 근거로 SA05-F10 추가. H 및 책임 Task는 임시 분류이며 실제 owner 수용 미완료. 기존 53개 집계는 초안 시점 역사적 기록; 현재 54개 행, 단계 1 신규 발견 전체 재대조 및 단계 6 최종 수용 미완료.

## P0.4-6 최종 대조 (2026-12-13)
2026-12-13 P0.4-6 문서 마감: 입력 70e3747a3652b5d2a556f74691f6761fca98f429, platform-ci 48995957305 SUCCESS. 기존 54행 보존 및 신규 34개 상세 후보 등록, 총 88행/고유 ID 88개. 7개 SA 상세 문서의 자기 파트 명시 ID와 대조하여 누락 0, 중복 ID 0; 축약 범위는 기존 번호 범위와 함께 보존. 동일 원인 후보는 개별 경로의 차이를 유지하고 연계 ID로 통합 대응한다. 심각도와 책임 Task는 잠정 제안이며 실제 담당자 승인/위험 해결/운영 인증이 아니다. SA08-F05 기존 CLOSED/PASS_SOURCE_ONLY 및 원본 FAIL 보존, 나머지 REVIEW/NOT_RUN. 신규 Fixture/시험/제품/Engine/서비스 변경 없음. 단계 6 DONE (등록부 문서 범위), 전체 7/8, 단계 7 최종 감사 및 최신 CI 확인 남음. PR #5 Draft/MERGE_HOLD 유지; 사용자 조건부 Merge 승인 기록, 조건 충족 전 해제 금지. P0.5 미착수.

공통 계약 연결: 소유권/lease(SA02-F02/F06/F07/F08, SA09-F03), transaction/복구(SA01-F03/F12/F14/F15/F17/F19/F26, SA05-F10), plan/stage(SA01-F13/F20/F22), provenance(SA01-F01/F16/F21/F25/F28), 공유 삭제(SA01-F11/F23/F24, SA02-F10/F11, SA04-F12/F13), integrity/UNKNOWN(SA04-F10/F11/F14/F15, SA09-F09), readiness/취소(SA06-F07, SA02-F09/F12/F13). SA01-F16은 SA08-F05와 별개로 미검증이다. 미확인 안전 경계와 실제 발생 가능성은 기존 상세 문서 및 단계 7에서 유지한다.


## 2026-12-13 P0.4 통합 전 종료 기록
2026-12-13 통합 전 종료 체크포인트: P0.4 8/8 DONE / SOURCE_ONLY 문서 범위. 수용 head d806c0a18ffffb0145dfcfcc479a2def142dc43b, platform-ci 48999301335 SUCCESS; 기준 develop 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380. 위험 88개(87 REVIEW/NOT_RUN, SA08-F05만 CLOSED/PASS_SOURCE_ONLY), 연구 18개 문서, 기존 미확인 경계/FAIL 보존. 사용자 조건부 Merge 승인에 따라 이 종료 기록을 PR #5에 포함하고 해당 최종 head의 필수 CI 및 차단 검토/충돌 여부를 확인한 뒤 merge commit 방식으로 통합한다. 실제 Merge SHA와 결과는 아직 미발생이며 GitHub PR 기록 및 통합 커밋을 권위 있는 근거로 사용한다. 이 기록은 완료 처리의 책임을 다음 Task로 넘기지 않는다. 통합 후 P0.4 재개 금지, 활성 Task/브랜치 없음; P0.5는 TODO / 착수 금지(사용자 별도 지시 대기). 이번 변경은 문서만, 신규 시험/제품/운영 변경 없음.

2026-12-20 SA04-F02/SA04-F09 연계 실제 하위 결함: [원본 preflight host 회계 UNKNOWN 오판](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md). 없는/빈/잘못된 meminfo를 회수 완료로 처리함을 fake source에서 재현, 기존 원본 guard에서 bounded wait/refuse로 수정. broader GPU 관측/lease/launcher/floor 리스크 REVIEW 유지; 실제 GB10 및 P9 NOT_RUN. 기존 88개 위험의 수용 상태는 변경하지 않음.

2026-12-20 SA04-F02/F09 추가 하위 결함: [GPU remnant 사용량 UNKNOWN](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PREFLIGHT-ACCOUNTING.md#후속-gpu-remnant-사용량-unknown-구분-2026-12-20). 기존 remnant 분류에 한정하여 N/A/invalid를 기존 bounded wait/refuse로 연결. broader partial/ownership/lease/관측 위험 REVIEW 및 실제 P9/GB10 NOT_RUN 유지.

2026-12-20 SA04-F02/F09 관련 관측 하위 결함: [원본 Pool 이력 표본 검증](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-POOL-HISTORY.md). malformed 이력/실제 응답의 정수 coercion에 따른 예외 및 오염을 기존 경로에서 보완. 실제 identity/freshness/admission/GB10 P9와 기존 위험 수용 REVIEW 유지.

2026-12-20 SA04-F02/F09 하위 관측 결함 [Fit/Floor](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-FIT-FLOOR.md): invalid floor 관측 및 invalid/cross-lane pool 자동 조정 경계 보강. [AutoFit 세대 경계](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-FIT-FLOOR.md#후속-autofit-동일-lane-활성화-경계) 부분 보강; 외부 변경 원자성/manual fit 기타 입력 잔여, 전체 위험 REVIEW 및 P9/GB10 NOT_RUN 유지.

2026-12-20 SA04-F02/F09 연계 [합성 구조 분류/수동 Fit](../plans/P2-resources/P2.2-memory-policy/CHECK-3-SYNTHETIC-DISPOSITION.md): 수동 CLI malformed Pool/model 경계 보강. 실제 profile bound 및 generation/freshness/ceiling 위험 REVIEW 유지; GB10/P9 NOT_RUN.

2026-12-20 SA04-F02/F09 [Proxy 관측 경계](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PROXY-POOL.md): malformed/expired pool/window 보강, [감지된 무효화 후 generation race](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PROXY-POOL.md#6-후속-in-flight-세대-경계) 보강, [TensorFold 관측 경계](../plans/P2-resources/P2.2-memory-policy/CHECK-3-ORIGINAL-PROXY-POOL.md#7-후속-tensorfold-관측-경계) 보강, 기타 generation/GB10·P2.3/P3 반환 미검증, REVIEW 유지.

2026-12-21 SA04-F04/F05/F12/F13/F14 연계 [P2.3 체크 2-B](../plans/P2-resources/P2.3-ple-storage/CHECK-2-B-PLE-SNAPSHOT-SCOPE.md): D-P23-03 source 경계 일부 보강, D-P23-06 임시 파일/manifest writer 외부 sentinel 변경 재현 H/BLOCKED, P2.3 체크 2 종료 전 최소 보강, 경합/owner/실기 REVIEW 유지.

2026-12-21 D-P23-06 [2-C](../plans/P2-resources/P2.3-ple-storage/CHECK-2-C-PLE-WRITER-BOUNDARY.md) 정적 alias source 회귀 PASS, 실제 root/동시 writer/reader lease REVIEW/BLOCKED 유지(SA04-F05/F13).

2026-12-21 P2.3 D-P23-07~09 / SA04-F03/F04/F12/F13 [2-D](../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md): 복수 ATS 행, cached replacement pin/동일 크기 손상, selected target 불일치 실제 재현 후 기존 경로 SOURCE_VERIFIED; 자동 backend/whole manifest/reader/ownership/실기 BLOCKED, 기존 위험 REVIEW 및 P9 이관 유지.

2026-12-21 D-P23-08 [정정](../plans/P2-resources/P2.3-ple-storage/CHECK-2-D-PLE-CAPABILITY-AND-PIN.md#5-동결-충돌-정정-및-재검증-2026-12-21): installer cached recipe pin propagation 및 invalid render 수정은 P2.2 profile-pins 동결 충돌(필수 CI FAIL)로 원본 복구. content-vs-blob SHA 보강 유지, wrong recipe pin mounts/copy XFAIL 2, BLOCKED, 사용자 명시 exact pin 처분 후 재검증 필수. 원 위험 REVIEW 및 운영 금지.

2026-12-21 D-P23-05 [3-A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-A-REGISTRY-DEVICE-INODE.md) cross-FS 같은 inode apparent bytes 누락만 보강/33 PASS. partial/refs/actual allocated 및 release/권한 위험 REVIEW/BLOCKED 유지.

2026-12-21 D-P23-04 [3-B](../plans/P2-resources/P2.3-ple-storage/CHECK-3-B-DISK-AVAILABILITY.md) 공통 helper floor/UNKNOWN 및 device 보수 합산 부분 SOURCE_VERIFIED; 독립 caller/vlane_room, apparent/cached/PLE size-only, 실제 quota/inode/partial/refs 및 admission/release 위험 REVIEW/BLOCKED 유지.

2026-12-21 D-P23-04 [3-C1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md) vLLM 최소 및 UNKNOWN, Switch 공유 floor, ckpt 명시 0 부분 SOURCE_VERIFIED. 독립 [3-C2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C2-INSTALLER-DISK-ROOM.md) installer 100 PASS; [3-D1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D1-HF-CACHE-CREDIT.md) HF credit 97 PASS; [3-D2A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2A-HF-FALLBACK-CREDIT.md) fallback 부분 104 PASS(로컬, 제출 CI FAIL); [3-D2B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B-SHELL-HF-CREDIT.md) Text/vLLM 및 단위 시험 정정 284 PASS/3 XFAIL (CI 50932417905 SUCCESS); [3-D2B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D2B2-MULTIMODAL-CREDIT.md) 멀티모달 292 PASS/3 XFAIL; Shell/UNKNOWN·Switch Video/partial/refs/실제 quota/inode REVIEW/BLOCKED.

2026-12-21 D-P23-10 [3-C1 정정](../plans/P2-resources/P2.3-ple-storage/CHECK-3-C1-DISK-CALLERS.md#4-제출-ci-실패-및-원본-복구-2026-12-21): 기존 Switch df -BG sub-GiB/negative/failed-stdout 거부 결함 3 XFAIL, Legacy Catalog exact pin 충돌 FAIL 및 원본 복구, H/BLOCKED. 명시 pin 처분 후 최소 patch 및 무 XFAIL 재검증 필요.

2026-12-22 D-P23-05 [3-D3A](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3A-REGISTRY-PARTIAL-ALLOCATION.md) blob partial/alloc 관측만 부분 SOURCE_VERIFIED (101 PASS). 불완전 flag의 UI/recipe/삭제 plan 전파 및 hub/root/snapshot/ref 불확실성 미해소: 기존 REVIEW/BLOCKED 유지, 다음 3-D3B.

2026-12-26 D-P23-05 [3-D3B1](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md) root/snapshot/consumer unknown 관측 부분 SOURCE_VERIFIED (188 PASS). 기존 recipes.py pin 직접 변경 로컬 FAIL→byte-exact 복구 및 유일 제품 caller mask. 기존 refs/main/.refs 직접 plan, hub partial, 경쟁/reader·ownership 및 실제 회수 미해소: REVIEW/BLOCKED 유지, 3-D3B2.

2026-12-26 D-P23-05 [3-D3B2](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3B2-REGISTRY-REFS-PLANS.md) partial/refs/shared owners/alias 131 PASS, 회수량 추정은 physical settlement 아님; [3-D3C](../plans/P2-resources/P2.3-ple-storage/CHECK-3-D3C-PLE-SIZE-BOUNDARY.md) 66 PASS/2 XFAIL, D-P23-08/10 동결 5 XFAIL, P3 authority 및 P5/P8 reader/writer/lock/TOCTOU REVIEW/BLOCKED. 별도 새 Task 신설 없음(기존 PS/RL 범위).

2026-12-26 [D-P23-08/10 처분](../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md): D-P23-08/10 prior 실패 보존 및 기존 원본 patch 복구, 5 XFAIL 로컬 정상 PASS. 실제 운영 artifact 안전·physical allocation/P3 authority 미검증, root installer pin 및 Video Switch device/cache grouping은 D-P23-04 잔여. stale symlink 확인 시험 2 subtest FAIL→공유 caller·actual device fixture 4 PASS. 최종 CI 대기.

2026-12-26 [CI 51928825336 SUCCESS](../plans/P2-resources/P2.3-ple-storage/PIN-DISPOSITION-D-P23-08-10.md) D-P23-08/10 5 XFAIL 기존 증인 일반 PASS(좁은 source 범위). D-P23-04 잔여 [3-E](../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) root/Video actual RED, pin 처분 대기, exact quota/physical release/authority 미인증. 별도 신규 Phase/Task 생성 아님.

2026-12-27 [3-E](../plans/P2-resources/P2.3-ple-storage/CHECK-3-E-ROOT-VIDEO-ROOM.md) D-P23-04 root/Video 공통 회계 보강 213 PASS 로컬, exact pin 처분/CI 대기. 추가 D-P23-04 H3 Image Switch unrelated apparent credit RED (3-F), 실제 quota·physical·authority BLOCKED. 소스 범위 수용 전.

2026-12-27 [3-F](../plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md): H3 Switch D-P23-04 unrelated/stale/alias credit 최소 보강, 127/127 PASS 로컬, exact Switch pin 및 원격 CI 대기. 실제 quota/physical/reader/authority/P9 미인증, P2.2 D1~D5 HOLD, 2/5 유지.

2026-12-27 [3-F exact 수용](../plans/P2-resources/P2.3-ple-storage/CHECK-3-F-H3-SWITCH-CREDIT.md) CI 52030412223 SUCCESS, 체크 3 기존 소스 SOURCE_VERIFIED + TEST_DEFERRED(3/5). D-P23-04 해당 caller 소스 보강 완료, D-P23-05 actual reader/quota/physical/TOCTOU 미검증. 체크 4 authority BLOCKED 및 5 variant/최종 수용 미완료, 전체 P9 NOT_RUN.

2026-12-27 [P2.3 체크 5-A](../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md) [PS/RL 인덱스](../../../tests/manifest/p9/p2.3-ps-rl-transfer.json): 13/77 의미 변형(43 P9.1/34 P9.2, 29 TEST_DEFERRED/48 BLOCKED), 역사 56 blob/67 representative method refs; 정적 7+대표 67 PASS, exact CI 대기. 원 572 그룹 및 P9 자체 134 불변. 전체 P9 NOT_RUN, 실제 FS/reader 및 P2.2/P3 authority와 RL 차단 유지. P2.3 3/5, 체크 4/5 미완료.

2026-12-27 [P2.3 체크 5-B](../plans/P2-resources/P2.3-ple-storage/CHECK-5-PS-RL-TRANSFER.md): SA02-F02 및 SA01-F13/F23/F24, SA02-F06/F07/F10의 PS/RL 원 그룹 mapping 보존; P3/P5/P8 실제 책임 유지. [권한 순환 의존](../plans/P2-resources/P2.3-ple-storage/CHECK-4-RESERVATION-BOUNDARY.md#2026-12-27-착수-순환-의존-검토) CHANGE_REQUIRED/BLOCKED, 위험 마감 아님.

2026-12-27 [P2.3 최종 평가](../plans/P2-resources/P2.3-ple-storage/FINAL-EVALUATION.md) 및 [수용 범위 처분](../plans/P2-resources/P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md): D-P23-01~10 원본 source 해당 범위 및 관련 회귀 확인; D-P23-04/05/06 actual quota/reader/physical/TOCTOU, actual backend/whole manifest, P3 authority 및 48 BLOCKED 위험은 해소 아님. 원 위험/권리/후속 owner 유지, 신규 구현/운영 승인 아님.
