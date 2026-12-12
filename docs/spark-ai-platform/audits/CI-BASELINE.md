# P0.3 CI 및 CPU 기준선 감사

상태: IN_PROGRESS / SOURCE_ONLY. 입력 commit: 92bddd5d34775dfd8919f2a2e207bb02b88c6330. 본 기록은 체크리스트 2의 소스 인벤토리이며 runner 실측이나 전체 CPU PASS가 아니다.
[SA-08](source-analysis/SA-08-BENCH-TEST-CI.md) | [CI 정책](../workflow/CI-POLICY.md) | [계획](../plans/P0.3-ci-baseline/implement_plan.md)

## Workflow 인벤토리
고정 commit의 GitHub contents API로 .github/workflows 디렉터리를 조회하여 4개 파일을 확인했다. 모든 runner는 GitHub-hosted Ubuntu label로 선언되어 있다. 실제 runner 환경은 다음 체크포인트에서 검증한다.

| Workflow | Blob SHA | Trigger | 권한 | Job 수 |
|---|---|---|---|---:|
| platform-ci.yml | 74d27a9d98399991dbe3e6a558f74c57814c4811 | pull_request, main/develop push, manual | contents: read | 2 |
| ci.yml | 701f0e3880ba5246bbf01657e9c7ecb6eaaf86f3 | manual | contents: read | 8 |
| nightly.yml | 5a80a03e9c82d0dd4a05d4703ac0cd268a378875 | manual | contents: read | 1 |
| pin-watch.yml | 5df6ad0ffdfc216425f8e158df9962f04c228836 | manual | contents: read, issues: write | 1 |

## Job별 실행 계약 (12개)
x86 = ubuntu-24.04 선언, arm = ubuntu-24.04-arm 선언. 선언은 실제 CPU 증거가 아니다. 공통 checkout@v5; ci의 static/suite/single/coverage/coverage-cockpit/cockpit 및 nightly는 setup-node@v7 Node 24. checks는 checkout 없음. 외부 action/package 준비 자체도 네트워크 의존이다.

| Workflow / Job (줄) | Runner | 의존성 / 실행 | 부작용 및 제한 | 후보 판정 |
|---|---|---|---|---|
| platform / policy (13–37) | x86 | Python3, Git full history, platform_ci, layout, inventory tests | checkout, Git tree 읽기, syntax 검사; persist-credentials false | 필수 경량 |
| platform / history-evidence (38–51) | x86 | Git, history audit, 공개 upstream refs | 외부 Git 읽기, LFS false, persist-credentials false; P0.2 PR 전용 | P0.3 제외 |
| ci / static (15–1453) | arm | shellcheck, Node24, ruff 0.5.0, jinja2 3.1.6, bash/Python, fixtures | scratch 쓰기/정리; 1408 SGLang 원본 다운로드, 1447 OpenCode arm64 archive 다운로드; uninstall --list, stubbed install, 템플릿 검사 | 개별 안전 검사만 후보 |
| ci / suite (1454–1529) | arm | Pillow 13.0.0, ss, suite_reaper, run_suite | witness HOME hash, 지정 serving-port Python audit, descendant 종료, temp 삭제; shell curl은 hook 미관측 | 격리 환경에서만 후보 |
| ci / single (1530–1593) | arm | jinja2 3.1.6, Pillow 13.0.0, typesafe-sdk 0.7.0, run_single | 그룹별 subprocess 및 skip 검증; 의존성 설치 | 격리 환경에서만 후보 |
| ci / coverage (1594–1680) | arm | coverage 7.16.0, testpy, root module suites | .coverage 생성/삭제, 보고서, floor 판정 | 별도 측정 |
| ci / coverage-cockpit (1681–1760) | arm | coverage 7.16.0, hypothesis 6.168.0, dashboard tests | .coverage 생성/삭제, property checks, floor 판정 | 별도 측정 |
| ci / cockpit (1761–1890) | arm | Chrome, Node24, OpenCode 1/2 release, dashboard tests | Chrome 부재 시 Google keyring/APT 변경(1789–1796), 외부 archive, loopback server/browser | SOURCE_ONLY 현 단계 제외 |
| ci / fuzz (1891–1930) | arm | hypothesis 6.168.0, proxy_fuzz, mutation, property_checks | generated inputs; mutation은 temp repo 복사본 수정/정리 | 별도 측정 |
| ci / checks (1931–1945) | arm | 앞선 7 job, needs 및 always | RESULTS를 검증; 7개 모두 success 요구 | 전체 실행 집계 전용 |
| nightly / one-process (16–33) | arm | Node24, jinja2/Pillow/typesafe-sdk 위 버전, run_single --one-process | 단일 프로세스 상태 공유 검증, package 설치, timeout 90분 | 별도 회귀 |
| pin-watch / check (16–끝) | x86 | curl, gh, check-pins, registry/HF/GitHub/PyPI | 외부 조회, 실패 시 600초 재시도, label/issue 쓰기 | 제외 |

