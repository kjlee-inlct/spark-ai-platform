# Source provenance

| Source | Reference | Policy |
|---|---|---|
| Alzeo | https://github.com/hasso5703/alzeo/tree/d4d82c196e378133670f1c8825537845974c0ce5 | inherited base, original MIT notice retained |
| Spark Studio | https://github.com/TheAwaken1/Spark-Studio | MIT metadata observed, VERSION 0.4.0 in earlier review; pin exact commit and audit files before copying |
| Orchestration Stack | https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama | VERSION 0.19.0 observed in earlier review; license unresolved, design reference only, no source copying |
| LiteLLM / llama-swap / SparkRun / engines | official upstreams | separate dependency and license review before inclusion |

Every imported file or adapted module needs source URL, immutable commit, source path, license/notice, modifications, maintainer and test evidence. Record in this document or a machine-readable provenance manifest linked from it. Do not infer license from public visibility. External model weights, images, datasets and drafts need separate licensing and terms review.

No Spark Studio or Orchestration Stack code is imported in the initial documentation commit. Alzeo's existing docs/credits.md, docs/licenses.md and LICENSE remain intact. Existing external dependencies are not newly certified.

## 2026-12-12 외부 원본 메타데이터 추가 조회
[비교 연구 인덱스](research/README.md)의 METADATA_VERIFIED 표에 원본별 현재 default HEAD를 기록했다. Alzeo 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 (계승 기준선과 다름), Studio 6062680394b43e487a175c55c877350929fad2b6, Orchestration eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. 이번 조회값은 최초 조사 시점의 정확한 SHA를 증명하지 않는다. [재사용 후보](research/decisions/SOURCE-REUSE-CANDIDATES.md)와 P0.5 파일별 라이선스 원문 확인을 연결한다. 기존 코드 복사 금지/라이선스 정책 및 원본 이력 보존 유지.


## 2026-12-13 P0.5 — MIT 개별 허가 확인
사용자는 Orchestration Stack 개발자가 전체 재사용을 MIT 조건으로 허가했다고 명시했다 (USER_REPORTED_AUTHOR_PERMISSION). 공개 저장소의 라이선스 metadata는 null이고 고정 revision eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd의 LICENSE 조회는 404, recursive tree 138항목/truncated=false에서 LICENSE/LICENCE/COPYING/NOTICE/COPYRIGHT 이름은 발견되지 않았다. 공개 라이선스 게시와 개별 허가를 구분한다. 기존 DESIGN_ONLY/SOURCE_COPY_BLOCKED 판정은 이 신규 근거에 따라 권리자가 소유한 코드에 한해 MIT 재사용 후보로 대체한다. 승인 원문 및 권리자 범위는 직접 검증되지 않았으므로 실제 복사·공개 배포 전 보존된 허가 원문, 저작권자와 MIT 고지, 파일별 제3자 권리 및 출처를 확인한다. 독립 구현은 선택지이며 강제하지 않는다. 기술 채택은 P0.6 이후, 제품 변경 없음. 기존 분석 및 판정 이력 보존.


## 2026-12-13 P0.5-1 부분 근거
| 원본 | 고정 revision | LICENSE blob | 판정 |
|---|---|---|---|
| Alzeo 계승 | d4d82c196e378133670f1c8825537845974c0ce5 | 2caa5f9146b42ea44412061fe38c27d82fac6119 | MIT 원문, Copyright (c) 2026 hasso5703 |
| Alzeo 비교 | 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 | 2caa5f9146b42ea44412061fe38c27d82fac6119 | 동일 MIT 원문 |
| Spark Studio | 6062680394b43e487a175c55c877350929fad2b6 | e596bcb9325a9c4a1c76f3b431002fa615e14872 | MIT 원문, Copyright (c) 2026 TheAwaken1 |
| Orchestration Stack | eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd | 없음(조회 404) | USER_REPORTED_AUTHOR_PERMISSION, 공개 고지 미확인 |
MIT 원문은 고정 ref의 LICENSE 직접 조회 결과이며 파일별 예외·의존성·자산은 아직 미감사. 최초 비교 당시 SHA와 신규 조회 SHA를 동일시하지 않는다.

## P0.5-3 현재 고정 근거
[외부 저장소 pin/notice Manifest](audits/external-repository-pins.json), [부분 A 상세](audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-A.md). 이전 정책 및 역사적 근거 보존; 현재 고정 ref는 manifest를 따른다. 공식 의존성 고정/파일별 권리 감사 미완료.

[부분 B — 실제 의존성 선언](audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-B.md). 고정 digest 선언/버전 조건/floating 참조 구분; 실제 채택 및 권리 미확정.

