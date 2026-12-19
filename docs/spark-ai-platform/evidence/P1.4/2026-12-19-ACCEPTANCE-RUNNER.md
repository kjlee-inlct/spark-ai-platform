# P1.4 체크 2 부분 B — 독립 SOURCE_ONLY Runner

2026-12-19 / [계획](../../plans/P1-core/P1.4-core-acceptance/implement_plan.md) / [부분 A](2026-12-19-LEDGER-FOUNDATION.md). 입력 head `2aa0d8cc70db7182a1f6f3c32859d42f2c278180`, tree `2b1d0fa851f9e8ab7d9966fe505c57ab052db583`, PR #13 Draft / develop e026fa869a3dad9a4bd9fc50b6a67772f03c9bc5. [입력 exact CI 50455750224](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50455750224) completed SUCCESS, policy job 155683802516 및 신규 ledger step SUCCESS. 원 코드/28그룹 221 원장 변경 없음.

## 구현 및 안전 경계
- [ledger](../../../../tests/p1_acceptance.py): 비 PASS case의 미관측 identity는 None으로 정확 보존(PASS에는 digest 필수), CLI 진입점.
- [runner](../../../../tests/p1_acceptance_runner.py): 기존 ledger 재사용. JSON manifest는 data-only expected inventory, 실제 등록된 2 HARNESS callbacks를 독립 실행(누락된 manifest로 실행 선택 축소 불가), 별도 frozen known-answer digest와 worker 관측 bytes SHA256 비교. callback에서 명시적 check가 실측 assertion count이며 조건 불충족/0/skip/exception/identity 없음은 비 PASS. 제공된 결과 값을 실행으로 인증하지 않음.
- Python 고정 등록 child만 실행, 각 120s 및 전체 600s deadline, subprocess timeout 후 회수, 미실행·실패/timeout의 identity 없음·spy 미관측 보존, raw stderr/exception 내용 기록 금지. child schema 및 exit 상호 대조, 누락/중복/예상외와 identity/expected assertions 변경은 ledger에서 실패/차단. stdout 제한은 수집 후 64KiB 검사이며 임의 신뢰 불가 코드용 자원 sandbox가 아님.
- 명시적 효과 Probe 12종과 child Python audit hook: process, socket, 파일 쓰기/삭제/rename 등 특정 mutation, 신규 파일 read 차단; 차단 시 시도 수를 실측하고 PASS 금지. worker는 minimal 환경, 고정 순수 synthetic callbacks만 실행. 독립 OS sandbox, 실제 제품/Docker/systemd/secret 전체 경로의 무부작용 증거는 아님. 체크 3 fixture 및 adapter injection에서 실제 관련 spy 적용 예정. 지정 Git 조회/child 실행/격리 report는 test-only 허용 작업.
- CLI 고정 manifest, clean actual Git HEAD/tree 및 base 조상 전/후 확인, temp/RUNNER_TEMP의 신규 JSON report exclusive 생성, 기존 파일/checkout write 거부, SOURCE_ONLY, normalized repo-relative worker argv(개인 경로 미기록), exit 0 PASS / 1 실패·차단 / 2 입력·환경·보고서 오류. 기존 immutable source ledger/P9 원 기록 그대로. Manifest seed 2 HARNESS cases는 제품 RC/EA/LG나 실제 엔진 시험 아님.
- [검증](../../../../tests/integration/test_p1_acceptance_runner.py): 기존 10개 보존 + 11 methods(실제 독립 실행, omitted manifest, timeout, whole deadline, assertion, swallowed failure/spy, skip/missing, malformed JSON, report overwrite, child audit guard, independent count mismatch).
- [CI](../../../../.github/workflows/platform-ci.yml): 기존 모든 steps/권한/trigger 유지, 별도 CLI 실행 및 보고서 step 추가.

## 실제 로컬 검증
Windows Python 3.13.15, 격리 5파일 복사, `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests/integration -p 'test_p1*.py' -v`: Ran 21 tests in 1.261s, OK exit 0 (기존 10 + 신규 11). 실제 socket/write/subprocess 시도는 disposable child audit에서 선차단. 실제 서비스/엔진/GPU/network 호출 없음.
로컬 합성 fixture Git checkout(원격 전체 checkout 아님) 자체 SHA `199ec057a6edaef9963eb7093e8c4066079312a4`, tree `162a6d02a9d0f1731be64011e91e58c765e67281`: `python -B tests/p1_acceptance.py --manifest tests/fixtures/p1/acceptance_manifest.json --base <fixture SHA> --report <isolated temp JSON>`, exit 0, SOURCE_ONLY PASS 2/2, 2+2 assertions, child exits (0,0), 두 known-answer digest exact. 최초 Git fixture 준비에서 Windows dubious ownership 오류 발생(exit 128); 해당 fixture에만 process-local safe.directory 지정 후 성공, global Git 설정 변경 없음. Ubuntu exact checkout/CI는 새 head에서 확인 필요.

## 상태
체크 2 부분 B 구현 제출, 아직 exact 새 head CI 및 검토 전 공식 1/6. CI 충족 후 체크 2 DONE 및 체크 3 착수. P9 NOT_RUN / 전체 CPU SKIPPED_BY_POLICY / 운영 NOT_CERTIFIED. 실제 제품 E2E·LG-06 및 29그룹 전체 manifest는 체크 3/4 책임, 외부 권리·위험 및 기존 FAIL 변경 없음.