## 자격증명 및 외부 쓰기
- platform 두 job은 checkout credential 지속 저장을 명시적으로 해제한다. 나머지 checkout은 해당 옵션을 명시하지 않는다. contents: read는 쓰기 권한을 부여하지 않지만 runner 내 token 접근이나 모든 외부 접촉 방지를 의미하지 않는다.
- pin-watch는 github.token을 GITHUB_TOKEN/GH_TOKEN으로 주입하고 issues: write를 부여한다. 실패 경로의 gh label create --force 및 gh issue create는 실제 저장소 쓰기다. 이 workflow를 호출하지 않는다.
- tools/check-pins.sh (blob 1bef47f017adad9e1d08286224f83a481fbf368e, 137–161, 251–289, 322–448): 선택적 HF_TOKEN/GITHUB_TOKEN을 curl stdin config로 전달, registry token 취득 및 bearer header 사용, HF/GitHub/Docker Hub/GHCR/PyPI/NVIDIA PyPI 조회. 실제 값은 읽거나 기록하지 않았다. token 전달 경로의 상세 보안 검증은 P0.4.
- tests/suite_reaper.py (blob 62d09a1effc85ce7241e6b2ac16b249388c0e641, 78,147): listener 관측 및 signal 종료. 실제 운영 호스트 실행 금지.
- dashboard/tests/agent-bench.mjs (blob 400f899e8092ad7bb3930445007e6671edac793b, 63–125,191–329): temp root, release fetch, subprocess/loopback, fake host-command PATH 및 cleanup.
- tests/mutation.py (blob 3d4d5ed3fa7717309db49d4c05d6e3cdec68ed6d, 163–212): temp repo 복사본에서 수정하고 finally 복원/정리. 이전 SA-08의 소스 수정 표현을 구체화한다. 원본 checkout을 수정하는 설계가 아니다.

## 발견 사항 및 후속 처리
SA08-F01: 자동 주기 설명은 현행 수동 trigger와 불일치. 이번에 TESTING.md와 workflow 주석을 갱신하여 현행 정책을 명시하되 실행 로직은 변경하지 않는다.
SA08-F02: 부분 skip rc=0은 전체 PASS 아님. 환경/시험 단계에서 명시적인 수량과 결과 기록.
SA08-F03: 전체 wrapper 및 외부 설치/쓰기 job 실행 금지, 격리 후보만 선택.
SA08-F04: checkout credential 설정 차이 및 pin-watch token 경로는 P0.4 상세 안전 감사 후보. 현재 권한 변경 없음.

## 검증 상태
입력 head platform-ci run 48774334615 SUCCESS. 이번 인벤토리 4 workflows / 12 jobs의 소스 관측 완료. 신규 runner 실측, CPU 시험, 전체 회귀, 운영 인증은 NOT_RUN. 다음 체크포인트는 격리 arm64/x86 환경 확인. 개별 시험 내부의 완전한 side-effect 감사나 실제 외부 endpoint 검증은 주장하지 않는다.

## 격리 환경 확인 — 부분 관측 및 원격 probe 준비
입력 71897fd1cbfad48a27e38ee4edbf04d0875aab78, platform-ci 48774690076 SUCCESS, policy job 149947421114 SUCCESS, history-evidence skipped. 로그: hosted Ubuntu image ubuntu-24.04, image version 20261129.29.1, runner 2.338.2. 실제 arm64 및 runner Python/Node 실측은 아직 없음.
로컬 격리 컨테이너 실측: Linux x86_64, Python 3.13.5, Node v22.16.0, Git 2.47.3. bash/ss/unshare 존재, shellcheck/ruff/docker/qemu-aarch64 미발견. yaml/coverage/jinja2/PIL 존재, hypothesis/typesafe_sdk 미발견. unshare -Urn true rc=0 (namespace 생성 가능성만 관측, 모든 네트워크 차단 증명 아님). git ls-remote origin develop rc=128: github.com DNS 해석 실패. 로컬 전체 checkout 및 arm64 시험 불가.
P0.3 PR 전용 x86/arm matrix 환경 probe를 추가한다. checkout credential 지속 저장 및 LFS 해제, read-only permissions, 5분 timeout, 설치/운영 명령 없음. probe는 architecture, hosted runner, scratch, checkout SHA, 도구/모듈 및 namespace 가능성을 관측하며 CPU 회귀는 실행하지 않는다. 기존 policy job 유지. 신규 probe 결과 확인 전 체크리스트 3은 미완료.

