# GOV-04 — 전체 영구 문서 정합성 검토

2026-12-28 KST / SOURCE_ONLY / 상태 REVIEWED(문서 범위). 사용자 요청 영구 문서 전체 검토. 입력 고정: develop `fc073a65dca0e03c231d900e782096a30a7e209e` (#19 MERGED, push CI 52187026457 SUCCESS), P3.1 `1ed8fe57bbc6fa4ee6d6205084402b23911e89ca` (#18 Draft, PR CI 52187210532 SUCCESS), Alzeo `d4d82c196e378133670f1c8825537845974c0ce5`. 두 ref 및 #18 실제 base/head·mergeable 확인. [GOV-03 규범](../workflow/PHASE-FUSION-ACCEPTANCE.md), [문서 규약](../workflow/DOCUMENTATION-STANDARD.md).

## 조사 범위 및 실제 결과

| 범위 (입력 tree) | develop | P3.1 | 결과/한계 |
|---|---:|---:|---|
| 추적 Markdown 전수 UTF-8 읽기 | 665 | 674 | 정상 |
| 플랫폼 폴더 + root Agent 문서 | 575 | 584 | 구조 전수; 활성 규범·목표/계약/ADR, 연구 D/C 및 계획 인덱스/수용 책임의 직접 대조 |
| 기타 Alzeo 계승 Markdown | 90 | 90 | 원본 보존, 상대 경로 점검. 역사 원본의 모든 실측/운영 주장 재검증 아님 |
| 플랫폼 JSON | 8 | 8 | JSON decode 정상 |
| 상대 Markdown 링크 검사(플랫폼) | 9437 | 9544 | 대상 누락/제목 anchor 후보 없음(간이 Markdown 파서, 실제 GitHub 렌더 전체 인증 아님) |
| Task ID / 계획 / branch map | 61/61/61 | 61/61/61 | 중복, 경로 누락 및 ID/브랜치 불일치 없음. 상태 요약 드리프트는 아래 참조 |
| 플랫폼 문서 16 KiB 이상 / 32 KiB 이상 | 34/1 | 34/1 | 1개 위험 등록부 40,405 B. 상세 이력 분리; 기존 안정 표 유지 |

검사 방법: `git ls-files -z`에서 *.md/플랫폼 *.json 전체 열거, Python UTF-8 decode/JSON parse, markdown fenced code 제외 상대 경로/heading slug 및 명시 anchor 대조, 각 task.md 8열/plan 링크와 TASK-BRANCH-PR-MAP 첫 두 열의 ID/branch 비교, byte count. 기존 경량 검사 `python3 tools/platform_ci.py`의 task 순환/대소문자/링크/보류 검사 별도. 외부 URL 접속 재검증은 하지 않음(원본 고정 pin/권리 상태 임의 변경 없음). 원본 문서 검사에서 CHANGELOG의 LEAN.md 과거 상대 링크 누락 1개, OCR 문서의 `tbl-0.md`는 Markdown 출력 예시, BENCHMARKS heading anchor 1개는 실제 제목 존재 확인(간이 파서 한계); 원본 이력 및 본문 비변경. 플랫폼 문서의 역사적 증거/각 기능 실제 동작의 전수 재실행·재해석을 의미하지 않는다.

## 확인된 정합성 차이 및 처분

| ID | 발견 사항 | 정정/남은 책임 |
|---|---|---|
| DA-01 | README·CURRENT·HANDOFF·상태·task 및 plan index의 P2.2/P2.4 또는 P3.1 이전 상태가 최신으로 표시, develop의 GOV-03 PR 대기 및 #18의 stale receipt | [CURRENT](../workflow/CURRENT.md)를 원격 관측의 단일 최신 커서로 사용. 브랜치별 상태/CI·수용 vs 융합 명시, 인계/상태/index는 링크 위주. 과거 원문은 동일 디렉터리 history 또는 입력 commit의 정확 경로로 보존. |
| DA-02 | D-01 초기 "완전히 새로운 독립 프로젝트", D-02/F04 독립 구현, 초기 INTEGRATION-MATRIX와 P8 실기 등 역사 제안이 현재 규범처럼 읽힐 위험 | 최초 원문/표 보존하고 최신 ADR/ADAPT·G7·P9·융합 수용 선행 문구 추가. [아키텍처](../ARCHITECTURE.md) 구성도와 파일 목록은 목표 책임이지 새 제품 생성 지시 아님. |
| DA-03 | P3~P9 상위/마지막 수용 child 및 템플릿에 융합 수용 직접 연결 부족 | P3.5, P4.5, P5.4, P6.5, P7.4, P8.4, P9.6에 해당 마지막 체크에 적용 명시. 각 상위 계획에서 동일 규약을 링크. P0.8 및 P1/P2 역사 수용 유지. 9축을 D-02 F01~F12와 연결(신규 범위/수치 목표 아님). |
| DA-04 | P1/P2 기존 소스 DONE과 정식 융합 평가 미완료의 책임이 P3.1 보조 체크에만 있어 누락 위험 | [GOV-05](../plans/GOV-05-p1-p2-fusion-review/implement_plan.md) TODO 등록. 정식 요구별 재평가와 후속 정정을 구분해 추적. P3 독립 안전 검토 허용, 영향 구현 READY 보류. |
| DA-05 | 단일 위험 원장 40,405 B, 이전 32 KiB 예외가 장기화 | [위험 등록부](RISK-REGISTER.md)의 88개 stable row·헤더 원문 유지, 후반 이력은 [분리 이력](RISK-REGISTER-HISTORY-01.md)으로 이동, 합성/해시 대조 및 링크 유지. 16 KiB 이상 기존 문서는 [크기 등록부](../workflow/DOCUMENT-SIZE-REGISTER.md)의 기존 단계적 검토 유지. |
| DA-06 | 일반 PR·소스·Phase·운영 수용과 추상 후보 해석의 혼동 가능 | [문서 규약](../workflow/DOCUMENTATION-STANDARD.md), [템플릿](../plans/TEMPLATE.md), [PR 템플릿](../../../.github/pull_request_template.md) 및 [기능 채택표](../research/decisions/FEATURE-ADOPTION-MATRIX.md)에 직접 연결. 기존 필수 CI/최소 시험/권리·G7/HOLD·P9 불변. |

## 판정과 재개

문서 전수 구조 및 활성 규범/계획 정합성 검토는 완료 대상. 다음 P1/P2의 실제 코드·caller·참조 기능 융합 달성 정식 평가는 별도 GOV-05 미완료. 기존 P3.1 1/5, 체크 2-F exact CI SUCCESS 및 기존 독립 source review 다음 2-G 유지; durable authority BLOCKED, P2 D1~D5 HOLD, R03 G7/복원 UNKNOWN, 39/235(147 TEST_DEFERRED/88 BLOCKED), P9 NOT_RUN/운영 NOT_CERTIFIED 유지. 기존 Alzeo 기본 동작/제품 코드 변경 없음. 일반 CI 성공을 실제 기능 융합이나 실기 수용으로 승격하지 않는다.


P1~P9 상위 9 + child 41 = 50개 계획 모두 SOURCE-REFERENCES.md 상대 링크 보유 및 대상 존재 확인. 마지막 수용 child P3~P9 7개에 융합 수용 직접 링크 검사. root task/branch map 및 계획 인덱스의 새 GOV-04/GOV-05 2개 행/링크 정합, 미실행 Task 상태는 유지.

## 정정 산출물 로컬 검증 (GOV-04)

격리 checkout Python 3. 변경 Markdown 55개, 비문서 diff 0. `python3 tools/platform_ci.py` 1543 추적 경로 PASS; `python3 tests/test_platform_ci.py` 10/10 PASS; `python3 tests/test_layout.py` 8/8 PASS; `git diff --cached --check` PASS. 정정 후 672개 Markdown/582개 플랫폼·Agent 문서, JSON 8개; 플랫폼 상대 링크 9,622개 검사에서 누락/anchor 후보 0. Task 63개(22 DONE, 39 TODO, 2 IN_PROGRESS)의 map/plan/index 경로/ID/브랜치 63/63 일치. 기존 위험 표 88행 exact, 원문 40,405 B를 앞 100줄 + 별도 13,885 B 이력으로 재결합 exact; 현 대표 27,216 B. 새 history 3개(CURRENT, HANDOFF, 계획 인덱스) 입력 blob byte exact. 변경 문서 중 32 KiB 초과 없음. 전체 CPU/실기/운영 NOT_RUN. 이 결과는 문서 수용이며 원격 최종 CI 별도.
