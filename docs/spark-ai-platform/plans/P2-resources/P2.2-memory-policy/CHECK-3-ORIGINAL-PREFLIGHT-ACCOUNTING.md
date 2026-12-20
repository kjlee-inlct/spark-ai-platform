# P2.2 체크 3 — Alzeo 원본 기동 전 메모리 회계 결함

2026-12-20 / SOURCE_ONLY / PR #15 Draft. 입력 head `a43a93c14f5025eb2699266daa622d29e8da3e4a`, develop `3037677434886a569dd64232cde22311cc80db23`, [입력 CI 50586600299](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50586600299) SUCCESS. [보류 및 재평가](SOURCE-FIRST-ARCHITECTURE-HOLD.md) 우선 적용. D1~D5 HOLD/2 of 5/체크 3 CHANGE_REQUIRED 유지.

## 실제 요구 및 원본 경로

R-01 `lanes/engine-preflight.sh` baseline blob `e0087ccea2029c0754867fb1420b5a9ae82f1f67` (입력 tree 동일). 기존 unit ExecStartPre → guard → cockpit `dashboard/lifecycle.py::parse_preflight`의 기존 권한·소비 경로. 원본 `gpu_holders` 성공 후 `orphan_gib`의 awk 계산에서 없는 MemTotal은 0; 파일 열기 실패의 rc도 호출부에서 무시. 따라서 no memory held라는 잘못된 성공을 반환했다. 직접 fake SMI exit 0, missing total/empty/missing file에서 rc0 재현. 이는 실제 호출 경로 결함이며 새로운 memory manager나 모델 추정기의 필요성을 입증하지 않는다.

## 참고 코드 적용 판정

| 원본/참고 | 판단 |
|---|---|
| R-01 `orphan_gib`, 기존 bounded wait, 정상 타 Lane 허용 및 cockpit 계약 | EXTEND(실제 결함 최소 수정), 나머지 REUSE. |
| R-02 Spark-Studio @ `6062680394b43e487a175c55c877350929fad2b6`, [runners.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/runners.py) blob `23585a37785ffaaf291061fd02d0def14c40d9b0` L167–176 `_mem_available_gb`: 예외 시 None; L937–988 `_reclaim_after_teardown`: bounded 재측정/회수. 두 부분 직접 재조회. | 측정 실패와 값 0 분리라는 검증된 구현 패턴 참고. psutil/daemon thread/drop caches/timeout 후 flush는 목적 및 권한 불일치로 미채택. 직접 코드 복사 ADAPT 아님. |
| R-03 @ `eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd`, `llama-swap/scripts/lib-wait-mem-stable.sh::wait_for_stable_memory/wait_for_gmem_release` L15~EOF blob `b3e44071bfb213f6de0a57686b25654d89101c35` | [고정 원문 검토 기록](../../../audits/P1-P2.2-SOURCE-REUSE-P2.md) 참조(이번 세션 직접 재조회 아님). 기존 R-01 wait로 충분; 신규 wait/외부 source 복사 DEFER, G7/R09/B02 차단 유지. |

## 최소 수정 및 보존 범위

- 기존 awk에서 MemTotal 양수·MemFree 존재/범위, 보고된 회계 필드의 단위·정수·중복·범위 검증. 누락 subtractive 필드는 보수적으로 과대 추정(예: 구버전 커널의 SecPageTables); 기존 계산 및 threshold/rounding 보존.
- orphan_gib의 nonzero 결과를 기존 wait/refuse 분기로 연결. 원래 remnant 및 SMI 실패 우선순위, bounded retry, 'beside' 동작과 타 프로그램 허용 유지. 회계 오류에는 실제 회수 실패와 구분되는 기존 journal 형식으로 사유 표출. 실제 재부팅 권고 대신 회계 점검.
- MemAvailable은 기존 진단용이며 이 수정의 허용 기준이 아님. SMI의 partial/N/A, orphan 휴리스틱, host sample race 및 lease/admission 증명은 아직 별개 문제. 성공은 global admission이 아니다.
- 신규 제품 모듈/외부 파일/manager/daemon/설정/엔진 수정 없음. 4 pin 및 신규 구조 HOLD CI 보호 유지. SA04-F02/F09 관련 제한적 개선이며 기존 위험 REVIEW를 닫지 않는다.

## 검증

Linux Python 3.12.16 부분 checkout. 기존 `Box`의 가짜 proc/meminfo/SMI/docker를 그대로 활용.
- RED: 신규 unknown test 1 method, 일반/보조 Lane 20 subtest 모두 실패(기존 guard에서 rc0 또는 다른 사유); missing total/empty/missing file 직접 rc0 확인.
- GREEN: `bash -n lanes/engine-preflight.sh` PASS; `python -m unittest discover -s tests -p test_engine_preflight.py -k WhatBlocksAStart -k TheEngineOfALaneBeside -k TheCockpitReadsWhatItWrites -v` **29/29 PASS (52.787s)**, 추가 4 methods(20 invalid subcase, optional kernel category, 재측정 정상 복구, cockpit contract). 최초 28 methods 실행은 부분 checkout에 install-ocr.sh 누락으로 1 ERROR; 동일 input head 원문 보충 및 최종 재실행 성공. 원본 기존 정상/외부 program/remnant/driver 오류/side Lane 회귀 포함.
- 경량 CI 기존 preflight selector에 beside 및 cockpit class 추가. 신규 head CI 미확인(원격 SHA 기준 후속 확인). 실제 GPU, 서비스/모델, 전체 CPU, Coverage/Fuzz, P9/GB10 NOT_RUN; 운영 NOT_CERTIFIED. 외부 시험 NOT_RUN. P9 관련 SA04-F02/F09 및 MP/RO scope 이관 유지.
- 다음: 기존 guard의 partial/N/A 및 실제 fit/pool/floor 차이를 원본/참고 소스와 비교하고, 기존 합성 결과의 유지·축소·이관 범위를 판단한다. 전체 구조 보류 해제나 Merge가 아니다.

2026-12-20 원격 검증: 구현 head `cb68a4f9d9231d056d784056bcee60647241840e`, tree `28c90e682939a2926eec5a7a480c55d01396e80b`, [CI 50587848060](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50587848060) SUCCESS. policy job 156094986738 checkout adc48e96 (해당 head → develop 3037677434886a569dd64232cde22311cc80db23), 필수 steps 전체 SUCCESS, 원본 preflight 29/29 PASS(51.177s), 선택 2 SKIPPED. 변경 파일 13/13 exact. D1~D5 HOLD, 체크 3 CHANGE_REQUIRED, 공식 2/5 유지. 이 검증 기록 커밋 자체의 CI는 별도 원격 확인.