## 격리 환경 확인 — 원격 실측 완료 (PASS_WITH_LIMITATIONS)
입력 3d600480b992d8915d9d9894941e86ddaf9597a8; platform-ci run [48775073387](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48775073387) SUCCESS. policy job 149948751009 SUCCESS; history-evidence skipped (P0.2 전용). 두 probe job SUCCESS.
실제 checkout SHA 3e0316084287d4ad3f68800796a0540302af0a8b는 GitHub PR merge ref이며 부모는 develop 9465969348eae9dc63ae82651023d92e0bc30430 및 입력 head 3d600480b992d8915d9d9894941e86ddaf9597a8; Git commit API로 tree 6371ea608b89cb2aa240d92fdc78a5dc6ea425fd 일치 확인. 원격 로그의 JSON 근거:
```json
[
  {
    "job_id": 149948750593,
    "report": {
      "arch": "aarch64",
      "expected_arch": "aarch64",
      "git": {
        "output": "git version 2.56.1",
        "rc": 0
      },
      "head": {
        "output": "3e0316084287d4ad3f68800796a0540302af0a8b",
        "rc": 0
      },
      "hosted_runner": true,
      "modules": {
        "PIL": false,
        "coverage": false,
        "hypothesis": false,
        "jinja2": true,
        "typesafe_sdk": false,
        "yaml": true
      },
      "network_namespace": {
        "output": "",
        "rc": 1
      },
      "node": {
        "output": "v22.23.5",
        "rc": 0
      },
      "python": "3.12.3",
      "scratch_writable": true,
      "tools": {
        "bash": true,
        "docker": true,
        "ruff": false,
        "shellcheck": true,
        "ss": true,
        "unshare": true
      }
    }
  },
  {
    "job_id": 149948751055,
    "report": {
      "arch": "x86_64",
      "expected_arch": "x86_64",
      "git": {
        "output": "git version 2.56.1",
        "rc": 0
      },
      "head": {
        "output": "3e0316084287d4ad3f68800796a0540302af0a8b",
        "rc": 0
      },
      "hosted_runner": true,
      "modules": {
        "PIL": false,
        "coverage": false,
        "hypothesis": false,
        "jinja2": true,
        "typesafe_sdk": false,
        "yaml": true
      },
      "network_namespace": {
        "output": "",
        "rc": 1
      },
      "node": {
        "output": "v22.23.5",
        "rc": 0
      },
      "python": "3.12.3",
      "scratch_writable": true,
      "tools": {
        "bash": true,
        "docker": true,
        "ruff": false,
        "shellcheck": true,
        "ss": true,
        "unshare": true
      }
    }
  }
]
```
두 architecture 및 hosted runner, scratch 확인 성공. Python 3.12.3 / Node v22.23.5 / Git 2.56.1. bash, ss, shellcheck, docker, unshare 존재; ruff 및 PIL/coverage/hypothesis/typesafe_sdk 부재. yaml/jinja2 존재. unshare -Urn true는 양쪽 rc=1: OS network namespace 격리 미수용. docker 존재는 사용 권한 또는 격리 검증이 아니며 실행하지 않았다. 네트워크 접근·운영 서비스가 없는 순수 로직 시험만 다음 단계 후보로 선정하고 실행 전 실제 시험 소스와 부작용을 검토한다. 외부 다운로드, sudo, 실제 Docker/서비스, 전체 suite 및 미설치 의존성 시험은 별도 근거 없이는 실행하지 않는다.
체크리스트 3은 환경 능력 및 제한을 확인하는 조건으로 완료한다. CPU 시험/전체 회귀/운영 인증 NOT_RUN. 다음은 안전한 정적/CPU 시험 선별 및 실행. 이전 로컬 관측 기록은 독립적인 이력이며 이번 수용은 위 원격 로그 및 Git API 근거에 한정한다.

## 안전한 정적/CPU 시험 — 선별 및 실행 경로 준비
입력 9dc88e588cbfa6dcf3cfcbaac3a2c317c7efad47; platform-ci 48780153988 SUCCESS. 단계 4 진행 중. 아래 4개 파일의 전체 소스를 검토했다.
- tests/test_patch_yarn.py (34dc0c06abf698785fbd871a40c4510b9b2ba5e2): 1 script, 23–124 synthetic temp cache/CLI/cleanup, 성공 marker 확인. 개별 assert 수를 unittest 수로 환산하지 않는다.
- tests/test_patch_kv.py (e380b58e29ec22dfcdc5303c6e2dbff569836d14): 15 unittest, 54–99 temp cache/symlink 및 CLI/inproc; 101–251 선언/거부/복구 검증.
- lanes/patch-yarn.py (8107d7d0df69b726a8fcf615afb04b30f498bba2): 36–116 파일 선택/백업/atomic replace. 실제 모델 캐시 대신 합성 fixture 인자만 전달한다.
- lanes/patch-kv.py (d8ad6ff2bbe1d0db3f5e5be9b742a19ac4535cf6): 42–116 local JSON read/atomic write 및 거부.
이 범위는 표준 라이브러리 및 임시 파일만 사용하고 실제 네트워크/서비스/GPU를 호출하지 않는다. reviewed source subset이지 일반 sandbox 증명은 아니다. 신규 tools/p03_cpu_baseline.py는 기존 matrix probe 성공 후 실행, 6개 파일 AST 및 2개 시험 실행, scratch HOME/TMPDIR, 최소 환경, timeout, 종료 코드/실행 수/marker 검증, JSON 로그 출력. 외부 설치 없음. 전체 suite/coverage/fuzz/browser 및 미검토 시험은 NOT_RUN; architecture-specific 실행은 별도 보류. 실제 CI 결과 확인 전 단계 4 미완료.
SA08-F05: patch-yarn.py 39–50에서 명시 revision의 config가 없으면 최신 snapshot으로 fallback한다. patch-kv.py의 fail-closed 동작 및 exact revision 설명과 다르다. 잘못된 snapshot 수정 가능성을 소스 관측으로 기록하고 P0.4/P1 관련 검토 후보로 연결한다. 이번 단계에서는 기존 동작 변경하지 않으며 실패 재현/분류 단계에서 합성 fixture로 확인할 예정이다.

