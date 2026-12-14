# P0.5 — External source and license audit

Status: DONE (SOURCE_ONLY audit deliverables; PR integration subject to live gates). Dependencies: P0.2. Scope: SOURCE_ONLY unless separate approval.

## Goal
Verify exact external source provenance and permissible reuse.

## Read first
Read SOURCE-PROVENANCE.md, THIRD-PARTY-LICENSES.md, external repositories' license and source.

## Implementation checklist
- [x] [초기 외부 비교 분석](../../research/README.md)의 R-01~R-03 및 D-03 기록을 기준으로 실제 외부 revision, license 원문, 후보 파일/함수/줄 범위와 의존성을 대조한다. 최초 분석 SHA 미확인 부분과 이번 신규 검토를 구분하고, 허용/차단 판정 및 근거를 누적한다.
- [x] 소스 분석 체크포인트 (SA-10): 출처 및 라이선스 판정 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: 출처, immutable revision 및 라이선스.
- [x] Pin external revisions and collect actual license notices.
- [x] Audit candidates file-by-file including dependencies/assets/models. DONE_WITH_LIMITATIONS — 사용자 승인된 정적 범위; [수용 및 채택 전 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-ACCEPTANCE.md).
- [x] Classify reuse, independent implementation, dependency or blocked; no unlicensed copying. [분류 근거](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-5.md).
- [x] Review diverged branches for provenance without merging. [분기 출처 근거](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-6.md).
- [x] Record license gates and integration matrix updates. [게이트 및 추적](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md).

- [x] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
audits/EXTERNAL-SOURCE-AUDIT.md; provenance/license manifests.

## 2026-12-14 사용자 승인 — 감사 간소화
현재 단계의 수용 기준은 기존 정적 근거, 기본 권리 분류, 미확인 권리 차단 및 채택 전 검증 이관이다. 실제 모델/데이터 해시, 전체 전이 의존성/SBOM, 자산 최종 권리는 관련 후보 채택 전 검증한다. 추가 감사 하위 단계 생성 금지. 기존 근거와 최초 요구 보존. 상세 조건은 [단계 4 수용](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-ACCEPTANCE.md). P0.5-5~8 기존 수용 조건 유지.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
[최종 수용](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-8.md). Orchestration 개별 허가 원문 및 제3자 권리, 실제 artifact/source, 모델·데이터·자산 권리 미확정; [G1~G8 채택 전 게이트](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md) 유지. 초기 MIT metadata 및 공개 Orchestration 라이선스 미확인 이력 보존.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.


2026-12-13 P0.5 착수: 사용자 진행 승인으로 기존 착수 보류 해제. PR #5 MERGED, develop 5c5bfa09c519ea8690ab0dab507be0e5300f8426, 통합 platform-ci 49001461437 SUCCESS. 기존 P0.5 브랜치 동일 SHA에서 재개. P0.5-1 부분 근거: 3개 LICENSE 원문 조회 및 Orchestration tree/개별 MIT 허가 사용자 확인. 0/8, 다음 D-03 후보 파일/함수/줄/의존성 대조. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 이 변경의 CI/PR은 원격 확인.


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


2026-12-13 P0.5-1 부분 대조 A: 입력 4bb69b4cd672a5d2a56d2d019c2028a349727109, PR #6 OPEN Draft, platform-ci 49002995392 SUCCESS. 외부 고정 revision 18개 파일(각 원본 6개)의 blob/선언 행/직접 import 근거 기록. 전체 함수 및 파일별 권리 감사 아님. 0/8 유지. 다음 Studio benchmark/agent/engine 및 Orchestration launcher/guard/recipe 후보, Alzeo 기존 SA 범주 대조. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.
[감사 상세](../../audits/EXTERNAL-SOURCE-AUDIT.md).


