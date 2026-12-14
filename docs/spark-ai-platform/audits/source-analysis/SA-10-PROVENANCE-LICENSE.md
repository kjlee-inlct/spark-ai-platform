# SA-10 - 외부 소스·이미지·라이선스

상태: REVIEWED / SOURCE_ONLY (P0.5 정적 분석 범위; 권리 미확인 유지).
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 39a791779dfb589afa770bad5fcfffa0d4b5566a (부분 A; 아래 초기 템플릿은 이력).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 목적 및 조사 범위
images/, LICENSE, 외부 pin 및 의존성

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.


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

## 최신 상세 근거
[부분 A — 계승 고지·이미지·Pin](SA-10-PROVENANCE-LICENSE-P0.5-2-A.md). 2026-12-13 P0.5-2 부분 A: 입력 39a791779dfb589afa770bad5fcfffa0d4b5566a, CI 49006246709 SUCCESS, PR #6 Draft. 계승 출처 후보 35/35 동일 blob, 10개 본문 직접 조회, 고지·overlay·pin·mirror·시험 경계 기록. SA-10 IN_PROGRESS, P0.5 1/8 유지. 다음 부분 B pin/mirror 세부 및 images/ patch/overlay 헤더, 이후 C 벤치/UI 고지와 인벤토리. 상세 [SA-10 부분 A]의 정확한 목록 참조. 제품·시험·운영 변경 없음.

[부분 B — Pin/Mirror 및 이미지 출처](SA-10-PROVENANCE-LICENSE-P0.5-2-B.md). 2026-12-13 P0.5-2 부분 B: 입력 62f000b46c08f4a3178d2625b7e20f1e3c362107, CI 49006672599 SUCCESS, PR #6 Draft. Pin/Mirror·이미지 patch/overlay 18개 고유 경로 본문 조회, 날짜 기반 mirror 허용 조건과 이미지 권리 gate 차이, KDA/patch 출처 및 미확인 경계 기록. 다음 부분 C bench/UI 고지 및 인벤토리 대조. SA-10 IN_PROGRESS, 1/8, 신규 시험/복제/빌드/운영 변경 없음.

[부분 C — Benchmark/UI 및 인벤토리](SA-10-PROVENANCE-LICENSE-P0.5-2-C.md). 2026-12-13 P0.5-2 부분 C 및 단계 2 수용: 입력 d9dbfac4c0420fcffb6c58ec7541d17fdd89d62e, CI 49050684439 SUCCESS, PR #6 Draft. Benchmark/UI 고지 9개 본문 조회, A–C 고유 34개, 인벤토리 47/47 blob 동일. SA-10 REVIEWED(출처·고정 참조·고지 분석 범위), P0.5 2/8. 외부 원문·파일별 권리 미완료, 다음 P0.5-3 pin/notice manifest. 제품/시험/운영 변경 없음.

## P0.5-8 최종 수용
[최종 정합성 및 종료](../EXTERNAL-SOURCE-AUDIT-P0.5-8.md), [후속 채택 게이트](../EXTERNAL-SOURCE-AUDIT-P0.5-7.md). 입력 f13ca8fa7091ee46131eafc2d8781343d0de84ba의 저장 근거 및 선별 인덱스 링크를 대조했다. 기존 P0.5-2 분석 근거와 실패 이력 유지, 단계 4 제한 수용과 실제 권리 미확정/채택 차단 유지. 신규 제품 소스 및 시험 없음. SA-03/07/11의 후속 검토는 P0.6 책임이다.
