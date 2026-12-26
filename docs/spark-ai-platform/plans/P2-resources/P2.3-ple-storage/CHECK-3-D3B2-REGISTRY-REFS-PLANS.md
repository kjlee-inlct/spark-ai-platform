# 체크 3-D3B2 — 기존 Registry refs 및 삭제 계획의 관측 경계

2026-12-26 KST / SOURCE_ONLY. 입력 PR #16 Draft head `038b9496f48c28cbcbdc854fb2d9f6b3e4698c74`, tree `1873f055317d65e58429addb047439acf8076084`, develop `be3d51d89127201d07f12b0dfba8b05544e43aac`, 19 ahead/0 behind. [CI 51874325734](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/51874325734) SUCCESS, policy 160378643708 35/35, 선택 2 SKIPPED. D-P23-08/10 5 XFAIL/동결 Merge BLOCKED 불변.

## 작성 전 원본·참고

- R01 baseline `d4d82c196e378133670f1c8825537845974c0ce5`, [3-A](CHECK-3-A-REGISTRY-DEVICE-INODE.md) / [3-D3B1](CHECK-3-D3B1-REGISTRY-UNKNOWN-CALLERS.md). registry.py 입력 `3db55d89125a96ec461734cd1c0c2806d7253ba9` L429–649: refs glob/read 무음 실패, 삭제 계획 walk/stat skip, 공유 .refs 텍스트 소유자 및 apparent/blocks, hub_bytes 오류 무음 skip. cockpit.py 입력 `7a4618a85230adf6242046357aeb5c84d5af8b18` served_snapshot, registry_snapshot video ref 소비, disk_rows 및 storage_snapshot. 기존 read-only 계획/관측 재사용(EXTEND), writer/삭제 실행·새 관리자 변경 없음.
- R02/R03 [체크 1 실제 원문 비교](CHECK-1-INPUT-REVIEW.md#3-실제-참고-코드-대조-복사-없음) 재사용: recipe/hostinfo, gpu_admission/recipe_tool에 HF refs/삭제 계획 직접 대응 없음. 외부 ADAPT/복사 없음. 실제 refs writer는 lanes/ckpt-fetch.py::refs_main(기존 40자 SHA), shared .refs writer는 이 저장소 소스에서 확인되지 않아 기존 계획/테스트 형식만 입력. 소유자 증명 또는 실제 해제 인증 아님.
- read-only 관측 실패/invalid ref는 부재와 구분. 직접 계획도 목록/경로 오류 시 거절; shared .refs의 visible owner 대조, 누락·오류 시 shared 대상/sidecar 보존. 정상 relocation과 기존 partial recovery/kept pattern 형식 유지. hub_bytes 기존 dict 호환을 유지하며 부분 관측의 명시적 증거를 기존 Library 소비자에 전달. 실제 cache/삭제/운영 수행 금지, 임시 fixture만.

## 구현·검증

- 기존 `read_ref`는 실제 missing/invalid/IO를 구분(40자 SHA, regular ref). 직접 revision/repository plan에서 ref/dir/walk/stat 오류 거절, active partial 보호, hardlink 회수량 0. 공유 sidecar는 single-link regular, canonical owner 목록 및 hub 내 실제 blob link와 일치할 때에만 기존 계획 규칙 적용. 다른 repo의 직접 snapshot alias 및 비정상 hop은 공유 대상/sidecar 보존. 기존 전체/부분 삭제의 normal fixture 호환성 유지. 쓰기 실행기 자체는 변경하지 않음.
- `hub_bytes(errors=...)`는 기존 dict 인터페이스를 보존하고 관측 실패 구분; Cockpit storage_partial와 Library 안내에 전달. served_snapshot와 video target은 알 수 없는 refs를 absent/pin fallback으로 표시하지 않음. 기존 UI에 대한 node syntax 검사 별도 기록.
- 격리 CPU (Python 3.12) `python3 -m unittest dashboard.tests.test_registry dashboard.tests.test_registry_stale_incomplete dashboard.tests.test_registry_delete_repo dashboard.tests.test_cockpit_delete_repo dashboard.tests.test_cockpit_delete_strays dashboard.tests.test_cockpit_load_plan dashboard.tests.test_cockpit_fetch -q` 130/130 PASS(rc0); 이후 신규 실제 잘못된 ref 소비자 method 단독 1/1 PASS(rc0), 총 131 고유 methods. CI 기존 Registry step에 repo plan 전체 및 신규 Cockpit named-ref method 포함.
- D-P23-05 부분 SOURCE_VERIFIED: hub 외부 참조, reader/lock/namespace, reflink/extent, concurrent scan/TOCTOU, permission 변화, actual filesystem/quota/physical release 증명 없음. 공유 store .refs writer의 진실성/시점 보장 및 기존 sidecar rewrite의 경쟁은 P5/P8/P3 검토. 이 단계는 운영 삭제/정리 승인·실행이 아니다. D-P23-08/10 pin 충돌 미해소, 체크 3 미체크.

공통 검사: Legacy unit 44 + contract 12 PASS, `node --check dashboard/static/js/ops.js` PASS, 문서/Task/경로 1498 PASS, policy 9/9, layout 8/8, develop 대비 syntax 71 경로 PASS(기존 SyntaxWarning), staged diff check PASS. 개발 branch에서 install-flash-local.sh / switch-model.sh / install.sh / dashboard/recipes.py 동결 SHA 차이 없음, Alzeo baseline ancestor 확인. 실제 CI는 새 head에서 확인.

## exact CI 및 인수인계

소스 head `89c9947c6681eda3a9efa5c2d2e923e1af5469d8`, tree `07a9484d03836e76f59dd95bc70a263d13214d30`, [CI 51926000510](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/51926000510) SUCCESS, policy 160544006440 35/35 SUCCESS, 선택 2 SKIPPED. 32/32 원격 blob exact, 독립 Git fetch/staged tree 일치 및 develop 20 ahead/0 behind, baseline ancestor 확인. PR #16 open Draft, mergeable=true, 실질 차단으로 Merge 금지.
이 기록 commit은 문서만 갱신. 실제 제품·테스트·동결 변경 없음. 사용자에게 두 결함 한정 Legacy pin 처분 명시 결정을 요청했고, 미응답 상태에서 변경하지 않음.
