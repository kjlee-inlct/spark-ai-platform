# SA-08 - Benchmark·테스트·CI

상태: REVIEWED (P0.3 CI/선별 CPU 범위) / SOURCE_ONLY. P6 Benchmark 미검토. 관련 Task: P0.2, P0.3, P6.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 미확인.
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 목적 및 조사 범위
bench/, tests/, dashboard/tests/, .github/, tools/ci-local.sh

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-11 — P0.3 시험 전 소스 분석
입력 commit: cc0bc3656f3b8845d72324db4a19c9f4d568b9c3. 상태: IN_PROGRESS / SOURCE_ONLY. 이전 초기 기록은 보존한다. 아래는 소스 관측이며 실행 결과가 아니다.

| 경로 | Blob SHA | 줄 범위 및 역할 |
|---|---|---|
| `docs/TESTING.md` | 4041099567592aa7b8c268a7673f7a7e131bd33f | 1–100: 계층, 로컬 실행, 격리 및 skip 의미 |
| `tools/ci-local.sh` | 2b77ea76e0a8f430a7c534b090dde30b3fb41741 | 64–96 도구 stub 및 Python 의존성; 122–186 환경 격리와 bash 실행; 233–285 worktree 생성/제거 |
| `.github/workflows/ci.yml` | 701f0e3880ba5246bbf01657e9c7ecb6eaaf86f3 | 3–30 수동 trigger/arm runner; 30–1181 정적·계약 검사; 1455–1945 suite, coverage, browser, fuzz 및 집계 경로 |
| `.github/workflows/platform-ci.yml` | 74d27a9d98399991dbe3e6a558f74c57814c4811 | 1–37 경량 정책 및 인벤토리 검증; 38–51 P0.2 전용 history-evidence |
| `.github/workflows/nightly.yml` | 5a80a03e9c82d0dd4a05d4703ac0cd268a378875 | 9–33 수동 arm64 one-process 회귀, pip 의존성 |
| `.github/workflows/pin-watch.yml` | 5df6ad0ffdfc216425f8e158df9962f04c228836 | 9–끝 수동 외부 pin 조회, token, label/issue 쓰기 |
| `tests/testpy.sh` | ecb4913b5fb2375dc8182c768b060f42dc22af5c | 1–26 Python 선택 및 의존성 실패 |
| `tests/run_suite.py` | 6a4b9a1947e81d08d9edd32ae18302477f7af9c8 | 49–85 Python audit hook 및 환경 검사; 86–156 파일 계획, subprocess timeout, sitecustomize 생성 |
| `tests/run_single.py` | eefed176b358ef3887cef5338726bf2de5dbb623 | 89–168 unittest 탐색, 그룹 실행 및 선언/실행 수 검증 |

### 호출 관계 및 부작용
- platform-ci는 정책 검사기와 구조/인벤토리 시험을 직접 호출한다. 현재 PR에서는 P0.2 전용 job이 적용되지 않는다.
- ci.yml은 static/suite/single/coverage/coverage-cockpit/cockpit/fuzz 및 checks 집계로 구성된다. run_suite의 Python socket.connect audit hook은 OS 수준 네트워크 차단이 아니다. run_single은 별도 subprocess에서 그룹 또는 one-process로 실행한다.
- ci-local은 workflow run 블록을 실행하며 HOME/TMPDIR 및 일부 자격증명 환경을 격리하고 도구 stub/패키지 유무를 검사한다. 그러나 임의 workflow 실행의 완전한 sandbox가 아니다. 전체 실행은 Git worktree 생성 및 제거/prune을 수행한다. 실제 DGX에서 전체 실행하지 않는다.
- cockpit workflow에는 Chrome 미설치 시 sudo apt/keyring 변경 및 외부 다운로드, agent bench에는 OpenCode release 다운로드가 있다. fuzz mutation은 시험 대상 소스를 일시 수정한다. pin-watch는 외부 접촉과 GitHub issue/label 쓰기를 명시적으로 수행하므로 CPU 기준선에서 제외한다.
- SA08-F01: 기존 TESTING.md/nightly/pin-watch 설명의 자동 실행 주기와 현행 수동 trigger가 불일치한다. 다음 CI 인벤토리 단계에서 정정 범위를 평가한다.
- SA08-F02: 로컬 wrapper의 부분 skip과 rc=0은 전체 PASS가 아니다. 다음 환경/시험 단계에서 실제 실행 수 및 skip을 별도 기록한다.
- SA08-F03: 외부 설치/쓰기 경로가 있어 전체 workflow 무조건 실행 금지. 다음 인벤토리 및 격리 환경 단계에서 안전한 실행 범위를 구체화한다.

