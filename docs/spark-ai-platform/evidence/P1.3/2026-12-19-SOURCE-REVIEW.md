# P1.3 최종 소스 및 계승 검토

SOURCE_ONLY. 평가 head `534dd2da7598d59a32da618740e7f34a10f5d6e8`, tree `8d29863993103a685657c0fa35075d35faff695c`, [CI 50451501706](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50451501706) SUCCESS, policy job 155670466709, 실제 checkout `0f4439ee56db2c3eea4397fc56706a89915336e0`, tree 및 develop/head 부모 exact. [P1.3 계획](../../plans/P1-core/P1.3-lane-adapters/implement_plan.md), [최종 평가](../../plans/P1-core/P1.3-lane-adapters/FINAL-EVALUATION.md). 검토자는 위임된 작업 Agent이며 독립 승인 아님. 관련 scope만 검토, 실제 운영/전체 P9 미실행.

## 정확한 입력·차이
- develop 103a56670a436a339d0247bfe6af5f758fbdd4b0, tree e9ce55994223473c392eca356cfe4b6a83967ad2. 비절단 Git tree 비교 1328→1363 blobs, 53 changed(35 added,18 modified,0 removed), 25 신규 비문서(5 core, 5 test, 9 fixture, 6 LG JSON). 기존 비문서 수정 1: platform-ci.yml만. 기존 installer/switch/lane registry/dashboard/lifecycle/systemd/legacy tests/기존 RC·EA 9 blobs 동일. 
- 51/51 original source rows(9 original 포함), profile 7/7 pinned blobs match; [원 pin](../../plans/P1-core/P1.3-lane-adapters/START-READINESS-SOURCE-PINS.md). upstream/alzeo-baseline d4d82c196e378133670f1c8825537845974c0ce5 그대로. R01 lead 37081f5b4265170dd3fa0aa1a47d9a1c8ec49090, R02 6062680394b43e487a175c55c877350929fad2b6 동일; R03 ref 404 UNKNOWN/G7/B02. 신규 포팅 NONE; ds4/차기 모델 DEFER, 실제 권리/복원 상태 변경 없음.
- GitHub review comments 0, submitted reviews 0, requested reviewers 없음(REST). develop protected=false, rulesets [] 관측. review-thread 연결 도구의 argument mismatch는 REST reviews/comments로 보충, 독립 승인 주장 없음. 서버 요구 또는 실제 blocking review가 생기면 우회 금지.

## 실제 코드 계약과 계승 판단
| 모듈/증거 | 직접 검토 및 최소 수용 |
|---|---|
| [Catalog](../../../../core/compatibility/legacy_catalog.py) L103~307 | AST bounded allowlist 및 pin SHA/blob, duplicate/unknown field/shape/reader errors 및 immutable descriptors; 기존 helper 실행 안 함. independent golden 22/29/8/18+1+3, 64/None 및 9 root/builtin. 기존 registry source of truth 유지. |
| [Profiles](../../../../core/compatibility/legacy_profiles.py) L158~325 | 7 source pin, root/builtin vs 29 distinction, explicit choice/alias/default/native omission/64/1m, unsupported/unknown/ambiguous. 강제 class는 admission 아님. |
| [Provider](../../../../core/compatibility/legacy_provider.py) L64~235 | strict parse/digest/extension + trusted adapter validation; synth alias namespace/manifest source/quant/family/identity checks, separate lookup; 실제 legacy alias/real pin 미확인에 fallback 없음. 5 synthetic only. |
| [Observation](../../../../core/compatibility/legacy_observation.py) L145~381 | injected immutable read model, unit literal/display/observed separate; note/read freshness and exact owner/identity, flash launcher pending base, unsupported nontext generation/complex endpoints. 실제 systemd effective config/ready/authority 없음. |
| [Cross](../../../../tests/contract/test_legacy_compatibility.py) | Catalog→Profile→Recipe→artifact→Plan→observation 5 synth; different identity same port, unbound plan/side lane reject 및 spies. | 

SA-03/07/11 연결 및 Lane/CA/CD 원 지도 보존. SA-02/05/09의 실제 실행/cleanup/ownership/client 경로 그대로; P08-C02/C03 actual dispatch/prepare 이후 P3/P7/P8. [SA 인덱스](../../audits/source-analysis/README.md), [Lane 지도](../../audits/LANE-CONTRACT-MAP.md), [CA/CD 지도](../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md). 기존 87 REVIEW/NOT_RUN 및 SA08-F05 제한 CLOSED/PASS_SOURCE_ONLY 보존; F01/F03 계승만, G1~8 및 R01/R05/I01/I02/D02/D05/B01/B03/B08/R09/B02 G7 제한 변경 없음. 권리·실제 운영을 소스 수용으로 승격 금지. 실제 engine/SDK/network/model/GPU/host effect 신규 호출 경로 없음; trusted injection callbacks는 P9 실제 격리/timeout 검증 별도.

## 시험/이관 판정
234 주요 methods(58/56/14/44/12/35/15), 추가 34 methods(6/8/5/15) OK, SA08-F05 별도 15 refusal cases + valid/omitted PASS, step 3~16 success. 실제 CI 조건부 2 jobs skipped, 전체 CPU SKIPPED_BY_POLICY. 로컬 184 역사 근거 겹침. [관련 회귀](2026-12-19-LEGACY-REGRESSION.md), [원장](../../plans/P1-core/P1.3-lane-adapters/TRANSFER-AND-CONSUMER-HANDOFF.md) 5 LG/47(33/14), RC/EA 37 exact reference-only, 원 owner ledger 9 unchanged. Full selector/command/fixture expansion/runner per-case deadline P9 책임, 모두 NOT_RUN. LG-06 및 29 그룹 독립 harness P1.4. 체크 6 source review 범위에서 차단되는 관련 결함 발견 없음. 기존 기록된 초기 실패/미완료/권리 유지, 실제 GB10/운영 NOT_CERTIFIED.
