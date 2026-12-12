# CI 기준선 — 선별 정적·CPU 시험

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [CI-BASELINE](CI-BASELINE.md), 분할 입력 commit 4ec329f4c8974e29d71d5352d8927adcb152a6d5, 원본 blob 6bc9a0ecad6f1e174fb0859f7b27a7f782a23761, 원래 줄 150–339. 아래 원문은 당시 판정이며 최신 상태는 대표 문서를 따른다. 실제 시험을 새로 실행하지 않았다.

---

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