## 선별 정적/CPU 시험 — 실행 결과 (PASS_WITH_LIMITATIONS)
입력 5e729e082f67b75a54313ec85df879831b3df1b2; [platform-ci 48780755008](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48780755008) SUCCESS. policy 149968230698 SUCCESS, history-evidence 149968233092 SKIPPED. arm job 149968230179, x86 job 149968230524 SUCCESS.
Checkout merge-ref 189990b713fc350cad87bb7694e24a5ae37ef89b, 부모 9465969348eae9dc63ae82651023d92e0bc30430, 5e729e082f67b75a54313ec85df879831b3df1b2, tree e6b0f50b982ec87cf673b3e4cf78bafc8dc6af9f; 입력 head tree 일치. 실제 로그 JSON:
```json
[
  {
    "job_id": 149968230179,
    "rows": [
      {
        "arch": "aarch64",
        "expected_arch": "aarch64",
        "git": {
          "output": "git version 2.56.1",
          "rc": 0
        },
        "head": {
          "output": "189990b713fc350cad87bb7694e24a5ae37ef89b",
          "rc": 0
        },
        "hosted_runner": true,
        "modules": {
          "PIL": false,
          "coverage": false,
          "hypothesis": false,
          "jinja2": true,
          "typesafe_sdk": false,
          "yaml": true
        },
        "network_namespace": {
          "output": "",
          "rc": 1
        },
        "node": {
          "output": "v22.23.5",
          "rc": 0
        },
        "python": "3.12.3",
        "scratch_writable": true,
        "tools": {
          "bash": true,
          "docker": true,
          "ruff": false,
          "shellcheck": true,
          "ss": true,
          "unshare": true
        }
      },
      {
        "gate": "ast",
        "files": [
          "lanes/patch-yarn.py",
          "lanes/patch-kv.py",
          "tests/test_patch_yarn.py",
          "tests/test_patch_kv.py",
          "tools/p03_runner_probe.py",
          "tools/p03_cpu_baseline.py"
        ],
        "rc": 0
      },
      {
        "argv": [
          "/usr/bin/python3",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/tests/test_patch_yarn.py"
        ],
        "declared": null,
        "marker": "test_patch_yarn: OK",
        "passed": true,
        "ran": null,
        "rc": 0,
        "stderr": "",
        "stdout": "test_patch_yarn: OK\n",
        "test": "tests/test_patch_yarn.py"
      },
      {
        "argv": [
          "/usr/bin/python3",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/tests/test_patch_kv.py"
        ],
        "declared": 15,
        "marker": null,
        "passed": true,
        "ran": 15,
        "rc": 0,
        "stderr": "...............\n----------------------------------------------------------------------\nRan 15 tests in 0.147s\n\nOK\n",
        "stdout": "",
        "test": "tests/test_patch_kv.py"
      }
    ]
  },
  {
    "job_id": 149968230524,
    "rows": [
      {
        "arch": "x86_64",
        "expected_arch": "x86_64",
        "git": {
          "output": "git version 2.56.1",
          "rc": 0
        },
        "head": {
          "output": "189990b713fc350cad87bb7694e24a5ae37ef89b",
          "rc": 0
        },
        "hosted_runner": true,
        "modules": {
          "PIL": false,
          "coverage": false,
          "hypothesis": false,
          "jinja2": true,
          "typesafe_sdk": false,
          "yaml": true
        },
        "network_namespace": {
          "output": "",
          "rc": 1
        },
        "node": {
          "output": "v22.23.5",
          "rc": 0
        },
        "python": "3.12.3",
        "scratch_writable": true,
        "tools": {
          "bash": true,
          "docker": true,
          "ruff": false,
          "shellcheck": true,
          "ss": true,
          "unshare": true
        }
      },
      {
        "gate": "ast",
        "files": [
          "lanes/patch-yarn.py",
          "lanes/patch-kv.py",
          "tests/test_patch_yarn.py",
          "tests/test_patch_kv.py",
          "tools/p03_runner_probe.py",
          "tools/p03_cpu_baseline.py"
        ],
        "rc": 0
      },
      {
        "argv": [
          "/usr/bin/python3",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/tests/test_patch_yarn.py"
        ],
        "declared": null,
        "marker": "test_patch_yarn: OK",
        "passed": true,
        "ran": null,
        "rc": 0,
        "stderr": "",
        "stdout": "test_patch_yarn: OK\n",
        "test": "tests/test_patch_yarn.py"
      },
      {
        "argv": [
          "/usr/bin/python3",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/tests/test_patch_kv.py"
        ],
        "declared": 15,
        "marker": null,
        "passed": true,
        "ran": 15,
        "rc": 0,
        "stderr": "...............\n----------------------------------------------------------------------\nRan 15 tests in 0.177s\n\nOK\n",
        "stdout": "",
        "test": "tests/test_patch_kv.py"
      }
    ]
  }
]
```
양쪽 AST 6/6, YaRN script marker 및 rc=0, KV unittest 15/15 rc=0, skip 없음. 합산 30 unittest 및 2 script 실행(서로 다른 시험 30개라는 의미 아님). 기존 runtime 소스 변경 없음. namespace rc=1 양쪽. coverage/fuzz/browser/전체 suite/architecture-specific 시험 NOT_RUN 또는 SKIPPED_BY_POLICY(격리 및 의존성 제한); 전체 CPU 기준선은 미인증. 단계 4의 안전한 선별 실행 및 제외 기록 조건 완료. 다음 단계 5: SA08-F05 synthetic missing-revision 재현 및 inherited baseline 비교; 현재 기존 시험 실패 없음. 잠재 결함은 미재현 상태로 유지.