[부분 C — 계승 Engine pin](audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-C.md). 선언과 실제 운영/권리 검증 구분.

[부분 D1 — 계승 upstream 원문](audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-D1.md), [고지 인덱스](audits/external-dependency-pins-D1.json). 실제 source pin 4개; image/전이 권리 미확정.

[부분 D2 — LiteLLM/vLLM release 고지](audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-D2.md), [고지 인덱스](audits/external-dependency-pins-D2.json). LiteLLM enterprise/는 별도 권한 조건; MIT 일괄 적용 금지. artifact-source 결합 미검증.

[부분 D3 — 공식 비교 ref](audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-D3.md), [고지 인덱스](audits/external-dependency-pins-D3.json). [단계 3 수용 및 제한](audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-ACCEPTANCE.md): 비교 revision 및 고지 수집 DONE, 실제 권리/채택 및 artifact-source 결합 미확정. 이전 정책과 허가 조건 유지.

[P0.5-4 A1 파일별 권리 근거](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md): SGLang 원본 구간, HumanEval/Ornith 고지 확인; UI 자산 및 dataset 권리 별도. 신규 배포 승인 없음.

[P0.5-4 A2](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-A2.md): Lobe SVG 8/8 정규화 일치 및 MIT 고지, simple-evals MIT 비교 고지 확인; package-source 결합/상표/데이터 권리 미확정.

[P0.5-4 B1](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md): Studio vendor 133개 경로 및 별도 고지; 실제 배포 권리 미확정.

[P0.5-4 B2](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B2.md): vendor 공식 고지 및 파일 대조; Font Awesome 폰트 8개 불일치, Monaco/Marked 별도 고지, 실제 배포 권리 미확정.

[P0.5-4 B3a](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3a.md): Studio Python 4/18 공식 비교 고지; 실제 설치 및 전이 권리 미확정.

[P0.5-4 B3b](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3b.md): Studio Python 9/18 공식 비교 고지; 실제 설치 및 전이 권리 미확정.

[P0.5-4 B3c](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3c.md): Python 13/18 원문, openpyxl metadata만 확인, 실제 설치 및 전이 권리 미확정.

[P0.5-4 B3d1](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d1.md): Python 15/18 원문, lxml 별도 고지 및 실제 native wheel 권리 미확정.

[P0.5-4 B3d2](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d2.md): Python 17/18 원문, openpyxl metadata only; 실제 버전/전이 권리 미확정.

[B3 및 Studio B 정적 수용](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md): 18/18 선언 대조, 17 원문 및 1 metadata. 배포 권리 미수용.

[P0.5-4 C1](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C1.md): Orchestration 고정 인벤토리, LiteLLM 8개 원문 근거; 사용자 보고 MIT 허가 및 제3자 권리 제한 유지.

[P0.5-4 C2a](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C2a.md): 구성/patch/recipe 10개 근거, image·runtime patch·모델 권리 별도.

[P0.5-4 C2b 및 C 정적 수용](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md): 31/120 선별 본문, myllmbox 외부 recipe 별도 권리, 미조회/배포 보류 유지.

[P0.5-4 D 정적 범위 수용](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D-ACCEPTANCE.md): D1~D3e 9개 상세 및 제한, Engine/패키지/컨테이너 권리 경계와 후속 게이트. 실제 채택/배포 미수용; E 모델/데이터/자산 조사 계속.

[단계 4 수용](audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-ACCEPTANCE.md) 및 [단계 5 재사용 경로 분류](audits/EXTERNAL-SOURCE-AUDIT-P0.5-5.md): 최신 정적 분류 기준. 미확인 권리와 실제 채택 전 검증 조건은 유지하며 본 분류를 배포 승인으로 해석하지 않는다.

[단계 6 분기 출처 감사](audits/EXTERNAL-SOURCE-AUDIT-P0.5-6.md): 원본 upstream과 동일한 두 역사적 분기 head 및 MIT root 확인. 전체 merge 금지, 현재 기준의 파일별 채택 전 검증 유지.

2026-12-20 R-03 운영자 보존 pin의 선별 원문 기술 조회 성공([보존 상태](workflow/UPSTREAM-ARCHIVE-STATUS.md)). 사용자 보고 MIT 개별 허가·G7 원문/권리자/범위 및 B02 차단 판단 유지, 소스 직접 복사/채택 없음. 모든 실제 ADAPT/ADOPT/EXTEND는 [재사용 규약](workflow/REFERENCE-REUSE-STANDARD.md)의 원본·대상·수정·실제 검증 근거를 기록한다.
