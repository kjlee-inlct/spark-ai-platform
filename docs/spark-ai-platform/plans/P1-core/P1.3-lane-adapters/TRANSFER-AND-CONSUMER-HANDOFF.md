# P1.3 — Legacy 계승 시험 이관 및 소비 계약

상태 체크 5 DONE(관련 필수 시험 및 P9 등록), SOURCE_ONLY / TEST_DEFERRED / P9 NOT_RUN. 체크 6 최종 소스 수용·통합 별도. [계획](implement_plan.md), [원 P0.7 명세](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md), [P9 인덱스](../../P9-validation/TRANSFER-GROUP-INDEX.md), [P9 원장 계약](../../P9-validation/P9.1-unit-contract/TRANSFER-LEDGER-CONTRACT.md), [기존 회귀](../../../evidence/P1.3/2026-12-19-LEGACY-REGRESSION.md).

## 1. 실제 등록
[JSON 인덱스](../../../../../tests/manifest/p9/p1.3-lg-transfer.json) 및 원 그룹별 [01](../../../../../tests/manifest/p9/p1.3-lg-transfer-01.json)/[02](../../../../../tests/manifest/p9/p1.3-lg-transfer-02.json)/[03](../../../../../tests/manifest/p9/p1.3-lg-transfer-03.json)/[04](../../../../../tests/manifest/p9/p1.3-lg-transfer-04.json)/[05](../../../../../tests/manifest/p9/p1.3-lg-transfer-05.json), index의 shard blob 검증 후 읽는다. 정적 비교는 원 행 5/5, child 행 5/5, qualified variant ID 47/47, P9.1 33/P9.2 14, source/fixture/test pins exact. P0.7 및 child 상세 row와 실제 source_commit/tree는 index 및 shard에 고정되어 있다.

| 원 그룹 | 원 보존 범위 | P9.1 | P9.2 |
|---|---|---:|---:|
| LG-01 | frozen 22/29/8, source/blob, 필드·중복·누락·rename·64/None | 9 | 1 |
| LG-02 | 18 GPU switch / 1 OCR / 3 CPU side, kind/port/target/authority | 5 | 1 |
| LG-03 | 2 Lane/1 engine/9 builtin 및 root 9 대 29, native/1m/64/FP8/IQ3/Q4 | 9 | 1 |
| LG-04 | local/unsloth/iq3 pin/variant/argv/digest, revision/alias/family/no-effect | 3 | 6 |
| LG-05 | boot 등 상태 분리, note/port/freshness/ownership, legacy disabled/zero mutation | 7 | 5 |
| 합계 | 5 groups/47 variants | 33 | 14 |

원 LG-06은 P1.4 소유; 원 29 P1 그룹에는 포함되나 본 원장에서 등록하지 않는다. RC-07/10(9 keys)와 EA-05/12(28 keys) 원 소유 원장을 exact ID로 참조(37/37 검증, record 복제 0), RC 11/64 및 EA 12/110 원장 보존. 실제 등록 누적 28 groups/221 variants(180/41), 계획 572/35 child 및 P9 own 134 불변.

## 2. 실행 및 소비 경계
구현 head `11d9018b2ee7d209a862bd0b21e16bced969ec7e`, tree `425244730696488bba53599702caa9e09b238237`, [CI 50450965294](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50450965294) SUCCESS; policy job 155668773702 step 3~16 SUCCESS. 실제 checkout `47244e99c2a6b2c85ee60264443f0be0ce8d1ac9`, tree 및 develop/head 부모 exact. Recipe 58, Engine 56, Engine contract 14, Legacy unit 44, Legacy contract 12, registry 35, boxmem 15 = 234 methods OK. 나머지 34 unittest 및 revision 별도 PASS. 실제 테스트 source/blob, representative argv와 historical step receipt는 index에 고정. 각 그룹은 fixture 후보 및 source refs/receipt refs를 명시하고 각 variant는 expected assertion, route 및 category를 가진다. 공통 source/approval/timeout/environment/fixture-expansion 정책은 index에서 상속한다. **47 semantic variants ≠ 234 minimum methods**. 원별 full selector/actual argv는 미확정(null), P9에서 독립 수집, 실제 fixture/negative permutations/expected counts 및 per-case ceiling 120s+stage deadline, reviewed runner/allowlist/cleanup을 검증해야 한다. Exact final input만 실행하고 historical PASS를 현재 결과로 승격하지 않는다. NOT_RUN/FAIL/timeout/skip/empty selection 구분, no-effect 확인. 
- P1.4: LG-06, 29개 그룹 manifest reconciliation, immutable receipt/harness 책임. 본 이관은 P1.4 또는 P9 runner 구현이 아님.
- P2: declared kind/port/64 class는 resource evidence/승인 아님; OCR 동시 자원 수용 미검증.
- P3/P7/P8: 기존 launcher/unit/installer/client 및 legacy default 변경 없음; P08-C02/C03 실제 dispatch/prepare 해소 및 운영 경로 관측은 원 소유 후속. 선언/display port ≠ observed endpoint, synthetic binding ≠ 운영 권한.
- 권리/위험 원문 및 SA08-F05 역사 PASS_SOURCE_ONLY 보존; R03 UNKNOWN/G7/B02, 실제 GB10/모델/엔진 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. 본 인계 신규 upstream port/실제 권한 없음.

2026-12-19 P1.3 산출물 DONE 6/6, SOURCE_VERIFIED + TEST_DEFERRED, PR #12 최종 gate 대기. 체크 5 마감 head 534dd2da7598d59a32da618740e7f34a10f5d6e8 / CI 50451501706 SUCCESS(주요 234 methods). [최종 평가](FINAL-EVALUATION.md). 원장 등록 당시 상태 보존; 이관 내용/원/권리/실제 결과 불변. P1.4는 실제 통합 CI 확인 후 착수, 전체 P9 NOT_RUN.