첫 체크포인트의 시험 전 소스 검토 완료. 개별 테스트 내부 전체 감사, 정확한 job별 권한/의존성 인벤토리, runner 실측, 신규 시험은 아직 수행하지 않았다. P6 benchmark 상세 분석은 후속 Task 범위. 기존 head platform-ci run 48767242138 SUCCESS 관측, 새 CPU 기준선 PASS 아님.

## 2026-12-11 — CI 인벤토리 체크포인트
입력 92bddd5d34775dfd8919f2a2e207bb02b88c6330. [CI 기준선 감사](../CI-BASELINE.md)에 4 workflow / 12 job, 권한, 의존성, 외부 쓰기 및 실행 제한을 기록했다. SA08-F04(credential 경로 상세 검토)는 P0.4 후속 후보로 등록. 이전 mutation 설명 정정: 실제 tests/mutation.py 163–212는 임시 복사본만 수정한다. 기존 기록을 보존한다. 신규 CPU 시험 NOT_RUN.

## P0.3 환경 관측 준비
로컬 x86_64 및 DNS 차단 관측, PR 전용 hosted x86/arm probe 추가. [CI 기준선 감사](../CI-BASELINE.md) 참조. 원격 probe 미확인, CPU 시험 NOT_RUN.

## P0.3 원격 환경 관측 완료
run 48775073387, arm/x86 probe SUCCESS, 실제 merge-ref tree와 head tree 일치. namespace rc=1 양쪽, 의존성 제한 존재. [CI 기준선 감사](../CI-BASELINE.md)에 JSON 근거 누적. CPU 시험은 아직 NOT_RUN.

## P0.3 선별 CPU 시험 준비
CI-BASELINE.md에 YaRN/KV 합성 fixture 및 대상 코드 4개 전체 소스 검토, 안전 실행 범위와 SA08-F05 revision fallback 관측을 누적했다. 신규 matrix CPU runner 구현; 결과 확인 전 NOT_RUN.

## P0.3 선별 CPU 시험 결과
run 48780755008 양쪽 성공. AST 6/6 및 YaRN script rc=0, KV 15/15 각각 확인. 실제 merge tree 일치. [CI 기준선 감사](../CI-BASELINE.md)에 원시 JSON 근거 누적. SA08-F05 재현은 다음 단계.

## P0.3 SA08-F05 원본 비교
Alzeo 원본/develop/P0.3의 YaRN 및 KV blob SHA 동일 확인. 재현 관측 코드 추가, 실제 결과 미확인. 안전 계약 FAIL과 관측 성공을 분리한다. [CI 기준선 감사](../CI-BASELINE.md).

## P0.3 SA08-F05 동적 재현 완료
run 48792252717, 양쪽 동일 blob 실행 및 실제 tree 일치. YaRN rc=0/다른 snapshot 수정/backup 생성, safety_contract FAIL; KV rc=1/불변, safety_contract PASS. INHERITED_DEFECT_REPRODUCED 확정, OPEN 유지. P0.4 안전 감사 및 P1 fail-closed 수용 조건 후보. [CI 기준선 감사](../CI-BASELINE.md)에 JSON 근거 누적.

