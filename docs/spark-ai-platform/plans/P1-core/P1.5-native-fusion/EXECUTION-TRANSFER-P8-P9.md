# P1.5 실행 필요 검증의 P8/P9 인계

상태 ACTIVE / SOURCE_ONLY / 2027-01-01 KST. 기준 `feat/p1.5-native-fusion` 입력 head `6523ecef675323cd961c8c47898d596a91ded5bf`, #22 Draft 1/5. [현재 계획](implement_plan.md), [구현·검증 정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [P8.3](../../P8-release/P8.3-hardware-acceptance/implement_plan.md), [P9.1](../../P9-validation/P9.1-unit-contract/implement_plan.md), [P9.2](../../P9-validation/P9.2-cpu-integration/implement_plan.md), [P9.3](../../P9-validation/P9.3-gb10-engine/implement_plan.md). 사용자 지시로 **실제 실행이 필요한 잔여 검증**은 P8 준비 또는 P9 실행 책임으로 등록한다. 원 P1 RC/EA/LG 그룹·variant와 이력의 FAIL/NOT_RUN을 바꾸거나 중복 계수하지 않는다.

| P1.5 잔여 범위 | P1.5 source 수용에 남는 작업과 최소 검사 | 실행 인계 및 해소 조건 |
|---|---|---|
| native Recipe의 모델·tokenizer·draft·PLE 전체 선택, immutable revision/출처/byte identity | 실제 원본 caller에 선택 구성요소 범위와 fail-closed reader·manifest/identity 연결. 작은 소유 fixture로 정상·변조·누락·범위 이탈을 검사. 현재 Hub 응답 파일명/크기·로컬 entry 목록 및 선택 GGUF pin 관측은 완전한 identity가 아니다. | P8.3 HW-01/06/11에서 실제 후보의 모델/부속 파일·revision·검증 명령·한계/복구 절차 준비. P9.3 승인 범위의 실제 GB10 모델 cache bytes, LFS/Git 출처·크기/hash와 PLE/ATS 경로 확인. 미승인·미실행은 NOT_RUN/BLOCKED, `READY`나 PASS 아님. |
| Engine/Lane typed adapter, health/metrics, 단일 실행 권한 | 기존 native caller에 typed adapter를 연결하고 fixture/HTTP 응답으로 정상·UNKNOWN·잘못된 ID·권한 경계를 좁게 검증. 실제 engine 실행 없이 코드/관련 필수 시험·CI를 완료한다. | P8.3 HW-06/09/10/11/12에 지원 family·bounded 요청·abort/회복 계획. P9.2 IV-05~08 합성 CPU/Fake 통합, P9.3 승인된 실제 load/start/health/semantic smoke/terminal·release. |
| 실제 alias/provider 및 관측 producer | 기존 alias의 product source selection/기본값/오류 경계와 read-only producer를 source로 연결하고 mock/fixture 소비 시험. synthetic fixture를 actual alias READY로 승격하지 않는다. | P8.3 HW-01/06/09에서 exact recipe/profile/engine/model/tokenizer 식별자와 실행 승인 준비. P9.3 actual alias별 semantic identity 및 관련 지원/미지원 상태 확인. |
| 전체 RC/EA/LG 부정·계약 variant, 전체 CPU/coverage/fuzz 및 cross-phase 회귀 | 변경 모듈마다 정상·핵심 fail-closed 최소 시험과 경량 CI·리뷰는 P1.5에서 실행. 실제 결함·관련 필수 실패를 이관으로 은폐하지 않는다. | P9.1 기존 RC-01~11/EA-01~12/LG-01~06의 해당 전체 단위·계약 variant, P9.2 IV-05~08/16/19의 CPU/Fake/통합·전수. [기존 원장](../../P9-validation/TRANSFER-GROUPS-P1-P4.md)과 owner-qualified IDs 유지. |

2027-01-02 P1.5 #22의 `native_invocation_inputs`는 실제 원본 설치 호출에서 model/DFLASH revision과 `--chat-template`·`--config` 경로를 분리했다. Flash `--speculative-token-map`은 tier에 따른 **조건부**, `--ple-offload-dir`은 **산출 위치**다. P8.3 HW-01/06/11 준비 목록에 해당 설치 파일의 출처·크기/SHA256, 선택된 tier와 token map, PLE 생성 파일의 lifecycle·보존/복구 절차를 명시한다. P9.3의 별도 승인 실행에서 실제 선택·bytes·세대/관측 일치를 확인한다. 소스에서 읽은 경로만으로 PASS/READY 또는 파일 선택 완료를 기록하지 않는다. P1.5의 원본 caller 연결과 관련 최소 정상/거부 시험은 계속 이 Task 책임이다.

P8.3은 준비만 하며 실제 GB10/엔진 기동·다운로드·설치·삭제/서비스 전환·릴리스는 이 지시로 승인되지 않는다. P9.3 실기는 별도 범위·운영자·호스트·모델·명령·상한·중단/복구 승인 후 수행한다. P9.4 성능/안정성, P9.5 설치/복구, P9.6 최종 인증이 해당하는 경우 각각 원 계획을 따른다. R-03 G7/권리·Git 충돌·소스 안전 결함·관련 최소 시험 실패, 미연결 제품 기능은 실행 이관 대상이 아니다. P1.5 체크 2/3/4 및 최종 수용은 source 연결이 실제 충족되기 전 [ ] 유지하고 P2.5 영향 게이트를 임의 해제하지 않는다.

검증: 본 이관 문서 작성 시 실제 GB10/모델/운영 시험 NOT_RUN. source-only 문서/경량 CI 결과는 정확한 새 head에서 별도 확인. 후속 P1.5 종료 시 원 ID별 selector·fixture·최소 결과·실행 목적지·승인/차단 및 정확 source SHA를 P9 원장에 결합해야 한다.