## 단계 5 — 기존 결함 분류 및 재현 경로
입력 8ca0d6bf957a91dad4407e4257d141694d9926e9; platform-ci 48789609872 SUCCESS. 고정 원본 Alzeo d4d82c196e378133670f1c8825537845974c0ce5, develop 9465969348eae9dc63ae82651023d92e0bc30430, P0.3 head에서 lanes/patch-yarn.py blob 8107d7d0df69b726a8fcf615afb04b30f498bba2 및 lanes/patch-kv.py blob d8ad6ff2bbe1d0db3f5e5be9b742a19ac4535cf6 일치 확인. SA08-F05는 신규 변경이 아닌 동일 원본 소스의 잠재 결함으로 분류 가능; 동적 재현 결과는 아직 미확인.
신규 tools/p03_revision_repro.py는 위 blob SHA를 런타임에 검증하고 각 도구에 독립적인 temp cache와 존재하지 않는 revision을 전달한다. 다른 snapshot의 config 변경/backup 생성/rc/sha256/출력을 관측. YaRN 안전 계약 FAIL이 예상되는 재현 관측이며, 관측 성공과 기능 안전 PASS를 분리한다. KV는 fail-closed 대조군. 예상 불일치 시 job 실패. 기존 시험은 그대로 유지하며 실제 모델/서비스 접근 없음. 양쪽 CI 로그 확인 전 단계 5 미완료. 원본과 동일 blob을 직접 실행하므로 별도의 원본 checkout 실행을 주장하지 않는다. 후속 수정 시 관측기의 고정 blob 계약도 재검토해야 한다.