2026-12-13 P0.5-1 부분 대조 B: 입력 2fe61dde642725688bc703e3a233a7d4a6d115ba, CI 49003260572 SUCCESS, PR #6 Draft. Studio 잔여 명시 후보 13개 조회 및 선언/선별 import/Blob 기록, 누적 31개(Alzeo 6/Studio 19/Orchestration 6). 사용자 지시: 각 부분 종료마다 상세 근거·잔여 파일·재개 위치를 동일 커밋에 기록. 다음 Orchestration launcher/guard/recipe 6개(정확한 목록은 감사 상세), 이후 Alzeo 범주별 SA 대조. 0/8 유지; 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 대조 C: 입력 e00de22205d5b904e0147253ef7e774ecccddd0f, CI 49003725910 SUCCESS, PR #6 Draft. Orchestration 잔여 6개 고정 revision 본문/Blob/선별 선언·명령 근거 기록. 누적 명시 후보 37/37 (Alzeo 6/Studio 19/Orchestration 12), 전체 함수/권리/의존성 수용 아님. 다음 Alzeo installer/Lane/systemd/diagnostic/bench/tests 기존 SA-01/02/04/05/08/09 근거 대조 및 단계 1 수용 조건 확인. 상세 감사 문서에 재개 위치 보존. 0/8 유지, 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 D 및 단계 1 수용: 입력 b9677a1ac523ffe594f70d2769519603d4dfb104, CI 49003978283 SUCCESS, PR #6 Draft. Alzeo 계승/외부 비교/프로젝트 tree 3개 대조, R-01 명시 22개 경로 기준선/프로젝트 blob 22/22 동일, 7개 SA 상세 근거 연결, 추가 5개 직접 조회(Studio hostinfo/vitals/db/sparkrun_service, Alzeo sudoers 시험). A–D 누적 42개 고유 직접 조회. 단계 1 비교 근거 범위 DONE, 1/8; 파일별 권리/전이 의존성 및 미확인 경계 유지. 다음 P0.5-2 SA-10 실제 출처·이미지·pin·라이선스 근거 누적. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 사용자 문서 크기 관리 지시: 입력 3c74302f94abc302a03861528e926f242e64ba63, PR #6 OPEN Draft, platform-ci 49004377530 SUCCESS. P0.5-1 DONE(1/8) 유지, 현재 문서 정리만 수행. EXTERNAL-SOURCE-AUDIT, CURRENT, SESSION-LOG, IMPLEMENTATION-STATUS의 원문을 동급 경로 상세 문서로 분할하고 기존 경로는 인덱스/최신 요약으로 유지. 원문 연속 구간 재결합 일치 확인(커밋 전), 새 CI/원격 재검증 대기. 다음 P0.5-2 SA-10. 제품/시험/운영 변경 없음.
[감사 분할 인덱스](../../audits/EXTERNAL-SOURCE-AUDIT.md), [문서 크기 정리 현황](../../workflow/DOCUMENT-SIZE-REGISTER.md). 다음부터 상세 근거는 단계별 문서, 진행 이력은 활성 Task 로그에 기록하고 계획에는 체크리스트/현재 요약/근거 링크만 유지한다.

문서 구조 정리 DONE 8/8: 원격 검증 입력 f3518bcb33d77013d7ec46c7f131f67edfd8c1a0, CI 49005918656 SUCCESS, 원문 8/8 및 상세 연결 35/35 일치. [정리 현황](../../workflow/DOCUMENT-SIZE-REGISTER.md), [활성 로그](../../workflow/SESSION-LOG-P0.5-01.md). P0.5 1/8, 다음 SA-10.

P0.5-2 부분 A: [상세 근거 및 다음 파일](../../audits/source-analysis/SA-10-PROVENANCE-LICENSE-P0.5-2-A.md). 1/8 유지.

P0.5-2 부분 B: [상세 근거 및 다음 파일](../../audits/source-analysis/SA-10-PROVENANCE-LICENSE-P0.5-2-B.md). 1/8 유지.

2026-12-13 P0.5-2 부분 C 및 단계 2 수용: 입력 d9dbfac4c0420fcffb6c58ec7541d17fdd89d62e, CI 49050684439 SUCCESS, PR #6 Draft. Benchmark/UI 고지 9개 본문 조회, A–C 고유 34개, 인벤토리 47/47 blob 동일. SA-10 REVIEWED(출처·고정 참조·고지 분석 범위), P0.5 2/8. 외부 원문·파일별 권리 미완료, 다음 P0.5-3 pin/notice manifest. 제품/시험/운영 변경 없음.
[부분 C 상세](../../audits/source-analysis/SA-10-PROVENANCE-LICENSE-P0.5-2-C.md).

