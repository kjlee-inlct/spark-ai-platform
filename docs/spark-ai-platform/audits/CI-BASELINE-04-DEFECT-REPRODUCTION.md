# CI 기준선 — SA08-F05 기존 결함 재현

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [CI-BASELINE](CI-BASELINE.md), 분할 입력 commit 4ec329f4c8974e29d71d5352d8927adcb152a6d5, 원본 blob 6bc9a0ecad6f1e174fb0859f7b27a7f782a23761, 원래 줄 340–633. 아래 원문은 당시 판정이며 최신 상태는 대표 문서를 따른다. 실제 시험을 새로 실행하지 않았다.

---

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
