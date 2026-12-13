# P0.5-3 — 고정 revision 및 고지 수용

2026-12-13 P0.5-3 수용: 입력 1791201c24008c2193620273aca8fa5bea1d81b2, platform-ci 49059210701 SUCCESS, PR #6 Draft. A–D3 상세 6개 및 JSON manifest 4개 대조, 고유 repository/revision 16개, tree 83517항목, 고지 후보 85개, 구조 오류 0. 고정 비교 ref 및 고지 수집 범위 DONE, 3/8. 실제 채택/배포 권리 및 artifact-source 결합 미확정. 다음 P0.5-4 A: Alzeo 파일별 고지 및 제3자 코드/자산 대조. 제품/시험/운영 변경 없음.

## 근거 및 정합성
| 부분 | 고정 ref | Tree 항목 | 고지 후보 |
|---|---:|---:|---:|
| [A](EXTERNAL-SOURCE-AUDIT-P0.5-3-A.md) / [manifest](external-repository-pins.json) | 4 | 2084 | 19 |
| [D1](EXTERNAL-SOURCE-AUDIT-P0.5-3-D1.md) / [manifest](external-dependency-pins-D1.json) | 4 | 46036 | 38 |
| [D2](EXTERNAL-SOURCE-AUDIT-P0.5-3-D2.md) / [manifest](external-dependency-pins-D2.json) | 3 | 30129 | 13 |
| [D3](EXTERNAL-SOURCE-AUDIT-P0.5-3-D3.md) / [manifest](external-dependency-pins-D3.json) | 5 | 5268 | 15 |
| 합계 | 16 | 83517 | 85 |

[B](EXTERNAL-SOURCE-AUDIT-P0.5-3-B.md)의 Studio/Orchestration 선언 12개 및 [C](EXTERNAL-SOURCE-AUDIT-P0.5-3-C.md)의 계승 24개 경로, 10개 image digest 선언을 연결한다. 기존 직접 조회 결과와 manifest의 SHA 형식, unique repository/revision, tree_truncated=false, root 고지 path/blob 및 직접 조회 경로 포함 여부를 JavaScript로 검사했다. JSON parse 4/4, 구조 오류 0. 이는 저장 근거의 정합성 검사이며 모든 외부 파일을 다시 읽거나 실제 artifact를 검증한 결과는 아니다. D1~D3 직접 조회 39개 ref/path, A root 3개 ref/path; Orchestration 공개 고지 없음 및 USER_REPORTED_AUTHOR_PERMISSION 별도 유지. Manifest의 PARTIAL은 전체 권리/의존성 미수용을 나타내므로 변경하지 않는다.

## 수용 및 제한
기존 체크리스트의 revision 및 실제 고지 수집을 감사 범위에서 수용한다. 최초 역사적 SHA UNKNOWN, floating 실제 설치 pin UNSELECTED, artifact-source UNVERIFIED, Orchestration 허가 원문 미검증 및 제3자 권리 미확정 유지. LiteLLM Enterprise 별도 권한, SGLang gateway 링크/byte 경계, TensorFold 추가 고지, CUDA/이미지/패키지/모델/자산 권리는 단계 4에서 검토한다. 소스 복사나 배포 허가를 뜻하지 않는다. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED. 이전 근거 및 실패 이력 보존.

## 다음 정확한 재개 위치 — P0.5-4
A: Alzeo 계승 ref의 manifest 고지 8개 및 해당 bench/evals, dashboard/static/img/logos, docs/licenses.md와 연결된 파일별 출처를 기존 SA-10 근거에 대조한다. 비교 ref의 동일 blob은 중복 본문 조회 없이 별도 ref 근거 유지. 이후 Studio xterm 및 직접 의존성, Orchestration 후보 및 제3자 권리, D1–D3 하위 고지와 package/image/model/asset을 검토한다. 미확인 권리는 차단으로 기록하고 실제 다운로드/빌드/실행은 하지 않는다. 단계 4는 아직 TODO.