## 단계 5 — SA08-F05 실제 재현 및 기존 결함 분류 완료
입력 db2bff93cd1f16467b0dbb9f0c915945f65b02bc; [platform-ci 48792252717](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48792252717) SUCCESS. policy 150008112315 SUCCESS, history-evidence 150008114102 SKIPPED. x86 job 150008111906, arm job 150008112209 SUCCESS.
실제 merge-ref 801cb575a20299984cacdb6228cb02e6336f39e7, 부모 9465969348eae9dc63ae82651023d92e0bc30430, db2bff93cd1f16467b0dbb9f0c915945f65b02bc, tree ae404ad68cd448676734c54071d4f414400cbd68; 입력 head tree 일치. 실제 JSON:
```json
[
  {
    "job_id": 150008111906,
    "rows": [
      {
        "arch": "x86_64",
        "expected_arch": "x86_64",
        "git": {
          "output": "git version 2.56.1",
          "rc": 0
        },
        "head": {
          "output": "801cb575a20299984cacdb6228cb02e6336f39e7",
          "rc": 0
        },
        "hosted_runner": true,
        "modules": {
          "PIL": false,
          "coverage": false,
          "hypothesis": false,
          "jinja2": true,
          "typesafe_sdk": false,
          "yaml": true
        },
        "network_namespace": {
          "output": "",
          "rc": 1
        },
        "node": {
          "output": "v22.23.5",
          "rc": 0
        },
        "python": "3.12.3",
        "scratch_writable": true,
        "tools": {
          "bash": true,
          "docker": true,
          "ruff": false,
          "shellcheck": true,
          "ss": true,
          "unshare": true
        }
      },
      {
        "gate": "ast",
        "files": [
          "lanes/patch-yarn.py",
          "lanes/patch-kv.py",
          "tests/test_patch_yarn.py",
          "tests/test_patch_kv.py",
          "tools/p03_runner_probe.py",
          "tools/p03_cpu_baseline.py"
        ],
        "rc": 0
      },
      {
        "argv": [
          "/usr/bin/python3",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/tests/test_patch_yarn.py"
        ],
        "declared": null,
        "marker": "test_patch_yarn: OK",
        "passed": true,
        "ran": null,
        "rc": 0,
        "stderr": "",
        "stdout": "test_patch_yarn: OK\n",
        "test": "tests/test_patch_yarn.py"
      },
      {
        "argv": [
          "/usr/bin/python3",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/tests/test_patch_kv.py"
        ],
        "declared": 15,
        "marker": null,
        "passed": true,
        "ran": 15,
        "rc": 0,
        "stderr": "...............\n----------------------------------------------------------------------\nRan 15 tests in 0.165s\n\nOK\n",
        "stdout": "",
        "test": "tests/test_patch_kv.py"
      },
      {
        "after_sha256": "5318e11c6a6cd2d4e053aebd0ad019e996d52419184b95027857efa691354461",
        "after_window": 1010000,
        "argv": [
          "/usr/bin/python3",
          "-I",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/lanes/patch-yarn.py",
          "/tmp/p03-revision-mt3sa79j/cache",
          "fixture/model",
          "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
        ],
        "backup_created": true,
        "before_sha256": "c83f360143f25c1ccfde8ff2622d2d7c495f0b8d75eab2cf6f42bff300d4407c",
        "blob_sha": "8107d7d0df69b726a8fcf615afb04b30f498bba2",
        "changed": true,
        "classification": "INHERITED_DEFECT_REPRODUCED",
        "missing_created": false,
        "observation_matched": true,
        "present": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "rc": 0,
        "requested": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
        "safety_contract": "FAIL",
        "script": "patch-yarn.py",
        "stderr": "",
        "stdout": "note: pinned revision bbbbbbbbbbbb has no config.json snapshot, falling back to the newest one\nYaRN 1M applied to /tmp/p03-revision-mt3sa79j/cache/hub/models--fixture--model/snapshots/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/config.json (original backed up as config.json.pre-yarn)\n"
      },
      {
        "after_sha256": "c83f360143f25c1ccfde8ff2622d2d7c495f0b8d75eab2cf6f42bff300d4407c",
        "after_window": 262144,
        "argv": [
          "/usr/bin/python3",
          "-I",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/lanes/patch-kv.py",
          "/tmp/p03-revision-6m1_63b0/cache",
          "fixture/model",
          "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
        ],
        "backup_created": false,
        "before_sha256": "c83f360143f25c1ccfde8ff2622d2d7c495f0b8d75eab2cf6f42bff300d4407c",
        "blob_sha": "d8ad6ff2bbe1d0db3f5e5be9b742a19ac4535cf6",
        "changed": false,
        "classification": "FAIL_CLOSED_CONTROL",
        "missing_created": false,
        "observation_matched": true,
        "present": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "rc": 1,
        "requested": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
        "safety_contract": "PASS",
        "script": "patch-kv.py",
        "stderr": "no cached config.json for fixture/model @ bbbbbbbbbbbb under /tmp/p03-revision-6m1_63b0/cache: fetch the checkpoint first\n",
        "stdout": ""
      }
    ]
  },
  {
    "job_id": 150008112209,
    "rows": [
      {
        "arch": "aarch64",
        "expected_arch": "aarch64",
        "git": {
          "output": "git version 2.56.1",
          "rc": 0
        },
        "head": {
          "output": "801cb575a20299984cacdb6228cb02e6336f39e7",
          "rc": 0
        },
        "hosted_runner": true,
        "modules": {
          "PIL": false,
          "coverage": false,
          "hypothesis": false,
          "jinja2": true,
          "typesafe_sdk": false,
          "yaml": true
        },
        "network_namespace": {
          "output": "",
          "rc": 1
        },
        "node": {
          "output": "v22.23.5",
          "rc": 0
        },
        "python": "3.12.3",
        "scratch_writable": true,
        "tools": {
          "bash": true,
          "docker": true,
          "ruff": false,
          "shellcheck": true,
          "ss": true,
          "unshare": true
        }
      },
      {
        "gate": "ast",
        "files": [
          "lanes/patch-yarn.py",
          "lanes/patch-kv.py",
          "tests/test_patch_yarn.py",
          "tests/test_patch_kv.py",
          "tools/p03_runner_probe.py",
          "tools/p03_cpu_baseline.py"
        ],
        "rc": 0
      },
      {
        "argv": [
          "/usr/bin/python3",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/tests/test_patch_yarn.py"
        ],
        "declared": null,
        "marker": "test_patch_yarn: OK",
        "passed": true,
        "ran": null,
        "rc": 0,
        "stderr": "",
        "stdout": "test_patch_yarn: OK\n",
        "test": "tests/test_patch_yarn.py"
      },
      {
        "argv": [
          "/usr/bin/python3",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/tests/test_patch_kv.py"
        ],
        "declared": 15,
        "marker": null,
        "passed": true,
        "ran": 15,
        "rc": 0,
        "stderr": "...............\n----------------------------------------------------------------------\nRan 15 tests in 0.218s\n\nOK\n",
        "stdout": "",
        "test": "tests/test_patch_kv.py"
      },
      {
        "after_sha256": "5318e11c6a6cd2d4e053aebd0ad019e996d52419184b95027857efa691354461",
        "after_window": 1010000,
        "argv": [
          "/usr/bin/python3",
          "-I",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/lanes/patch-yarn.py",
          "/tmp/p03-revision-expddtma/cache",
          "fixture/model",
          "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
        ],
        "backup_created": true,
        "before_sha256": "c83f360143f25c1ccfde8ff2622d2d7c495f0b8d75eab2cf6f42bff300d4407c",
        "blob_sha": "8107d7d0df69b726a8fcf615afb04b30f498bba2",
        "changed": true,
        "classification": "INHERITED_DEFECT_REPRODUCED",
        "missing_created": false,
        "observation_matched": true,
        "present": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "rc": 0,
        "requested": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
        "safety_contract": "FAIL",
        "script": "patch-yarn.py",
        "stderr": "",
        "stdout": "note: pinned revision bbbbbbbbbbbb has no config.json snapshot, falling back to the newest one\nYaRN 1M applied to /tmp/p03-revision-expddtma/cache/hub/models--fixture--model/snapshots/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/config.json (original backed up as config.json.pre-yarn)\n"
      },
      {
        "after_sha256": "c83f360143f25c1ccfde8ff2622d2d7c495f0b8d75eab2cf6f42bff300d4407c",
        "after_window": 262144,
        "argv": [
          "/usr/bin/python3",
          "-I",
          "-B",
          "/home/runner/work/spark-ai-platform/spark-ai-platform/lanes/patch-kv.py",
          "/tmp/p03-revision-r4j1mzwr/cache",
          "fixture/model",
          "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
        ],
        "backup_created": false,
        "before_sha256": "c83f360143f25c1ccfde8ff2622d2d7c495f0b8d75eab2cf6f42bff300d4407c",
        "blob_sha": "d8ad6ff2bbe1d0db3f5e5be9b742a19ac4535cf6",
        "changed": false,
        "classification": "FAIL_CLOSED_CONTROL",
        "missing_created": false,
        "observation_matched": true,
        "present": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "rc": 1,
        "requested": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
        "safety_contract": "PASS",
        "script": "patch-kv.py",
        "stderr": "no cached config.json for fixture/model @ bbbbbbbbbbbb under /tmp/p03-revision-r4j1mzwr/cache: fetch the checkpoint first\n",
        "stdout": ""
      }
    ]
  }
]
```
양쪽 기존 AST 6/6, YaRN script 성공, KV 15/15 재확인. SA08-F05 양쪽 동일 재현: 요청 revision b*40 부재, 존재 revision a*40 수정, window 262144→1010000, backup 생성, rc=0. 안전 계약 FAIL. KV 대조군 rc=1, 기존 파일 SHA256 불변, backup 없음, 안전 계약 PASS. 관측기 성공은 결함 재현 성공이며 제품 안전 PASS가 아니다. Alzeo/develop/head의 동일 blob 및 실행시 blob 검증에 근거하여 INHERITED_DEFECT_REPRODUCED 확정. 별도 원본 checkout 실행은 하지 않았다.
처리: P0.3은 기준선 분석 업무로 제품 동작 보존. SA08-F05 OPEN, P0.4 안전 감사에서 위험 및 호출자 영향 평가, P1 엔진/모델 adapter 설계 시 명시 revision fail-closed 및 부정/회귀시험 수용 조건 반영 후보. 수정 완료 아님; 실제 모델 cache에는 적용하지 않았다. 기존 시험 실패 없음, 전체 CPU 회귀 NOT_RUN. 단계 5 완료. 다음 단계 6: 전체 기준선 근거 정리 및 미실행 사유 명시.