## P0.3 기준선 근거 정리
run 48792987815 policy 및 양쪽 재현 재확인. CI-BASELINE.md에 전체 실행/제외 판정, 누적 run 링크, 변경 범위 기록. 선별 PASS_WITH_LIMITATIONS, 전체 CPU NOT_RUN, SA08-F05 OPEN/safety FAIL. 마지막 분석 마감 대기.

## 2026-12-11 — P0.3 분석 마감
입력 13dd02721552ff40b9c28d1afdd3c6c4c9316a77. [CI 기준선 감사](../CI-BASELINE.md)의 실제 근거와 run 48797154849 재검증으로 P0.3 범위 REVIEWED. 초기 NOT_RUN 기록과 이후 분석/실패 결과는 역사적 근거로 보존한다. 신규 PR 전용 환경/CPU/재현 도구는 소스 검토와 시험 관측으로 분류한다. 전체 Benchmark 및 미검토 suite는 P6 등 후속 범위로 남긴다. SA08-F01 안내 반영, F02/F03 제한 유지, F04/F05 P0.4 위험 감사 후보, F05 P1 fail-closed 후보. F05 안전 FAIL/OPEN, 전체 CPU NOT_RUN, 운영 NOT_CERTIFIED. 소스 분석 마감 완료.

## 2026-12-12 — SA08-F05 사용자 승인 결함 보완 (P0.4)
입력 dcba3cf53b638b88abbabfe282f1126fef5e3c13, CI 48920320893 SUCCESS. 원본 YaRN blob 8107d7d0df69b726a8fcf615afb04b30f498bba2의 resolve_snapshot은 명시 revision 미존재 시 newest로 fallback한다. 사용자 요청에 따라 활성 PR #5에서 최소 변경: 명시 인수 미존재/빈 인수 rc=1, patch/check/restore 공통 resolver, 인수 생략 시 기존 newest 유지. tests/test_patch_yarn.py에 15개 거부 사례(5 revision 형태 x 3 mode), cache bytes/mtime 불변, valid ref/omitted revision 양성 시험 추가. platform-ci에 YaRN/KV 관련 CPU fixture 시험 연결. 과거 재현 도구 및 P0.3 FAIL 근거 보존; 과거 도구는 원본 blob 기준이므로 수정 head의 합격 시험이 아니다. 현재 OPEN/FAIL 역사 유지, FIX_IMPLEMENTED / VERIFICATION_PENDING; 새 head CI 및 관련 시험 확인 전 CLOSED 금지. 운영 NOT_RUN.

## 2026-12-12 — SA08-F05 수정 수용
검증 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d, source blob 5cf69ab73be203f749b240ba771693628beb6dd4, test blob 746a507bf7d39e11fb73110a0ce5144a23a845b1. platform-ci run 48921488203 / policy job 150461532851 SUCCESS. 로그: SA08-F05: 15 refusal cases, valid ref and omitted revision OK; test_patch_yarn: OK; KV 15 tests OK. 정책/구조/링크/고정 인벤토리 828개 및 변경 문법 검사 성공. 이전 P0.3 원본 재현 FAIL 보존. 현재 결함 범위 CLOSED / SOURCE_ONLY PASS (hosted x86_64); 수정 후 ARM64, 전체 회귀 및 운영 검증 NOT_RUN. 일반 경로 신뢰/동시 변경/실제 운영 cache는 별도 검토. PR #5 Draft, develop 미통합.

P0.4 단계 5: 4개 workflow의 현행 trigger/권한 재조회 및 [Security audit](../SECURITY-AUDIT.md)에 이전 제안 기록. SA08-F06 후보: pin-watch issue 조회 실패/중복 경쟁/출력 게시 경계. 실제 외부 호출 및 쓰기 NOT_RUN. SA08-F05 CLOSED/PASS 유지.
