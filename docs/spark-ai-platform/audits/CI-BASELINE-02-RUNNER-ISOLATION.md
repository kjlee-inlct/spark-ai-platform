# CI 기준선 — 격리 환경 및 Runner 실측

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [CI-BASELINE](CI-BASELINE.md), 분할 입력 commit 4ec329f4c8974e29d71d5352d8927adcb152a6d5, 원본 blob 6bc9a0ecad6f1e174fb0859f7b27a7f782a23761, 원래 줄 51–149. 아래 원문은 당시 판정이며 최신 상태는 대표 문서를 따른다. 실제 시험을 새로 실행하지 않았다.

---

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