## 단계 6 — 기준선 검증 근거 확정
입력 15408a0f552a1b4903f7d5a47543344757d971b4; develop 9465969348eae9dc63ae82651023d92e0bc30430. [platform-ci 48792987815](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48792987815) SUCCESS. 실제 merge ref b6fb3779233781954d2073504c3901d9a8c55259의 두 부모 및 tree 483755be96821c4396132a08680390c046ea57e5 일치 확인. 양쪽 job 로그와 policy 로그를 직접 조회했다.
| Gate | 근거 | 판정 |
|---|---|---|
| 필수 policy | job 150010659985: 정책 6, layout 8, inventory 5 tests OK, 변경 경로 검사 대상 15 | PASS |
| 환경 | x86 150010660257 / arm 150010660563: hosted, arch 일치, namespace rc=1 | PASS_WITH_LIMITATIONS |
| 선별 정적/CPU | 같은 job: AST 6/6, YaRN script rc=0/marker, KV 15/15 rc=0 각각 | PASS |
| SA08-F05 | 같은 job: YaRN rc=0 safety FAIL, KV rc=1 safety PASS, 양쪽 observation_matched true, 원본 blob 일치 | INHERITED_DEFECT_REPRODUCED / OPEN |
| P0.2 history-evidence | 150010662138 | SKIPPED_BY_POLICY |
| 전체 static/suite/single/coverage/coverage-cockpit/cockpit/fuzz/checks | ci.yml 수동 미실행; namespace 미수용, 일부 의존성 부재 및 외부 설치/접촉 경로 | NOT_RUN |
| nightly one-process | 수동 미실행, 같은 제한 | NOT_RUN |
| pin-watch | 외부 token/issue/label 쓰기 | SKIPPED_BY_POLICY |
| 실제 GPU/GB10/운영 서비스 | SOURCE_ONLY, 별도 승인 및 실기 없음 | NOT_RUN / NOT_CERTIFIED |