P0.5-3 부분 A: [상세 및 다음 목록](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-A.md), [pin/notice manifest](../../audits/external-repository-pins.json). 2/8 유지.

P0.5-3 부분 B: [상세 및 다음 목록](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-B.md). 2/8 유지.

P0.5-3 부분 C: [상세 및 다음 목록](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-C.md). 2/8 유지.

P0.5-3 부분 D1: [상세 및 다음 목록](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-D1.md). 2/8 유지.

P0.5-3 부분 D2: [상세 및 다음 목록](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-D2.md). 2/8 유지.

P0.5-3 부분 D3: [상세 근거 및 다음 수용 대조](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-D3.md). 2/8 유지.

P0.5-3 DONE (3/8): [수용 근거 및 P0.5-4 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-3-ACCEPTANCE.md).

P0.5-4 부분 A1: [상세 및 A2 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md). 3/8 유지.

P0.5-4 부분 A2: [상세 및 B 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-A2.md). 3/8 유지.

P0.5-4 부분 B1: [상세 및 B2 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md). 3/8 유지.

P0.5-4 부분 B2: [상세 및 B3 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B2.md). 3/8 유지.

P0.5-4 B3a: [상세 및 B3b 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3a.md). 3/8 유지.

P0.5-4 B3b: [상세 및 B3c 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3b.md). 3/8 유지.

P0.5-4 B3c: [상세 및 B3d 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3c.md). 3/8 유지.

P0.5-4 B3d1: [상세 및 B3d2 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d1.md). 3/8 유지.

P0.5-4 B3d2: [상세 및 B3 수용 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d2.md). 3/8 유지.

P0.5-4 B3 및 Studio B: [정적 범위 수용 및 제한](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md). 다음 C, 3/8 유지.

P0.5-4 C1: [상세 및 C2 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C1.md). 3/8 유지.

P0.5-4 C2a: [상세 및 C2b 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C2a.md). 3/8 유지.

P0.5-4 C2b 및 C: [정적 범위 수용 및 D 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md). 3/8 유지.

P0.5-4 D1: [상세 및 D2 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D1.md). 3/8 유지.

P0.5-4 D2a: [상세 및 D2b 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D2a.md). 3/8 유지.

P0.5-4 D2b: [상세 및 D2c 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D2b.md). 3/8 유지.

P0.5-4 D2c: [상세 및 D3 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D2c.md). 3/8 유지.

P0.5-4 D3a: [상세 및 D3b 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D3a.md). 3/8 유지.

P0.5-4 D3b: [상세 및 D3c 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D3b.md). 3/8 유지.

P0.5-4 D3c: [상세 및 D3d 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D3c.md). 3/8 유지.

P0.5-4 D3d: [상세 및 D3e 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D3d.md). 3/8 유지.

P0.5-4 D3e: [상세 및 D3 정합성 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D3e.md). 3/8 유지.

P0.5-4 D: [정적 범위 수용 및 E1 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-D-ACCEPTANCE.md). DONE_WITH_LIMITATIONS, 3/8 유지.

P0.5-4 E1a: [다운로드/recipe 인벤토리 및 E1b 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-E1a.md). 3/8 유지.

P0.5-4 E1b: [config/launcher 인벤토리 및 E1c 재개 위치](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-E1b.md). 3/8 유지.

P0.5-4 E1c: [후보 통합 및 E2/E3/E4 인계](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-E1c.md). E1 인벤토리 범위 완료, 3/8 유지.

P0.5-4 DONE_WITH_LIMITATIONS (4/8): [E2~E4 종합 및 사용자 승인된 수용 범위](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-4-ACCEPTANCE.md). 다음 P0.5-5.

P0.5-5 DONE (5/8): [재사용 경로 분류](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-5.md). 실제 채택 승인 아님. 다음 P0.5-6.

P0.5-6 DONE (6/8): [분기 출처 감사](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-6.md). 실제 merge 없음. 다음 P0.5-7.

P0.5-7 DONE (7/8): [게이트 및 통합 추적](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md). 실제 채택 승인 아님. 다음 P0.5-8.

P0.5-8 DONE (8/8): [최종 정합성 검증 및 종료 근거](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-8.md). PR #6 최종 head CI/검토 후 통합; 다음 P0.6.