### 누적 CI 근거 인덱스
| 입력 Head | CI Run | 확인 범위 |
|---|---|---|
| cc0bc3656f3b8845d72324db4a19c9f4d568b9c3 | [48767242138](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48767242138) | 초기 경량 |
| 92bddd5d34775dfd8919f2a2e207bb02b88c6330 | [48774334615](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48774334615) | SA-08 |
| 71897fd1cbfad48a27e38ee4edbf04d0875aab78 | [48774690076](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48774690076) | CI 인벤토리 |
| 3d600480b992d8915d9d9894941e86ddaf9597a8 | [48775073387](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48775073387) | 양쪽 환경 |
| 9dc88e588cbfa6dcf3cfcbaac3a2c317c7efad47 | [48780153988](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48780153988) | 환경 문서 후 CI |
| 5e729e082f67b75a54313ec85df879831b3df1b2 | [48780755008](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48780755008) | 선별 CPU |
| 8ca0d6bf957a91dad4407e4257d141694d9926e9 | [48789609872](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48789609872) | CPU 문서 후 CI |
| db2bff93cd1f16467b0dbb9f0c915945f65b02bc | [48792252717](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48792252717) | 결함 재현 |
| 15408a0f552a1b4903f7d5a47543344757d971b4 | [48792987815](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48792987815) | 재현 문서 후 재검증 |

### 변경 범위 및 판정
develop 대비 15개 변경 경로: workflow 1, 신규 P0.3 도구 3, 문서 11(기존 task.md 포함). runtime 및 기존 시험 소스 변경 없음. 기존 baseline의 결함을 수정한 것이 아니며 기존 회귀 조건 완화 없음. 신규 관측기의 성공은 제품 안전 FAIL을 숨기지 않는다. SA08-F01 문서 안내 반영, F02/F03 선별 실행 제한, F04/F05 후속 P0.4 감사 후보(F05 P1 설계 후보 포함). 전체 CPU 기준선은 NOT_RUN; 선별 기준선은 PASS_WITH_LIMITATIONS. P0.3 체크리스트 6의 근거 기록 완료, 마지막 분석 마감 및 동일 PR 종료 문서/최종 CI는 아직 미완료. 이 기록은 입력 head에 대한 것이며 신규 문서 커밋의 CI를 선행 주장하지 않는다.

## 단계 7 — P0.3 소스 분석 마감
입력 13dd02721552ff40b9c28d1afdd3c6c4c9316a77; [platform-ci 48797154849](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48797154849) SUCCESS. policy 150025230987 SUCCESS; x86 150025231419 및 arm 150025231468 SUCCESS; history-evidence 150025233220 SKIPPED. 양쪽 로그에서 checkout 0da36374c806cb461eb6217c2964ac2da5b79741, AST rc=0, YaRN script rc=0, KV 15/15 rc=0, YaRN 안전 FAIL 및 KV 대조군 PASS 재확인. merge ref 부모 및 tree 806863eefe0fe69e8e57274771006a51af4115f4 일치.
P0.3 범위의 분석/선별 시험/기존 결함 분류/근거 기록 완료. SA-08의 P0.3 범위 REVIEWED; Benchmark(P6) 및 전체 suite 내부 감사 미완료. 신규 도구 3개와 PR 전용 matrix는 P0.3 증거 재현용이며 일반 PR에서 실행되지 않는다. 고정 blob 관측기는 후속 제품 수정에 일반 회귀 gate로 전용하지 않는다. SA08-F04/F05를 P0.4 위험 감사 후보로 전달하며 F05의 fail-closed 개선은 P1 설계 후보; OPEN 및 안전 FAIL 보존. 기존 분석/실패/수용 조건 유지.
최종 산출물 판정 DONE / 선별 PASS_WITH_LIMITATIONS; 전체 CPU NOT_RUN, 운영 NOT_CERTIFIED. 동일 PR #3 종료 문서에 7/7 반영, 실제 통합은 최종 head 필수 CI와 diff 검토 후에만 수행한다. 아직 발생하지 않은 merge 결과는 주장하지 않는다.

## 2026-12-12 — SA08-F05 후속 수정 수용 (P0.4)
검증 head 25fdf4a75de4552d4840c436e45fbc2a0f79bd9d, source blob 5cf69ab73be203f749b240ba771693628beb6dd4, test blob 746a507bf7d39e11fb73110a0ce5144a23a845b1. platform-ci run 48921488203 / policy job 150461532851 SUCCESS. 로그: SA08-F05: 15 refusal cases, valid ref and omitted revision OK; test_patch_yarn: OK; KV 15 tests OK. 정책/구조/링크/고정 인벤토리 828개 및 변경 문법 검사 성공. 이전 P0.3 원본 재현 FAIL 보존. 현재 결함 범위 CLOSED / SOURCE_ONLY PASS (hosted x86_64); 수정 후 ARM64, 전체 회귀 및 운영 검증 NOT_RUN. 일반 경로 신뢰/동시 변경/실제 운영 cache는 별도 검토. PR #5 Draft, develop 미통합.
P0.3 기준선의 FAIL은 변경하지 않는다. 현재 수정 결과는 별도 검증 head의 결과다.
